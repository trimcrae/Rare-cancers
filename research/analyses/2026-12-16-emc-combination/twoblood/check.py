"""Recheck Eastley mixed cohorts. No network calls. See README for dependencies."""

import csv
import hashlib
import io
import json
import re
import sys
from datetime import date
from pathlib import Path
from zipfile import ZipFile

import numpy as np
from scipy import stats as st

here = Path(__file__).resolve().parent
index = json.loads((here / "sources.json").read_text())
main = ["PMC7349923", "PMC5828212"]


def numbers(s):
    return np.array(
        [
            float(i)
            if i.strip() not in ("-", "Unknown", "Not available", "n/a")
            else np.nan
            for i in s.split()
            if i
        ]
        if isinstance(s, str)
        else [
            float(i)
            if i.strip() not in ("-", "Unknown", "Not available", "n/a")
            else np.nan
            for i in s
        ]
    )


def near(observed, expected, d=4):
    np.testing.assert_allclose(
        observed, expected, atol=0.51 * 10 ** (-d), rtol=0, equal_nan=True
    )


def clean(v):
    return v[np.isfinite(v)]


def desc(v):
    x = clean(v)
    return [len(x), x.mean(), st.sem(x), np.median(x), min(x), max(x)]


def pooled(x, y):
    return st.ttest_ind(clean(x), clean(y)).pvalue


def healthy(x):
    x = clean(x)
    return st.ttest_ind_from_stats(
        x.mean(), x.std(ddof=1), len(x), 3.9, 0.8 * np.sqrt(6), 6
    ).pvalue


def test(x, y):
    valid = np.isfinite(x + y)
    r, pval = st.pearsonr(x[valid], y[valid])
    return [int(valid.sum()), r * r, pval]


# 2020 Tables 1 and S1. Separate measurements in printed order. Missing recurrence
# status is -1. The local event counts despite a later NED outcome.
volume = numbers(
    "663 588 8 - 9 539 - 198 364 117 144 630 759 129 113 525 151 2947 4 3289 27 38 576 9 61 68 70 2160 506"
)
surgery = numbers(
    "9.5 15 - 13.8 9.3 15.8 - 13.3 - 2.3 4 - 4 16.1 5.5 4.3 14.5 5.8 4.3 27.5 2.5 2.8 35.25 6.5 8.6 24.5 14.3 43.6 4.05"
)
post = numbers(
    "5.5 7.8 2 3.2 12 7.3 7.5 9.3 9.25 6.3 2 4 3 10.9 7 4.8 4.3 30 9.5 10.8 15.3 4.5 17.3 7.8 7.6 - 19.7 - -"
)
at_event = numbers(
    "6.5 - 3.5 3.2 - - 16.9 - 16 - 7.75 3 - - - - - 16.75 - 17 - - - - - - - - -"
)
rec = numbers("1 0 1 1 0 0 1 0 1 0 1 -1 0 0 0 0 -1 1 0 1 1 0 0 0 0 0 0 0 0")
wide = numbers("0 0 1 0 1 1 1 1 1 1 0 1 1 1 1 0 1 0 1 1 1 1 1 1 1 0 1 1 1")
grades = np.array(list("3U2321U2322322233333232223323"))
subtype = np.array(
    [
        "MFS",
        "ExMC",
        "UPS",
        "LMS",
        "SS",
        "MFS",
        "HS",
        "MLS",
        "UPS",
        "UPS",
        "MFS",
        "UPS",
        "DDLS",
        "UPS",
        "MFS",
        "LMS",
        "ES",
        "UPS",
        "MFS",
        "LMS",
        "UPS",
        "MFS",
        "DDLS",
        "MFS",
        "LMS",
        "MFS",
        "MFS",
        "MFS",
        "LMS",
    ]
)
assert (
    len(volume)
    == len(surgery)
    == len(post)
    == len(rec)
    == len(wide)
    == len(grades)
    == len(subtype)
    == 29
)
assert (subtype == "ExMC").sum() == 1
near((post / surgery - 1)[subtype == "ExMC"], [-0.48])
near(desc(volume)[:2], [27, 544.1481])
near(desc(surgery), [25, 12.284, 2.1233, 9.3, 2.3, 43.6])
near(desc(post), [26, 8.7942, 1.2187, 7.55, 2, 30])
near(test(volume, surgery), [24, 0.18529, 0.03575], 5)
for strata, prob in [(grades, 0.91838), (subtype, 0.96029)]:
    groups = [clean(surgery[strata == g]) for g in sorted(set(strata) - {"U", "HS"})]
    near(st.f_oneway(*groups).pvalue, prob, 5)
