"""Recheck NCT02404441. Optionally supply the original receipt directory."""

import csv
import hashlib
import json
import math
import re
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
N = [16, 15, 11, 6, 10, 59, 61, 40, 59, 42]
rates = {
    3: [9, 17, 0, 4, 8, 38],
    12: [0, 1, 1, 2, 0, 0, 0, 2],
    13: [9, 7, 3, 19, 3, 2, 5, 24],
    16: [0, 1, 1, 2, 0, 0, 0, 2],
    17: [10, 8, 3, 21, 3, 3, 6, 27],
    20: [29, 38, 8, 21, 13, 109],
    23: [11, 19, 0, 5, 10, 45],
    24: [33, 41, 9, 23, 15, 121],
}


def sums(v):
    assert sum(v[:3]) == v[3] and sum(v[4:6]) == v[6] and v[3] + v[6] == v[7]
    if len(v) > 8:
        assert sum(v[8:13]) == v[13]


def boundary(n, x, lo):
    if lo and x == 0:
        return 0.0
    if not lo and x == n:
        return 100.0
    a, b = 0.0, 1.0
    for _ in range(55):
        p = (a + b) / 2
        cdf = sum(
            math.comb(n, j) * p**j * (1 - p) ** (n - j)
            for j in range(x if lo else x + 1)
        )
        if cdf > (0.95 if lo else 0.05):
            a = p
        else:
            b = p
    return 100 * p


def rows(t):
    for c in t["classes"]:
        for r in c["categories"]:
            yield r["measurements"]


def counts(t):
    v = t["denoms"][0]["counts"]
    assert [x["groupId"] for x in v] == [x["id"] for x in t["groups"]]
    return [int(z["value"]) for z in v]


def values(r):
    return [float(z["value"]) for z in r]


risk = [16, 15, 11, 42, 6, 10, 16, 58, 59, 61, 40, 59, 42, 261]
I = risk[:8]
II = risk[8:]
for v in rates.values():
    if len(v) == 8:
        sums(v)
    else:
        assert sum(v[:-1]) == v[-1]
    assert all(0 <= x <= n for x, n in zip(v, I if len(v) == 8 else II, strict=True))
assert sum(N) == 319 and (55 + 261) / 2 == 158
assert 35 + 11 == 46 and 46 - 31 - 10 == 5 and 216 - 158 - 40 == 18


