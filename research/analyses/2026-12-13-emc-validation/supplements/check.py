"""Verify the frozen calculations or recheck the original source files."""

import hashlib
import json
import sys
import xml.etree.ElementTree as et
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent


def checked(folder):
    import fitz

    def docx(name):
        with zipfile.ZipFile(folder / name) as z:
            tree = et.fromstring(z.read("word/document.xml"))
        return ["".join(p.itertext()).strip() for p in tree.findall(".//{*}p")]

    def page(trial, num):
        with fitz.open(folder / f"NCT{trial}-Prot_SAP_000.pdf") as f:
            return "".join(f[num - 1].get_text().split()).lower()

    def load(name):
        return json.loads((folder / name).read_bytes())

    for fn, m in manifest.items():
        if m.get("status") == 200 and not fn.startswith("eu"):
            assert (
                hashlib.sha256((folder / fn).read_bytes()).hexdigest() == m["sha256"]
            ), fn
    assert "The following institutions participated in this study:" in docx(
        "S0923753419359101mmc1.docx"
    )
    with fitz.open(folder / "S1470204518300068mmc1.pdf") as d:
        p = " ".join(d[6].get_text().split())
        assert p.count("Yes, PR") == 8 and "Other/recurrent sarcoma" in p
        for i in (7, 8):
            assert "Spider Plot" in d[i].get_text()
    assert "atleast4weeksduringthefirst6monthsoftreatment" in page("02500797", 80)
    kelly = page("03069378", 16)
    assert "5histologicalsubtypes" in kelly
    assert "theorroverallwas35%andtheorrat24weekswas30%" in kelly
    assert "6weeks(±1week)" in page("02564900", 120)
    group = load("studyNCT03069378")["resultsSection"]["outcomeMeasuresModule"][
        "outcomeMeasures"
    ][0]
    assert [
        int(x["measurements"][0]["value"]) for x in group["classes"][0]["categories"]
    ] == reg
    assert int(group["denoms"][0]["counts"][0]["value"]) == sum(reg)
    ids = {str(x["id"]) for x in load("fg8292921")}
    assert ids == {"22535045", "22535042", "22535039", "22535036"}
    for key in ids:
        meta = load(key)["files"][0]
        name = meta["name"]
        assert meta["size"] == manifest[name]["bytes"]
        assert meta["download_url"] == manifest[name]["url"]
        body = docx(name)
        assert "chondrosarcoma" not in "".join(body).lower()
        if key == "22535036":
            assert "HER2-expressing" in "".join(body) and "HER2 mutation" in "".join(
                body
            )
        if key == "22535042":
            assert [body.count(a) for a in ("BC", "CRC", "NSCLC")] == her
    assert "NCT03069378" in docx("pooled.docx")


manifest = json.loads((HERE / "sources.json").read_text())
reg = [13, 13, 14, 1]
her = [2, 6, 11]
assert sum(reg) == 41
assert sum(her) == 19
assert [20 * p / 100 for p in (35, 30)] == [7, 6]
assert sum(k.startswith("21598") and k.endswith(".docx") for k in manifest) == 4
if len(sys.argv) > 1:
    checked(Path(sys.argv[1]))
print(
    "Verified frozen totals for Kelly and T-DXd"
    + (" and archived source files" if len(sys.argv) > 1 else "")
)
