"""Check the published packet, arithmetic and optionally the versioned local receipts."""

import csv
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read(name):
    with (HERE / (name + ".csv")).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def load(name):
    return json.loads((HERE / (name + ".json")).read_text(encoding="utf-8"))


def checks():
    claims = read("evidence")
    assert len({x["id"] for x in claims}) == len(claims) == 33
    assert Counter(x["stream"] for x in claims) == {"primary": 31, "secondary": 2}
    decisions = read("decisions")
    assert sum(x["access"] == "Access exhausted" for x in decisions) == 6
    assert {
        x["citation_rank"] for x in decisions if x["access"] != "Access exhausted"
    } == {"48"}
    routes = read("challenge")
    assert len(routes) == len({x["id"] for x in routes}) == 21
    assert {r["id"] for r in routes} == {
        x["id"] for x in claims if x["status"] != "compatible"
    } | {"ser50-12-02", "ser50-34-03"}
    assert (
        next(r for r in routes if r["id"] == "ser50-12-01")["reader"] == "singlecontrol"
    )
    imp = read("impact")
    assert {r["root"] for r in imp} == {
        x["root"] for x in claims if x["status"] == "conditional"
    }
    assert len(imp) == 10 and all(
        r["grade"] == r["second_grade"] == "Not major" for r in imp
    )
    assert all(r["reader"] != r["challenger"] and r["second_reason"] for r in imp)
    for x in decisions:
        key = x["record"]
        n = int(x["new_checks"])
        assert x["status"] == "Partial" and x["screen"] in ("PP", "SS")
        assert sum(r["record"] == key for r in claims) == n
        if n:
            assert {r["area"] for r in read("coverage") if r["record"] == key} == {
                "text",
                "tables",
                "figures",
                "supplements",
                "results",
                "linked sources",
            }
        else:
            prev = HERE.parent / "2026-12-19-emc-priority-access/evidence.csv"
            with prev.open(newline="", encoding="utf-8") as f:
                assert sum(r["record"] == key for r in csv.DictReader(f)) == int(
                    x["checks"]
                )
    sources = load("sources")
    assert len(sources) == len({x["url"] for x in sources.values()}) == 30
    assert sum(x["outcome"].startswith("Verification") for x in sources.values()) == 4
    assert {r["record"] for r in read("versions")} == {r["record"] for r in decisions}
    sem = load("semantic")
    assert len(sem) == 7 and [
        k for k, v in sem.items() if v["reported_pdf"]["url"]
    ] == ["48"]
    assert sem["48"]["reported_pdf"]["status"] == "BRONZE"
    assert {x["status"] for x in load("held")} == {"403"}
    assert sum(len(x["records"]) for x in load("indexes").values()) == 21


def arithmetic():
    # Membership bounds only. No event-time or treatment-effect recovery.
    assert 3 + 3 + 2 + 1 + 1 == 10 and 4 + 1 == 5
    deaths = [4, 5, 8, 10, 15, 16, 17]
    assert len(deaths) + len([13, 14, 16]) == 10
    assert sum(d < 10 for d in deaths) == 3
    assert 3 + 1 == 2 + 1 + 1 == 4
    assert round(1400 / 603, 2) == 2.32 and round(1000 / 14, 1) == 71.4
    assert 172 - 156 == 16 and (97 - 85, 94 - 85) == (12, 9)

    def counts(p):
        return [
            i for i in range(157) if (2 * p - 1) * 156 <= 200 * i < (2 * p + 1) * 156
        ]

    assert counts(94) == [146, 147] and counts(32) == [50]
    # Under exhaustive inclusion by surgery or EBRT, the neither cell is empty.
    assert [(s + 50 - 156, 156 - 50, 156 - s) for s in counts(94)] == [
        (40, 106, 10),
        (41, 106, 9),
    ]


def cache(path):
    def get(pool, digest):
        b = (path / pool / "objects" / digest).read_bytes()
        assert hashlib.sha256(b).hexdigest() == digest
        return b

    for r in read("versions"):
        b = get("", r["sha256"])
        assert len(b) == int(r["bytes"])
        m = next(
            x
            for x in json.loads(b)["resultList"]["result"]
            if "PMID:" + x["id"] == r["record"]
        )
        assert (
            m["source"] == "MED"
            and m["abstractText"]
            and m["hasPDF"] == m["inPMC"] == "N"
        )
    for v in load("semantic").values():
        d = json.loads(get(v["pool"], v["object"]))
        assert (
            d["openAccessPdf"] == v["reported_pdf"]
            and "PMID:" + d["externalIds"]["PubMed"] == v["record"]
        )
    for digest in load("indexes"):
        get("alternatives", digest)
    fresh = {
        k: get("priority1559", v["sha256"])
        for k, v in load("sources").items()
        if v["sha256"]
    }
    assert all(json.loads(fresh[k])["hits"]["total"] == 0 for k in ["R16", "R17"])
    assert len(json.loads(fresh["R15"])["response"]["docs"]) == 13
    assert json.loads(fresh["R24"])["response"]["numFound"] == 0
    assert all(
        b"not a bot" in fresh[k][:500].lower() for k in ["R23", "R27", "R28", "R29"]
    )
    assert not json.loads(fresh["R14"])["openAccessPdf"]["url"]
    ft = json.loads(
        (HERE.parent / "2026-12-19-emc-text-access/sources.json").read_text()
    )

    def ids(key):
        return {
            r["identifier"]
            for r in json.loads(get("top100", ft[key]["sha256"]))["response"]["docs"]
        }

    assert "sim_cancer_1992_70_index" in ids("FT062")
    assert "sim_cancer_1976_37_index" in ids("FT070")
    assert len(ids("FT128")) == 3 and all(x.startswith("DTIC_") for x in ids("FT128"))


if __name__ == "__main__":
    checks()
    arithmetic()
    print(
        "Checked seven access reviews, five new abstract reviews, 33 comparisons, 21 challenges and treatment bounds."
    )
    if len(sys.argv) > 1:
        cache(Path(sys.argv[1]))
        print(
            "Checked source digests, matching identifiers, archive and index responses, access barriers and the unverified PDF lead."
        )