def audit(raw):
    x = json.loads((raw / "pdr").read_text())
    q = x["protocolSection"]
    d = x["resultsSection"]
    p = d["participantFlowModule"]
    b = d["baselineCharacteristicsModule"]
    a = d["adverseEventsModule"]
    m = {j: t for j, t in enumerate(d["outcomeMeasuresModule"]["outcomeMeasures"], 1)}
    assert [
        z["measure"]
        for z in [o for block in q["outcomesModule"].values() for o in block]
    ] == [m[i]["title"] for i in range(1, 27)]
    for i, z in enumerate(
        [o for block in q["outcomesModule"].values() for o in block], 1
    ):
        assert all(z[k] == m[i][k] for k in ("description", "timeFrame"))
    assert len(m) == 27 and m[27]["type"] == "POST_HOC"
    labels = [z["title"].replace(" ", "") for z in p["groups"]]
    assert counts(b) == N + [319]
    assert [z["title"].replace(" ", "") for z in b["groups"][:-1]] == labels
    for j, l in enumerate(p["periods"]):
        for k, key in [("milestones", "achievements"), ("dropWithdraws", "reasons")]:
            for y in l[k]:
                assert [r["groupId"] for r in y[key]] == [g["id"] for g in p["groups"]]
        f = [
            [int(z["numSubjects"]) for z in y["achievements"]] for y in l["milestones"]
        ]
        assert f[0] == f[-1] == ([0] * 5 + N[5:] if j else N[:5] + [0] * 5) and not any(
            f[-2]
        )
        if j:
            assert f[1] == f[2] and sum(f[1]) == 16 and sum(f[3]) == 158
        dr = [[int(z["numSubjects"]) for z in y["reasons"]] for y in l["dropWithdraws"]]
        assert list(map(sum, zip(*dr))) == f[0]
        assert list(map(sum, dr)) == ([15, 22, 172, 17, 35] if j else [1, 1, 47, 5, 4])
    for r in b["measures"]:
        u = list(map(values, rows(r)))
        assert all(sum(v[:-1]) == v[-1] for v in u)
        assert list(map(sum, zip(*u))) == counts(b)
    for i, t in m.items():
        n = counts(t)
        groups = [z["title"].replace(" ", "") for z in t["groups"]]
        assert (
            groups
            == {
                8: labels[:3]
                + ["AllPhaseIq2w"]
                + labels[3:5]
                + ["AllPhaseIq4w", "AllPhaseIPatients"],
                6: labels[5:] + ["AllPhaseIIPatients"],
                5: labels[:5] if i in (1, 2, 4, 5, 6, 14, 18) else labels[5:],
                4: labels[1:3] + ["AllPhaseIq2w", "AllPhaseIPatients"]
                if i < 20
                else labels[5:7] + labels[8:],
                10: labels,
            }[len(n)]
        )
        if i in [2, 4, 5, 6]:
            assert n == N[:5]
        if i in [7, 8, 9]:
            assert n == N[5:]
        if i == 27:
            assert n == N
        ids = [z["id"] for z in t["groups"]]
        for row, c in zip(rows(t), t["classes"], strict=True):
            ns = (
                list(map(int, re.findall(r"\d+", c["title"].split("=")[-1])))
                if "=" in c.get("title", "")
                else n
            )
            assert all(0 <= x <= y for x, y in zip(ns, n, strict=True))
            assert [z["groupId"] for z in row] == [g for g, y in zip(ids, ns) if y]
            for z in row:
                v = float(z["value"])
                assert v >= 0
                if z.get("lowerLimit"):
                    assert float(z["lowerLimit"]) <= v
                if z.get("upperLimit", "NA") != "NA":
                    assert float(z["upperLimit"]) >= v
                if z.get("spread", "NA") != "NA":
                    assert float(z["spread"]) >= 0
        if i in rates:
            assert n == (I if len(n) == 8 else II)
            for z, r, k in zip(next(rows(t)), n, rates[i], strict=True):
                for field, expected in zip(
                    ["value", "lowerLimit", "upperLimit"],
                    [100 * k / r, boundary(r, k, True), boundary(r, k, False)],
                ):
                    assert abs(float(z[field]) - expected) <= 0.050001, (
                        i,
                        r,
                        k,
                        field,
                        z[field],
                        expected,
                    )
        if i in (14, 18, 21, 25):
            assert t["unitOfMeasure"] == "Percentage of participants"
            assert n == {14: [16, 15, 6, 11, 10], 18: [16, 15, 11, 11, 10]}.get(
                i, N[5:]
            )
        if i in (15, 19, 22, 26):
            assert t["dispersionType"] == "Full Range" and t["paramType"] == "MEAN"
            assert n == [
                k
                for k in rates[{15: 12, 19: 16, 22: 3, 26: 23}[i]]
                if k and (i < 20 or k != rates[{22: 3, 26: 23}[i]][-1])
            ]
            if i < 20:
                assert values(next(rows(t))) == [261, 55, 158, 158]
            else:
                assert sum("CI" in z.get("comment", "") for z in next(rows(t))) == 3
        if i in (10, 11):
            neg, pos, an, ap, ind, boost = map(values, rows(t))
            for v in [n, neg, pos, an, ap, ind, boost]:
                if i == 10:
                    sums(v)
                else:
                    assert sum(v[:-1]) == v[-1]
            assert all(
                r == u + w and s + h == y and s <= u and h <= w and z + y <= r
                for r, u, w, z, y, s, h in zip(n, neg, pos, an, ap, ind, boost)
            )
            assert n[-1] - an[-1] - ap[-1] == (5 if i == 10 else 18)
    for i, expected in {
        4: [55, 6, None, 55, None, 20],
        5: [55, 25],
        6: [55, 25],
        7: [244, 35, None, 225, 153, 4, 167, 134],
        8: [232, 146],
        9: [232, 146],
    }.items():
        for row, n in zip(m[i]["classes"], expected, strict=True):
            if n is not None:
                assert (
                    sum(map(int, re.findall(r"\d+", row["title"].split("=")[-1]))) == n
                )
    assert counts(m[1]) == [8, 4, 4, 3, 4]
    assert values(next(rows(m[1])))[:3] == values(list(rows(m[4]))[-1])[:3]
    assert not any(values(next(rows(m[2]))))
    assert m[19]["timeFrame"] == "61 Days"
    for i, j in [(5, 6), (8, 9)]:
        for y, z in zip(m[i]["classes"], m[j]["classes"]):
            assert re.findall(r"\d+", y["title"]) == re.findall(r"\d+", z["title"])
    on, total = map(values, rows(m[27]))
    assert (
        sum(on) == 43
        and sum(total) == 214
        and all(u <= v <= w for u, v, w in zip(on, total, N))
    )
    eg = a["eventGroups"]
    for prefix in ["deaths", "serious", "other"]:
        assert [g[prefix + "NumAtRisk"] for g in eg] == risk
        tot = [g[prefix + "NumAffected"] for g in eg]
        sums(tot)
        if prefix == "deaths":
            assert tot[:3] + tot[4:6] + tot[8:13] == on
            continue
        terms = a[prefix + "Events"]
        assert len(terms) == (128 if prefix == "serious" else 204)
        for ev in terms:
            s = ev["stats"]
            assert [z["groupId"] for z in s] == [g["id"] for g in eg]
            assert [z["numAtRisk"] for z in s] == risk
            v = [z["numAffected"] for z in s]
            sums(v)
            assert all(0 <= x <= y <= n for x, y, n in zip(v, tot, risk))
            if prefix == "other":
                assert max(x / y for x, y in zip(v, risk)) >= 0.05
    # S2 any-grade by cohort. People with serious and nonserious episodes can overlap.
    s2 = {
        "Fatigue": [10, 3, 2, 2, 5],
        "Nausea": [7, 5, 3, 3, 4],
        "Anaemia": [6, 7, 2, 1, 3],
        "Dyspnoea": [6, 7, 2, 0, 4],
        "Diarrhoea": [7, 6, 1, 0, 3],
        "Abdominal pain": [3, 4, 2, 2, 3],
        "Vomiting": [6, 1, 3, 2, 2],
        "Decreased appetite": [5, 1, 3, 2, 2],
        "Constipation": [5, 5, 0, 2, 0],
        "Weight decreased": [4, 2, 1, 1, 3],
        "Cough": [3, 4, 0, 0, 3],
        "Dizziness": [4, 6, 0, 0, 0],
        "Headache": [1, 4, 1, 1, 3],
        "Hypothyroidism": [3, 3, 1, 0, 2],
        "Pruritus": [3, 5, 1, 0, 0],
        "Arthralgia": [0, 3, 1, 1, 2],
        "Dehydration": [0, 3, 1, 2, 1],
        "Hyponatraemia": [2, 3, 1, 0, 1],
        "Pleural effusion": [3, 1, 1, 0, 2],
        "Aspartate aminotransferase increased": [2, 1, 2, 0, 1],
        "Dry mouth": [3, 1, 1, 0, 1],
        "Hypercalcaemia": [1, 2, 2, 1, 0],
        "Oedema peripheral": [1, 2, 2, 0, 1],
        "Pain in extremity": [0, 2, 2, 1, 1],
        "Pyrexia": [2, 2, 1, 0, 1],
    }
    for name, v in s2.items():
        for idx, n in zip([0, 1, 2, 4, 5], v):
            t = [
                e["stats"][idx]["numAffected"]
                for k in ("seriousEvents", "otherEvents")
                for e in a[k]
                if e["term"] == name
            ]
            assert max(t) <= n <= sum(t), (name, idx, n, t)


