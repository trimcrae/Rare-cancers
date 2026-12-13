"""Independent aggregate checks for Masunaga et al. No patient records or simulation."""

import argparse
import csv
import hashlib
import io
import json
import re
import subprocess
import tempfile
import urllib.request
from itertools import product
from pathlib import Path
from statistics import median
from xml.etree import ElementTree as ET

BASE = Path(__file__).resolve().parent
SOURCES = json.loads((BASE / "sources.json").read_text())["receipts"]

# Plot rectangle calibrated to x=0 and 15 years, then y=1 and 0.
AXES = {1: (117.5, 1095, 16.5, 792), 3: (134.5, 1209, 19.5, 871)}
# Row probes through vertical steps, and independent visual center reads.
# All visible steps in the metastatic group, and late steps for the other group.
PROBES = {
    (1, "metastatic"): [
        (35, 155),
        (56, 161.5),
        (88, 177),
        (116, 185),
        (149, 245.5),
        (190, 367.5),
        (250, 653),
        (462, 867),
    ],
    (1, "no_distant_spread"): [(100, 563), (147, 697)],
    (3, "chemotherapy"): [
        (46, 176.5),
        (100, 182.5),
        (150, 199.5),
        (211, 275),
        (377, 723),
    ],
    (3, "no_chemotherapy"): [(61, 208.5), (140, 409.5), (325, 958.5)],
}
# x probe and y center on the relevant horizontal plateaus.
LEVELS = {
    (1, "metastatic"): [(510, 205.5), (760, 303.5), (948, 547)],
    (1, "no_distant_spread"): [(500, 84), (630, 119), (793, 171)],
    (3, "chemotherapy"): [(499, 252), (756, 458)],
    (3, "no_chemotherapy"): [(684, 202.5), (1039, 536.5)],
}


def check_pdf(pdf):
    """Use Poppler's pdfimages and Pillow for an independent color check."""
    from PIL import Image

    assert hashlib.sha256(pdf.read_bytes()).hexdigest() == SOURCES["jpdf2"]["sha256"]
    with tempfile.TemporaryDirectory() as here:
        prefix = Path(here) / "figure"
        subprocess.run(
            ["pdfimages", "-f", "5", "-l", "10", str(pdf), str(prefix)], check=True
        )
        for key, probes in PROBES.items():
            n, group = key
            im = Image.open(f"{prefix}-{n - 1:03}.ppm")
            red = group in {"metastatic", "no_chemotherapy"}

            def match(x, y, im=im, red=red):
                r, g, b = im.getpixel((x, y))
                return (r - g > 64 and r - b > 24) if red else b - r > 75

            for y, x in probes:
                mid = median(
                    z for z in range(round(x) - 8, round(x) + 9) if match(z, y)
                )
                assert abs(mid - x) <= 2, (key, y, mid, x)
            for x, y in LEVELS[key]:
                mid = median(
                    z for z in range(round(y) - 8, round(y) + 9) if match(x, z)
                )
                assert abs(mid - y) <= 2, (key, x, mid, y)
            im.close()
    print("Verified step positions and plateau heights against the publisher PDF")


def checks():
    # Table 1. Rounding to 0.1 percentage point.
    for n, followup, deaths, s60, low in [
        (171, 38, 19, 0.886, 0.811),
        (29, 41, 9, 0.758, 0.547),
    ]:
        assert followup < 60 and s60 - 0.0005 > 0.5 and low > 0.5 and deaths < n / 2
    # Row totals, rather than sums across different treatments.
    assert 5 + 0 != 7 and 15 + 16 != 30
    assert 142 + 29 == 171 and 10 + 9 == 19
    # Cross-check step locations. +/-6 pixels on step, +/-3 on axis endpoints.
    rows = []
    for key, probes in PROBES.items():
        fig, group = key
        left, right, _, _ = AXES[fig]
        for j, (y, x) in enumerate(probes, 1):
            times = [
                180 * (x + a - left - b) / (right + c - left - b)
                for a, b, c in product((-6, 6), (-3, 3), (-3, 3))
            ]
            rows.append(
                [
                    fig,
                    group,
                    j,
                    y,
                    x,
                    round(180 * (x - left) / (right - left), 2),
                    round(min(times), 2),
                    round(max(times), 2),
                ]
            )
    table(
        "steps",
        "figure group visible_index_in_window y_probe_px x_mid_px months low_months high_months",
        rows,
    )
    assert 136 < rows[7][6] and rows[7][7] < 140
    assert 136 < rows[-1][6] and rows[-1][7] < 140
    # Six separate M1 steps through month 60. Thus >=6 of 9 disease deaths
    # occurred by this point. The fifth occurred no later than step 5.
    assert rows[4][-1] < 26
    assert len(PROBES[(3, "chemotherapy")]) == 5
    # Integer possibilities at each late decline using widened y envelopes.
    # Up to 3 M1 deaths after month 60, hence at most 2 at either visible
    # drop. With two drops, any compatible event counts leave at most one spare.
    out = []
    for pad in (4, 8, 12, 20):
        for key, step, cap, max_deaths in [
            ((1, "metastatic"), 1, 29, 2),
            ((3, "chemotherapy"), 1, 16, 1),
            ((1, "metastatic"), 2, 29, 2),
            ((3, "no_chemotherapy"), 1, 13, 2),
        ]:
            _, _, top, bottom = AXES[key[0]]
            prev, post = [bottom - y for _, y in LEVELS[key][step - 1 : step + 1]]
            # Before the first post-60 drop, use rounded printed five-year
            # survival to eliminate one height-reading error.
            printed = {
                (1, "metastatic"): 0.758,
                (3, "chemotherapy"): 0.727,
                (3, "no_chemotherapy"): 0.786,
            }[key]
            denom = bottom - top
            plow, phigh = (prev - pad, prev + pad)
            if step == 1:
                assert abs(prev / denom - printed) < 0.002
                plow, phigh = (printed - 0.0005) * denom, (printed + 0.0005) * denom
            low = 1 - (post + pad) / plow
            high = 1 - (post - pad) / phigh
            options = [
                (d, n)
                for d in range(1, max_deaths + 1)
                for n in range(d + 1, cap + 1)
                if low <= d / n <= high
            ]
            out.append(
                [
                    pad,
                    *key,
                    step,
                    round(low, 4),
                    round(high, 4),
                    " ".join(f"{d}/{n}" for d, n in options),
                ]
            )
        # Only the treated group has a visible drop near month 99.
        # Five distinct treated drops exhaust its five reported deaths.
        first, treated, last, untreated = out[-4:]
        eligible = [
            int(x.split("/")[1]) for x in first[-1].split() if x.startswith("1/")
        ]
        assert eligible == ([6] if pad <= 12 else [5, 6, 7])
        assert treated[-1] == "1/3"
        assert last[-1] == untreated[-1] == "1/2 2/4"
        # For pads through 12 pixels at most 6 - 3 = 3 untreated remain.
        # The last drop is untreated, so two deaths among four cannot fit.
        assert [
            x for x in untreated[-1].split() if int(x[-1]) <= max(eligible) - 3
        ] == (["1/2"] if pad <= 12 else ["1/2", "2/4"])
    table(
        "fractions",
        "height_pad_px figure group post_60_step minimum_drop maximum_drop compatible_events_over_risk",
        out,
    )

    # Product bound on pooled KM before the late fall. Stage-specific
    # survival ratios must be computed over the same interval.
    blue_min = (792 - 171 - 12) / 775.5
    red_min = (792 - 303.5 - 12) / 775.5
    bound = 0.8855 * (blue_min / 0.9135) * (red_min / 0.7585)
    print(f"Conditional lower bound before the late drop: {bound:.4f}")
    assert bound > 0.60