delta = post - surgery
match = np.isfinite(delta)
near(desc(surgery[match]), [22, 10.6795, 1.7721, 8.95, 2.3, 35.25])
near(desc(post[match]), [22, 9.3591, 1.3859, 7.7, 2, 30])
near(
    [
        clean(delta).mean(),
        clean(delta[post != 30]).mean(),
        st.ttest_rel(surgery[match], post[match]).pvalue,
    ],
    [-1.3205, -2.5357, 0.5113],
)
near(
    [pooled(x[rec == 1], x[rec == 0]) for x in (surgery, post, delta)],
    [0.67178, 0.85058, 0.64817],
    5,
)
near([pooled(x[wide == 1], x[wide == 0]) for x in (post, delta)], [0.96902, 0.65976], 5)
near(
    st.ttest_ind(
        clean(delta[rec == 1]), clean(delta[rec == 0]), equal_var=False
    ).pvalue,
    0.75303,
    5,
)
near(desc(post[rec == 1]), [9, 9.5056, 2.9529, 7.5, 2, 30])
near(desc(delta[rec == 0]), [15, -1.5033, 1.6095, 0.5, -17.95, 5.4])
events = (rec == 1) & np.isfinite(at_event)
for keep, ref in [
    (events, [8, 8.78125, 10.95, 2.16875, 0.41225]),
    (events & (post != 30), [7, 5.75, 10.12143, 4.37143, 0.01696]),
]:
    a, b = post[keep], at_event[keep]
    near(
        [len(a), a.mean(), b.mean(), (b - a).mean(), st.ttest_rel(a, b).pvalue], ref, 5
    )
assert ((rec == -1) & np.isfinite(at_event)).sum() == 1
assert (date(2016, 1, 20) - date(2015, 6, 29)).days == 205
assert [
    (d - date(2016, 3, 16)).days
    for d in [
        date(2016, 5, 23),
        date(2016, 9, 12),
        date(2016, 12, 19),
        date(2017, 5, 15),
    ]
] == [68, 180, 278, 425]
assert 12 / 2407 < 0.005 and round(1200 / 2407, 1) == 0.5
assert round(100 * 4 / 24) == 17 and round(100 * 13 / 71) == 18
assert 9 + sum([5, 6, 4, 4, 4, 2, 3, 1, 2]) == 40
assert (2 + 1) / (8 + 10) == 3 / 18
near((864 + 1488) * 100 / 5230, 44.9713)
# Figure 3 dates are used only as within-report intervals, in days.
assert (date(2016, 6, 20) - date(2015, 11, 4)).days == 229
assert (date(2016, 6, 20) - date(2015, 9, 9)).days == 285
assert (date(2017, 6, 7) - date(2017, 2, 8)).days == 119
assert (date(2017, 6, 7) - date(2016, 5, 26)).days == 377
# 2018 Table 1 in print order. First five include the ambiguous result.
burden = numbers("329 70 194 44 98 218 187 97 342 164 25")
dna = numbers("105.9 26.6 62.6 9 89.4 90.7 37.6 40.6 38.1 10.5 21.1")
grade = numbers("1 2 3 3 3 3 3 2 - - 3")
near(desc(dna), [11, 48.3727, 10.2119, 38.1, 9, 105.9])
near(burden.mean(), 160.7273)
near([healthy(x) for x in (dna, surgery, post)], [0.00639, 0.06704, 0.06897], 5)
assert all(pooled(dna, x) < 0.0001 for x in [surgery, post])
for sl, expected in [
    (slice(None), [11, 0.26059, 0.10861]),
    (slice(5), [5, 0.60856, 0.11962]),
    (slice(1, 5), [4, 0.33852, 0.41818]),
]:
    near(test(burden[sl], dna[sl]), expected, 5)
near(
    [pooled(x[i:5], x[5:]) for i in (0, 1) for x in (burden, grade)],
    [0.71906, 0.50972, 0.27997, 1],
    5,
)
assert (
    round(100 * 4 / 11) == 36
    and round(100 * 5 / 11) == 45
    and round(100 * 36 / 6926) == round(100 * 17 / 2532) == 1
)


def data(name):
    with (here / (name + ".csv")).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


