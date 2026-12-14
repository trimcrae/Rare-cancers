"""Check the saved citation lists. With --cache, replay the text screen using Poppler."""

import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path
from xml.etree import ElementTree as ET

terms = re.compile(
    r"\b(?:Yoshino|Honda|Yamamoto|cisplatin|carboplatin|CDDP|13[ -]?years?|"
    r"thirteen|51[.,]8|52\s*%|120\s*mg|100\s*mg)",
    re.IGNORECASE,
)


def extract(key, raw):
    if key in ("revs2", "uluss"):
        return [
            x["citingPaper"]["externalIds"]["DOI"].lower()
            for x in json.loads(raw)["data"]
        ]
    if key in ("revoa", "uluo"):
        return json.loads(raw)["cited_by_count"]
    if key in ("revelink", "ulun"):
        return json.loads(raw)["linksets"][0]["linksetdbs"][0]["links"]
    if key in ("revoc", "uluoc"):
        return [
            x["citing"].split("doi:")[1].split()[0].lower() for x in json.loads(raw)
        ]
    if key == "reveu":
        return [x["id"] for x in json.loads(raw)["citationList"]["citation"]]
    if key == "spulupdf":
        assert b"<html" in raw.lower() and not raw.startswith(b"%PDF")
        return "HTML"
    if key.startswith("PMC"):
        xml = ET.fromstring(raw)
        parts = xml.findall(".//abstract") + [xml.find(".//body")]
        text = " ".join("".join(x.itertext()) for x in parts)
    elif key == "springuluc":
        html = raw.decode().split('id="Abs1"', 1)[1].split("</section>", 1)[0]
        text = re.sub("<[^>]*>", " ", html)
        assert "Thirty subjects" in text
    else:
        text = subprocess.check_output(["pdftotext", "-", "-"], input=raw).decode()
    return terms.findall(" ".join(text.split()))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--cache", type=Path)
    args = parser.parse_args()
    records = json.loads(Path(__file__).with_name("sources.json").read_text())
    results = {}
    for key, entry in records.items():
        if "failed" in entry:
            continue
        results[key] = entry["result"]
        if args.cache:
            raw = (args.cache / key).read_bytes()
            assert hashlib.sha256(raw).hexdigest() == entry["sha256"], key
            assert extract(key, raw) == results[key], key

    papers = {d["doi"]: k for k, d in records.items() if "doi" in d}
    review, surgery = set(results["revs2"]), set(results["uluss"])
    assert len(review) == len(surgery) == 6
    assert set(papers) == review | surgery and len(papers) == 11
    assert [papers[d] for d in review & surgery] == ["PMC13598529"]
    assert [k for k in papers.values() if records[k]["coverage"] == "abstract"] == [
        "springuluc"
    ]
    assert results["spulupdf"] == "HTML"
    for group, link, oc, count in [
        (review, "revelink", "revoc", 2),
        (surgery, "ulun", "uluoc", 4),
    ]:
        pmids = {records[papers[d]]["pmid"] for d in group}
        assert len(results[oc]) == count and set(results[oc]) <= group
        if group == review:
            assert len(results[link]) == len(results["reveu"]) == 4
            assert set(results[link]) | set(results["reveu"]) == pmids - {None}
        else:
            assert set(results[link]) == pmids
    assert (results["revoa"], results["uluo"]) == (9, 7)
    assert {k: results[k] for k in papers.values() if results[k]} == {
        "PMC12650801": [
            "cisplatin",
            "13 years",
            "CDDP",
            "cisplatin",
            "CDDP",
            "cisplatin",
            "cisplatin",
        ],
        "viasrc": ["100 mg"] * 3,
    }
    print(
        "Two sets of six, one shared paper. Ten full texts and one abstract. Two texts require context review."
    )


if __name__ == "__main__":
    main()
