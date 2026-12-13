"""Compare all aggregate records under documented OncoTree releases."""

import argparse
import csv
import hashlib
import json
import re
import time
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from pathlib import Path


def ordered_terms(b):
    rows = []

    def visit(nodes):
        for key, v in nodes.items():
            if key != "TISSUE":
                rows.append([key, v["mainType"]])
            visit(v.get("children") or {})

    visit(json.loads(b))
    return rows


def readjson(b):
    out = {}

    def visit(nodes, p):
        for key, v in nodes.items():
            assert key == v["code"] and key not in out
            if key != "TISSUE":
                out[key] = [v["name"], p]
            visit(v.get("children") or {}, key)

    visit(json.loads(b), None)
    return out


def readrdf(b):
    sk = "{http://www.w3.org/2004/02/skos/core#}"
    rd = "{http://www.w3.org/1999/02/22-rdf-syntax-ns#}"
    nodes = {
        r.get(rd + "about"): r for r in ET.fromstring(b) if r.findtext(sk + "notation")
    }
    keys = {k: r.findtext(sk + "notation") for k, r in nodes.items()}
    result = {}
    for k, r in nodes.items():
        code = keys[k]
        if code == "TISSUE":
            continue
        parents = r.findall(sk + "broader")
        assert len(parents) == 1
        result[code] = [
            r.findtext(sk + "prefLabel"),
            keys[parents[0].get(rd + "resource")],
        ]
    assert len(result) + 1 == len(nodes)
    return result


def classify(d, tab):
    def anc(c):
        path = set()
        while c != "TISSUE":
            assert c not in path and c in d
            path.add(c)
            c = d[c][1]
        return path

    names = defaultdict(set)
    for c, (n, p) in d.items():
        names[n].add(c)
        anc(c)

    def pair(code, label):
        if not code or not label:
            return "missing"
        if code not in d:
            return "code absent"
        options = names[label]
        if not options:
            return "name absent"
        if len(options) > 1:
            return "ambiguous"
        key = next(iter(options))
        if code == key:
            return "same"
        if code in anc(key):
            return "detail narrower"
        if key in anc(code):
            return "detail broader"
        return "different branches"

    return {k: pair(k[0], k[2]) for k in tab}


def table(root):
    with (root / "cross-tab.csv").open() as f:
        rows = list(csv.DictReader(f))
    return {
        (r["ONCOTREE_CODE"], r["CANCER_TYPE"], r["CANCER_TYPE_DETAILED"]): int(
            r["records"]
        )
        for r in rows
    }


HERE = Path(__file__).resolve().parent
PRIOR = HERE.parent.parent / "2026-12-13-emc-cohort-labels" / "labels"
EARLY = "2021-11-02"
LATE = "2026-11-20"
VALID = {"same", "detail broader", "detail narrower", "different branches"}
CATEGORIES = [
    "missing",
    "code absent",
    "name absent",
    "ambiguous",
    "same",
    "detail broader",
    "detail narrower",
    "different branches",
]


def expand(terms, deltas):
    now = terms.copy()
    result = {}
    for date in [*sorted(set(deltas) - {"legacy"}, reverse=True), "legacy"]:
        edits = deltas[date]
        for key, term in edits.items():
            if term is None:
                del now[key]
            else:
                now[key] = term
        result[date] = now.copy()
    return result


def ambiguity(tab, flags, d):
    """Range over all matching codes, never breaking ties by the paired observation."""
    result = Counter()
    paths = {}
    for code in d:
        c = code
        paths[code] = set()
        while c != "TISSUE":
            assert c not in paths[code]
            paths[code].add(c)
            c = d[c][1]
    for row, flag in flags.items():
        if flag != "ambiguous":
            continue
        code, _, detail = row
        keys = {k for k in d if d[k][0] == detail}
        assert len(keys) > 1
        options = set()
        for k in keys:
            if k == code:
                options.add("same")
            elif k in paths[code] or code in paths[k]:
                options.add("ancestor")
            else:
                options.add("different branches")
        result[detail, " / ".join(sorted(options))] += tab[row]
    return result


