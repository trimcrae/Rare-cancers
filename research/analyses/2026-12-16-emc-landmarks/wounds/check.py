"""Recheck reported denominators and explicitly labelled sensitivity analyses."""

import json
import sys
from csv import DictReader
from hashlib import sha256
from itertools import product
from math import comb
from pathlib import Path

from scipy.stats import ttest_ind_from_stats

base = Path(__file__).resolve().parent


def rows(key):
    with (base / (key + ".csv")).open() as f:
        return list(DictReader(f))


def tests(a, n, b, m):
    """Exact tail in the observed direction and probability-ordered two-sided Fisher."""
    k = a + b
    support = range(max(0, k - m), min(n, k) + 1)
    mass = {i: comb(n, i) * comb(m, k - i) for i in support}
    den = comb(n + m, k)
    assert sum(mass.values()) == den
    tail = sum(v for i, v in mass.items() if (i - a) * (a * m - b * n) >= 0)
    two = sum(v for v in mass.values() if v <= mass[a])
    return tail / den, two / den


def rounded(ps):
    return [round(p, 3) for p in ps]


def omnibus(s, a):
    weights = {}
    for x in range(s[0] + 1):
        for y in range(s[1] + 1):
            z = sum(a) - x - y
            if 0 <= z <= s[2]:
                weights[x, y, z] = comb(s[0], x) * comb(s[1], y) * comb(s[2], z)
    return sum(v for v in weights.values() if v <= weights[tuple(a)]) / comb(
        sum(s), sum(a)
    )


events = ["Any", "Healing", "Infection", "Seroma", "Fistula", "Hematoma", "Abscess"]
site = [[14, 1, 3], [10, 0, 1], [8, 1, 2], [4, 0, 0], [4, 0, 0], [2, 0, 0], [2, 0, 0]]
sitep = [
    [0.013, 0.066, 0.364],
    [0.007, 0.079, 0.270],
    [0.202, 0.326, 0.716],
    [0.076, 0.418, 0.570],
    [0.076, 0.418, 0.570],
    [0.495, 0.651, 1.0],
    [0.495, 0.651, 1.0],
]
timing = [[14, 4], [9, 2], [10, 1], [3, 1], [4, 0], [2, 0], [2, 0]]
timep = [0.059, 0.103, 0.022, 0.478, 0.125, 0.360, 0.360]
lower = [[11, 3], [8, 2], [8, 0], [3, 1], [4, 0], [2, 0], [2, 0]]
lowerp = [0.097, 0.155, 0.012, 0.498, 0.129, 0.372, 0.372]
diabetic = [[5, 9], [3, 7], [4, 4], [1, 3], [2, 2], [1, 1], [2, 0]]
diap = [0.003, 0.096, 0.004, 0.436, 0.072, 0.243, 0.013]


def counts():
    for j, label in enumerate(events):
        assert (
            sum(timing[j]) == sum(site[j])
            and sum(lower[j]) == sum(diabetic[j]) == site[j][0]
        )
        for i, key in enumerate(["Lower", "Upper", "Trunk"]):
            a = site[j][i]
            n = [39, 15, 20][i]
            b = sum(site[j]) - a
            yield label, key + " vs rest", a, n, b, 74 - n, sitep[j][i], n, 74 - n
        for i, key in enumerate(
            ["Before vs after", "Lower before vs after", "Lower diabetes vs none"]
        ):
            a, b = [timing, lower, diabetic][i][j]
            n, m = [(44, 30), (24, 15), (5, 34)][i]
            yield label, key, a, n, b, m, [timep, lowerp, diap][i][j], n, m


def reproduce():
    for row in counts():
        label, comparison, a, n, b, m, p, _, _ = row
        native = tests(a, n, b, m)
        alt_n, alt_m = n, m
        if label != "Any":
            if comparison == "Upper vs rest":
                alt_n -= 1
            elif comparison in ["Lower vs rest", "Trunk vs rest", "Before vs after"]:
                alt_m -= 1
        modified = tests(a, alt_n, b, alt_m)
        yield {
            "event": label,
            "comparison": comparison,
            "count_a": str(a),
            "n_a": str(n),
            "count_b": str(b),
            "n_b": str(m),
            "reported_p": f"{p:.3f}",
            "directional": f"{native[0]:.6f}",
            "two_sided": f"{native[1]:.6f}",
            "alt_n_a": str(alt_n),
            "alt_n_b": str(alt_m),
            "alt_directional": f"{modified[0]:.6f}",
            "alt_two_sided": f"{modified[1]:.6f}",
        }


