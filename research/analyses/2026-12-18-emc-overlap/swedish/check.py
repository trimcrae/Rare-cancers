"""Use python check.py [../raw]. Raw replay needs openpyxl, numpy and scipy."""

import csv
import hashlib
import io
import json
import sys
import zipfile
from collections import Counter
from pathlib import Path

p = Path(__file__).resolve().parent


def read(name):
    with (p / name).open() as f:
        return list(csv.DictReader(f))


ch = read("checks.csv")
cv = read("coverage.csv")
sources = json.loads((p / "sources.json").read_text())
items = sources["items"]
assert (
    list(sources["identifiers"])
    == [(p / "plan.txt").read_text().splitlines()[-1]]
    == ["41661217"]
)
assert len(ch) == 31 and len(cv) == 7 and len(items) == 44
for i, r in enumerate(ch, 1):
    assert (
        r["id"] == r["root"] == f"sw28-{i:02}"
        and r["report"] == "pmid:41661217"
        and all(r.values())
    )
    assert (r["stream"] == "mixed_context") == (i >= 26)
assert {r["area"] for r in cv if r["record"] == "PMID:41661217"} == {
    "text",
    "tables",
    "results",
    "figures",
    "supplements",
    "linked sources",
}
assert sum("NFUD" in r["reported"] for r in ch) == 4
assert 7 + 3 + 1 + 1 + 1 == 13 and 319 + 111 == 430 and 370 + 160 != 531
for k, v in items.items():
    assert (
        len(v["sha256"]) == 64
        and v["status"] == 200
        and v["url"].startswith("https://")
    )
    if len(sys.argv) > 1:
        d = Path(sys.argv[1])
        blob = (d / k).read_bytes()
        assert (
            len(blob) == v["bytes"] and hashlib.sha256(blob).hexdigest() == v["sha256"]
        ), k
if len(sys.argv) > 1:
    import numpy as np
    from openpyxl import load_workbook
    from scipy.stats import chi2

    def sheet(i):
        path = next(d.glob(f"ccr-25*ts{i}.xlsx"))
        if i < 3:
            assert (
                hashlib.md5(path.read_bytes()).hexdigest()
                == json.loads((d / f"f{i}").read_text())["files"][0]["computed_md5"]
            )
        return list(load_workbook(path, read_only=True, data_only=True).active.values)[
            2:
        ]

    a, b, c, f, h = map(sheet, range(1, 6))

    def key(r):
        return r[0].split("_")[0]

    label = "Extraskeletal myxoid chondrosarcoma"
    keys = {key(r) for r in a[:704]}
    case = {key(r): r for r in a[:704] if label in r}
    assert len(keys) == 704 and len(case) == 13
    assert all(
        r[2] == None and r[10] == "NA" and r[13:15] == ("Yes", "Yes") and r[22] >= 5
        for r in case.values()
    )
    assert len(b) == 2646 and {key(r) for r in b} - keys == {"4714-22", "3653-04"}
    dual = [r for r in b if r[1] == label]
    assert len(dual) == 21 and {key(r) for r in dual} == set(case) | {"4714-22"}
    assert len({key(r) for r in c[:206]}) == 203
    kept = [r for r in c if r[1] == label]
    assert len(kept) == 12 and set(case) - {key(r) for r in kept} == {"3371-22"}
    assert all(any(z[:8] == r[:8] for z in dual) for r in kept)
    assert Counter(r[2] for r in kept) == {
        "EWSR1": 7,
        "TAF15": 2,
        "HSPA8": 1,
        "TCF12": 1,
        "FUS": 1,
    }
    assert f[55][1:3] == (13, 13)
    assert sum(r[1] == r[2] for r in h[:190]) == 93
    test = [r for r in h[:190] if label in r]
    assert [r[3] for r in test] == [0.37, 0.492, 0.35, 0.544] and all(
        r[3] == r[12] == max(r[4:]) for r in test
    )
    z = zipfile.ZipFile(d / "archive")

    def rows(name, delimiter="\t"):
        t = io.TextIOWrapper(
            z.open(next(i for i in z.namelist() if i.endswith("/source_data/" + name)))
        )
        return csv.reader(t, delimiter=delimiter)

    def data(name):
        return list(rows(name))[1:]

    m = {r[0]: r for r in data("meta_data.txt")}
    assert set(m) == keys
    g = {key(r): float(r[1]) for r in data("GSVA_CINSARC.txt")}
    assert set(g) == keys
    for i, (k, r) in enumerate(case.items(), 1):
        assert k in ch[i]["reported"] and str(r[11]) in ch[i]["reported"]
        assert (
            abs(g[k] - r[20]) < 1e-9
            and -17.89 < float(m[k][4]) < -15.20
            and -23.64 < float(m[k][5]) < -20.26
        )
    assert [m[k][9] for k in case] == [
        "42",
        "62",
        "48",
        "NA",
        "58",
        "NA",
        "28",
        "NA",
        "5",
        "120",
        "0",
        "NA",
        "15",
    ]
    assert {k for k in case if m[k][10] == "1"} == {"4840-13", "5149-18", "536-00"}
    assert sum(g[k] < -0.3 for k in case) == 11
    genes = {r[0] for r in data("CINSARC_67_genes.txt")}
    t = rows("tpm_matrix.tsv")
    names = next(t)[1:]
    v = np.array([r[1:] for r in t if r[0] in genes], float)
    assert v.shape == (67, 704)
    for k in case:
        assert abs(np.log2(v[:, names.index(k)] + 0.01).mean() - case[k][19]) < 1e-8
    sil = {k: float(v) for k, v in data("Silhouette_per_diagnosis.tsv")}
    assert set(sorted(case, key=sil.get)[:4]) == {key(r) for r in test}
    t = rows("TmV_25_Ano.csv", ",")
    next(t)
    r = list(t)
    x = np.array([a[2:] for a in r], float)
    y = np.array([a[1].split(" Class")[0] for a in r])
    assert x.shape == (704, 4779)
    for i, row in enumerate(r):
        if row[0] in case:
            dist = np.linalg.norm(x - x[i], axis=1)
            within = sum(dist[y == y[i]]) / 12
            nearest = min(np.mean(dist[y == k]) for k in set(y) if k != y[i])
            assert abs((nearest - within) / nearest - sil[row[0]]) < 1e-9
    cohort = [r for r in m.values() if r[7] != "Benign" and "NA" not in r[9:11]]
    complete = [r for r in cohort if r[8] != "NA"]
    assert (
        len(cohort) == 455
        and len(complete) == 430
        and sum(int(r[10]) for r in complete) == 131
    )
    assert sum(r[0] in case for r in complete) == 7
    co = [
        (float(r[9]), int(r[10]), int(g[r[0]] >= -0.3) + int(g[r[0]] >= 0.3))
        for r in cohort
    ]
    for a, b, target in [
        (0, 1, 0.00096437348),
        (0, 2, 2.2360385e-9),
        (1, 2, 0.07278906),
    ]:
        u = v = 0
        for t in sorted({r[0] for r in co}):
            l, h = [sum(i >= t and k == q for i, j, k in co) for q in (a, b)]
            d1, e = [sum(i == t and k == q and j for i, j, k in co) for q in (a, b)]
            n = l + h
            if n > 1:
                u += d1 - l * (d1 + e) / n
                v += l * h * (d1 + e) * (n - d1 - e) / n**2 / (n - 1)
        assert abs(chi2.sf(u * u / v, 1) / target - 1) < 1e-6
print(len(ch), len(cv), len(items))
