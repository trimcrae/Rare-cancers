"""Independent check using scipy.stats.ecdf, on observed diagram coordinates."""

import csv
from pathlib import Path

from scipy import stats

root = Path(__file__).resolve().parent
with (root / "bars.csv").open() as f:
    rows = list(csv.DictReader(f))
with (root / "km.csv").open() as f:
    target = next(csv.DictReader(f))


# Use x-coordinates only to order the published bars. No times or identities inferred.
def positions(flag):
    return [int(r["last_x"]) for r in rows if int(r["arrow"]) == flag]


surv = stats.ecdf(stats.CensoredData(uncensored=positions(0), right=positions(1))).sf
x = 36 + 961 * 6 / 25
assert abs(100 * surv.evaluate(x) - float(target["percent"])) < 0.001
for mode, code in [("linear", "normal"), ("log-log", "loglog")]:
    ci = surv.confidence_interval(confidence_level=0.95, method=mode)
    for edge in ("low", "high"):
        assert (
            abs(100 * getattr(ci, edge).evaluate(x) - float(target[code + "_" + edge]))
            < 0.001
        )
print("SciPy reproduced the estimated PFS and both interval methods.")
