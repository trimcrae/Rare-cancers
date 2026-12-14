"""Recheck elapsed day ranges, cited works and optional source copies."""

import argparse
import hashlib
import json
import re
import subprocess
import urllib.request
import xml.etree.ElementTree as ET
from calendar import monthrange
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
sources = json.loads((HERE / "sources.json").read_text(encoding="utf-8"))
records = json.loads((HERE / "citing.json").read_text(encoding="utf-8"))


def bounds(start, finish):
    return (
        (date(*finish, 1) - date(*start, monthrange(*start)[1])).days,
        (date(*finish, monthrange(*finish)[1]) - date(*start, 1)).days,
    )


def indices(rows):
    return {
        "ss": {r["title"] for r in rows},
        "oa": {r["doi"] for r in rows if "oa" in r["indices"]},
        "oc": {r["doi"] for r in rows if "oc" in r["indices"]},
        "cit26434451": {r["pmid"] for r in rows if "cit26434451" in r["indices"]},
    }


def verify_files(folder):
    def get(key):
        data = (folder / key).read_bytes()
        assert hashlib.sha256(data).hexdigest() == sources[key]["sha256"], key
        return data

    for key, r in sources.items():
        if r.get("sha256"):
            get(key)
    kin = ET.fromstring(get("kin"))
    assert "at 1 year after the operation" in kin.findtext(".//AbstractText")
    pii = kin.findtext(".//ArticleId[@IdType='pii']")
    assert pii == sources["kin"]["pii"]
    for i in (1, 2):
        key = "im" + str(i)
        assert sources[key]["url"].endswith(f"{re.sub('[^A-Z0-9]', '', pii)}-gr{i}.jpg")
        assert get(key).startswith(b"\xff\xd8")
    report = ET.fromstring(get("PMC12660641"))
    txt = " ".join("".join(report.find("body").itertext()).split())
    for phrase in ("By August 2019", "October 2019", "January 2020", "By May 2020"):
        assert phrase in txt
    assert indices(records) == {
        "ss": {i["title"] for i in json.loads(get("ss"))["citations"]},
        "oa": {
            i["doi"].split("doi.org/")[1].lower()
            for i in json.loads(get("oa"))["results"]
        },
        "oc": {
            i["citing"].split("doi:")[1].split()[0].lower()
            for i in json.loads(get("oc"))
        },
        "cit26434451": {
            i["id"] for i in json.loads(get("cit26434451"))["citationList"]["citation"]
        },
    }
    for k in ("yamjkey", "cid0", "yamTitle"):
        (item,) = [
            i
            for i in json.loads(get(k))["items"]
            if i["@id"].endswith("1573105975743576576")
        ]
        assert item["title"] == sources["yamjkey"]["title"]
        assert item["prism:volume"] == "31" and item["prism:startingPage"] == "182"
    print("Verified cached digests, PII, four dates, citation sets and title identity.")


def meetings():
    """Reproduce only the term-distance screen. A long gap is not an exclusion."""
    for rec in json.loads((HERE / "meetings.json").read_text(encoding="utf-8")):
        with urllib.request.urlopen(rec["url"], timeout=40) as response:
            data = response.read()
        assert hashlib.sha256(data).hexdigest() == rec["sha256"], rec["id"]
        if rec["url"].endswith(".pdf"):
            raw = subprocess.run(
                ["pdftotext", "-", "-"], input=data, capture_output=True, check=True
            ).stdout.decode()
        else:
            raw = " ".join(ET.fromstring(data).itertext())
        text = " ".join(raw.lower().split())
        a = [
            m.start()
            for m in re.finditer(
                r"extraskeletal myxoid|nr4a3|extra-skeletal myxoid", text
            )
        ]
        b = [
            m.start()
            for m in re.finditer(
                r"spontaneous (?:regression|remission|resolution|disappearance)|(?:disappeared|regressed) spontaneously",
                text,
            )
        ]
        assert (len(a), len(b)) == (rec["disease_terms"], rec["regression_terms"])
        assert min(abs(i - j) for i in a for j in b) == rec["closest_characters"]
    print("Verified five meeting volume digests and term gaps.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--cache", type=Path)
    parser.add_argument("--meetings", action="store_true")
    args = parser.parse_args()
    assert len(records) == 10 and len({r["source"] for r in records}) == 10
    assert {k: len(v) for k, v in indices(records).items()} == {
        "ss": 10,
        "oa": 8,
        "oc": 6,
        "cit26434451": 7,
    }
    aug, oct19, jan, may = (2019, 8), (2019, 10), (2020, 1), (2020, 5)
    assert bounds(aug, oct19) == (31, 91)
    assert bounds(oct19, jan) == (62, 122)
    assert bounds(oct19, may) == (183, 243)
    print("Ten records across four indexes. Day ranges 31–91, 62–122 and 183–243.")
    if args.cache:
        verify_files(args.cache)
    if args.meetings:
        meetings()
