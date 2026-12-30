"""Offline smoke tests. Never call any model or write over an existing workbook."""
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET
import sys
import zipfile
from export_book import FIELDS, NS, TEMPLATE, export_book


def test(template=TEMPLATE):
    with TemporaryDirectory() as tmp:
        for n, successes in [(5, 0), (7, 3), (10, 10)]:
            seats = [{"id": f"B{i:02d}", "source": f"A{i:02d}", "anchor": "private_excerpt"} for i in range(1, n+1)]
            study = dict(batch="1234567890abcdef", target="群体", goal="目标", mode="anchored",
                         seats=seats, questions=["问题"]*6)
            if successes:
                study["results"] = [dict(id=s["id"], ok=True, answers=["=2+2"]*6, counterexample="反例",
                    followup="追问", profile={k:"测试" for k in FIELDS}) for s in seats[:successes]]
                if successes < n:
                    study["results"].append(dict(id=seats[-1]["id"], ok=False))
            output = Path(tmp)/f"test{n}.xlsx"
            assert export_book(study, output, template) == successes
            with zipfile.ZipFile(output) as book, zipfile.ZipFile(template) as original:
                assert book.testzip() is None
                for i in (3, 6):
                    key = f"xl/worksheets/sheet{i}.xml"
                    assert book.read(key) == original.read(key)
                def cell(i, ref):
                    root = ET.fromstring(book.read(f"xl/worksheets/sheet{i}.xml"))
                    return root.find(f'.//{NS}c[@r="{ref}"]')
                assert cell(1, "C12").findtext(NS+"v") == str(successes*6)
                assert cell(1, "E8").findtext(NS+"v") == "0"
                assert b"private_excerpt" not in book.read("xl/worksheets/sheet4.xml")
                if successes:
                    assert cell(5,"F8").get("t") == "inlineStr"
                    assert cell(5,"F8").find(NS+"f") is None
                    assert cell(5,"F8").findtext(NS+"is/"+NS+"t") == "=2+2"
                if n==10:
                    assert cell(5,"J67").findtext(NS+"v") == "已记录"
            try:
                export_book(study, output, template)
            except ValueError:
                pass
            else:
                raise AssertionError("Overwrite should fail")
    print("Offline export tests passed.")


if __name__ == "__main__":
    test(Path(sys.argv[1]) if len(sys.argv)>1 else TEMPLATE)
