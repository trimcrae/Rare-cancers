"""Verify the reporting packet and, optionally, the archived descriptive numbers offline."""

import csv
import gzip
import hashlib
import io
import json
import re
import sys
import zipfile
from collections import Counter
from pathlib import Path
from statistics import mean

here = Path(__file__).resolve().parent
report = "10.21203/rs.3.rs-10959636/v1"


def rows(p):
    with (here / p).open() as f:
        return list(csv.DictReader(f))


sha = lambda b: hashlib.sha256(b).hexdigest()
if len(sys.argv) == 1:
    checks = rows("checks.csv")
    assert len({r["id"] for r in checks}) == len(checks)
    assert {r["report"] for r in checks} == {report}
    assert {r["area"] for r in rows("coverage.csv")} == set(
        ["text", "tables", "figures", "supplements", "results"] + ["linked sources"]
    )
    assert len(json.loads((here / "sources.json").read_text())["items"]) >= 4
    assert abs(mean([99 / 126, 113 / 117, 151 / 162]) - 0.89454) < 5e-6
    assert abs(mean([2 / 3, 14 / 15, 5 / 6]) - 0.81111) < 5e-6
    print(
        "Receipt index and summary arithmetic checked. Supply raw path for source verification."
    )
    sys.exit()
import numpy as np
import openpyxl

root = Path(sys.argv[1])
for f, v in json.loads((here / "sources.json").read_text())["items"].items():
    assert sha((root / f).read_bytes()) == v["sha256"]
z = zipfile.ZipFile(root / "archive.zip")


def get(p, z=z):
    return z.read(next(f for f in z.namelist() if f.endswith(p)))


def j(p):
    return json.loads(get(p))


def tab(p):
    return list(csv.DictReader(io.StringIO(get(p).decode())))


def zip2(p):
    return zipfile.ZipFile(io.BytesIO(get(p)))


for f in j("FILES-SHA256.json")["files"]:
    assert sha(z.read(f["path"])) == f["sha256"]
b = zip2("source-provenance.zip")


def sheet(n):
    return list(
        openpyxl.load_workbook(
            io.BytesIO(get(f"suppts{n}.xlsx", b)), read_only=True
        ).active.values
    )


s = sheet(1)[2:706]
assert sheet(3)[70][21] == 15434
m = j("metadata-manifest.json")
years = {
    r["lab_no"]: r["sequencing_year"]
    for r in csv.DictReader(
        io.StringIO(get("meta_data.txt", b).decode()), delimiter="\t"
    )
}
E = "Extraskeletal myxoid chondrosarcoma"
P = m["primary_histologies"]
panel = m["panel"] + ["CHRNA6"]
orig, rev = {}, {}
for r, k in zip(s, m["samples"], strict=True):
    i = r[0].split("_")[0]
    assert (i, r[1], r[2] or "", r[12] or "", years[i]) == tuple(
        k[a]
        for a in [
            "sample_id",
            "diagnosis",
            "revised_diagnosis",
            "specimen_exception",
            "sequencing_year",
        ]
    ), i
    if r[1] == E:
        assert r[10] == r[18] == "NA" and r[13] == "Yes"
        if r[21] or r[12]:
            print(i, r[21], r[12])
    if not r[12] and not (r[1] == E and r[21]):
        orig[i], rev[i] = r[1], r[2] or r[1]
print(
    [
        (h, sum(x == h for x in orig.values()))
        for h in [E]
        + P
        + m["context_histologies"]
        + ["Desmoid", "Solitary fibrous tumor"]
    ]
)
v = j("selected-values.json")
t = gzip.decompress(get("tpm_matrix.tsv.gz"))
assert sha(t) == m["source_files"]["source_data/tpm_matrix.tsv"]["sha256"]
head, *lines = t.splitlines()
ids = head.decode().split("\t")[1:]
assert len(lines) == 19116 and len(set(ids)) == 704 and set(ids) == set(years)
seen = []
for line in lines:
    g, vals = line.split(b"\t", 1)
    if g.decode() in v:
        seen.append(g.decode())
        assert dict(zip(ids, map(float, vals.split()), strict=True)) == v[g.decode()]