def check_numbers():
    assert list(reproduce()) == rows("fisher")
    assert (
        14 + 1 + 3 == 14 + 4 == 18
        and round(1800 / 74, 1) == 24.3
        and round(2100 / 74, 1) == 28.4
    )
    assert [x for x in range(45) if round(100 * x / 44, 1) == 31.8] == [14]
    assert [x for x in range(31) if round(100 * x / 30, 1) == 13.3] == [4]
    assert round(omnibus([39, 15, 20], site[0]), 3) == 0.054
    # Pre-specified in the paper only as Fisher: compare both tails, holding counts fixed.
    assert rounded(tests(14, 44, 4, 30)) == [0.059, 0.098]
    assert rounded(tests(11, 24, 3, 15)) == [0.097, 0.171]
    assert rounded(tests(10, 44, 1, 30)) == [0.020, 0.023]
    assert rounded(tests(10, 44, 1, 29)) == [0.022, 0.041]
    assert rounded(tests(8, 24, 0, 15)) == [0.012, 0.015]
    assert round(100 / 29, 1) == 3.4 and round(100 / 30, 1) == 3.3
    assert all(100 * j / 30 != 3.4 for j in range(31))
    assert [sum(a[i] for a in lower[1:]) for i in [0, 1]] == [27, 3]
    assert all(
        rounded(tests(a, 24, b, 15))[0] == p
        for (a, b), p in zip(lower, lowerp, strict=True)
    )
    assert all(
        rounded(tests(a, 5, b, 34))[1] == p
        for (a, b), p in zip(diabetic, diap, strict=True)
    )
    # Compatibility search, one effective denominator for the six subtypes.
    possible = []
    for excluded in range(4):
        ns = [39, 15, 20]
        if excluded:
            ns[excluded - 1] -= 1
        ok = True
        for ys, ps in zip(site[1:], sitep[1:], strict=True):
            for y, n, p in zip(ys, ns, ps, strict=True):
                ok &= p in rounded(tests(y, n, sum(ys) - y, sum(ns) - n))
        if ok:
            possible.append(ns)
    assert possible == [[39, 14, 20]]
    assert all(
        rounded(tests(a, 44, b, 29))[0] == p
        for (a, b), p in zip(timing[1:], timep[1:], strict=True)
    )
    # Whole-cohort diabetes comparison. Counts searched, not observed.
    for n in [73, 74]:
        possible = []
        for r in range(5, 19):
            if all(
                any(
                    p in rounded(tests(v, r, t - v, n - r))
                    for v in range(a, min(t, r) + 1)
                )
                for t, a, p in [
                    (11, 3, 0.065),
                    (2, 2, 0.008),
                    (4, 2, 0.044),
                    (2, 1, 0.184),
                    (4, 1, 0.338),
                ]
            ):
                possible.append(r)
        assert possible == ([7] if n == 73 else [])
    assert rounded(tests(3, 4, 1, 35))[0] == 0.002 and tests(3, 4, 1, 69)[0] < 0.001
    # Conditional assuming dichotomous complete high-risk counts.
    assert 35 + 34 + 38 - (29 * 3 + 8 * 2 + 1) == 3
    assert 61 + 61 + 29 + 41 - (49 * 3 + 18 * 2 + 5) == 4
    assert [49 - 16, 18 - 11, 5 - 3] == [33, 7, 2]
    assert (
        rounded(tests(33, 49, 9, 23))[1] == 0.039
        and rounded(tests(29, 49, 6, 23))[1] == 0.012
    )
    assert [round(omnibus([5, 18, 49], a), 3) for a in ([2, 7, 33], [1, 5, 29])] == [
        0.066,
        0.029,
    ]
    assert 0.029 in rounded(tests(4, 44, 9, 30))
    assert not any(0.029 in rounded(tests(i, 24, 4 - i, 15)) for i in range(5))
    ps = [
        ttest_ind_from_stats(u, s, 39, v, t, 35, equal_var=common).pvalue
        for u, s, v, t, common in product(
            (10.85, 10.95), (5.85, 5.95), (8.45, 8.55), (4.55, 4.65), (False, True)
        )
    ]
    assert min(ps) > 0.0305
    assert (39 * 10.95 + 35 * 8.55) / 74 < 9.85
    for com, p in [(True, 0.057), (False, 0.054)]:
        assert (
            round(
                ttest_ind_from_stats(10.9, 5.9, 39, 8.5, 4.6, 35, equal_var=com).pvalue,
                3,
            )
            == p
        )
    assert (10 + 5, 4 + 3, 2 + 0) == (15, 7, 2)
    assert [round(100 * n / 39, 1) for n in (3, 5, 34, 4, 29)] == [
        7.7,
        12.8,
        87.2,
        10.3,
        74.4,
    ]
    assert round(100 * 36 / 74, 1) == 48.6 and round(100 * 43 / 74, 1) == 58.1


