"""Prespecified exploratory IMmotion150 rank comparisons, without pooling treatment arms."""
import argparse
import hashlib
import itertools
import shutil
import tempfile
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = ("https://media.githubusercontent.com/media/cBioPortal/datahub/"
        "1da5c747e4fdb6125e46410e61842a786e134833/public/rcc_iatlas_immotion150_2018/")
SHA = {
    "data_mrna_seq_tpm.txt": "8e35d15c1a37dfdd9789f900cc17075af0e8793bcb7456d7be78a63fb93c32ce",
    "data_clinical_patient.txt": "99ea748020f333096f82ebd8c2f21daeaf3d184055ab1202fc1233061bfd19d2",
    "data_clinical_sample.txt": "12a4e693fb085c721f1710236b42535261b7ae2396c73f634daf884d2fb32810",
}
ARM = {("Atezolizumab", ""): "atezo", ("Atezolizumab", "Bevacizumab"): "atezo_bev",
       ("None", "Sunitinib"): "sunitinib"}
RANDOMIZED = {"atezo": 103, "atezo_bev": 101, "sunitinib": 101}
RESP = {"Complete Response": 1, "Partial Response": 1, "Stable Disease": 0,
        "Progressive Disease": 0, "NA": np.nan}
DRAWS = 2000


def download(cache):
    for name, digest in SHA.items():
        f = cache / name
        if not f.exists():
            with urllib.request.urlopen(ROOT + name, timeout=150) as r, f.open("wb") as out:
                shutil.copyfileobj(r, out)
        with f.open("rb") as raw:
            if hashlib.file_digest(raw, "sha256").hexdigest() != digest:
                raise ValueError(f"Corrupt or changed input {f}")


def clinical(cache):
    p, s = [pd.read_csv(cache / f"data_clinical_{t}.txt", sep="\t", skiprows=4,
                        keep_default_na=False) for t in ["patient", "sample"]]
    x = p.merge(s, how="outer", on="PATIENT_ID", validate="one_to_one", indicator=True)
    assert x._merge.eq("both").all() and x.SAMPLE_TREATMENT.eq("Pre").all()
    assert len(x) == 263 and x.SAMPLE_ID.is_unique and set(x.RESPONSE) == set(RESP)
    x["arm"] = [ARM[a] for a in zip(x.ICI_RX, x.NON_ICI_RX)]
    x["event"] = x.PFS_STATUS.map({"0:Not_Progressed": 0, "1:Progressed": 1})
    x["resp"] = x.RESPONSE.map(RESP)
    assert x.resp.equals(x.RESPONDER.map({"TRUE": 1, "FALSE": 0, "NA": np.nan}))
    assert x.event.notna().all() and (x.PFS_MONTHS > 0).all()
    return x.set_index("SAMPLE_ID").sort_index()


def get_scores(pilot, cache, cohort):
    def signed(prefix):
        f = pd.read_csv(pilot / "inputs" / (prefix + "signs.csv"))
        return f.set_index("gene", verify_integrity=True).direction
    broad, fig, vascular = [signed(i) for i in ("", "figure_", "angiogenesis_")]
    gtex = pd.read_csv(pilot / "results/mapping.csv").set_index("symbol")
    keep = gtex.ens.notna() & ~gtex.peak_tissue.eq("Lung")
    renal = pd.Series(1, index=["VEGFA", "KDR", "ESM1", "PECAM1", "ANGPTL4", "CD34"])
    panels = {"broad": broad, "figure": fig, "no_lung": broad[broad.index.isin(gtex[keep].index)],
              "vascular": vascular, "renal_control": renal,
              "figure_no_overlap": fig.drop(renal.index, errors="ignore")}
    genes = set().union(*(s.index for s in panels.values()))
    rows = []
    with (cache / "data_mrna_seq_tpm.txt").open() as fh:
        names = next(fh).rstrip("\n").split("\t")[1:]
        assert len(names) == len(cohort) and set(names) == set(cohort.index)
        for line in fh:
            gene, tail = line.rstrip("\n").split("\t", 1)
            if gene in genes:
                rows.append([gene, *tail.split("\t")])
    mat = pd.DataFrame(rows, columns=["gene", *names]).set_index("gene")
    mat = mat[~mat.index.duplicated(False)].T.astype(float).loc[cohort.index]
    mat = mat.loc[:, np.isfinite(mat).all()]
    ranks = mat.rank(method="average", pct=True)
    records, scores = [], {}
    for name, signs in panels.items():
        mapped = signs[signs.index.isin(mat.columns)]
        pos, neg = mapped[mapped == 1].index, mapped[mapped == -1].index
        z = ranks[pos].mean(axis=1) - (ranks[neg].mean(axis=1) if len(neg) else 0)
        scores[name] = z.round(12)
        records.append([name, len(signs), len(pos), len(neg), int((mat[mapped.index].nunique() == 1).sum()),
                        " ".join(signs.index.difference(mapped.index))])
    return pd.DataFrame(scores), pd.DataFrame(records,
        columns=["panel", "listed", "positive", "negative", "constant", "not_mapped"])


