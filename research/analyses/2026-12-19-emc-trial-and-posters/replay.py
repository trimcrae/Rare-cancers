"""Reproduce the comparisons and source receipts from packet 67."""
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


def check():
    decisions = {x["record"]: x for x in rows("decisions")}
    assert len(decisions) == len(rows("decisions")) == 10
    assert all(d["gap"] and d["reopen"] and d["reader"] != d["challenger"]
               and d["tier"] == "Tier 1" and d["votes"] in ("CC", "PP")
               and d["status"] in ("Inaccessible", "Partial") for d in decisions.values())
    assert Counter(d["decision"] for d in decisions.values()) == {
        "Open": 6, "Access exhausted": 3, "Audited to available evidence": 1
    }
    assert decisions["PMID:38557577"]["decision"] == "Audited to available evidence"
    assert decisions["PMID:12672100"]["decision"] == "Open"
    areas = {"text", "results", "tables", "figures", "supplements", "linked sources"}
    assert Counter((r["record"], r["area"]) for r in rows("coverage")) == Counter(
        (k, area) for k in decisions for area in areas
    )
    evidence = {r["id"]: r for r in rows("evidence")}
    assert len(evidence) == len(rows("evidence")) == 21
    assert Counter(r["record"] for r in evidence.values()) == {
        k: int(d["new_checks"]) for k, d in decisions.items()
    }
    assert Counter(r["id"] for r in rows("challenge")) == Counter(evidence.keys())
    for r in rows("challenge"):
        assert r["record"] == evidence[r["id"]]["record"]
        assert r["reader"] == decisions[r["record"]]["challenger"]
        assert r["grade"] == "Not major"
    run, = rows("run")
    assert int(run["priority_before"]) - int(run["priority_after"]) == 3 + 1
    assert run["net_full"] == "0" and run["access_exhausted"] == "3"
    assert int(run["routed"]) == sum(r["routed"] == "Yes" for r in rows("challenge")) + 4
    sources = json.loads((HERE / "sources.json").read_text())
    assert len(sources) == len({v["url"] for v in sources.values()}) == 135
    assert sum(bool(x["sha256"]) for x in sources.values()) == 100
    assert set(decisions) == {v["record"] for v in sources.values()}
    # Pazopanib trial denominators. The second rate is a sensitivity calculation.
    assert [round(400 / n, 2) for n in (22, 23)] == [18.18, 17.39]
    # Hu. Vary the two chordomas with unreported individual results.
    assert 2 + 6 + 6 + 3 + 2 + 6 == 25 and sum([5, 3, 2, 5]) == 15
    pairs = [(6 + t, 6 + 15 + b) for t in range(3) for b in range(3 - t)]
    assert {x for x, y in pairs} == {6, 7, 8} and {y for x, y in pairs} == {21, 22, 23}
    # Drilon, Table 2. Observed local events, no three-year risk reconstructed.
    assert [round(100 * n / d) for n, d in [(18, 51), (9, 22), (27, 73)]] == [35, 41, 37]
    # Wagner Tables 1 and 3, Supplementary Table 3. Oliveira Table 3.
    assert 373 + 66 == 439 and 0.13 < 0.41 < 1 < 1.27 and 0.19 < 0.36 < 0.69 < 1
    assert round(100 * (6 + 7) / 18) == 72
    return sources


def versions(scratch, sources):
    def verified(p, x):
        b = p.read_bytes()
        assert len(b) == int(x["bytes"] if "bytes" in x else x["size"])
        assert sha256(b).hexdigest() == x["sha256"]
        return b

    prior = {v["item"]: verified(scratch / v["file"], v) for v in rows("versions")}
    objects = scratch / "emc-source-pool" / "priority1635" / "objects"
    data = {k: verified(objects / v["sha256"], v) for k, v in sources.items() if v["sha256"]}
    article = data["S091"].decode().lower()
    assert "10.1097/rlu.0000000000005146" in article
    assert all(f"00003072-202405000-00008.fu{n}.jpeg" in article for n in [1, 2, 3])
    assert "3.1 (at the crosshairs)" in "".join(ElementTree.fromstring(prior["PMC5105269"]).itertext())
    assert 2.8 < 3.1 < 5.2 < 7.4
    work, = json.loads(data["S008"])["results"]
    assert work["id"].endswith("W7162771947")
    words = sorted((i, t) for t, ll in work["abstract_inverted_index"].items() for i in ll)
    assert [i for i, _ in words] == list(range(497))
    assert words[9][1] == "CASE:" and words[227][1] == "Discussion:"
    assert "35% in 3 years" in " ".join(t for _, t in words)
    item, = json.loads(data["S017"])["response"]["results"]["result"]
    assert "S100" in item["metadata"]["oaf:entity"]["oaf:result"]["description"]["$"].replace("-", "")
    assert "2019 Final Program" in data["S107"].decode()
    assert "3217271" not in data["S107"].decode()


if __name__ == "__main__":
    result = check()
    if len(sys.argv) > 1:
        versions(Path(sys.argv[1]), result)
    print("Ten Tier 1 reports, 21 checks, one available-only and three access decisions")