def exploratory(tab, d, order, flags):
    # Post hoc. Keep delimiter tests separate from the primary exact-name result.
    main = dict(order)
    assert set(main) == set(d) and len(order) == len(d)
    groups = defaultdict(list)
    for c, m in order:
        groups[m].append(d[c][0])
    shortened = Counter()
    positions = Counter()
    for k, n in tab.items():
        c, g, l = k
        if not l:
            if not g:
                assert c not in d
                positions["no broad or detailed name"] += n
                continue
            assert main[c].split(",")[0] == g and main[c] != g
            shortened["broad", g, main[c]] += n
            positions["broad name cut before comma, no detail"] += n
            continue
        assert main[c] == g
        opts = groups[g]
        if flags[k] == "name absent":
            assert l + ", NOS" in opts
            shortened["detail", l, l + ", NOS"] += n
        if l not in opts:
            position = "unmatched"
        elif len(opts) == 1:
            position = "only term"
        elif l == opts[0]:
            position = "first"
        elif l == opts[-1]:
            position = "last"
        else:
            position = "interior"
        positions[position] += n
    assert sum(n for (f, _, _), n in shortened.items() if f == "detail") == 1337
    assert sum(n for (f, _, _), n in shortened.items() if f == "broad") == 409
    assert positions["interior"] == 37680
    return {
        "order.csv": [["name_position", "records"]]
        + [[k, v] for k, v in sorted(positions.items())],
        "commas.csv": [["field", "displayed", "possible_full_name", "records"]]
        + [[*k, n] for k, n in sorted(shortened.items())],
    }


def replay(snapshots, tab):
    versions = [
        [
            "version",
            "nonroot_terms",
            "records",
            *CATEGORIES,
            "eligible",
            "emchs_different_branches",
        ]
    ]
    buckets = {}
    for v, d in sorted(snapshots.items()):
        flags = classify(d, tab)
        totals = Counter()
        for key, n in tab.items():
            totals[flags[key]] += n
        emc = sum(
            tab[k]
            for k, value in flags.items()
            if k[0] == "EMCHS" and value == "different branches"
        )
        assert emc == 10 and sum(tab[k] for k in flags if k[0] == "EMCHS") == 10
        assert sum(totals.values()) == 42714
        if v != "legacy":
            assert d["EMCHS"] == ["Extraskeletal Myxoid Chondrosarcoma", "CHS"]
            assert d["ES"] == ["Ewing Sarcoma", "BONE"]
        versions.append(
            [
                v,
                len(d),
                sum(totals.values()),
                *[totals[key] for key in CATEGORIES],
                sum(totals[k] for k in VALID),
                emc,
            ]
        )
        buckets[v] = flags
    changes = Counter()
    differences = [
        [
            "code",
            "broad_label",
            "detailed_label",
            "records",
            "historical_status",
            "current_status",
        ]
    ]
    stable = Counter()
    for k, n in tab.items():
        a, b = buckets[EARLY][k], buckets[LATE][k]
        changes[a, b] += n
        if a != b:
            differences.append([*k, n, a, b])
        states = {flags[k] for v, flags in buckets.items() if v != "legacy"}
        if states <= VALID:
            stable[tuple(sorted(states))] += n
    transitions = [["historical_status", "current_status", "records"]] + [
        [a, b, n] for (a, b), n in sorted(changes.items())
    ]
    common = [["statuses_across_all_dated_versions", "records"]] + [
        [" / ".join(s), n] for s, n in sorted(stable.items())
    ]
    ambiguity_rows = [["version", "label", "possible_states", "records"]]
    for v in (EARLY, LATE):
        report = ambiguity(tab, buckets[v], snapshots[v])
        assert sum(report.values()) == 606
        assert (
            sum(
                n for (_, states), n in report.items() if states == "different branches"
            )
            == 517
        )
        ambiguity_rows.extend(
            [v, label, status, n] for (label, status), n in sorted(report.items())
        )
    assert changes["different branches", "different branches"] == 12997
    assert changes["detail broader", "different branches"] == 1
    assert sum(n for (a, b), n in changes.items() if a in VALID and b in VALID) == 38570
    assert (
        sum(n for (a, b), n in changes.items() if a in VALID and b not in VALID) == 1789
    )
    assert sum(int(row[3]) for row in differences[1:] if row[1] == "Glioma") == 1789
    assert (
        sum(
            n
            for (a, b), n in changes.items()
            if a == "different branches" and b not in VALID
        )
        == 766
    )
    assert stable[("different branches",)] == 12882 and sum(stable.values()) == 38343
    assert (
        snapshots[EARLY]["ANGL"][1] == "MNET" and snapshots[LATE]["ANGL"][1] == "PDIFLG"
    )
    return {
        **exploratory(
            tab,
            snapshots[EARLY],
            json.loads((HERE / "order.json").read_bytes()),
            buckets[EARLY],
        ),
        "ambiguity.csv": ambiguity_rows,
        "versions.csv": versions,
        "transitions.csv": transitions,
        "changes.csv": differences,
        "common.csv": common,
    }


