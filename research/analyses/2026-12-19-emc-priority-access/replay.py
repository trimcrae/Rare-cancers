"""Replay packet 49 from the committed tables, optionally with original cached files."""

import csv
import hashlib
import json
import sys
from collections import Counter
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read(name):
    with (HERE / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def by_record(name):
    data = read(name + ".csv")
    out = {r["record"]: r for r in data}
    assert len(out) == len(data) == 7
    return out


def claims():
    e = read("evidence.csv")
    ds = by_record("decisions")
    versions = by_record("versions")
    ch = by_record("challenge")
    assert ds.keys() == versions.keys() == ch.keys()
    ids = {r["id"] for r in e}
    assert len(ids) == len(e) == 65
    assert Counter(x["stream"] for x in e) == {
        "primary": 41,
        "secondary": 9,
        "mixed_context": 15,
    }
    cv = read("coverage.csv")
    assert len(cv) == 42
    for k, d in ds.items():
        assert d["tier"] == "Tier 1" and d["status"] in {"Inaccessible", "Partial"}
        assert len(d["screen"]) == 2 and d["screen"][0] == d["screen"][1]
        assert {r["area"] for r in cv if r["record"] == k} == {
            "text",
            "figures",
            "tables",
            "results",
            "linked sources",
            "supplements",
        }
        checks = [r for r in e if r["record"] == k]
        assert (
            int(d["new_checks"])
            == len(checks)
            == int(d["checks"]) - int(d["prior_checks"])
        )
        assert d["gap"] and d["next_step"] and d["action"] == "Await new evidence"
        routed = ch[k]["routed"].split(" | ")
        assert ch[k]["reader"] != ch[k]["independent_reader"] and ch[k]["resolution"]
        assert len(routed) == len(set(routed))
        assert set(routed) - {"report"} <= {r["id"] for r in checks}
        assert {r["id"] for r in checks if r["status"] != "compatible"} <= set(routed)
        assert (
            ("report" in routed)
            == (d["decision"] == "Access exhausted")
            == (k in {"PMID:4261659", "PMID:10366145"})
        )
    assert sum(len(r["routed"].split(" | ")) for r in ch.values()) == 57
    conflicts = [x for x in e if x["status"] == "conflict_as_printed"]
    priority = [
        r
        for r in conflicts
        if r["stream"] in {"primary", "secondary"}
        and ds[r["record"]]["eligibility"] == "Eligible"
    ]
    assert {r["root"] for r in priority} == {"sw27-04", "ka49-01", "ka49-04"}
    assert len({r["record"] for r in priority}) == 2
    assert sum(x["stream"] == "mixed_context" for x in conflicts) == 6
    prior = json.loads(
        (HERE.parent / "2026-12-19-emc-text-access/sources.json").read_text()
    )
    for k, indices in [
        ("PMID:4261659", [1, 2, 51, 52, 53, 54, 82, 83]),
        ("PMID:10366145", [52, 55, 56, 57, 58, 59, 84]),
    ]:
        for idx in indices:
            r = prior[f"FT{idx:03d}"]
            assert (
                k in r["records"]
                and r["checked"].startswith("2026-12-19")
                and r["result"]
            )
    print(
        "Checked seven versions, decisions, 42 coverage rows, 65 claims, 57 routed tasks and two access histories."
    )


def arithmetic():
    assert 48 + 41 + 10 == 99 and 117 - 99 == 18
    assert (40 + 99 - 83, 35 + 99 - 76) == (56, 58)
    assert [round(n / d * 100, 2) for n, d in [(40, 83), (23, 40), (35, 76)]] == [
        48.19,
        57.5,
        46.05,
    ]
    assert [
        [i for i in range(118) if round(100 * i / 117) == p] for p in (80, 20, 29)
    ] == [[94], [23], [34]]
    assert 9 + 4 + 4 == 17 and 11 + 1 + 3 == 15 and 15 + 3 == 18
    assert not any(round(100 * i / 18) == 60 for i in range(19))
    visits = [date(2023, 1, 15), date(2024, 1, 17), date(2025, 1, 10)]
    assert [(v - date(2022, 1, 15)).days for v in visits] == [365, 732, 1091]
    assert 20 + 3 + 3 + 2 == 6 + 21 + 1 == 28 and 3 + 2 + 2 == 7
    assert (
        75 + 17 + 10 + 28 + 29 + 3 + 29 + 6 == 197 and round(100 * 21 / 116, 1) == 18.1
    )
    assert [round(100 * n / d, 1) for n, d in [(2372, 7494), (30, 83), (30, 80)]] == [
        31.7,
        36.1,
        37.5,
    ]
    print(
        "Replayed outcome denominators, rounding, follow-up dates and cited study fractions."
    )


def verify_file(path, r):
    b = path.read_bytes()
    assert len(b) == int(r["bytes"]) and hashlib.sha256(b).hexdigest() == r["sha256"], (
        path.name
    )
    return b


def files(scratch):
    import openpyxl

    pool = scratch / "emc-source-pool"
    folder = scratch / "emc-1219-1357"
    pdf = {
        "PMID:38573684": "swede",
        "10.7096/jpsa.200612.0400": "taipei",
        "10.15674/0030-59872026191-95": "knee",
    }
    for k, v in by_record("versions").items():
        if k in pdf:
            assert verify_file(folder / (pdf[k] + ".pdf"), v).startswith(b"%PDF")
        else:
            records = json.loads(verify_file(pool / "objects" / v["sha256"], v))[
                "resultList"
            ]["result"]
            (a,) = [r for r in records if r["id"] == k[5:] and r["source"] == "MED"]
            assert bool(a.get("abstractText")) == (k != "PMID:4261659")
            assert (
                a["inPMC"] == "N"
                and a["fullTextUrlList"]["fullTextUrl"][0]["availabilityCode"] == "S"
            )
    cited = json.loads((HERE / "cited.json").read_text())
    assert len(cited) == 3
    seen = set()
    for source_id, r in json.loads((HERE / "sources.json").read_text()).items():
        if r["status"] == "200":
            result = json.loads(
                verify_file(pool / "priority1357/objects" / r["sha256"], r)
            )
            for x in result.get("resultList", {}).get("result", []):
                key = "PMID:" + x["id"]
                item = cited[key]
                assert item["source_receipt"] == source_id
                assert item["title"] == x["title"] and item["doi"] == x["doi"]
                assert (
                    item["abstract_sha256"]
                    == hashlib.sha256(x["abstractText"].encode()).hexdigest()
                )
                seen.add(key)
            if r["method"] == "S2 deferred":
                assert not result["openAccessPdf"]["url"] and r["records"] == [
                    "PMID:" + result["externalIds"]["PubMed"]
                ]
            else:
                assert all(
                    x["id"] in r["result"] for x in result["resultList"]["result"]
                )
    source = HERE.parent / "2026-12-18-emc-eligibility/swedish/sources.json"
    raw = scratch / "emc-1218-0628/swedish/raw"
    supplements = {
        k: r
        for k, r in json.loads(source.read_text())["items"].items()
        if k.startswith("ccr-24-0384_")
    }
    assert len(supplements) == 10
    for name, r in supplements.items():
        verify_file(raw / name, r)

    def sheet(n):
        path = next(raw.glob(f"*_suppts{n}.xlsx"))
        wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
        try:
            return {
                j: [str(x).strip() if x is not None else "" for x in row]
                for j, row in enumerate(wb.active.values, 1)
            }
        finally:
            wb.close()

    s4, s5 = sheet(4), sheet(5)
    for a, b, num, gene in [(42, 8, "44", "TFG"), (103, 14, "107", "EWSR1")]:
        assert s4[a][:2] == s5[b][:2] == [num, "EMCS"]
        assert s5[b][2:4] == [gene + "::NR4A3"] * 2 and s4[a][6] == "III"
        assert s4[a][7] == "no" and s4[a][9:11] == ["", ""]
    assert s4[103][2] == "no" and s4[103][12] == "Failed SoC" and not s5[14][4]
    subjects = [x for x in s4.values() if x[0].isdigit()]
    assert len(subjects) == len({x[0] for x in subjects}) == 197
    assert sum(r[5] == "Complex" for r in subjects) == 121
    assert sum(r[6] == "III" for r in subjects) == 96
    assert sum(r[8] == "GIST" and r[6] == "III" for r in subjects) == 29
    assert sum(float(r[13]) > 10 for r in subjects if r[13] and r[13][0].isdigit()) == 7
    assert {
        r[0]
        for r in subjects
        if r[0] in {"34", "80", "108", "185", "193"} and float(r[13]) > 10
    } == {"34"}
    print(
        "Verified saved source digests, Swedish S4 and S5 rows, identifiers and access responses."
    )
    assert seen == set(cited)


if __name__ == "__main__":
    logs = json.loads((HERE / "sources.json").read_text())
    assert len({r["url"] for r in logs.values()}) == len(logs) == 17
    assert Counter(r["status"] for r in logs.values()) == {
        "200": 6,
        "202": 4,
        "403": 2,
        "URLError": 2,
        "404": 1,
        "429": 1,
        "503": 1,
    }
    claims()
    arithmetic()
    if len(sys.argv) > 1:
        files(Path(sys.argv[1]))