assert sorted(seen) == sorted(panel)
probes = dict(
    zip(
        [
            "7984743",
            "8009526",
            "8074856",
            "8056257",
            "7949588",
            "7990545",
            "7992071",
            "8175871",
            "8175234",
            "8049123",
            "8151795",
            "8150550",
        ],
        panel,
    )
)
ann = get("GPL6244-original-annotation.tsv", zip2("original-source-recovery.zip"))
for line in ann.splitlines():
    p = line.split(b"\t", 1)[0].decode()
    if p in probes:
        assert {
            f.split(" // ")[1] for f in line.decode().split("\t")[9].split(" /// ")
        } == {probes[p]}
a = j("array-values.json")
ar = {}
n = 0
for line in gzip.decompress(get("GSE24369.soft.gz")).splitlines():
    if line.startswith(b"^SAMPLE = "):
        i = line.decode().split()[-1]
    if line.startswith(b"!Sample_title = "):
        ar[i] = (
            line.decode()
            .split(" = ")[1]
            .rsplit(" ", 1)[0]
            .replace("Desmoid fibromatosis", "Desmoid")
        )
    p = line[:7].decode(errors="ignore")
    if i in ar and p in probes and line[7:8] == b"\t":
        assert a[probes[p]][i] == float(line.split()[1])
        n += 1
assert n == 504
print(Counter(ar.values()))


def close(x, y):
    if x is None or y is None:
        assert x == y
    else:
        assert abs(float(x) - float(y)) < 1e-10, (x, y)


def score(values, X, Y):
    if X and Y:
        return sum(
            (values[x] > values[y]) + 0.5 * (values[x] == values[y])
            for x in X
            for y in Y
        ) / (len(X) * len(Y))


def group(d, h, omit=""):
    return [i for i in d if d[i] == h and i != omit and years.get(i) != omit]


def verify(block, roster=orig, omit=""):
    X = group(roster, E, omit)
    for h, t in block["histologies"].items():
        Y = group(roster, h, omit)
        close(score(v[g], X, Y), t["marginal"])
        placements = {
            x: score(v[g], [x], [y for y in Y if years[x] == years[y]]) for x in X
        }
        supported = [p for p in placements.values() if p != None]
        close(mean(supported) if supported else None, t["matched"])
        assert [len(X), len(Y), len(supported)] == [
            t[k] for k in ("n_emc", "n_comparator", "matched_emc")
        ]
        for c in t["cells"]:
            U, V = ([i for i in L if years[i] == c["year"]] for L in (X, Y))
            assert (len(U), len(V), len(U) * len(V), 1 in [len(U), len(V)]) == (
                c["n_emc"],
                c["n_comparator"],
                c["pairs"],
                c["singleton"],
            )
            close(score(v[g], U, V), c["A"])
            close(len(U) / len(supported) if U and V else 0, c["weight"])
        for p in t.get("placements", []):
            i = p["sample_id"]
            close(p["marginal_placement"], score(v[g], [i], Y))
            close(p["matched_placement"], placements[i])
    if block.get("summary"):
        for key, x in block["summary"].items():
            vals = [d[key] for d in block["histologies"].values()]
            close(mean(vals) if None not in vals else None, x)


rng = np.random.default_rng(20260906)


