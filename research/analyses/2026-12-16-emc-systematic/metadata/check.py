"""Store only linked metadata and screening aids. Keep abstracts external."""

import csv
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "search"))
from blind import clean
from fetchmore import targets

here = Path(__file__).resolve().parent


def check(name, rows):
    p = here / name
    if "--create" in sys.argv:
        with p.open("w") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
    assert list(csv.DictReader(p.open())) == rows


def build(raw):
    receipts = {
        f.name[:-8]: json.loads(f.read_bytes()) for f in sorted(raw.glob("*.receipt"))
    }
    for k, v in receipts.items():
        assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == v["sha256"]
    if "--create" in sys.argv:
        (here / "sources.json").write_text(json.dumps(receipts, indent=2) + "\n")
    assert json.loads((here / "sources.json").read_bytes()) == receipts
    meta = []
    links = []
    for f in sorted(raw.glob("pm*.xml")):
        for x in ET.parse(f).getroot():
            pid = x.findtext(".//PMID")
            title = clean(x.find(".//ArticleTitle"))
            a = clean(x.find(".//Abstract"))
            words = f"{title} {a}"
            match = re.search(
                r"NR4A3|myxoid.{0,25}chondrosarcom|chondrosarcom.{0,25}myxoid|chordoid sarcoma|\b(?:EMCS|ESMC)\b",
                words,
                re.IGNORECASE,
            )
            meta.append(
                {
                    "pmid": pid,
                    "abstract": "yes" if a else "no",
                    "signal": "read" if match else "check_body",
                    "title": title,
                }
            )
            for c in x.findall(".//CommentsCorrections"):
                links.append(
                    {
                        "parent": pid,
                        "relation": c.attrib["RefType"],
                        "target": c.findtext("PMID") or "",
                        "source": c.findtext("RefSource") or "",
                    }
                )
    check("linked.csv", meta)
    check("relations.csv", links)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        build(Path(sys.argv[1]))
    rows = list(csv.DictReader((here / "linked.csv").open()))
    assert [r["pmid"] for r in rows] == [p for p in targets() if p != "34700853"]
    links = list(csv.DictReader((here / "relations.csv").open()))
    print(
        "Additional PubMed records",
        len(rows),
        "with abstracts",
        sum(r["abstract"] == "yes" for r in rows),
        "signals",
        sum(r["signal"] == "read" for r in rows),
        "erratum links",
        sum(r["relation"] == "ErratumIn" for r in links),
    )
    if len(sys.argv) > 1:
        for k, m in json.loads((here / "proton.json").read_bytes()).items():
            if "sha256" in m:
                assert (
                    hashlib.sha256((Path(sys.argv[1]) / k).read_bytes()).hexdigest()
                    == m["sha256"]
                )
        assert (
            "error"
            in json.loads((Path(sys.argv[1]) / "pmid").read_bytes())["result"][
                "34700853"
            ]
        )
        assert (
            "Proton Radiation Therapy for Pediatric Skull Base Chondrosarcomas"
            in json.loads((Path(sys.argv[1]) / "doi").read_bytes())["message"]["title"]
        )
