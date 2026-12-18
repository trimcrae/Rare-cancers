"""Verify ledger, counts and optional local receipts. Images require human review."""

import csv
import hashlib
import json
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

here = Path(__file__).resolve().parent
sources = json.loads((here / "sources.json").read_text())


def read(filename, fields):
    with (here / filename).open(encoding="utf8") as f:
        reader = csv.DictReader(f)
        assert reader.fieldnames == fields.split()
        rows = list(reader)
        assert all(None not in row and all(row.values()) for row in rows)
        return rows


checks = read(
    "checks.csv",
    "id report stream domain locator reported test status reader_guidance root",
)
coverage = read("coverage.csv", "record area locator assessment outcome")
assert [r["id"] for r in checks] == [f"assay26-{i:02}" for i in range(1, 21)]
assert all(r["root"].startswith("assay26-") for r in checks)
ids = {k if k.startswith("10.") else "pmid:" + k for k in sources["identifiers"]}
assert ids == {r["report"] for r in checks}
assert len(coverage) == 30
for report in ids:
    group = [r for r in coverage if r["record"] == report.replace("pmid:", "PMID:")]
    assert {r["area"] for r in group} == {
        "text",
        "tables",
        "figures",
        "results",
        "supplements",
        "linked sources",
    }
    assert any(r["outcome"] == "Unresolved" for r in group) == report.startswith(
        "pmid:"
    )
assert divmod(263 - 1, 3) == (87, 1) and (421 - 1) // 3 == 140
if len(sys.argv) > 1:
    import gzip
    from math import exp, lgamma, log
    from statistics import mean, variance

    raw = Path(sys.argv[1])
    for k, d in sources["items"].items():
        b = (raw / k).read_bytes()
        assert len(b) == d["bytes"] and hashlib.sha256(b).hexdigest() == d["sha256"], k
    for num, i in [(31, 6), (38, 8)]:
        assert (raw / f"pdf{i}_0").read_bytes().startswith(b"%PDF")
        assert "first 108" in (raw / f"pdf{i}_1").read_text()
        assert (
            json.loads((raw / f"up{num}").read_text())["message"]["total-results"] == 0
        )
    assert "264..421" in (raw / "gene").read_text()
    assert "dose-dependent" in (raw / "binding").read_text()
    assert "represses" in ET.parse(raw / "six").findtext(".//AbstractText")
    labels = []
    values = []
    with gzip.open(raw / "geo24369", "rt", errors="replace") as f:
        for line in f:
            if line.startswith("!Sample_title"):
                labels.append(line.split(" = ")[1].split()[0])
                values.append({})
            if not labels and line.startswith("8150550\t"):
                assert " // CHRNA6 // " in line
            if labels and line[0].isdigit():
                key, value = line.split()
                values[-1][key] = float(value)
    assert len(labels) == 42 and all(len(d) == 28459 for d in values)
    x = [d for l, d in zip(labels, values) if l == "Extraskeletal"]
    for omit, expected in [(True, [100.93, 43.40]), (False, [100.62, 44.46])]:
        y = [
            d
            for l, d in zip(labels, values)
            if l != "Extraskeletal" and not (omit and l == "Skeletal")
        ]
        assert len(x) == 6 and len(y) == (34 if omit else 36)

        def fold(k, y=y):
            return 2 ** (mean(d[k] for d in x) - mean(d[k] for d in y))

        top = sorted(((fold(k), k) for k in x[0]), reverse=True)[:2]
        assert [round(v, 2) for v, k in top] == expected and top[0][1] == "8150550"
        if omit:
            a, b = ([d["8150550"] for d in g] for g in [x, y])
            assert min(a) > max(b)
            # Two-sided Student tail via incomplete beta power series.
            for equal, want in [(True, "1.76e-27"), (False, "4.97e-06")]:
                u, v = variance(a) / 6, variance(b) / 34
                df = 38 if equal else (u + v) ** 2 / (u * u / 5 + v * v / 33)
                se2 = (30 * u + 1122 * v) / 38 * (1 / 6 + 1 / 34) if equal else u + v
                z = df / (df + (mean(a) - mean(b)) ** 2 / se2)
                h = df / 2
                term = total = 1 / h
                for j in range(1, 60):
                    term *= z * (j - 0.5) / j * (h + j - 1) / (h + j)
                    total += term
                prob = total * exp(
                    h * log(z) + lgamma(h + 0.5) - lgamma(h) - lgamma(0.5)
                )
                assert f"{prob:.2e}" == want
print("Verified 20 checks and 30 section assessments")