def sensitive():
    def allocations(n, k, b, p, direction=False):
        return [
            y
            for y in range(max(0, k + b - n), min(k, b) + 1)
            if (not direction or y * n > k * b)
            and p in rounded(tests(y, b, k - y, n - b))
        ]

    # Consider every total bounded by the 14 lower patients and 35 elsewhere.
    outcomes = [(61, 0.391), (61, 0.332), (43, 1.0), (42, 0.787), (28, 0.783)]
    assert [
        k for k in range(14, 50) if all(allocations(74, k, b, p) for b, p in outcomes)
    ] == [18]
    assert round(omnibus([5, 18, 49], [1, 3, 14]), 3) == 0.739

    def ages(n, k, p):
        return [(y, b) for b in range(1, n) for y in allocations(n, k, b, p, True)]

    assert ages(74, 18, 0.092) == [(4, 8)] and ages(39, 14, 0.098) == [(7, 13)]
    assert (9, 25) in ages(73, 18, 0.092)
    assert rounded(tests(14, 34, 0, 5)) == [0.092, 0.139]
    assert [round(v * 100 / 74, 1) for v in [11, 4, 2]] == [14.9, 5.4, 2.7]
    assert [round(v * 100 / 73, 1) for v in [11, 4, 2]] == [15.1, 5.5, 2.7]
    assert [round(v * 12, 2) for v in [4.83, 6.2]] == [57.96, 74.4]
    assert all(
        r["reported_p"]
        in {f"{float(r[k]):.3f}" for k in ("alt_directional", "alt_two_sided")}
        for r in rows("fisher")
    )


def check_files(data):
    reports = {
        data["identifiers"][k]["doi"] for k in ["36544149", "41055792", "39195329"]
    }
    assert {r["report"] for r in rows("checks")} == reports
    assert [r["id"] for r in rows("checks")] == [f"wounds-{i:02}" for i in range(1, 35)]
    assert {r["area"] for r in rows("coverage")} == {
        "text",
        "figures",
        "tables",
        "results",
        "supplements",
        "linked sources",
    }
    assert all(r["record"] == "PMID:36544149" for r in rows("coverage"))
    assert len(rows("passages")) == 45 + 23
    assert [r["locator"] for r in rows("passages") if r["direction"] == "cited"] == [
        f"CR{i}" for i in range(1, 46)
    ]
    assert all(
        r["record"][5:] in data["identifiers"]
        for r in rows("passages")
        if r["record"].startswith("PMID:")
    )
    for key in ("checks", "coverage", "fisher", "passages"):
        assert all(None not in r and all(r.values()) for r in rows(key))
    assert all("url" in i and "checked" in i for i in data["items"].values())


