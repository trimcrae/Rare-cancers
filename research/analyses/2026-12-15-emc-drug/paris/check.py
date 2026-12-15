"""Check the Cochin cohort comparison. Optionally pass the source cache directory."""

import csv
import hashlib
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent


def rows(name):
    with (HERE / name).open(encoding="utf8") as src:
        return list(csv.DictReader(src))


def load(name):
    return json.loads(name.read_text(encoding="utf8"))


def pdf(path):
    return " ".join(
        subprocess.check_output(
            ["pdftotext", "-layout", str(path), "-"], text=True
        ).split()
    )


def audit(cache, sources, screen):
    for key, receipt in sources.items():
        if "sha256" in receipt:
            assert (
                hashlib.sha256((cache / key).read_bytes()).hexdigest()
                == receipt["sha256"]
            ), key
    pmids = {
        i.findtext(".//PMID") for i in ET.parse(cache / "pub").findall("PubmedArticle")
    }
    assert pmids == set().union(
        *(load(cache / q)["esearchresult"]["idlist"] for q in ("q0", "qq1", "q2"))
    )
    assert pmids == {
        r["identifier"].strip("/").split("/")[-1]
        for r in screen
        if r["source"] == "PubMed"
    }
    for key, n in [("pazop", 8), ("pazos", 0), ("chond", 1)]:
        hit = load(cache / key)
        assert hit["totalHits"] == len(hit["theses"]) == n
        for item in hit["theses"]:
            assert load(cache / item["id"])["resumes"]["en"]
            assert any(r["identifier"].endswith(item["id"]) for r in screen)
    assert (
        load(cache / "earlyDOI")["message"]["relation"]["is-preprint-of"][0]["id"]
        == load(cache / "pubDOI")["message"]["DOI"]
    )
    assert load(cache / "roPa")["studies"] == []
    xml = ET.parse(cache / "minot")
    text = " ".join("".join(xml.getroot().itertext()).split())
    for s in (
        "December 2013 and October 2020",
        "Ninety-five STS patients",
        "4.21, 95% confidence interval (CI) (1.47–12.12)",
    ):
        assert s in text, s
    base = " ".join(xml.find(".//table-wrap").itertext())
    for s in ("Extraskeletal myxoid chondrosarcoma", "71 (75%) 24 (25%)", "13 (13%)"):
        assert s in base
    report = pdf(cache / "naturepdf")
    early = pdf(cache / "reprepdf")
    assert "extrasqueletal chondrosarcoma" in early
    for s in [
        "extraskeletal chondrosarcoma",
        "December 2013 and February 2020",
        "March 2020 and February 2023",
        "Pazopanib Cmin, n (%) 81",
        "Pazopanib Cmin (µg/mL) (n = 49)",
        "Pazopanib Cmin (µg/mL) (n = 32)",
        "18 (20.7) 10 (19.2) 8 (22.9)",
        "77 (88.5) 47 (90.4) 30 (85.7)",
        "30 (37.0) 21 (42.9) 9 (28.1)",
        "51 (63.0) 28 (57.1) 23 (71.9)",
        "51 (58.6) 40 (76.9) 11 (31.4)",
        "1 (1.1) 1 (1.9) 0 (0)",
        "0.84 (0.47–1.51)",
        "0.55 (0.24–1.25)",
    ]:
        assert s in report, s
    with ZipFile(cache / "esm1") as a, ZipFile(cache / "repreesm1") as b:
        for i in (1, 2):
            assert a.read(f"word/media/image{i + 1}.png") == b.read(
                f"word/media/image{i}.png"
            )
        texts = [
            "".join(ET.fromstring(z.read("word/document.xml")).itertext())
            for z in [a, b]
        ]
        blob = a.read("word/media/image1.emf")
        flow = subprocess.check_output(
            ["pdftotext", "-", "-"],
            input=blob[blob.index(b"%PDF-") : blob.rindex(b"%%EOF") + 5],
        ).decode()
        assert "Desmoid" in flow and "PAZOSARC 2" in flow
    for t in (report, early, *texts, flow):
        assert not re.search(r"myxoid|NR4A3|\bEMC\b", t, re.IGNORECASE)
    print("Source hashes, articles, supplementary files and search counts checked")


def main():
    records = rows("cohorts.csv")
    screen = rows("screen.csv")
    sources = load(HERE / "sources.json")
    assert len(screen) == len({r["identifier"] for r in screen}) == 32
    assert [(r["group"], r["start"], r["end"]) for r in records] == [
        ("Minot-This", "2013-12", "2020-10"),
        ("PAZOSARC 1", "2013-12", "2020-02"),
        ("PAZOSARC 2", "2020-03", "2023-02"),
    ]
    assert sources["naturepdf"]["sha256"] == sources["nref"]["sha256"]
    assert sum("sha256" in v for v in sources.values()) == 48
    assert all("sha256" in v or "error" in v for v in sources.values())
    a, b, c = [[int(v) for v in list(r.values())[3:10] if v] for r in records]
    assert a == [95, 71, 24, 13]
    assert b == [52, 11, 41, 10, 47, 21, 28] and c == [35, 24, 11, 8, 30, 9, 23]
    for n, low, high, *_ in (a, b, c):
        assert low + high == n
    assert [sum(v) for v in zip(b, c)] == [87, 35, 52, 18, 77, 30, 51]
    assert sum(min(a[k], b[k] + c[k]) for k in (1, 2)) == 59
    assert sum(min(a[k], b[k]) for k in (1, 2)) == 35
    assert [(r["pfs_hr"], r["lower95"], r["upper95"]) for r in records[1:]] == [
        ("0.84", "0.47", "1.51"),
        ("0.55", "0.24", "1.25"),
    ]
    print(
        "PAZOSARC 87, 81 with trough estimates. Conditional overlap ceilings 59 overall and 35 in training."
    )
    if len(sys.argv) > 1:
        audit(Path(sys.argv[1]), sources, screen)


if __name__ == "__main__":
    main()
