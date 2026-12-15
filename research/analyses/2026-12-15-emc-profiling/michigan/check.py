"""Recheck published table margins, sequences and date differences. No source files redistributed."""

import csv
import hashlib
import json
import re
import sys
from datetime import date
from pathlib import Path
from statistics import median
from xml.etree import ElementTree as ET
from zipfile import ZipFile

base = Path(__file__).resolve().parent
src = json.loads((base / "sources.json").read_text())
rows = {r["key"]: r for r in csv.DictReader((base / "histories.csv").open())}


def m(x):
    y, mo = map(int, x.split("-")[:2])
    return 12 * y + mo


def text(e):
    return " ".join(" ".join(e.itertext()).split())


def offline():
    for a, b in [
        ("pdf", "pubpdf"),
        ("published1", "oncotarget-08-21770-s002.docx"),
        ("published0", "oncotarget-08-21770-s001.pdf"),
    ]:
        assert src[a]["sha256"] == src[b]["sha256"]
    assert set(rows) == {"1023", "1088", "1180", "1222", "1381", "1582"}
    bounds = [int(r["table_survival_years_lower"]) for r in rows.values()]
    assert sorted(bounds) == [2, 4, 7, 13, 20, 23] and median(bounds) == 10
    assert int(rows["1088"]["table_survival_years_lower"]) > 2017 - 2011
    for key, expected in [("1222", 8), ("1381", 55), ("1582", 14)]:
        row = rows[key]
        diff = m(row["history_end"]) - m(row["history_start"])
        assert diff == int(row["month_difference"]) == expected
        assert (diff == int(row["table_months"])) == (key != "1582")
        print(
            key,
            "published treatment months",
            row["table_months"],
            "calendar month difference",
            diff,
        )
    assert (
        date.fromisoformat(rows["1222"]["history_end"])
        - date.fromisoformat(rows["1222"]["history_start"])
    ).days == 265
    assert (date(2008, 10, 21) - date(2008, 8, 24)).days == 58
    print(
        "Six history summaries. Printed follow-up lower values have median",
        median(bounds),
    )


def check_sources(folder):
    for name, ref in src.items():
        if ref.get("status") == 200:
            assert (
                hashlib.sha256((folder / name).read_bytes()).hexdigest()
                == ref["sha256"]
            ), name
    article = ET.parse(folder / "PMC5400622")
    assert "Davis" in text(article.find(".//article-meta"))
    assert "one patient with diabetes mellitus" in text(article.find("body"))
    assert "stable metastatic EMC for 13 months" in text(article.find("body"))
    assert "Five out of six biopsy samples passed" in text(article.find("body"))
    assert "Between January 31, 2012 and April 15, 2016" in text(
        article.find(".//abstract")
    )
    tr = article.findall(".//table-wrap//tr")[1:]
    assert len(tr) == 6
    for node in tr:
        r = [text(t) for t in node]
        key = r[0].split("-")[-1]
        entry = rows[key]
        assert r[-1] == entry["table_survival_years_lower"] + "+"
        if entry["table_months"]:
            assert (
                entry["table_drug"] + " × " + entry["table_months"] + " months"
            ).lower() in r[-2].lower()
        if key == "1582":
            assert "Doxorubicin × 3 months" in r[-2]
        if key == "1381":
            assert "Cyclophosphamide × 24 months" in r[-2]
    with ZipFile(folder / "published1") as doc:
        tree = ET.fromstring(doc.read("word/document.xml"))
    ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
    # Join split text runs and collapse repeated headings from alternate Word layouts.
    full = "\n".join(
        "".join(t.text or "" for t in p.findall(".//w:t", ns))
        for p in tree.findall(".//w:p", ns)
    )
    headings = list(re.finditer(r"MO_(\d{4}): PATIENT HISTORY", full))
    starts = {h[1]: h.start() for h in reversed(headings)}
    indexes = sorted(starts, key=starts.get)
    assert indexes == list(rows)
    spans = [starts[k] for k in indexes] + [len(full)]
    chunks = {
        k: " ".join(full[spans[i] : spans[i + 1]].split())
        for i, k in enumerate(indexes)
    }
    phrases = {
        "1023": [
            "about 5 millimeters",
            "October 2009, there was definite but small growth of lung nodules",
            "November 2010",
            "residual disease in his left lung",
        ],
        "1088": [
            "mass noticed in May 2011",
            "10/24/12 Chest CT",
            "approximate increase in size of 40%",
            "No new pulmonary nodules",
            "lung biopsy on 11/20/12",
        ],
        "1180": [
            "scattered pulmonary nodules",
            "left hilum from 3/25/13 until 4/10/13",
            "6/10/13 revealed extensive progression",
        ],
        "1222": [
            "August 2001 demonstrated pulmonary nodules",
            "8/24/08",
            "10/21/2008 demonstrated disease progression",
            "DTIC for 4 cycles",
            "1/12/2009 demonstrated disease progression",
            "3/5/09",
            "11/25/09 due to enlargement of 1 nodule",
        ],
        "1381": [
            "May 2008",
            "metastatic extraskeletal myxoid chondrosarcoma",
            "September 2009, chest CT revealed progression of nodule",
            "November 2009, patient initiated Cytoxan and rapamycin",
            "Cytoxan was on hold",
            "He continued on rapamycin",
            "June of 2014 indicated progression in size of lung nodules, so rapamycin was stopped",
        ],
        "1582": [
            "06/2014",
            "up to 1.7 cm",
            "10/2014: Started pazopanib for progressive disease",
            "12/2015: D/C pazopanib for disease progression",
            "1/2016-2/2016: Doxorubicin",
            "2 cycles",
            "03/03/2016: Progression of EMC on doxorubicin",
            "Pleural Nodal Biopsy",
        ],
    }
    for k, needles in phrases.items():
        for n in needles:
            assert n in chunks[k], (k, n)
        assert "EWSR1-NR4A3" in chunks[k]
    assert json.loads((folder / "cr").read_text())["message"]["published"][
        "date-parts"
    ][0] == [2017, 2, 21]
    assert json.loads((folder / "cl").read_text())["message"]["total-results"] == 0
    assert len(ET.parse(folder / "michpuba").findall("PubmedArticle")) == 7
    assert json.loads((folder / "ep").read_text())["hitCount"] == 21
    assert "December 31, 2007 through August 2009" in text(
        ET.parse(folder / "PMC7009782").find("body")
    )
    print("Verified source digests, Table 1, six Word histories and cross-checks.")


if __name__ == "__main__":
    offline()
    if len(sys.argv) > 1:
        check_sources(Path(sys.argv[1]))