def load_sources(src, cache):
    def obtain(k):
        meta = src["files"][k]
        if cache:
            b = (cache / k).read_bytes()
        else:
            time.sleep(0.3)
            with urllib.request.urlopen(meta["url"], timeout=75) as req:
                b = req.read()
        if hashlib.sha256(b).hexdigest() != meta["sha256"]:
            raise ValueError("Source changed: " + k)
        return b

    index = json.loads(obtain("immutable"))
    assert not index["truncated"] and index["sha"] == src["archive_commit"]
    full = {
        x["path"].split("/")[1][9:-5].replace("_", "-"): x
        for x in index["tree"]
        if re.fullmatch(r"trees/oncotree_\d{4}_\d\d_\d\d\.json", x["path"])
    }
    assert len(full) == 27 and max(k for k in full if k <= "2024-06-17") == EARLY
    out = {}
    for date in [*full, "legacy"]:
        raw = obtain(date)
        if date in full:
            assert (
                hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()
                == full[date]["sha"]
            )
        out[date] = readjson(raw)
    assert readrdf(obtain("rdf21")) == out[EARLY] == readjson(obtain("stable"))
    assert readrdf(obtain("rdf20")) == out["2020-10-01"]
    for k in ["changes24", "news25"]:
        assert b"oncotree_2021_11_02* is now the latest stable release" in obtain(k)
    update = obtain("changes")
    assert (
        b"Angiocentric Glioma (ANGL)" in update
        and b"Glioblastoma Multiforme (GBM)" in update
    )
    assert ordered_terms(obtain("stable")) == json.loads(
        (HERE / "order.json").read_bytes()
    )
    return out


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--prior", type=Path, default=PRIOR)
    option = p.add_mutually_exclusive_group()
    option.add_argument("--raw", type=Path)
    option.add_argument("--fetch", action="store_true")
    opt = p.parse_args()
    src = json.loads((HERE / "sources.json").read_bytes())
    for f, sha in src["input_hashes"].items():
        assert hashlib.sha256((opt.prior / f).read_bytes()).hexdigest() == sha
    tab = table(opt.prior)
    assert len(tab) == 532 and sum(tab.values()) == 42714
    terms = json.loads((opt.prior / "terms.json").read_bytes())
    snapshots = expand(terms, json.loads((HERE / "edits.json").read_bytes()))
    assert snapshots[LATE] == terms and len(snapshots) == 28
    if opt.raw or opt.fetch:
        assert snapshots == load_sources(src, opt.raw)
        print(
            "Both dated RDF sources, stable copy and all archived dictionaries agree."
        )
    result = replay(snapshots, tab)
    for name, rows in result.items():
        with (HERE / name).open(encoding="utf-8", newline="") as f:
            assert list(csv.reader(f)) == [[str(c) for c in row] for row in rows], name
    for v in [EARLY, LATE]:
        row = next(x for x in result["versions.csv"] if x[0] == v)
        print(v, "different branches, eligible, EMC rows", row[-3:])
    print(
        "Classified with every dated version",
        sum(r[-1] for r in result["common.csv"][1:]),
    )
    print(
        "Different branches in all 27 dated versions",
        next(n for k, n in result["common.csv"][1:] if k == "different branches"),
    )


if __name__ == "__main__":
    if not __debug__:
        raise ValueError("Use Python without optimization")
    main()
