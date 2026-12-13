"""Check the paired aggregate controls. With --download use hash-verified public files in memory."""

import csv
import hashlib
import json
import sys
import urllib.request
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
meta = json.loads((HERE / "sources.json").read_bytes())


def raw(key):
    row = meta[key]
    if sys.argv[1] == "--download":
        with urllib.request.urlopen(row["url"], timeout=60) as f:
            b = f.read()
    else:
        root = Path(sys.argv[1])
        b = (
            root / (key + "_clinical_sample" if key.startswith("msk_") else key)
        ).read_bytes()
    assert hashlib.sha256(b).hexdigest() == row["sha256"]
    return b.decode()


def summary(key):
    data = csv.DictReader(
        (l for l in raw(key).splitlines() if not l.startswith("#")), delimiter="\t"
    )
    return Counter(
        (x["CANCER_TYPE"], x["ONCOTREE_CODE"], x["CANCER_TYPE_DETAILED"]) for x in data
    )


def check():
    assert all(m["status"] == 200 and len(m["sha256"]) == 64 for m in meta.values())
    if len(sys.argv) == 1:
        print("Receipt metadata checked. Add --download to verify aggregate counts.")
        return
    assert "cancerTypeDetailed" in raw(
        "summary"
    ) and "sample.cancerTypeDetailed = clinicalDatum.value" in raw("store")
    assert "a sub-type of the specified CANCER_TYPE" in raw("docpin")
    data = summary("msk_ch_2023")
    assert data == summary("old") and sum(data.values()) == 42714
    for key in ["version4", "version1", "msk_ch_2020"]:
        t = summary(key)
        assert sum(t.values()) == 24146
        for cancer, code, label, n in [
            ("Non-Small Cell Lung Cancer", "ALUCA", "Atypical Lung Carcinoid", 3559),
            ("Soft Tissue Sarcoma", "ANGS", "Angiosarcoma", 940),
        ]:
            assert (
                t[cancer, code, label]
                == n
                == sum(v for (k, _, _), v in t.items() if k == cancer)
            )
    early = summary("msk_impact_2017")
    assert sum(early.values()) == 10945
    for code, name, n in [
        ("EMCHS", "Extraskeletal Myxoid Chondrosarcoma", 5),
        ("LUSC", "Lung Squamous Cell Carcinoma", 170),
    ]:
        assert Counter(
            {
                label: sum(
                    v for (_, k, s), v in early.items() if k == code and s == label
                )
                for (_, c, label) in early
                if c == code
            }
        ) == {name: n}
    print(
        "Verified the control counts, the original aggregate frequencies and frontend branches."
    )


if __name__ == "__main__":
    check()
