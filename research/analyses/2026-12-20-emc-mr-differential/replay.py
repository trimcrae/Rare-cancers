"""Check packet 77 and optionally verify the local public-source cache."""
import csv
import json
import sys
from collections import Counter
from hashlib import sha256
from pathlib import Path
from xml.etree import ElementTree

HERE = Path(__file__).resolve().parent


def rows(name):
    with (HERE / (name + ".csv")).open(encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def verify_files(source, parent):
    data = {}
    for r in rows("versions"):
        b = (parent / r["file"]).read_bytes()
        assert len(b) == int(r["bytes"]) and sha256(b).hexdigest() == r["sha256"]
        data[r["item"]] = b
    assert all(not r["sha256"] or r["sha256"] in data for r in source.values())
    assert b"10.1148/cases.20238817" in data["case.txt"]
    assert b"Liposarcoma will contain intralesional fat" in data["case.txt"]
    assert b"lipomas do not demonstrate any enhancement" in data["case.txt"]
    assert b"exclusively for RSNA members" in data["case.txt"]
    assert all(t in data["later.txt"].decode() for t in
               ("3092107", "UT51-93-J473", "000000260447", "1993", "送信限定"))
    med = json.loads(data[source["S001"]["sha256"]])["resultList"]["result"]
    main, = [r for r in med if r["id"] == "37858349"]
    assert main["firstPublicationDate"] == "2022-06-02"
    assert all(t in main["abstractText"] for t in
               ("36 patients", "97.2%", "23 myxoid liposarcomas", "16 (69.6%)"))
    xml = ElementTree.fromstring(data[source["S005"]["sha256"]])
    words = " ".join(xml.find("body").itertext())
    assert all(t in words for t in ("48 patients", "12 patients", "81.2%", "18.8%"))
    poster = json.loads(data[source["S020"]["sha256"]])
    assert {"sources-uscap", "types-poster", "poa-institutions-emory-university",
            "poa-institutions-winship-cancer-institute"} <= set(poster["class_list"])
    assert "over half of informative" in poster["content"]["rendered"]
    assert poster["id"] == 39533357 and not json.loads(data[source["S021"]["sha256"]])
    assert 14+2+1+1 == 18
    table = ElementTree.fromstring(data["PMC6011095"]).find(".//table")
    fields = [[("".join(c.itertext())).strip() for c in tr.findall("td")]
              for tr in table.findall("tbody/tr")]
    assert len(fields) == 13
    assert [int(r[0]) for r in fields if r[-3].lower().startswith("iso")] == [3,4,7,8,9]


def main():
    decisions = {x["record"]: x for x in rows("decisions")}
    assert len(decisions) == 3 and all(
        d["tier"] == "Tier 2" and d["decision"] == "Access exhausted"
        and d["reader"] != d["challenger"] and d["gap"] and d["reopen"]
        for d in decisions.values()
    )
    assert {x["record"] for x in rows("screen_links")} == set(decisions)
    assert Counter(x["record"] for x in rows("coverage")) == {k:6 for k in decisions}
    checks = {r["id"]:r for r in rows("evidence")}
    assert len(checks) == 16 and set(checks) == {r["id"] for r in rows("challenge")}
    assert {k for k, r in checks.items() if r["status"] == "conflict_as_printed"} == {
        "series77-2228-04", "series77-2228-06"
    } == {r["support"] for r in rows("judgments") if r["grade"] == "Major"}
    run, = rows("run")
    assert int(run["routed"]) == len(rows("reports")) + sum(
        r["routed"] == "Yes" for r in rows("challenge"))
    assert int(run["priority_before"]) - int(run["priority_after"]) == 3
    assert int(run["new_full"]) == 0
    # All possible counts compatible with the printed percentages.
    assert [n for n in range(37) if round(100*n/36,1) == 97.2] == [35]
    assert round(100*23/36,1) == 63.9 and round(100*16/23,1) == 69.6
    assert 23-(36-35) == 22
    assert [n for n in range(49) if round(100*n/48,1) == 18.8] == [9]
    assert not any(round(100*n/12,1) == 81.2 for n in range(13))
    assert 19-5 == 14
    prior = rows("basis")
    assert len(prior) == 15 and all(r["challenge"] for r in prior)
    assert [r["record"] for r in prior if r["full_at_prior_checkpoint"] == "Yes"] == [
        "10.1016/j.labinv.2024.102311"
    ]
    checked = {}
    for path in HERE.parent.glob("2026-12-19-emc-*/evidence.csv"):
        with path.open() as stream:
            for r in csv.DictReader(stream):
                if r["id"].startswith(tuple("series" + str(i) + "-" for i in range(72,77))):
                    checked[r["id"]] = r["record"]
    claims = [(r["record"], uid) for r in prior for uid in r["locator"].split(", ")]
    assert len(claims) == 46 and all(checked[u] == k for k,u in claims)
    source = json.loads((HERE/"sources.json").read_text())
    assert len({r["url"] for r in source.values()}) == len(source)
    assert len(source) + 2 == int(run["distinct_routes"])
    if len(sys.argv) > 1:
        verify_files(source, Path(sys.argv[1]))
    print("Verified three access decisions, 16 checks, two Major roots and 15 basis amendments.")


if __name__ == "__main__":
    main()