def pair(mean, sd):
    delta = sd / math.sqrt(2)
    return math.sqrt(mean**2 - delta**2), 100 * math.sqrt(
        math.expm1(math.log((mean + delta) / (mean - delta)) ** 2 / 2)
    )


for mean, sd, gm, cv in [
    (1035.4, 173.20, 1028.1, 16.9),
    (2816.3, 727.94, 2768.9, 26.6),
    (187.5, 78.49, 179.1, 45.2),
]:
    assert tuple(round(v, 1) for v in pair(mean, sd)) == (gm, cv)
assert pair(1035.45, 173.195)[0] < 1035
checks = list(csv.DictReader((here / "checks.csv").open()))
assert all(r["report"] == "CTG:NCT02404441" and r["root"] for r in checks)
assert len({r["id"] for r in checks}) == len(checks) > 0
assert {r["area"] for r in csv.DictReader((here / "coverage.csv").open())} == {
    "text",
    "tables",
    "figures",
    "supplements",
    "linked sources",
    "results",
}
if __name__ == "__main__" and len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    for k, v in json.loads((here / "sources.json").read_text())["items"].items():
        data = (raw / k).read_bytes()
        assert (
            len(data) == v["bytes"] and hashlib.sha256(data).hexdigest() == v["sha256"]
        )
    audit(raw)
