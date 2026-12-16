"""Check schedules, reporting and denominator arithmetic against stored sources."""

import hashlib
import json
import re
import sys
import unicodedata
from pathlib import Path

receipts = json.loads(Path(__file__).with_name("sources.json").read_bytes())


def clean(s):
    return " ".join(unicodedata.normalize("NFKC", s).replace("\xad", "").split())


def evidence(d):
    import pymupdf
    from lxml import html

    def j(name):
        return json.loads((d / name).read_bytes())

    def h(name):
        tree = html.parse(str(d / name))
        return clean(" ".join(tree.getroot().itertext()))

    def p(name, *pages):
        with pymupdf.open(d / name, filetype="pdf") as doc:
            return clean(" ".join(doc[i - 1].get_text() for i in pages))

    for k, v in receipts.items():
        if "sha256" in v:
            assert hashlib.sha256((d / k).read_bytes()).hexdigest() == v["sha256"], k
    source = j("source")["message"]
    a = clean(re.sub("<[^>]+>", " ", source["abstract"]))
    for s in (
        "first 14 days",
        "16/23 pts free of progression",
        "77%",
        "18 (82%)",
        "Two (9%) pts",
        "6/23",
        "Thirteen (54%)",
        "p = 0.038",
    ):
        assert s in a, s
    assert "91%" not in a and "each cycle" not in a
    assert j("own")["meta"]["count"] == 3
    assert {q["doi"].split("doi.org/")[1] for q in j("own")["results"]} == {
        "10.47184/tk.2025.04.2",
        "10.1007/s12254-026-01116-0",
        "10.5603/ocp.114539",
    }
    a = p("paper1p0", 3)
    assert "benefit rate (CBR) of 91%" in a and "ORR of 9%" in a
    assert "11513" in p("paper1p0", 5)
    b = p("paper2p0", 8).replace("sup- porting", "supporting")
    for s in [
        "77% (16/23 patients",
        "supporting upfront use",
        "Prior antiangiogenic therapy",
        "p = 0.038",
    ]:
        assert s in b, s
    assert "11513" in p("paper2p0", 13)
    for k in ("directc", "deyc"):
        assert j(k)["message"]["total-results"] == 0
    assert "first 14 days of each cycle" in h("link1")
    assert "first 14 days followed by" in h("link5")
    for name, pages in [("v8.pdf", [35]), ("contract_11.pdf", [9, 10])]:
        scheme = p(name, *pages)
        for s in (
            "Stage 2",
            "initial induction phase",
            "From day 15 onwards",
            "Adult population: Sunitinib 25 mg/day orally continuously",
        ):
            assert s in scheme, (name, s)
    assert "CS/DDCS cohort only" in p("v8.pdf", 35)
    assert "COHORT 2 - Extraskeletal Myxoid Chondrosarcoma" in p("v8.pdf", 64)
    trial = j("nct")["protocolSection"]
    assert (
        "C1-6: IP d1-14 sunitinib 37.5mg/d then MP sunitinib 25mg/d"
        in trial["armsInterventionsModule"]["armGroups"][0]["description"]
    )
    assert "Rapid Oral Presentations" in h("event")
    assert "AI-generated" in h("link4") and "77%" in h("link4")
    assert j("social")["hits"]["total"] == j("zenla2")["hits"]["total"] == 1
    assert "Clear Cell Sarcoma" in j("zenla2")["hits"]["hits"][0]["title"]
    assert j("epall")["totalHits"] == len(j("epall")["hits"]) == 45
    print("Checked archived text. Version 12 images require visual review.")


if __name__ == "__main__":
    assert (
        len({receipts[k]["sha256"] for k in ("meetS", "meetingpost", "ascoabs")}) == 1
    )
    assert [n for n in range(20, 25) if round(100 * 20 / n) == 91] == [22]
    assert [round(100 * 20 / n, 1) for n in range(22, 25)] == [90.9, 87.0, 83.3]
    assert round(100 * 16 / 23, 1) == 69.6
    assert round(100 * 2 / 22) == 9 and 23 - 6 - 13 == 4
    print("91% fits 20 of 22. At least four previously treated comparators.")
    if len(sys.argv) > 1:
        evidence(Path(sys.argv[1]))