checks = data("checks")
cov = data("coverage")
links = data("passages")
assert [r["id"] for r in checks] == [
    f"twoblood-{i:02d}" for i in range(1, len(checks) + 1)
]
assert all(all(r.values()) for r in checks + cov)
assert all(
    r["report"] in {v["doi"].lower() for v in index["identifiers"].values()}
    for r in checks
)
assert len(links) == 32 and len({r["pmid"] for r in links}) == 27
for record in ("PMID:32599895", "PMID:29535826"):
    assert {r["area"] for r in cov if r["record"] == record} == {
        "text",
        "figures",
        "tables",
        "results",
        "supplements",
        "linked sources",
    }
print(
    len(checks),
    "checks,",
    len(cov),
    "coverage entries,",
    len(links),
    "citation links. Numeric checks passed.",
)


def verify(raw):
    import lxml.etree as et
    from openpyxl import load_workbook

    def text(x):
        return " ".join("".join(x.itertext()).split())

    def column(t, i):
        return numbers([x[i] for x in t])

    def tables(k):
        return [
            [[text(t) for t in row] for row in item.xpath(".//tr")]
            for item in et.parse(str(raw / k)).xpath("//table-wrap")
        ]

    for k, resp in index["items"].items():
        if "sha256" in resp:
            assert (
                hashlib.sha256((raw / k).read_bytes()).hexdigest() == resp["sha256"]
            ), k
    for k in ("0", "1"):
        assert (
            json.loads((raw / ("updates" + k)).read_bytes())["message"]["total-results"]
            == 0
        )
        pmids = json.loads((raw / ("pe" + k)).read_bytes())["linksets"][0][
            "linksetdbs"
        ][0]
        assert set(pmids["links"]) == {
            r["pmid"] for r in links if r["source"] == ["32599895", "29535826"][int(k)]
        }
    assert not et.parse(str(raw / "pm")).xpath("//CommentsCorrections")
    for r in links:
        if r["ref"]:
            doc = et.parse(str(raw / r["pmcid"]))
            assert doc.xpath("count(//xref[@rid=$id])", id=r["ref"]) == int(
                r["instances"]
            )
            ref = doc.xpath("//ref[@id=$id]", id=r["ref"])[0]
            assert r["source"] in text(ref) or index["identifiers"][
                main[int(r["source"] == "29535826")]
            ]["doi"] in text(ref)
    nct = json.loads((raw / "nct").read_bytes())
    protocol = nct["protocolSection"]
    assert protocol["designModule"]["enrollmentInfo"] == {"count": 77, "type": "ACTUAL"}
    assert protocol["outcomesModule"]["primaryOutcomes"][0]["timeFrame"] == "18 months"
    assert "highgrade" in protocol["eligibilityModule"]["eligibilityCriteria"]
    assert protocol["statusModule"]["overallStatus"] == "TERMINATED"
    assert not nct.get("hasResults")
    a, b, c, d = tables(main[0])
    a = a[1:]
    assert len(a) == 29 and a[1][2] == "ExMC (unknown)"
    assert [x[2].split()[0] for x in a] == list(subtype)
    assert [x[2].split("(")[1][0].upper() for x in a] == list(grades)
    near(column(a, 3), volume)
    for k, n, count in [("V2", 9, 40), ("ddPCR", 8, 30), ("V345", 10, 13)]:
        selected = [x for x in a if k in x[9]]
        assert len(selected) == n
        assert sum(sum(map(int, re.findall(r"\d+", x[8]))) for x in selected) == count
    assert len([x for x in a if x[9] != "/"]) == 26
    assert c[1][1] == "VWDE" and c[1][-1] == "N" and len(c) == 13
    assert sum(x[-1] == "Y" for x in c) == 2
    for row, (count, depth) in zip(
        b[2:],
        [(51, 5477), (14, 1628), (12, 2407), (174, 30247), (204, 30344), (4537, 25409)],
        strict=True,
    ):
        assert str(depth) in row
        pos = row.index(str(depth))
        assert sum(map(int, re.findall(r"\d+", row[pos + 1].split("(")[0]))) == count
    for j, row in enumerate(d[2:]):
        pos = row.index(next(x for x in row if "+/" in x))
        for i in [pos, pos + 3]:
            v = (
                100
                * sum(map(int, re.findall(r"\d+", row[i].split("(")[0])))
                / int(row[i - 1])
            )
            reported = float(
                re.search(r"(\d+\.\d+)%", row[i + 1] if i == pos else row[i])[1]
            )
            if j == 2 and i == pos:
                near([v, reported], [44.9713, 44.21])
            else:
                near(v, reported, 2)
    with ZipFile(raw / "s01") as pack:
        docs = [
            et.fromstring(ZipFile(io.BytesIO(pack.read(f))).read("word/document.xml"))
            for f in pack.namelist()
            if f.endswith(".docx")
        ]
    methods = next(doc for doc in docs if doc.findall(".//{*}tbl"))

    def cell(x):
        return "".join(t.text or "" for t in x.findall(".//{*}t")).strip()

    s = [
        [[cell(x) for x in row.findall("{*}tc")] for row in t.findall("{*}tr")]
        for t in methods.findall(".//{*}tbl")
    ]
    assert [len(t) for t in s] == [31, 47, 14, 48, 34, 5]
    for j, pos, length_n, mean_n, lo, hi in [
        (1, -1, 6, 84.0222, 65, 96),
        (3, -2, 16, 47.0652, 31, 59),
    ]:
        lengths = column(s[j][2:], pos)
        near([min(lengths), max(lengths), lengths.mean()], [lo, hi, mean_n])
        assert (
            sum(
                bool(r.findall(".//{*}i"))
                for r in methods.findall(".//{*}tbl")[j].findall("{*}tr")[2:]
            )
            == length_n
        )
    s1 = s[0][2:]
    assert [x[0] for x in s1] == [x[0] for x in a]
    for j, v in [(5, surgery), (6, post), (8, at_event)]:
        near(column(s1, j), v)
    near([int(x[3].endswith("Wide")) for x in s1], wide)
    near(
        [
            {"no": 0, "unknown": -1, "local": 1, "metastatic": 1}[x[7].lower()]
            for x in s1
        ],
        rec,
    )
    assert s1[1][4] == "30.1" and s1[1][9] == "NED" and s1[20][4:11:6] == ["8.8", "30"]
    assert [x[0].split()[0] for x in s[2][2:]] == [
        x[1] if len(x) == 9 else x[0] for x in c[1:]
    ]
    screened = [r for r in s[4][2:] if r[1].strip()]
    assert len(screened) == 30 and sum(r[9].startswith("yes") for r in screened) == 4
    assert [r[11] for r in screened if r[1] == "PLAG1"] == ["yes 45%"]
    u, v = tables(main[1])
    u = u[1:]
    near(column(u, 4), grade)
    near(column(u, 5), dna)
    near(column(u, 6), burden)
    near(desc(column(u, 2))[:2], [11, 68.0909])
    assert (min(column(u, 2)), max(column(u, 2))) == (46, 86)
    assert sum(x[1] == "F" for x in u) == 5
    assert [x[0] for x in u if x[8] == "Y"] == list("12345")
    assert [x[0] for x in u if x[7] == "SD"] == ["11"]
    assert [x[0] for x in u if x[7] == "PD"] == ["2", "4", "6", "8", "9", "10"]
    assert "myxoid" in u[7][3] and "myxoid" not in u[3][3]
    assert sum(x[9] != "n/a" for x in u) == 6
    for row in v[2:]:
        for i in [-12, -9, -6, -3]:
            assert round(100 * int(row[i + 1]) / int(row[i])) == int(row[i + 2])
        reps = re.findall(r"(\d+)/(\d+) \((\d+)%\)", row[-13])
        if reps:
            assert [sum(int(x[j]) for x in reps) for j in (1, 0)] == list(
                map(int, row[-12:-10])
            )
            assert all(round(100 * int(x) / int(y)) == int(z) for x, y, z in reps)

    def excel(k):
        with (raw / k).open("rb") as f:
            return list(load_workbook(f, data_only=True, read_only=True).active.values)

    genes, entries = excel("s12")[1:], excel("s13")[3:]
    assert len(genes) == 57 and len({g[3].split("_")[0] for g in genes}) == 13
    assert (
        len(entries),
        len(set(entries)),
        len({r[-1].split("_")[0] for r in entries}),
        len({r[:4] for r in entries}),
    ) == (9600, 3521, 3521, 1917)
    assert {r[-1] for r in entries if r[2] == 178921495} == {
        "COSM1666843_S326F",
        "COSM1666844_S326F",
    }
    print("Hashes, source rows, links, supplements and registry passed.")


if len(sys.argv) > 1:
    verify(Path(sys.argv[1]))