def sources(raw, data):
    from xml.etree import ElementTree as et

    import fitz

    for k, r in data["items"].items():
        if r.get("sha256"):
            b = (raw / k).read_bytes()
            assert len(b) == int(r["bytes"]) and sha256(b).hexdigest() == r["sha256"], k

    def doc(k):
        return et.parse(raw / k).getroot()

    def content(t):
        return " ".join("".join(t.itertext()).split())

    def words(k):
        return content(doc(k))

    article = doc("PMC9768905")
    tables = article.findall(".//table-wrap")
    assert len(tables) == 3 and len(article.findall(".//fig")) == 4
    assert "Extrasceletal myxoid chondrosarcoma3 (7.7%)" in content(tables[0])
    for s in [
        "21/74 (24.3%)",
        "14/39 (35.9%)",
        "1/15 (6.7%)",
        "3/20 (15.0%)",
        "2/74 (2.4%)",
    ]:
        assert s in content(tables[1])
    assert "11 (45.8%)3 (20.0%)" in content(tables[2])
    assert len(article.findall(".//ref")) == 45
    for z, r in zip(article.findall(".//ref"), rows("passages")[:45], strict=True):
        assert z.get("id") == r["locator"]
        if r["record"] != "index reference":
            assert z.findtext('.//pub-id[@pub-id-type="pmid"]') == r["record"][5:]
    assert not article.findall(".//supplementary-material")
    assert len(doc("list").findall(".//{*}Key")) == 8
    assert not doc("meta").findall(".//CommentsCorrections")
    assert json.loads((raw / "updates").read_text())["message"]["total-results"] == 0
    assert len(doc("refs").findall(".//PubmedArticle")) == 44
    assert "slightly better" in words("refs") and "p=0.0481" in words("refs")
    assert "deep location (P = 10(-2))" in words("refs")
    assert "36" in [
        content(td)
        for tr in doc("PMC11353844").findall(".//tr")
        if "Potkrajcic" in content(tr)
        for td in tr.findall("td")
    ]
    assert "Female (%)NACT (%)" in words("PMC11353844")
    assert "trunk (Wang et al. 2022" in words("PMC12504171")
    assert "soft tissue carcinoma resection" in words("PMC13312187")
    assert "a significant increase in wound complications" in words("PMC13395846")
    assert "Extraskeletal myxoid chondrosarcoma10.4" in words("PMC11708100")
    assert len(doc("cohort").findall(".//PubmedArticle")) == 73
    citing = json.loads((raw / "oaciting").read_text())["results"]

    def identity(k):
        if k.startswith("PMID:"):
            return data["identifiers"][k[5:]]["doi"].lower()
        return k.removeprefix("DOI:")

    assert {
        identity(r["record"]) for r in rows("passages") if r["direction"] == "citing"
    } == {
        (r["doi"] or r["id"]).split("/")[-1]
        if not r["doi"]
        else r["doi"].split("org/")[-1].lower()
        for r in citing
    }
    assert (raw / "pdf").read_bytes() == (raw / "orig").read_bytes()
    with fitz.open(raw / "pdf", filetype="pdf") as f:
        assert len(f) == 11
        d = f[3].get_drawings()
        # Lower curve height at final plateau divided by calibrated axis height.
        for j, v in zip([30, 56, 82, 108], [84.1, 92.6, 76.3, 76.3], strict=True):
            assert (
                abs(100 * (1 - d[j]["rect"].height / d[j - 19]["rect"].height) - v)
                < 0.1
            )
        bars = [
            s["rect"].height
            for s in f[4].get_drawings()
            if s["fill"] and 21 < s["rect"].width < 23 and s["rect"].y1 > 500
        ]
        assert [round(v / 3.6215) for v in bars[:6]] == [4, 13, 20, 1, 5, 29]
        assert [round(v / 3.557) for v in bars[6:-1]] == [3, 11, 16, 2, 7]
        assert 31.5 < bars[-1] / 3.557 < 31.7


if __name__ == "__main__":
    data = json.loads((base / "sources.json").read_text())
    check_files(data)
    check_numbers()
    sensitive()
    if len(sys.argv) > 1:
        sources(Path(sys.argv[1]), data)
    print(
        "Wounds arithmetic, 42 comparisons, 34 checks, coverage and references verified"
        + (" with raw files" if len(sys.argv) > 1 else " offline")
    )