def bootstrap(N, rng):
    groups = {}
    for i, h in orig.items():
        if h in [E] + P:
            groups.setdefault((h, years[i]), []).append(i)
    draws = {key: [] for key in groups}
    for _ in range(N):
        for key, L in groups.items():
            draws[key].append(rng.integers(len(L), size=len(L)))
    values = {
        key: np.array([v[g][i] for i in groups[key]])[draws[key]] for key in groups
    }

    def sim(X, Y):
        d = X[:, :, None] - Y[:, None, :]
        return ((d > 0) + 0.5 * (d == 0)).mean(axis=(1, 2))

    def pool(h):
        return np.hstack([x for (label, y), x in values.items() if label == h])

    scores = {}
    for h in P:
        M = [
            (x, values[h, y])
            for (l, y), x in values.items()
            if l == E and (h, y) in values
        ]
        scores[h] = np.stack(
            [
                sim(pool(E), pool(h)),
                np.average(
                    [sim(x, y) for x, y in M],
                    axis=0,
                    weights=[x.shape[1] for x, y in M],
                ),
            ]
        )
    scores["summary"] = np.mean(list(scores.values()), axis=0)
    return {h: np.percentile(x, [2.5, 97.5], axis=1).T for h, x in scores.items()}


for row in tab("all12-gene-effects.csv"):
    g = row["gene"]
    q = j("/results/" + g + ".json")
    verify(q["primary"])
    verify(q["context"])
    verify(q["revised_diagnosis_sensitivity"], rev)
    for k, x in q["primary"]["summary"].items():
        close(row["Hof_" + k + "_A"], x)
    for h, ci in bootstrap(2000, rng).items():
        for k, x in zip(["marginal", "matched"], ci):
            assert np.allclose(
                x, q["bootstrap_pointwise_conditional_95"][h][k], rtol=0, atol=1e-10
            ), (g, h, k, x)
    if g == "CSPG4":
        print(bootstrap(5000, np.random.default_rng(125))["summary"])
    passing = q["primary"]["summary"]["marginal"] >= 0.7
    for r in tab("all-hofvander-contrasts.csv"):
        if r["gene"] != g:
            continue
        t = q[r["group"]]["histologies"][r["histology"]]
        for k in ["marginal", "matched"]:
            close(t[k], r[k + "_A"])
            if r["group"] == "primary":
                passing &= t[k] > 0.5
    for r in tab("all-primary-deletions.csv"):
        if r["gene"] != g:
            continue
        d = next(
            x
            for x in q["deletions"][r["deletion_type"]]
            if str(x["deleted"]) == r["deleted"]
        )
        verify(d, omit=r["deleted"])
        for k, x in d["summary"].items():
            close(x, r[k + "_A"])
            if r["deletion_type"] in ("emc", "histology"):
                passing &= x > 0.5
    if g != "CHRNA6":
        assert passing == (row["allocation_pass"] == "True") == (g == "CSPG4")
    for r in tab("all-shared-histology-replication.csv"):
        if r["gene"] != g:
            continue
        h = r["histology"]
        u = j("replication-results/" + g + ".json")["contrasts"][h]
        close(score(a[g], group(ar, E), group(ar, h)), r["array_A"])
        verify(u["hofvander"])
        for key in ("EMC", "comparator"):
            for d in u["array"]["deletions"][key]:
                close(
                    score(a[g], group(ar, E, d["deleted"]), group(ar, h, d["deleted"])),
                    d["A"],
                )
            for d in u["hofvander_deletions"][key]:
                verify(d, omit=d["deleted"])
    print(g, row["Hof_marginal_A"], row["Hof_matched_A"])
from collections import defaultdict
from statistics import median

hist = (
    gzip.decompress(get("normalized_peaks_cancer_and_normal.txt.gz"))
    .decode()
    .splitlines()
)
selected = get("selected-source-rows.tsv").decode().splitlines()
assert len(set(selected) & set(hist)) == 19
groups = {}
for r in csv.DictReader(selected, delimiter="\t"):
    units = defaultdict(list)
    for name in list(r)[7:]:
        units[name.split("_rep")[0]].append(float(r[name]))
    bins = defaultdict(list)
    for name, L in units.items():
        value = mean(L)
        if "_normal_" in name:
            _, stage, _, organ = name.lower().split("_")
            for key in [
                stage + ":" + organ,
                stage + ":pooled",
                "normal:adult_fetal_pooled",
            ]:
                bins[key].append(value)
        elif name.startswith("EMC_"):
            bins["EMC"].append(value)
        elif name.split("_")[0] in ("ESS", "EWS", "GIST", "LMS", "MLPS", "DDLPS", "SS"):
            bins["sarcoma:" + name.split("_")[0]].append(value)
            bins["sarcoma:pooled"].append(value)
    groups[r["peak"]] = bins
