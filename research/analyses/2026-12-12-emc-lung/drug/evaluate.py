"""Replay using Python, pandas and numpy. Add --xlsx to cross-check the separate GEO workbook with openpyxl."""

from pathlib import Path
import os, tempfile, gzip, hashlib, io, re, sys, urllib.request
import numpy as np
import pandas as pd

here = Path(__file__).resolve().parent
base = here.parent
scratch = tempfile.TemporaryDirectory()
cache = Path(os.environ.get("GEO_CACHE", scratch.name))


def source(name, path, digest):
    f = cache / name
    if not f.exists():
        with urllib.request.urlopen(
            "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE156nnn/GSE156344/" + path,
            timeout=180,
        ) as r:
            payload = r.read()
        if hashlib.sha256(payload).hexdigest() != digest:
            raise ValueError("Source changed or partial")
        f.write_bytes(payload)
    assert hashlib.sha256(f.read_bytes()).hexdigest() == digest
    return f


def save(df, name):
    text = df.to_csv(index=False, float_format="%.10g", lineterminator="\n")
    if "--write" in sys.argv:
        (here / name).write_text(text)
    elif (here / name).read_text() != text:
        raise ValueError("Replay differs from " + name)


panels = {}
for prefix, label in [
    ("figure_", "Figure2C"),
    ("", "broad"),
    ("angiogenesis_", "vascular"),
    ("prpd_", "PR_PD"),
]:
    inp = (
        pd.read_csv(base / "inputs" / (prefix + "signs.csv"))
        .set_index("gene")
        .direction
    )
    assert inp.index.is_unique
    panels[label] = inp
    if label == "broad":
        ann = pd.read_csv(base / "results/mapping.csv").set_index("symbol")
        assert inp.to_dict() == ann.fold_sign.to_dict()
        panels["broad_no_lung"] = inp[
            ~inp.index.isin(ann.index[ann.peak_tissue == "Lung"])
        ]
targets = set().union(*(s.index for s in panels.values()))
soft = source(
    "soft",
    "soft/GSE156344_family.soft.gz",
    "bd6bcd4bbc288ba1c8e64f80b2e9d7afec831492769c75a6dc0abc042c335e97",
)
s = gzip.open(soft, "rt").read()
platform = s.split("!platform_table_begin\n")[1].split("!platform_table_end")[0]
probes = pd.read_csv(
    io.StringIO(platform),
    sep="\t",
    usecols=["ID", "GENE_SYMBOL", "CONTROL_TYPE"],
    dtype=str,
    keep_default_na=False,
)
assert probes.ID.is_unique
all_probes = probes[
    probes.CONTROL_TYPE.str.upper().eq("FALSE") & probes.GENE_SYMBOL.ne("")
].set_index("ID")
full = {}
other = {}
sensitive = []
probes = probes[
    probes.CONTROL_TYPE.str.upper().eq("FALSE") & probes.GENE_SYMBOL.isin(targets)
].set_index("ID")
patients = []
series = {}
cells = []
for raw in s.split("^SAMPLE = ")[1:]:

    def field(f):
        return re.search("!Sample_" + f + " = (.*)", raw)[1].strip()

    title = field("title")
    vals = raw.split("!sample_table_begin\n")[1].split("!sample_table_end")[0]
    df = pd.read_csv(io.StringIO(vals), sep="\t", index_col="ID_REF")
    assert df.index.is_unique and field("platform_id") == "GPL21185"
    if "Sarcoma Cell Sample" in title:
        key = title.split(":")[0]
        label = field("source_name_ch1")
        assert label in {"Cell line, Sensitive", "Cell line, Resistant"}
        other[key] = df.VALUE.reindex(probes.index)
        sensitive.append(label == "Cell line, Sensitive")
        cells.append(title)
        continue
    assert "Sarcoma Tissue Sample" in title and field("platform_id") == "GPL21185"
    code = title.split(":")[0]
    response = code.split("-")[0]
    assert (
        field("source_name_ch1")
        == {"R": "FFPE, Responder", "NR": "FFPE, Non-Responder"}[response]
    )
    slide = re.search(r"US80703200_(\d+)_S01", field("supplementary_file"))[1]
    patients.append(
        [
            code,
            raw.splitlines()[0],
            response,
            field("characteristics_ch1").split(": ")[1],
            slide,
        ]
    )
    assert "#VALUE = Normalized signal intensity" in raw
    full[code] = df.VALUE.reindex(all_probes.index)
    series[code] = df.VALUE.reindex(probes.index)
