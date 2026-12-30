"""Offline JSON to XLSX. No network, credentials or external packages.

python -B export_book.py study.json study.xlsx
One new file per run. Only simulation fields are imported. The embedded blank
template is pinned to prevent a populated workbook from leaking other records.
"""
import argparse
import hashlib
import io
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET
import zipfile

TEMPLATE = Path(__file__).resolve().parent.parent / "assets" / "Fullstackinno-User-Validation.xlsx"
DIGEST = "4a48f5a7abd01a19137f41f6d2991c3664508add854756aa9d7fd2f20f640622"
NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
ET.register_namespace("x", NS[1:-1])
ET.register_namespace("r", "http://schemas.openxmlformats.org/officeDocument/2006/relationships")
FIELDS = "role income family habits preferences interests personality mbti".split()
MONEY = re.compile(r"人民币|美元|欧元|日元|英镑|港币|港元|新台币|台币|澳元|加元|新元|韩元|卢比|CNY|RMB|USD|EUR|JPY|GBP|HKD|NTD|TWD|AUD|CAD|SGD|INR|KRW|[¥￥$€£元]", re.I)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def label(s, optional=False):
    require(isinstance(s, str) and (optional or s.strip()) and len(s) <= 5000,
            "需要非空文本，每个字段最多 5000 字。")
    require(not re.search(r"[\x00-\x08\x0b\x0c\x0e-\x1f\ud800-\udfff\ufffe\uffff]", s),
            "包含工作簿不支持的字符。")
    return s.strip()


def unique(pairs):
    row = dict(pairs)
    require(len(row) == len(pairs), "JSON 中有重复字段。")
    return row


def parse(data):
    require(isinstance(data, dict), "需要任务 JSON 对象。")
    batch = label(data.get("batch"))
    require(re.fullmatch(r"[a-fA-F0-9]{16}", batch), "批次编号须为 16 位十六进制。")
    mode = data.get("mode")
    require(mode in ("synthetic", "anchored"), "不支持的模拟模式。")
    questions = data.get("questions")
    require(isinstance(questions, list) and 1 <= len(questions) <= 6, "请提供 1 至 6 个问题。")
    questions = [label(q) for q in questions]
    seats, results = data.get("seats"), data.get("results", [])
    require(isinstance(seats, list) and 5 <= len(seats) <= 10, "请提供 5 至 10 席。")
    require(isinstance(results, list), "results 须为数组。")
    ids = [f"B{i:02d}" for i in range(1, len(seats) + 1)]
    subjects, completed, seen, sources = {}, {}, set(), set()
    for seat in seats:
        require(isinstance(seat, dict), "席位格式错误。")
        sid = label(seat.get("id"))
        require(sid in ids and sid not in subjects, "席位编号重复或不连续。")
        source = label(seat.get("source", ""), True)
        if mode == "anchored":
            require(re.fullmatch(r"A\d{2}", source) and source not in sources, "锚点须为独立匿名编号，如 A01。")
            sources.add(source)
        else:
            require(not source, "纯合成模式不能引用锚点。")
        subjects[sid] = (source, label(seat.get("variation", ""), True))
    for result in results:
        require(isinstance(result, dict), "返回结果格式错误。")
        sid = label(result.get("id"))
        require(sid in ids and sid not in seen, "返回结果含重复或未知席位。")
        seen.add(sid)
        if result.get("ok") is False:
            continue
        require(result.get("ok") is True, "每条结果都须给出布尔值 ok。")
        profile = result.get("profile")
        answers = result.get("answers")
        require(isinstance(profile, dict) and isinstance(answers, list) and len(answers) == len(questions),
                "成功结果须含完整画像和逐题回答。")
        completed[sid] = ([label(profile.get(k)) for k in FIELDS], [label(a) for a in answers],
                          label(result.get("counterexample")), label(result.get("followup")))
    return batch, mode, questions, ids, subjects, completed, seen


