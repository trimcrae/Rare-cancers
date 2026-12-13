"""Apply reviewed categories to the fixed candidate set. Unknown records require review."""

import csv
import re
import sys
from collections import Counter, defaultdict

from screen import ROOT, checkfile

manual = {
    "NCT00642941": "EMC response cohort",
    "NCT03217266": "central histology, mixed outcome group",
    "NCT02564900": "explicit enrollment, pooled outcomes",
    "NCT02601950": "possible histologies, EMC count unknown",
    "NCT01638013": "adverse event, myxoid subtype unspecified",
    "NCT00134056": "anatomical descriptor in prostate trial",
    "NCT03139344": "muscle gene expression",
    "NCT00464568": "other nuclear receptor",
    "NCT02522429": "emergence from minimally conscious state",
    "NCT04865770": "EMC10 gene/protein",
    "NCT03447314": "EMCH abbreviation in laboratory outcomes",
}


def classify(n, h):
    if n in manual:
        return manual[n]
    t = " ".join(h.values()).lower()
    if all("adverseEventsModule" in k for k in h):
        if "extraskeletal myxoid chondrosarcoma" in t:
            return "EMC adverse-event term only"
        return "other adverse-event term"
    if re.search(r"t\(9[;:]22\)", t):
        return "translocation without EMC attribution"
    if "ewsr1" in t:
        return "other fusion or disease"
    if "emc2" in t:
        return "communication intervention"
    if "corpuscular" in t or "emch" in t or "emc hgb" in t:
        return "laboratory marker"
    if "chondrosarcoma" in t:
        return "other or unspecified chondrosarcoma subtype"
    if "myxoi" in t:
        return "other myxoid tumor"
    if "skeletal" in t:
        return "other extraskeletal or anatomical label"
    raise ValueError(n)


rows = defaultdict(dict)
with (ROOT / "hits.csv").open() as f:
    for n, p, t in list(csv.reader(f))[1:]:
        rows[n][p] = t
assert len(rows) == 159
result = [[n, len(h), classify(n, h)] for n, h in sorted(rows.items())]
checkfile(
    "review.csv", [["nct", "matching_fields", "review"]] + result, "--write" in sys.argv
)
print(Counter(r[-1] for r in result))