M = pd.DataFrame(
    patients, columns=["code", "GSM", "label", "histology", "file_slide_id"]
).set_index("code")
assert (
    len(cells) == 16
    and len(M) == 23
    and M.GSM.is_unique
    and M.index.is_unique
    and (M.label == "R").sum() == 13
)
P = pd.DataFrame(series).T
assert M.index.equals(P.index)
if "--xlsx" in sys.argv:
    import openpyxl

    f = source(
        "tissue.xlsx",
        "suppl/GSE156344_Processed_data_file.xlsx",
        "fab9c3fef37cc5078b5ebca39dc725e5fcf8f7f832f6c409bc59433252e51eef",
    )
    ws = openpyxl.load_workbook(f, read_only=True, data_only=True)["F58341"]
    it = ws.values
    codes = [k.split(".")[0] for k in next(it)[8:31]]
    assert sorted(codes) == sorted(M.index)
    check = {}
    mismatch = []
    for row in it:
        if row[2] in P.columns:
            assert row[2] not in check
            check[row[2]] = row[8:31]
            if row[1] != probes.at[row[2], "GENE_SYMBOL"]:
                mismatch.append((row[2], row[1], probes.at[row[2], "GENE_SYMBOL"]))
    B = pd.DataFrame(check, index=codes).astype(float)
    assert set(P.columns) == set(B.columns)
    print("Workbook symbol differences", len(mismatch), mismatch[:12])
    print(
        "Workbook value discrepancy max",
        np.nanmax(np.abs(B.loc[P.index, P.columns].values - P.values)),
    )
    assert not mismatch
    assert np.allclose(
        B.loc[P.index, P.columns].values, P.values, equal_nan=True, atol=5e-7, rtol=0
    )
    Y = (
        B.loc[P.index, P.columns]
        .dropna(axis=1)
        .T.groupby(probes.GENE_SYMBOL)
        .median()
        .T
    )
probes["missing_values"] = P.isna().sum()
save(probes.reset_index(), "probes.csv")
complete = P.dropna(axis=1)
X = complete.T.groupby(probes.GENE_SYMBOL).median().T
assert np.isfinite(X.values).all()


def score(values, d):
    rank = values.rank(method="average", pct=True)
    pos = d.index[d > 0]
    neg = d.index[d < 0]
    return rank[pos].mean(axis=1) - (rank[neg].mean(axis=1) if len(neg) else 0)


def compare(u):
    a = u[M.label.loc[u.index] == "R"]
    b = u[M.label.loc[u.index] == "NR"]
    dif = np.round(a.values[:, None] - b.values, 12)
    w = int((dif > 0).sum())
    t = int((dif == 0).sum())
    return [len(a), len(b), w, t, dif.size, (w + 0.5 * t) / dif.size]


results = []
mapped = []
stats = []
shared = []
scores = M.copy()
technical = []
additional = []
for panel, d in panels.items():
    use = d[d.index.isin(X.columns)]
    for k in d.index:
        mapped.append(
            [panel, k, d[k], int((probes.GENE_SYMBOL == k).sum()), k in X.columns]
        )
    u = score(X, use)
    if "--xlsx" in sys.argv:
        w = score(Y, use)
        print(
            panel,
            "XLSX score difference",
            float((u - w).abs().max()),
            "XLSX pair fraction",
            compare(w)[-1],
        )
        assert compare(w) == compare(u)
    for slide, ids in M.groupby("file_slide_id"):
        assert ids.label.nunique() == 2
        technical.append([panel, slide] + compare(u.loc[ids.index]))
        additional.append(
            [panel, "omit_slide", slide] + compare(score(X.drop(ids.index), use))
        )
    additional.append(
        [panel, "omit_histology_discrepancy", "NR-05"]
        + compare(score(X.drop("NR-05"), use))
    )
    for ht, g in M.groupby("histology"):
        additional.append(
            [panel, "omit_histology", ht] + compare(score(X.drop(g.index), use))
        )
    results.append(
        [panel, len(d), len(use), int((use > 0).sum()), int((use < 0).sum())]
        + compare(u)
    )
    scores[panel] = u
    for ht, g in M.groupby("histology"):
        if g.label.nunique() == 2:
            shared.append([panel, ht] + compare(u.loc[g.index]))
    if panel == "Figure2C":
        for code in M.index:
            stats.append(["sample", code] + compare(score(X.drop(code), use)))
        for gene in use.index:
            stats.append(["gene", gene] + compare(score(X, use.drop(gene))))
cols = ["R", "NR", "R_higher", "ties", "pairs", "fraction"]
save(
    pd.DataFrame(
        mapped, columns=["panel", "gene", "direction", "platform_probes", "scored"]
    ),
    "mapping.csv",
)
save(scores.reset_index(), "cases.csv")
summary = pd.DataFrame(
    results, columns=["panel", "requested", "scored", "positive", "negative"] + cols
)
save(summary, "summary.csv")
save(pd.DataFrame(technical, columns=["panel", "file_slide_id"] + cols), "slide.csv")
save(
    pd.DataFrame(additional, columns=["panel", "sensitivity", "omitted"] + cols),
    "exploratory.csv",
)
save(pd.DataFrame(stats, columns=["drop_type", "drop_id"] + cols), "deletions.csv")
save(pd.DataFrame(shared, columns=["panel", "histology"] + cols), "shared.csv")
print(summary.to_string(index=False))

if "--challenge" in sys.argv:
    from stress import challenge

    tumors = (
        pd.DataFrame(full).T.dropna(axis=1).T.groupby(all_probes.GENE_SYMBOL).median().T
    )
    lines = (
        pd.DataFrame(other).T.dropna(axis=1).T.groupby(probes.GENE_SYMBOL).median().T
    )
    assert len(lines) == len(cells) == len(sensitive)
    pd.testing.assert_frame_equal(tumors.loc[:, X.columns], X)
    challenge(tumors, M, panels, scores, lines, np.array(sensitive), save)

if "--raw" in sys.argv:
    from quality import check_quality

    check_quality(s, cache, M, probes, P, panels, scores, score, compare, save)