def table(name, head, rows):
    output = io.StringIO()
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(head.split())
    writer.writerows(rows)
    path = BASE / (name + ".csv")
    if args.write:
        path.write_text(output.getvalue())
    assert path.read_text() == output.getvalue()
    print("Verified", name, len(rows))


def verify_cache(where):
    for key, claim in SOURCES.items():
        assert (
            hashlib.sha256((where / key).read_bytes()).hexdigest() == claim["sha256"]
        ), key

    def j(key):
        return json.loads((where / key).read_bytes())

    xml = ET.parse(where / "japan")
    first = [
        ["".join(c.itertext()).strip() for c in tr]
        for tr in xml.find(".//table-wrap").iter("tr")
    ]
    assert [x.split(" ")[0] for x in first[-1][1:4]] == ["38", "38", "41"]
    assert [x.split(" ")[0] for x in first[-2][1:4]] == ["88.6", "91.3", "75.8"]
    assert [x.split(" ")[0] for x in first[-3][1:4]] == ["19", "10", "9"]
    assert first[-9][1:4] == ["7 (4.1)", "5 (3.5)", "0"]
    assert first[-7][1:4] == ["30 (17.5)", "15 (10.6)", "16 (55.2)"]
    article = " ".join("".join(xml.getroot().itertext()).split())
    assert (
        "The median disease-specific survival and follow-up periods were 38 months"
        in article
    )
    assert (
        "The median disease specific survival and follow-up periods were both 41 months"
        in article
    )
    assert "death due to the tumor was 33 months" in article
    assert j("updates")["message"]["total-results"] == 0
    assert ET.parse(where / "pm").find(".//CommentsCorrections") is None
    assert j("oacites")["meta"]["count"] == j("s2")["citationCount"] == 1
    assert (
        j("oacites")["results"][0]["doi"]
        .lower()
        .endswith(j("s2")["citations"][0]["externalIds"]["DOI"].lower())
    )
    assert any(
        ref.get("DOI") == "10.1186/s13018-025-06245-6"
        for ref in j("citecr")["message"]["reference"]
    )
    assert (
        'aria-label="email Shinji Tsukamoto" href="mailto:sh104@naramed-u.ac.jp"'
        in (where / "publisher").read_text()
    )
    hits = j("full")["resultList"]["result"]
    assert len(hits) == j("full")["hitCount"] == 16
    assert sum(r.get("pmcid") in SOURCES for r in hits if r.get("pmcid")) == 7
    assert not any(
        re.search(r"\b(?:38|41)[ -]months?\b", row["abstractText"], re.IGNORECASE)
        for row in hits
    )
    print("Verified cached hashes and search counts")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--archive", type=Path)
    parser.add_argument("--pdf", type=Path)
    parser.add_argument("--download-pdf", action="store_true")
    args = parser.parse_args()
    checks()
    if args.archive:
        verify_cache(args.archive)
    if args.pdf:
        check_pdf(args.pdf)
    if args.download_pdf:
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp) / "article.pdf"
            with urllib.request.urlopen(
                SOURCES["jpdf2"]["url"], timeout=60
            ) as response:
                target.write_bytes(response.read())
            check_pdf(target)
