"""Rebuild the offline map. Python 3.9+, standard library only, no network."""
from pathlib import Path
import json, re
root = Path(__file__).resolve().parents[1]
def read(path):
    return (root/path).read_text(encoding="utf-8")
def check(ok, message):
    if not ok: raise ValueError(message)
registry = json.loads(read("catalog.json"))
skills = {s["idx"]:s for s in registry["skills"]}
check(len(skills)==len(registry["skills"])==len({s["id"] for s in skills.values()}), "Duplicate key")
check(set(skills)==set(range(1,len(skills)+1)), "Keep stable display order")
paths = {p.relative_to(root).as_posix() for p in (root/"skills").glob("*/*/SKILL.md")}
check(paths=={s["path"] for s in skills.values()},"Files differ from catalog")
docs = {}
for i,s in skills.items():
    key=s["id"]
    text=read(s["path"])
    check(text.startswith("---\nname: "+key+"\ndescription: ") and s["path"].endswith("/"+key+"/SKILL.md"),key)
    check(s["visual"][0] in text and s["result"] in text and s["trigger"] in text,key)
    check(len(set(s["options"]))==len(s["options"]) and i not in s["options"],key)
    for n in s["options"]:
        check("../../../"+skills[n]["path"] in text,key)
    check("产出" not in s["kind"] or "交付时附上" in text,key)
    docs[key]=text
for f in registry["flows"]:
    calls=[n for n,_ in f["calls"]]
    check(set(f["on"])<=set(calls)<=set(skills[f["owner"]]["options"]),f["key"])
    check(len(calls)==len(set(calls)),f["key"])
def inline(obj):
    return json.dumps(obj,ensure_ascii=False,separators=(",",":")).replace("<",r"\u003c")
page = read("scripts/explorer.template.html").replace("/*__ENGINE__*/",read("scripts/route.cjs"))
page = page.replace("/*__CATALOG__*/",inline(registry)).replace("/*__SKILLS__*/",inline(docs))
out = root/"docs"/"explorer.html"
out.parent.mkdir(exist_ok=True)
out.write_bytes(page.encode("utf-8"))
print("Built", len(docs),"skills,",len(registry["flows"]),"routes,",len(paths),"verified files")
