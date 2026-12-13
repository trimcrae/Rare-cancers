"""Offline arithmetic. Optionally verify the inputs against the archived appendix extraction."""

import json
import sys
from collections import Counter
from datetime import date
from hashlib import sha256
from pathlib import Path

# Appendix Table 1, subtype 4. Treatment start, pattern, date in progression field,
# best response. These dates reproduce the published calculation under one hypothesis.
cases = [
    ("2016-06-15", 4, "2018-03-13", "PR"),
    ("2017-10-12", 0, None, "PR"),
    ("2018-04-25", 4, "2019-03-18", "SD"),
]
cutoff = date(2020, 2, 2)  # Statistical Analysis
article = (6, 23, 4)  # PR, SD, PD from Table 2
appendix = (8, 22, 3)  # ditto across Appendix Table 1
archive = "9687fd2785fa726986c4dcc8c7be2b29a6b9a83781140fdc9cc932d83acb3466"
docx = "b2bbbedc2b2f8088eef8cea80966e68f921e6ac4598db8085271eaae66d45d49"


def iso(value):
    return date(*map(int, value.split("/"))).isoformat() if value.strip() else None


def verify(path):
    data = path.read_bytes()
    assert sha256(data).hexdigest() == archive
    record = json.loads(data)
    assert record["source_appendix_sha256"] == docx
    rows = record["appendix_rows"]
    assert len(rows) == 33
    counts = Counter(r[10] for r in rows)
    assert tuple(counts[k] for k in ("PR", "SD", "PD")) == appendix
    assert [
        (iso(r[9]), int(r[11]), iso(r[12]), r[10]) for r in rows if int(r[1]) == 4
    ] == cases
    print("Archived transcription verified")


if len(sys.argv) > 1:
    verify(Path(sys.argv[1]))
assert sum(article) == sum(appendix) == 33
assert Counter(r[-1] for r in cases) == {"PR": 2, "SD": 1}
print(
    "Overall PR percentages",
    [round(100 * counts[0] / 33, 2) for counts in (article, appendix)],
)
assert article[1] != appendix[1] + appendix[0] - article[0]
days = sorted(
    ((date.fromisoformat(end) if end else cutoff) - date.fromisoformat(start)).days
    for start, _, end, _ in cases
)
print("Elapsed days", days)
assert days == [327, 636, 843]
for scale in [30, 365.25 / 12]:
    print("Days per month", scale, [round(d / scale, 1) for d in days])
assert [d / 30 for d in days] == [10.9, 21.2, 28.1]
assert sum(start < "2017-02-01" for start, *_ in cases) == 1
# Historical A3 used 4/22, 6/10 and 2/23 in the three other reports.
n, total = 4 + 6 + 2, 22 + 10 + 23
print(
    "A3 scenarios as numerator and denominator",
    [(n + r, total + 3) for r in (1, 2)] + [(n, total)],
)
