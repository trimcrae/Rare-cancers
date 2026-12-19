"""Replay packet 63. Optionally pass the root of the retained source cache."""

from collections import Counter
import csv
from hashlib import sha256
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote
from xml.etree import ElementTree as ET

HERE = Path(__file__).resolve().parent


def rows(name):
    with (HERE / (name + ".csv")).open(encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def checks():
    reports = {d["record"]: d for d in rows("decisions")}
    assert len(reports) == len(rows("decisions")) == 26
    assert Counter(r["decision"] for r in reports.values()) == {
        "Access exhausted": 22, "Open": 3, "Audited to available evidence": 1
    }
    assert reports["10.70709/m8bbm9mmi4"]["decision"] == "Audited to available evidence"
    assert reports["PMID:40828003"]["tier"] == "Tier 1"
    assert {k for k, r in reports.items() if r["decision"] == "Open"} == {
        "10.1016/j.labinv.2024.102311", "10.1016/s0221-0363(06)87738-3",
        "10.1016/s0031-3025(16)32898-7"
    }
    evidence = {r["id"]: r for r in rows("evidence")}
    assert len(evidence) == len(rows("evidence")) == 52
    assert Counter(r["record"] for r in evidence.values()) == {
        k: int(d["new_checks"]) for k, d in reports.items()
    }
    assert Counter(r["id"] for r in rows("challenge")) == Counter(evidence.keys())
    for check in rows("challenge"):
        d = reports[check["record"]]
        assert d["reader"] != check["reader"] == d["challenger"]
        assert evidence[check["id"]]["record"] == check["record"]
        assert d["gap"] and d["reopen"] and d["status"] in {"Partial", "Inaccessible"}
    areas = {"text", "results", "tables", "figures", "supplements", "linked sources"}
    assert Counter((r["record"], r["area"]) for r in rows("coverage")) == Counter(
        (k, area) for k in reports for area in areas
    )
    concerns = {e["root"] for e in evidence.values()
                if e["status"] in {"conditional", "conflict_as_printed"}}
    assert len(concerns) == 10
    assert {c["finding"] for c in rows("corrections")} == concerns
    assert {c["root"] for c in rows("impact")} == concerns
    for c in rows("impact"):
        assert c["reader"] != c["challenger"]
        assert c["grade"] == c["first_grade"] == c["second_grade"]
        if c["grade"] == "Major":
            assert evidence[c["support"]]["root"] == c["root"]
    assert {r["support"] for r in rows("impact") if r["grade"] == "Major"} == {
        "series63-261-04", "series63-405-08"
    }
    sources = json.loads((HERE / "sources.json").read_text())
    assert len(sources) == 188
    assert {r["record"] for r in sources.values()} == reports.keys()
    assert len({unquote(x["url"]).lower().rstrip("/") for x in sources.values()}) == len(sources)
    assert all(r["record"] in reports for r in rows("prior_routes"))
    assert sum(bool(r["sha256"]) for r in sources.values()) == 164
    return sources


def arithmetic():
    assert 1 + 1 + 4 == 6 and 4 + 3 + 3 == 10 < 11
    assert 94 - 88 == 6 and 96 - 94 == 2
    rates = [100 * n / d for n, d in [(31, 88), (16, 94)]]
    assert [round(x, 2) for x in (*rates, rates[0] - rates[1])] == [35.23, 17.02, 18.21]
    assert 2.5 * 365 > 120
    assert 5 < 9.2 <= 10 < 10.5 <= 15
    assert 12 + 13 == 25 and round(2500 / 373, 1) == 6.7
    assert [100 * n / 25 for n in (23, 19, 6)] == [92, 76, 24]
    assert 21 + 16 == 37 and 19 + 13 == 32
    assert round(100 * (19 / 21 - 13 / 16), 2) == 9.23
    assert (14 + 2 + 1 + 1, 15 + 3, 12 + 6) == (18, 18, 18)
    assert round(1400 / 18) == 78 and round(1500 / 18) == 83
    for n, mean, totals in [(14, 1.36, [19]), (4, 2.75, [11]),
                            (18, 1.67, [30]), (20, 1.67, [])]:
        assert [t for t in range(n * 8 + 1) if round(t / n, 2) == mean] == totals
    assert 19 + 11 == 30 and 3 / 30 == .1 and (3 + 3) / 30 == .2


def versions(scratch, sources):
    earlier = {}
    for v in rows("versions"):
        data = (scratch / v["file"]).read_bytes()
        assert sha256(data).hexdigest() == v["sha256"] and len(data) == int(v["bytes"])
        if v["item"] in ("firstpm0400.xml", "firstpm0500.xml", "PMC3879193"):
            earlier[v["item"]] = ET.fromstring(data)
    for file, pmid, phrase in [
        ("firstpm0400.xml", "11153986", "one partial, one complete"),
        ("firstpm0500.xml", "7900708", "No objective responses")
    ]:
        record, = [x for x in earlier[file].findall(".//PubmedArticle")
                   if x.findtext(".//PMID") == pmid]
        assert phrase in "".join(record.find(".//Abstract").itertext())
    study = " ".join(earlier["PMC3879193"].find(".//abstract").itertext())
    assert "Ten patients are evaluable" in study and "partial response (PR)" in study
    objects = scratch / "emc-source-pool" / "priority1635" / "objects"
    bodies = {}
    for name, item in sources.items():
        if item["sha256"]:
            b = (objects / item["sha256"]).read_bytes()
            assert sha256(b).hexdigest() == item["sha256"] and len(b) == item["size"]
            bodies[name] = b
    quiz = json.loads(bodies["S053"])
    assert quiz["id"].endswith("W2118751844")
    words = {n: term for term, indexes in quiz["abstract_inverted_index"].items() for n in indexes}
    assert sorted(words) == list(range(948))
    assert " ".join(words[n] for n in range(900, 906)) == "The tumor is unresponsive to chemotherapy."
    assert re.search(rb"Chronic wound complications.{1,160}20% in some series", bodies["S036"])
    assert b"10.1016/S0140-6736(02)09292-9" in bodies["S036"]
    assert b"Preoperative MRI" in bodies["S036"] and b"Postoperative MRI" in bodies["S036"]
    for name in ("S039", "S040", "S107", "S109"):
        assert bodies[name].startswith(b"\xff\xd8") and bodies[name].endswith(b"\xff\xd9")
    for n in range(1, 5):
        assert f"F{n}-13".encode() in bodies["S121"]
    trial, = json.loads(bodies["S153"])["resultList"]["result"]
    assert trial["id"] == "12103287"
    for phrase in ("within 120 days of surgery", "31 (35%) of 88", "16 (17%) of 94"):
        assert phrase in trial["abstractText"]
    study, = json.loads(bodies["S154"])["resultList"]["result"]
    assert study["id"] == "40828003" and "20 samples" in study["abstractText"]


if __name__ == "__main__":
    manifest = checks()
    arithmetic()
    if len(sys.argv) == 2:
        versions(Path(sys.argv[1]), manifest)
    print("26 reports, 52 checks, 2 Major, 22 access decisions, 1 available only, 3 open")
