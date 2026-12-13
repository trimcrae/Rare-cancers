"""Load the raw tissue arrays and aggregate noncontrol spots before any panel calculations."""

import gzip
import hashlib
import os
import tempfile
from pathlib import Path
from urllib.request import urlopen

import pandas as pd

HERE = Path(__file__).resolve().parent
BASE = Path(os.environ.get("EMC_DEC12", HERE / "../../2026-12-12-emc-lung"))
DRUG = BASE / "drug"
FLAGS = [
    "gIsSaturated",
    "gIsFeatNonUnifOL",
    "gIsBGNonUnifOL",
    "gIsFeatPopnOL",
    "gIsBGPopnOL",
    "IsManualFlag",
]
COLS = [
    "ControlType",
    "ProbeName",
    "gMedianSignal",
    "gProcessedSignal",
    "gBGMedianSignal",
    "gIsWellAboveBG",
]
METRICS = [
    "gNonCtrlNumWellAboveBG",
    "gNonCtrl50PrcntNetSig",
    "gGlobalBGInlierAve",
    "gNumFeatureNonUnifOL",
    "gMedPrcntCVProcSignal",
    "gNegCtrlAveNetSig",
    "gNegCtrlAveBGSubSig",
    "gNegCtrlSDevBGSubSig",
    "gCtrleQC50PrcntNetSig",
    "eQCOneColorSpikeDetectionLimit",
    "eQCOneColorLinFitRSQ",
]


def raw_file(cache, row):
    assert row.url.startswith("https://ftp.ncbi.nlm.nih.gov/geo/samples/GSM4729nnn/")
    path = cache / row.url.split("/")[-1]
    if not path.exists():
        with urlopen(row.url, timeout=180) as r:
            data = r.read()
        if hashlib.sha256(data).hexdigest() != row.sha256:
            raise ValueError("Source changed or incomplete")
        path.write_bytes(data)
    with path.open("rb") as f:
        assert hashlib.file_digest(f, "sha256").hexdigest() == row.sha256
    return path


def load():
    samples = pd.read_csv(DRUG / "cases.csv", index_col="code")
    sources = pd.read_csv(DRUG / "raw_sources.csv", index_col="code")
    probes = pd.read_csv(DRUG / "probes.csv", index_col="ID").GENE_SYMBOL
    assert len(samples) == 23 and samples.index.equals(sources.index)
    assert (
        samples.index.is_unique
        and samples.GSM.is_unique
        and samples.label.value_counts().to_dict() == {"R": 13, "NR": 10}
    )
    assert len(probes) == 488 and probes.index.is_unique
    signals, metadata = {}, {}
    with tempfile.TemporaryDirectory() as tmp:
        cache = Path(os.environ.get("GEO_CACHE", tmp))
        for code, row in sources.iterrows():
            assert (
                str(samples.at[code, "file_slide_id"]) in row.url
                and samples.at[code, "GSM"] in row.url
            )
            with gzip.open(raw_file(cache, row), "rt", encoding="latin1") as f:
                head = [next(f).rstrip().split("\t") for _ in range(9)]
                assert head[1][0] == "FEPARAMS" and head[5][0] == "STATS"
                scan = dict(zip(head[1], head[2]))
                stats = dict(zip(head[5], head[6]))
                d = pd.read_csv(f, sep="\t", usecols=COLS + FLAGS)
            assert scan["Grid_Name"] == "072363_D_F_20180928"
            assert d[COLS + FLAGS].notna().all().all()
            assert d[FLAGS + ["gIsWellAboveBG"]].isin([0, 1]).all().all()
            x = d.loc[d.ControlType.eq(0)].copy()
            x["flag"] = x[FLAGS].max(axis=1)
            x["clean"] = x.gProcessedSignal.where(x.flag.eq(0))
            med = x.groupby("ProbeName")[
                ["gMedianSignal", "gProcessedSignal", "clean"]
            ].median()
            med["detected"] = x.groupby("ProbeName").gIsWellAboveBG.mean().gt(0.5)
            assert probes.index.isin(med.index).all()
            signals[code] = med
            qc = {k: float(stats[k]) for k in METRICS}
            assert qc["gNonCtrlNumWellAboveBG"] == row.gNonCtrlNumWellAboveBG
            qc["scan_day"] = scan["Scan_Date"].split()[0]
            qc["noncontrol_spots"] = len(x)
            qc["noncontrol_probes"] = len(med)
            qc["flagged_fraction"] = x.flag.mean()
            for field in FLAGS:
                qc["fraction_" + field] = x[field].mean()
            qc["median_local_background"] = x.gBGMedianSignal.median()
            for label, mask in [
                ("negative", d.ControlType.eq(-1)),
                ("E1A", d.ProbeName.str.startswith("(+)E1A")),
                ("ERCC", d.ProbeName.str.startswith("ERCC")),
            ]:
                ctrl = d.loc[mask]
                assert len(ctrl) > 0 and not ctrl.ControlType.eq(0).any()
                qc[label + "_foreground"] = ctrl.gMedianSignal.median()
                qc[label + "_processed"] = ctrl.gProcessedSignal.median()
            metadata[code] = qc
    raw = pd.concat(signals, axis=1)
    assert not raw.drop(columns="clean", level=1).isna().any().any()
    assert (raw.xs("gProcessedSignal", axis=1, level=1) > 0).all().all()
    return samples, probes, raw, pd.DataFrame(metadata).T.infer_objects()
