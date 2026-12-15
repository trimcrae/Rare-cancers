"""Check the published case numbering. Optional argument is a local source cache."""

import csv
import hashlib
import json
import re
import subprocess
import sys
from io import BytesIO
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

here = Path(__file__).resolve().parent
sources = json.loads((here / "sources.json").read_text())
with (here / "partners.csv").open() as f:
    rows = list(csv.DictReader(f))
assert {k for k, v in sources.items() if v.get("status") != 200} == {"record", "pubpdf"}
assert len(sources) == 13
body = {r["printed_case"]: r["narrative_partner"] for r in rows}
appendix = {r["printed_case"]: r["appendix_partner"] for r in rows}
assert len(rows) == 3 and body == {"1": "NR4A2", "2": "RORB", "3": "BEND2"}
assert appendix == {"1": "BEND2", "2": "RORB", "3": "NR4A2"}
assert [r["appendix_supporting_reads"] for r in rows] == ["1977", "156", "142"]
assert [
    r["printed_case"] for r in rows if r["narrative_partner"] != r["appendix_partner"]
] == ["1", "3"]
print("Disagreement at printed case numbers 1 and 3. Case 2 agrees.")


def flat(x):
    return " ".join("".join(x.itertext()).split())


def raw_check(root):
    for key, receipt in sources.items():
        if receipt.get("status") == 200:
            data = (root / key).read_bytes()
            assert (
                len(data) == receipt["bytes"]
                and hashlib.sha256(data).hexdigest() == receipt["sha256"]
            ), key
    article = ET.parse(root / "PMC10855420")
    tables = {
        t.findtext("label"): [[flat(c) for c in tr] for tr in t.findall(".//tr")[1:]]
        for t in article.findall(".//table-wrap")
    }
    assert "Extraskeletal myxoid chondrosarcoma" in tables["Table 1"][0]
    assert "sunitinib + nivolumab" in tables["Table 1"][0][6]
    titles = [flat(t) for t in article.findall(".//sec/title")]
    captions = {
        x.findtext("label"): flat(x.find("caption")) for x in article.findall(".//fig")
    }
    pdf = subprocess.check_output(
        ["pdftotext", "-layout", str(root / "paper"), "-"], text=True
    ).split("\f")
    publisher = " ".join(re.sub("<[^>]*>", "", (root / "mdpi").read_text()).split())
    for r, a in zip(rows, tables["Table A1"], strict=True):
        k = r["printed_case"]
        label = f"Case {k} (EWSR1::{body[k]})"
        assert f"{r['section']}. {label}" in titles
        assert captions["Figure " + r["figure"]].startswith(label)
        assert label in pdf[{"1": 2, "2": 4, "3": 6}[k]]
        assert a[0] == "#" + k and "::" + appendix[k] + "ex" in a[2]
        assert label in publisher
        assert re.search("#" + k + "FusionPlex[^#]*?::" + appendix[k] + "ex", publisher)
        assert a[6].split()[0] == r["appendix_supporting_reads"]
        assert re.search("#" + k + r".*?::" + appendix[k] + "ex", pdf[12])
    assert "conclusively diagnosed as EMCS" in pdf[4]
    assert "1977 reads spanning the breakpoint (Table A1)" in pdf[8]
    assert "16 months" in pdf[2] and "one year" in pdf[2]
    with ZipFile(root / "supp") as z, ZipFile(BytesIO(z.read(z.namelist()[0]))) as x:
        strings = [flat(t) for t in ET.fromstring(x.read("xl/sharedStrings.xml"))]
        assert "current study" in strings and "BEND2 exon" in strings
        sheet = ET.fromstring(x.read("xl/worksheets/sheet1.xml"))

        def value(c):
            v = c.findtext("{*}v", "")
            return strings[int(v)] if c.get("t") == "s" else v

        entries = [
            [value(c) for c in row.findall("{*}c")]
            for row in sheet.findall(".//{*}row")
        ]
        (entry,) = [r for r in entries if "current study" in r]
        assert entry[1] == "Undifferentiated mesenchymal neoplasm" and entry[6:8] == [
            "11",
            "5",
        ]
    assert "28 August 2026" in (root / "version").read_text()
    assert not ET.parse(root / "pubmed").findall(".//CommentsCorrections")
    assert json.loads((root / "updates").read_text())["message"]["total-results"] == 0
    assert json.loads((root / "corr2").read_text())["esearchresult"]["idlist"] == [
        "38339014"
    ]
    print(
        "Source hashes, XML, PDF, supplementary workbook and update records verified."
    )


if __name__ == "__main__" and len(sys.argv) > 1:
    raw_check(Path(sys.argv[1]))