def comparisons(a, b):
    return (a > b).astype(float) + 0.5 * (a == b)


def assignment_range(r, score):
    """Extreme responses consistent with known labels, allowing every missing value to vary."""
    missing = np.isnan(r)
    vals = []
    for fill in itertools.product((0, 1), repeat=int(sum(missing))):
        lab = r.copy()
        lab[missing] = fill
        vals.append(comparisons(score[lab == 1, None], score[lab == 0]).mean())
    return min(vals), max(vals)


def fraction(pairs, credit, weights):
    # Weight fixed pairs by the product of the participants’ bootstrap multiplicities.
    i, j = np.where(pairs)
    if len(i) == 0:
        raise ValueError("No comparable pairs")
    amount = credit[i, j]
    w = weights[:, i] * weights[:, j]
    boot = w @ amount / w.sum(axis=1)
    assert np.isfinite(boot).all()
    return len(i), amount.mean(), boot


def evaluate(cohort, scores):
    rng = np.random.default_rng(1502026)
    rows, flow, contrast, versus = [], [], [], []
    estimates, boot = {}, {}
    for arm, randomized in RANDOMIZED.items():
        x = cohort[cohort.arm == arm]
        r = x.resp.to_numpy()
        time, event = x.PFS_MONTHS.to_numpy(), x.event.to_numpy()
        flow.append([arm, randomized, len(x), sum(r == 1), sum(r == 0), sum(np.isnan(r)), sum(event)])
        masks = {"response": (r[:, None] == 1) & (r == 0),
                 "pfs": (time[:, None] > time) & (event == 1)}
        weights = rng.multinomial(len(x), np.ones(len(x)) / len(x), size=DRAWS)
        paired = {}
        for label in scores:
            s = scores.loc[x.index, label].to_numpy()
            credit = comparisons(s[:, None], s)
            for outcome, mask in masks.items():
                pairs, est, draws = fraction(mask, credit, weights)
                low, high = np.percentile(draws, [2.5, 97.5])
                extra = assignment_range(r, s) if outcome == "response" else [None, None]
                rows.append([label, arm, outcome, pairs, est, low, high, *extra])
                paired[label, outcome] = (est, draws)
                key = label, outcome
                if arm == "atezo":
                    estimates[key], boot[key] = est, draws
                else:
                    delta = draws - boot[key]
                    contrast.append([label, arm, outcome, est - estimates[key],
                                     *np.percentile(delta, [2.5, 97.5])])
        for (label, outcome), (est, draws) in paired.items():
            if label != "renal_control":
                std, ref_draws = paired["renal_control", outcome]
                versus.append([label, arm, outcome, est - std,
                               *np.percentile(draws - ref_draws, [2.5, 97.5])])
    return {
        "renal_benchmark": pd.DataFrame(versus, columns=["panel", "arm", "outcome", "minus_renal", "boot025", "boot975"]),
        "flow": pd.DataFrame(flow, columns=["arm", "randomized", "with_rna", "responded", "no_response", "unknown", "pfs_events"]),
        "arms": pd.DataFrame(rows, columns=["panel", "arm", "outcome", "comparable_pairs", "higher_fraction", "boot025", "boot975", "missing_min", "missing_max"]),
        "contrasts": pd.DataFrame(contrast, columns=["panel", "arm", "outcome", "minus_atezo", "boot025", "boot975"])
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--pilot", type=Path, default=HERE.parent.parent / "2026-12-12-emc-lung")
    parser.add_argument("--cache", type=Path, help="Existing directory for the original three data files")
    parser.add_argument("--write", type=Path, help="Optional directory for regenerated tables")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        cache = args.cache or Path(tmp)
        download(cache)
        x = clinical(cache)
        scores, coverage = get_scores(args.pilot, cache, x)
        tables = evaluate(x, scores)
        tables["coverage"] = coverage
    for name, frame in tables.items():
        f = (args.write or HERE) / f"{name}.csv"
        data = frame.to_csv(index=False, float_format="%.6f", lineterminator="\n")
        if args.write:
            f.write_text(data, encoding="utf-8")
        elif f.read_text(encoding="utf-8") != data:
            raise ValueError(f"Unexpected values in {f}")
        print(name, len(frame), "rows", "written" if args.write else "verified")