def export_book(data, destination, template=TEMPLATE):
    batch, mode, questions, ids, subjects, completed, seen = parse(data)
    dest = Path(destination)
    require(dest.suffix.lower() == ".xlsx", "输出文件名须以 .xlsx 结尾。")
    require(not dest.exists(), "输出文件已存在，请另选新文件名。")
    original = Path(template).read_bytes()
    require(hashlib.sha256(original).hexdigest() == DIGEST, "需要随包提供的原始空白模板。")
    with zipfile.ZipFile(io.BytesIO(original)) as source:
        parts = {name: source.read(name) for name in source.namelist()}
    paths = {i: f"xl/worksheets/sheet{i}.xml" for i in (1, 2, 4, 5)}
    sheets = {i: ET.fromstring(parts[p]) for i, p in paths.items()}
    rows = {(i, int(el.attrib["r"])): el for i, root in sheets.items() for el in root.iter(NS+"row")}
    cells = {(i, el.attrib["r"]): el for i, root in sheets.items() for el in root.iter(NS+"c")}

    def put(sheet, ref, value, cache=False):
        el = cells[sheet, ref]
        require((el.find(NS+"f") is not None) == cache, "模板公式区不匹配。")
        for child in list(el):
            if child.tag != NS+"f":
                el.remove(child)
        if isinstance(value, int):
            el.set("t", "n")
            ET.SubElement(el, NS+"v").text = str(value)
        elif cache:
            el.set("t", "str")
            if value:
                ET.SubElement(el, NS+"v").text = value
        elif value:
            # Excel treats inline strings literally even with =, +, -, or @ prefixes.
            el.set("t", "inlineStr")
            node = ET.SubElement(ET.SubElement(el, NS+"is"), NS+"t")
            node.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
            node.text = re.sub(r"_(?=[xX][0-9A-Fa-f]{4}_)", "_x005F_", value)
            row = rows[sheet, int(ref[1:])]
            lines = sum(1 + len(line)//12 for line in value.splitlines())
            row.set("ht", str(max(float(row.attrib.get("ht", 0)), min(400, 16*lines+8))))

    put(2, "C5", len(ids))
    put(2, "C7", "模拟访谈 " + batch)
    put(2, "C8", label(data.get("goal")))
    put(2, "C10", label(data.get("target")))
    put(2, "C14", "\n".join(f"{i}. {q}" for i, q in enumerate(questions, 1)))
    purpose = "纯合成" if mode == "synthetic" else "匿名行为锚定，仅保留编号"
    put(2, "C16", f"{purpose}。成功 {len(completed)} 席。B01 对应 S01 和 BOT-01，依次类推。画像及问答均为假设。")
    put(4, "B5", "所有属性均为合成假设，不能归因给真人。收入保留原币种和周期，MBTI 不预测购买行为。")
    put(5, "B5", "一行一问。反例与追问属于整席，共享内容重复展示，不能当作独立证据。无回答的席位不计入完成数。")
    parts["xl/tables/table2.xml"] = parts["xl/tables/table2.xml"].replace("月收入区间".encode(), "收入与周期".encode())
    put(4, "H7", "收入与周期")
    count = len(completed)
    for ref, value in (("C8", len(ids)), ("C10", count), ("C11", count), ("C12", count*len(questions))):
        put(1, ref, value, True)
    for idx, sid in enumerate(ids, 1):
        row = idx + 7
        pid, bot = f"S{idx:02d}", f"BOT-{idx:02d}"
        source, variation = subjects[sid]
        ok = sid in completed
        role = "结果失败" if sid in seen else "待模拟"
        if ok:
            profile, answers, counter, follow = completed[sid]
            role, income, *extras = profile
            match = MONEY.search(income)
            put(4, f"E{row}", batch+"-"+sid)
            for letter, field in zip("HIJKLMNO", [income, match[0] if match else "未注明", *extras]):
                put(4, letter+str(row), field)
        put(4, f"F{row}", role + ("\n设定要求：" + variation if variation else ""))
        put(4, f"G{row}", ("匿名锚点 "+source if source else "纯假设"))
        for letter, cache in (("C", pid), ("D", bot), ("P", "已分配" if ok else "待分配"), ("Q", len(questions) if ok else "")):
            put(4, letter+str(row), cache, True)
        for j, question in enumerate(questions):
            r = str(8+(idx-1)*len(questions)+j)
            put(5, "B"+r, pid)
            put(5, "C"+r, bot, True)
            put(5, "D"+r, f"Q{j+1:02d}")
            put(5, "E"+r, question)
            if ok:
                put(5, "F"+r, answers[j])
                put(5, "G"+r, "未单独采集，见本席反例")
                put(5, "H"+r, counter)
                put(5, "I"+r, follow)
            put(5, "J"+r, "已记录" if ok else "检查分配", True)
    xml = lambda node: ET.tostring(node, encoding="utf-8", xml_declaration=True)
    for i, path in paths.items():
        parts[path] = xml(sheets[i])
    root = ET.fromstring(parts["xl/workbook.xml"])
    ET.SubElement(root, NS+"calcPr", calcMode="auto", fullCalcOnLoad="1", forceFullCalc="1")
    parts["xl/workbook.xml"] = xml(root)
    payload = io.BytesIO()
    with zipfile.ZipFile(payload, "w", zipfile.ZIP_DEFLATED) as book:
        for key, part in parts.items():
            book.writestr(key, part)
    with dest.open("xb") as fh:
        fh.write(payload.getvalue())
    return count


def main():
    p = argparse.ArgumentParser(description="离线导出模拟访谈。公开行为和真人验证表保持空白。")
    p.add_argument("study", type=Path)
    p.add_argument("output", type=Path)
    p.add_argument("--template", type=Path, default=TEMPLATE)
    args = p.parse_args()
    try:
        require(args.study.stat().st_size <= 2_000_000, "任务 JSON 超过 2 MB。")
        data = json.loads(args.study.read_text(encoding="utf-8-sig"), object_pairs_hook=unique)
        n = export_book(data, args.output, args.template)
    except (ValueError, OSError, RecursionError) as exc:
        p.error(str(exc))
    print(f"已导出 {n} 席模拟结果。真人记录为 0。")


if __name__ == "__main__":
    main()
