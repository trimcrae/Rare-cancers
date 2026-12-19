"""Check the public comparisons and optionally replay archived sources offline."""
from collections import Counter
import csv
from hashlib import sha256
from html import unescape
import json
from pathlib import Path
import re
from statistics import mean
import sys
from urllib.parse import unquote

HERE = Path(__file__).resolve().parent


def rows(name):
    with (HERE / (name + ".csv")).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def verify():
    decisions = {d["record"]: d for d in rows("decisions")}
    assert len(decisions) == len(rows("decisions")) == 21
    assert Counter(d["decision"] for d in decisions.values()) == {"Access exhausted": 19, "Open": 2}
    assert {k for k, r in decisions.items() if r["decision"] == "Open"} == {
        "PMID:38557577", "PMID:12672100"}
    assert sum(d["eligibility"] == "Pending" for d in decisions.values()) == 3
    checks = {c["id"]: c for c in rows("evidence")}
    assert len(checks) == len(rows("evidence")) == 36
    assert Counter(c["id"] for c in rows("challenge")) == Counter(checks.keys())
    for c in rows("challenge"):
        d = decisions[c["record"]]
        assert c["reader"] == d["challenger"] != d["reader"]
        assert checks[c["id"]]["record"] == c["record"]
        assert c["grade"] == "Not major"
    for k, d in decisions.items():
        assert d["status"] == "Partial" and d["tier"] == "Tier 1"
        assert d["votes"] in {"PP", "HH", "SS"}
        assert int(d["new_checks"]) == sum(c["record"] == k for c in checks.values())
        assert {r["area"] for r in rows("coverage") if r["record"] == k} == {
            "text", "figures", "tables", "linked sources", "supplements", "results"}
    roots = {r["root"] for r in checks.values() if r["status"] in {"conditional", "conflict_as_printed"}}
    assert len(roots) == 4
    assert roots == {r["finding"] for r in rows("corrections")} == {r["root"] for r in rows("impact")}
    for r in rows("impact"):
        assert r["reader"] != r["challenger"]
        assert r["first_grade"] == r["second_grade"] == r["grade"] == "Not major"
    sources = json.loads((HERE / "sources.json").read_text())
    assert len(sources) == len({unquote(r["url"]).casefold() for r in sources.values()}) == 124
    assert sum(bool(r["sha256"]) for r in sources.values()) == 107
    assert sum("preview_receipt" in r for r in sources.values()) == 4
    assert {r["record"] for r in sources.values()} == set(decisions)
    return sources


def clinical():
    adjacent, remote = {1: 21, 4: 150}, {1: (23, 26), 2: (44, 58), 3: (23,)}
    lung = {1: 6, 2: 90, 3: 22}
    assert adjacent.keys() & remote.keys() == {1}
    assert adjacent.keys() | remote.keys() == {1, 2, 3, 4}
    differences = {i: [t - lung[i] for t in ts] for i, ts in remote.items()}
    assert differences == {1: [17, 20], 2: [-46, -32], 3: [1]}
    assert [min(v) for v in differences.values()] == [17, -46, 1]
    assert mean([30, 113, 60, 187]) == 97.5
    assert mean([53, 65, 44, 60]) == 55.5 and mean([53, 63, 44, 60]) == 55
    assert (3 * 12, 2 * 12) == (36, 24)
    assert (3 / 4, 4 / 10, 15 - 13) == (.75, .4, 2)
    assert [round(x * 100 / 42, 2) for x in (19, 20)] == [45.24, 47.62]
    print("Distant bone minus lung by patient, months", differences)


def versions(scratch, sources):
    assert len(rows("versions")) == 83
    med = {}
    for r in rows("versions"):
        data = (scratch / r["file"]).read_bytes()
        assert len(data) == int(r["bytes"]) and sha256(data).hexdigest() == r["sha256"]
        if r["item"].startswith("MED"):
            pmid = r["item"][3:]
            entry, = [x for x in json.loads(data)["resultList"]["result"] if x["id"] == pmid]
            med[pmid] = entry
    assert len(med) == 21
    assert {k for k, v in med.items() if not v.get("abstractText")} == {"21753718", "12672100"}
    assert "1 year after the operation" in med["26434451"]["abstractText"]
    assert "16 months after surgery" in med["21547635"]["abstractText"]
    assert "residual tumor nodules" in med["21651669"]["abstractText"]
    for pmid in ("38557577", "12672100"):
        urls = {v["url"] for v in med[pmid]["fullTextUrlList"]["fullTextUrl"]
                if v["availabilityCode"] in {"F", "OA"}}
        assert len(urls) == 1
    objects = scratch / "emc-source-pool" / "priority1635" / "objects"
    bodies = {}
    for name, r in sources.items():
        if r["sha256"]:
            b = (objects / r["sha256"]).read_bytes()
            assert sha256(b).hexdigest() == r["sha256"] and len(b) == r["size"]
            bodies[name] = b
    earlier = json.loads((HERE.parent / "2026-12-15-emc-bone/spinecases/sources.json").read_text())
    for i, key in enumerate(["img1", "img2", "img3", "img4alt"], 67):
        assert sha256(bodies[f"S{i:03}"]).hexdigest() == earlier[key]["sha256"]

    def text(n):
        raw = bodies[f"S{n:03}"].decode("utf-8")
        return " ".join(unescape(re.sub("<[^>]*>", " ", raw)).split())

    assert "Female/53 Male/65 Male/44 Male/60" in text(71)
    assert "21 23, 26 44, 58 23 150" in text(71)
    assert "Lumbar spine, humerus Thoracic spine, scapula" in text(71)
    assert "6 90 22 None" in text(71) and "DOD 30 DOD 113 DOD 60 NED 187" in text(71)
    assert "Femur Thoracic spine Humerus Lumbar spine Scapula" in text(72)
    assert "aged 63 at the initial diagnosis" in text(75) and "thoracic vertebra" in text(75)
    match, = json.loads(bodies["S077"])["resultList"]["result"]
    assert match["id"] == "12112816" and "leiomyosarcoma of uterus" in match["title"]
    deposit = json.loads(bodies["S115"])
    assert str(deposit["id"]) == "2017612" and not deposit["links"]
    for n in (123, 124):
        assert "Non ci sono file associati a questo prodotto" in text(n)


if __name__ == "__main__":
    manifest = verify()
    clinical()
    if len(sys.argv) == 2:
        versions(Path(sys.argv[1]), manifest)
    print("Packet 61 verified. 21 partial decisions, 36 challenged checks, 19 access closures.")