for r in csv.DictReader(io.StringIO(get("contrasts.tsv").decode()), delimiter="\t"):
    bins = groups[r["peak"]]
    a1, b1 = bins["EMC"], bins[r["stratum"]]
    close(median(a1) - median(b1), r["delta"])
    close(min(a1) - max(b1), r["minimum_emc_minus_maximum_comparator"])
import xml.etree.ElementTree as ET

hpa = zip2("original-source-packet.zip")
for r in tab("normal-context.csv"):
    gene = r["gene"]
    entry = ET.fromstring(get(gene + ".xml", hpa)).find("entry")
    assert entry.attrib["url"] == r["xml_versioned_url"]
    assert entry.attrib["version"] == r["xml_entry_version"] == "25"
    full = " ".join(
        (
            " ".join(entry.itertext())
            + " "
            + " ".join(y for x in entry.iter() for y in x.attrib.values())
        ).split()
    )
    for key in [
        "normal_IHC_summary",
        "ICC_IF_summary",
        "normal_IHC_reliability_description",
    ]:
        assert " ".join(r[key].split()) in full, (gene, key)
    data = json.loads(get(gene + ".json", hpa))
    for key in ["specificity", "distribution"]:
        assert r["rna_tissue_" + key] in str(data)
assert len(j("normal-IHC-cell-records.json")) == 1054
assert len(j("normal-RNA-source-records.json")) == 1092
for i, r in enumerate(j("prame-five-emc-factual-rows.json"), 128):
    assert r["C" + str(i)] == r["H" + str(i)] == "negative"
print("Archive checks passed")
svg = ET.fromstring(get("figure1.svg"))
numbers = [
    x.text
    for x in svg.iter()
    if x.tag.endswith("text") and re.fullmatch("[01]\\.\\d{2}", x.text or "")
]
effects = tab("all12-gene-effects.csv")
expected = [
    r[k]
    for r in effects
    for k in ["array_LGFMS_A", "Hof_LGFMS_A", "Hof_LGFMS_matched_A"]
]
expected += [
    r[k]
    for k in ["marginal_A", "matched_A"]
    for r in tab("all-hofvander-contrasts.csv")
    if r["group"] == "primary"
]
assert numbers == [f"{float(x):.2f}" for x in expected]
dots = [
    (float(x.get("x")), float(x.get("y")), x.get("style")[6:13])
    for x in ET.fromstring(get("figure2.svg")).iter()
    if x.tag.endswith("use") and x.get("style", "").startswith("fill:")
]
assert len(dots) == 71
color = dict(
    zip(
        sorted({years[i] for i in orig if orig[i] in [E] + P}),
        [x[2] for x in dots[54:62]],
    )
)
offset = 0
for label in [E] + P:
    values = sorted(
        [(color[years[i]], np.log2(1 + v["CSPG4"][i])) for i in group(orig, label)]
    )
    shown = sorted(
        [
            (c, (243.93178 - y) / 31.7128966 + 1)
            for x, y, c in dots[offset : offset + len(values)]
        ]
    )
    for (c, x), (d, y) in zip(values, shown):
        assert c == d and abs(x - y) < 1e-6
    offset += len(values)
refs = [0.811111111111] + [
    float(r["matched_A"])
    for r in tab("all-primary-deletions.csv")
    if r["gene"] == "CSPG4" and r["deletion_type"] == "year"
]
assert np.allclose([(x - 444.719056) / 269.324058 for x, y, c in dots[-9:]], refs)
print("Both figure sources passed")
workbook = list(
    openpyxl.load_workbook(root / "prame.xlsx", read_only=True).active.values
)
for n, r in enumerate(j("prame-five-emc-factual-rows.json"), 128):
    assert {
        chr(65 + i) + str(n): x for i, x in enumerate(workbook[n - 1]) if x is not None
    } == r
