"""Check the phase II IMMUNOSARC I graph and survival intervals using aggregate data."""

import argparse
import csv
import hashlib
import json
import math
import re
import subprocess
from collections import defaultdict
from fractions import Fraction as F
from itertools import groupby
from pathlib import Path
from statistics import NormalDist

ROOT = Path(__file__).resolve().parent
Z = NormalDist().inv_cdf(0.975)


def csvfile(name, header, data=None, write=False):
    path = ROOT / name
    if write:
        with path.open("w", newline="") as f:
            csv.writer(f, lineterminator="\n").writerows([header] + list(data))
    with path.open() as f:
        tab = list(csv.reader(f))
    assert tab[0] == header and all(len(r) == len(header) for r in tab)
    if data is not None:
        assert tab[1:] == [list(map(str, r)) for r in data], name
    return tab[1:]


def original(pdf):
    import numpy as np
    import pymupdf

    meta = json.loads((ROOT.parent / "mixed/sources.json").read_text())["imm"]
    assert hashlib.sha256(pdf.read_bytes()).hexdigest() == next(
        v["sha256"] for v in meta if v["name"] == "s3main"
    )
    with pymupdf.open(stream=pdf.read_bytes(), filetype="pdf") as doc:
        pix = pymupdf.Pixmap(doc, doc[5].get_images()[1][0])
        a = np.frombuffer(pix.samples, dtype=np.uint8).reshape(649, 1033, 3).astype(int)
        # Independent from the eight-color key in mixed/figure.py.
        # Group all high-chroma starts. Inspect only the center scanline for each.
        ink = np.flatnonzero(np.ptp(a[:605, 40], axis=1) > 36)
        rows = []
        for _, g in groupby(enumerate(ink), lambda z: z[1] - z[0]):
            ys = [i for _, i in g]
            y = (ys[0] + ys[-1]) // 2
            col = a[y, 40]
            end = int(
                np.flatnonzero(
                    abs(a[y, : 740 if y > 425 else 995] - col).max(axis=1) < 12
                )[-1]
            )
            arrow = int(a[y, end + 4 : end + 14, 0].max() < 110)
            emc = int(tuple(col) == (47, 85, 151))
            rows.append((len(rows) + 1, int(y), end, arrow, emc))
        p3 = " ".join(doc[2].get_text().replace("\xad", "").split())
        main = [
            list(map(int, t))
            for t in re.findall(r"(\d+)% \(95% CI (\d+) to (\d+)\)", p3)
        ]
        assert main == [[48, 41, 55], [51, 44, 58], [75, 68, 81], [67, 59, 74]], main
        p4 = " ".join(doc[3].get_text().replace("\xad", "").split())
        assert "Locally advanced 0 4 (8)" in p4
        assert "1 2 (12) 10 (19)" in p4 and "2 0 1 (2)" in p4
    table = subprocess.check_output(
        ["pdftotext", "-layout", "-f", "7", "-l", "8", str(pdf), "-"], text=True
    )
    # Integer survival estimates followed by two integer confidence limits.
    # Visually verified against Table 3 headers and rows, excluding median times.
    groups = [
        "age",
        "MFI",
        "ECOG",
        "extent",
        "lines",
        "prior_antiangiogenic",
        "PDGFD",
        "IL16",
        "TAL1",
        "IL23A",
        "TNFSF13B",
        "CD276",
        "PDCD1",
        "CD274",
    ]
    rows3 = []
    for line in table.splitlines():
        vals = re.findall(r"(?<![.\d])(\d+) \((\d+) to (\d+)\)", line)
        if vals:
            rows3.append(vals)
    assert len(rows3) == 28
    ints = [
        ("phase_II", 0, key, *t, 49)
        for key, t in zip(
            ["PFS6_central", "PFS6_local", "OS12", "OS18"], main, strict=True
        )
    ]
    for j, r in enumerate(rows3):
        assert len(r) == (1 if j == 7 else 2)
        for k, t in enumerate(r):
            ints.append(
                (
                    groups[j // 2],
                    1 + j % 2,
                    ["PFS6", "OS18"][k],
                    *map(int, t),
                    28 if j >= 12 else 49,
                )
            )
    return rows, ints


def km(points):
    risk = len(points)
    s = F(1)
    v = F(0)
    n = c = 0
    for x, arrow in sorted(points):
        if (x - 36) * 25 > 6 * 961:
            break
        if arrow:
            c += 1
        else:
            s *= F(risk - 1, risk)
            v += F(1, risk * (risk - 1))
            n += 1
        risk -= 1
    assert v >= (1 / s - 1) / len(points)
    p = float(s)
    se = p * math.sqrt(v)
    ll = [
        math.exp(math.log(p) * math.exp(z * math.sqrt(v) / abs(math.log(p))))
        for z in (Z, -Z)
    ]
    return [n, c, risk] + [
        round(100 * x, 3) for x in (p, se, p - se, p + se, p - Z * se, p + Z * se, *ll)
    ]


def need(p, lo, hi, delta, z):
    # Minimize p(1-p) over the whole rounding interval. Allow outward
    # rounding on the limits, using the untruncated side at 0 or 100.
    var = min(x * (100 - x) for x in [p - delta, p + delta])
    h = (hi - lo) / 2 + delta
    if lo == 0:
        h = hi - p + 2 * delta
    if hi == 100:
        h = p - lo + 2 * delta
    return math.ceil(z * z * var / (h * h))


def assess(rows, delta, z, write=False):
    groups = defaultdict(list)
    out = []
    for g, r, end, p, l, h, N in rows:
        n = need(*map(int, (p, l, h)), delta, z)
        if int(r):
            groups[g, end].append((n, int(N)))
        # Table 1 constraints for two subgroups. Each RNA comparison has two
        # nonempty groups. Keep the permissive parent-only results too.
        cap = (
            27
            if int(N) == 28
            else {("extent", "2"): 4, ("prior_antiangiogenic", "2"): 11}.get(
                (g, r), int(N)
            )
        )
        out.append([g, r, end, n, N, int(n > int(N)), cap, int(n > cap)])
    pairs = []
    for (g, end), entries in groups.items():
        if len(entries) < 2:
            continue
        n = sum(x[0] for x in entries)
        cap = entries[0][1]
        pairs.append([g, end, n, cap, int(n > cap), int(n > 49)])
    if delta == 0.5 and z == Z:
        csvfile(
            "bounds.csv",
            [
                "group",
                "row",
                "endpoint",
                "min_n",
                "parent_n",
                "fails_parent",
                "subgroup_ceiling",
                "fails_subgroup",
            ],
            out,
            write,
        )
        csvfile(
            "pairs.csv",
            [
                "group",
                "endpoint",
                "sum_min_n",
                "parent_n",
                "fails_parent",
                "fails_even_with_49",
            ],
            pairs,
            write,
        )
    print(
        f"z={z:.4f}, rounding ±{delta}. Main min n {[x[3] for x in out[:4]]}. Table 3 individually {sum(q[5] for q in out[4:])}/55 too narrow with full parent n. Split groups {sum(q[4] for q in pairs)}/{len(pairs)} incompatible, {sum(q[5] for q in pairs)} if n=49 throughout."
    )
    print("Incompatible after subgroup caps:", sum(row[7] for row in out[4:]))
    return out, pairs


def run(args):
    bars, ints = original(args.pdf) if args.pdf else (None, None)
    if args.write and not args.pdf:
        raise ValueError("Provide the original PDF to regenerate")
    b = csvfile(
        "bars.csv", ["rank", "center_y", "last_x", "arrow", "emc"], bars, args.write
    )
    intervals = csvfile(
        "printed.csv",
        ["group", "row", "endpoint", "estimate", "low", "high", "max_n"],
        ints,
        args.write,
    )
    assert len(b) == 49 and len(intervals) == 59
    values = [tuple(map(int, r)) for r in b]
    assert sum(r[3] for r in values) == 12
    emc = [r for r in values if r[-1]]
    assert len(emc) == 4 and min((r[2] - 3 - 36) * 25 / 961 for r in emc) > 11
    print(
        "EMC follow-up, rounded months", [round((r[2] - 36) * 25 / 961, 1) for r in emc]
    )
    results = []
    for name, event, censor in [
        ("nominal", 0, 0),
        ("early", -3, -3),
        ("late", 3, 3),
        ("events_first", -3, 3),
        ("censors_first", 3, -3),
    ]:
        res = km([(x + (censor if a else event), a) for _, _, x, a, _ in values])
        results.append([name, *res])
    csvfile(
        "km.csv",
        [
            "scenario",
            "events",
            "censored",
            "remain",
            "percent",
            "se",
            "minus_one_se",
            "plus_one_se",
            "normal_low",
            "normal_high",
            "loglog_low",
            "loglog_high",
        ],
        results,
        args.write,
    )
    print(results[0])
    assert results[0][1:4] == [25, 2, 22]
    assert all(r[-4] < 41 and r[-3] > 55 and r[-2] < 41 and r[-1] > 55 for r in results)
    for delta, z in [(0.5, Z), (1, Z), (0.5, 1)]:
        out, pairs = assess(intervals, delta, z, args.write)
        assert len(pairs) == 27
        if z > 1:
            assert all(r[3] > 68 for r in out[:4])
        if z == Z and delta == 0.5:
            assert all(r[7] for r in out[4:]) and all(r[5] for r in pairs)
        if z == 1:
            assert not any(r[4] for r in pairs)
    assert need(50, 36, 64, 0.5, Z) <= 49 < need(50, 43, 57, 0.5, Z)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--pdf", type=Path)
    ap.add_argument("--write", action="store_true")
    run(ap.parse_args())
