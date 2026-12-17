"""Replay the blinded calculations and then test source-dependent comparisons."""

import csv
import hashlib
import json
import re
import sys
from math import isclose, prod
from pathlib import Path

from exact import frequency, two_rows
from scipy.stats import chi2_contingency, fisher_exact

HERE = Path(__file__).resolve().parent


def read(name):
    with (HERE / name).open(encoding="utf8") as file:
        return list(csv.DictReader(file))


def transcribed():
    for line in (HERE / "freeze.txt").read_text().splitlines():
        digest, name = line.split()
        assert hashlib.sha256((HERE / name).read_bytes()).hexdigest() == digest
    checks = read("checks.csv")
    coverage = read("coverage.csv")
    links = read("passages.csv")
    sources = json.loads((HERE / "sources.json").read_text())
    assert list(checks[0]) == [
        "id",
        "report",
        "stream",
        "domain",
        "locator",
        "reported",
        "test",
        "status",
        "reader_guidance",
        "root",
    ]
    assert list(coverage[0]) == ["record", "area", "locator", "assessment", "outcome"]
    assert all(
        r["report"] == "pmid:40668466"
        and r["stream"] == "secondary"
        and r["root"].startswith("images-")
        and r["id"] == f"shiimages-{i:02d}"
        and r["status"]
        in {"conditional", "compatible", "conflict_as_printed", "unresolved"}
        and all(r.values())
        for i, r in enumerate(checks, 1)
    )
    assert len(checks) == 17
    assert {r["area"] for r in coverage} == {
        "text",
        "tables",
        "figures",
        "supplements",
        "linked sources",
        "results",
    }
    assert all(
        r["record"] == "PMID:40668466" and r["outcome"] in {"Checked", "Unresolved"}
        for r in coverage
    )
    assert len(links) == 51 and {int(r["S1"]) for r in links if r["S1"]} == set(
        range(1, 50)
    )
    assert len({r["main"] for r in links}) == 51
    assert all(
        r["record"] in sources["identifiers"]
        and all("sha256" in sources["items"][k] for k in r["keys"].split())
        for r in links
    )
    for item in sources["items"].values():
        assert item["url"].startswith("https://") and item["checked"]
        assert ("sha256" in item) != ("error" in item)
    nums = read("blind.csv")
    outcomes = (HERE / "blind-results.txt").read_text().splitlines()[1:]
    assert len(nums) == len(outcomes) == 27
    data = {}
    flags = []
    for i, (r, output) in enumerate(zip(nums, outcomes, strict=True)):
        table = [list(map(int, r[col].split())) for col in ("n1", "n2")]
        k = r["feature"]
        data[k] = table
        pct = [[100 * x / sum(row) for x in row] for row in table]
        if k == "density":
            pct[1][1] = 33.33
        if k == "visual":
            pct[0] = [3.04, 96.96]
        whole = [list(map(round, row)) for row in pct]
        count = chi2_contingency(table, correction=False)
        percent = chi2_contingency(whole, correction=False)
        exact = two_rows(*table)
        if len(table[0]) == 2:
            assert isclose(exact, fisher_exact(table).pvalue)
        yates = chi2_contingency(table, correction=True)
        name, printed, *stats = output.split()
        assert name == k and printed == r["printed"]
        values = [
            count.statistic,
            count.pvalue,
            exact,
            percent.statistic,
            chi2_contingency(pct, correction=False).statistic,
            yates.statistic,
        ]
        assert stats == [
            f"{x:.{d}f}" for x, d in zip(values, [5, 6, 6, 5, 5, 5], strict=True)
        ]
        if i >= 12:
            flags.append(float(printed) > sum(map(sum, table)))
            assert f"{count.statistic:.3f}" != printed
        expected = percent
        if k in {"gender", "recurrence"}:
            expected = count
        if k in {"metastasis", "sore_throat"}:
            expected = yates
        stat, p = expected[:2]
        if k == "metastasis":
            p = exact
        if k == "location":
            stat, q = frequency(whole)
            assert isclose(stat, 55.55038073922)
            assert isclose(frequency(table)[0], 18.503583693)
            assert isclose(percent.statistic, 52.874785909)
            assert isclose(exact, 0.001573112524)
            p = two_rows(*whole)
            bound = q * prod(1 + x for x in sorted(map(sum, zip(*whole)))[:-1])
            assert isclose(p, 8.44729479875e-11) and p < bound < 3.43e-9
        assert f"{stat:.3f}" == printed
        assert ("<0.001" if p < 0.001 else f"{p:.3f}") == r["published_p"]
    assert sum(flags) == 7
    control = [[0, 1, 0], [8, 1, 8]] + [[0, 1, 0]] * 5 + [[1, 0, 1]] * 2
    assert round(frequency(control)[0], 3) == 19.721
    a, b = data["location"]

    def shift(row, source, target=None):
        new = row.copy()
        new[source] -= 1
        if target is not None:
            new[target] += 1
        return new

    x = shift(a, 4)
    y = shift(b, 1, 0)
    for i, j, test in [
        (a, y, ".001120"),
        (x, b, ".000372"),
        (x, shift(y, 0, 6), ".000089"),
    ]:
        assert round(two_rows(i, j), 6) == float(test) and test in checks[2]["test"]
    t, u = data["t2"]
    c, d = data["csf"]
    for row1, row2, expect, index in [
        (t, shift(u, 1, 2), ".001110", 10),
        (t, shift(shift(u, 1, 2), 1, 2), ".003543", 10),
        (shift(t, 2), u, ".000328", 12),
        (shift(c, 0), d, ".002229", 12),
        (shift(c, 0, 1), d, ".003607", 12),
    ]:
        assert (
            round(two_rows(row1, row2), 6) == float(expect)
            and expect in checks[index]["test"]
        )
    return nums, data, links, sources


def validate_sources(raw, nums, data, links, sources):
    import pymupdf
    from docx import Document
    from lxml import etree, html

    for key, item in sources["items"].items():
        if "sha256" in item:
            assert (
                hashlib.sha256((raw / key).read_bytes()).hexdigest() == item["sha256"]
            ), key

    def web(name):
        return html.parse(str(raw / name))

    def xml(name):
        return etree.parse(str(raw / name))

    def obj(name):
        return json.loads((raw / name).read_bytes())

    def simple(s):
        return " ".join(s.replace("’", "'").split())

    spring = web("spring")
    supp = Document(str(raw / "supp"))
    assert "Pearson chi-square test" in supp.paragraphs[2].text
    assert "preview of subscription content" in web("shi-alt").xpath("string(//main)")
    assert len(set(spring.xpath('//a[contains(@href,"MOESM")]/@href'))) == 1
    assert not obj("upd40668466")["message"]["total-results"]
    assert not obj("m406")["message"].get("update-to")
    assert not obj("epmcfor")["hitCount"]
    assert {r["id"] for r in obj("shi-correct")["resultList"]["result"]} == {
        "40668466",
        "36237268",
    }
    assert not xml("pm").xpath(
        '//PubmedArticle[.//PMID="40668466"]//CommentsCorrections[@RefType="ErratumIn"]'
    )
    for i, v in enumerate(["patchy calcifications", "CD99", "ring and septate"], 1):
        assert v in web(f"figpage{i}").xpath("string(//main)")
    with pymupdf.open(stream=(raw / "ibma").read_bytes(), filetype="pdf") as pdf:
        s = pdf[160].get_text()
        assert all(v in s for v in ["Equation 10.5", "Equation 10.6", "19.721"])
    rows = []
    citations = {}

    def capture(label, i, cells):
        text = [simple(c) for c in cells]
        purpose = next(
            (j for j, c in enumerate(text) if re.match(r"^\d+\s*(?:\(|$)", c)), None
        )
        assert purpose is not None
        results = []
        for j, s in enumerate(text[purpose : purpose + 2], 1):
            results.append(int(re.match(r"\d+", s)[0]))
            ref = re.search(r"\[([^]]+)\]", s)
            citations[label, i, j] = []
            if ref:
                for packed in ref[1].split(","):
                    span = list(map(int, packed.split("-")))
                    citations[label, i, j].extend(range(span[0], span[-1] + 1))
        rows.append((text, results))

    for i, tr in enumerate(web("table1").xpath("//tr")[1:], 1):
        capture("main", i, [c.text_content() for c in tr.xpath("th|td")])
        hrefs = tr.xpath(".//a/@href")
        assert [int(h.split("ref-CR")[-1]) for h in hrefs] == citations[
            "main", i, 1
        ] + citations["main", i, 2]
    for i, row in enumerate(supp.tables[0].rows[1:], 1):
        capture("S1", i, [c.text for c in row.cells])
    assert len(rows) == 49
    counts = [2, 7] + [1] * 10 + [4, 2, 2, 2, 1, 3, 3, 2, 2, 2, 3, 1, 1, 1, 1]
    start = 0
    for n, feature in zip(counts, nums, strict=True):
        group = rows[start : start + n]
        top = group[0][0]
        start += n
        assert top[-2] == feature["printed"] + feature["mark"]
        assert top[-1].replace(" ", "") == feature["published_p"]
        match = re.search(r"n\s*=\s*(\d+)/(\d+)", " ".join(top))
        if match:
            den = list(map(int, match.groups()))
        for j, row in enumerate(data[feature["feature"]]):
            assert sum(row) == den[j]
            assert [entry[1][j] for entry in group] == row[:n]
    assert "3(33.33)" in " ".join(rows[20][0])
    assert "14(3.04)" in " ".join(rows[14][0])
    refs = {
        int(m[1]): simple(p.text)
        for p in supp.paragraphs
        if (m := re.match(r"\[(\d+)\]", p.text))
    }
    assert len(refs) == 49
    for r in links:
        for group, total in [("S1", 30), ("main", 19)]:
            if not r[group]:
                continue
            key = int(r[group])
            ref = (
                refs[key]
                if group == "S1"
                else simple(spring.xpath(f'string(//*[@id="ref-CR{key}"])'))
            )
            assert r["author"] in ref, (key, ref)
            found = [
                str(i)
                for i in range(1, total + 1)
                if key in citations[group, i, int(r["column"])]
            ]
            assert ",".join(found) == r[group + "_rows"]
        k = r["keys"].split()[0]
        if k.startswith("refs"):
            assert r["record"][5:] in {v["id"] for v in obj(k)["resultList"]["result"]}
        if k in ("ref0", "ref38"):
            assert xml(k).xpath(f'//PubmedArticle[.//PMID="{r["record"][5:]}"]')

    def refs_at(i, j=2, group="main"):
        return citations[group, i, j]

    assert [i for i in range(1, 20) if 77 in refs_at(i)] == [2, 4, 10, 17, 18]
    assert 39 in refs_at(7, 1) and 39 in refs_at(7)
    assert refs_at(14) == [41, 81, 85] and refs_at(12) == [11, 12, 40, 43, 75, 76, 81]
    assert len({v for i in range(10, 18) for v in refs_at(i)}) == 19
    assert [i for i in range(10, 18) if len(refs_at(i)) != rows[i - 1][1][1]] == [11]
    assert len(refs_at(11)) == 9
    assert [len(refs_at(i, 1, "S1")) for i in [15, 16, 17]] == [8, 1, 8]
    assert refs_at(6, 2, "S1") == [4] and refs_at(30, 2, "S1") == [25]
    assert [r["id"] for r in obj("nearby")["resultList"]["result"][:2]] == [
        "22234225",
        "22234224",
    ]
    assert [r["pageInfo"] for r in obj("nearby")["resultList"]["result"][:2]] == [
        "929-931",
        "927-929",
    ]
    assert "cholesterol granuloma" in obj("bohra-meta")["message"]["title"][0].lower()
    assert "mesenchymal chondro" in obj("Ramesh-meta")["message"]["title"][0].lower()
    terms = {
        "PMC9131214": [
            "No hemorrhage, calcification or bone destructive lesions",
            "heterogeneously hyperintense",
            "iso-hypointensity",
        ],
        "PMC8672547": [
            "conventional dural chondrosarcoma grade II",
            "malignant mesenchymal tumors such as our case",
        ],
        "PMC11226283": [
            "brightly hyperintense",
            "mild contrast enhancement",
            "subtle ankle",
            "No gliosis or parenchymal edema",
        ],
        "PMC3483328": [
            "heterogeneous high signal",
            "grade II weakness",
            "visual and hearing loss",
        ],
        "PMC5820899": [
            "hypointense zones",
            "second recurrence",
            "rim-like enhancement",
        ],
        "PMC5708947": [
            "severe peritumoral bleeding and edema",
            "destruction of occipital bone",
        ],
        "PMC3055022": ["slightly low density", "high signal intensity on T2"],
        "PMC7162808": ["iso-intense anterior", "hypo-intense posterior"],
        "PMC9473847": ["recurrence of the first tumor", "several metastases"],
        "PMC9552257": ["mild homogeneous enhancement", "rim of CSF"],
        "PMC7195971": ["isodense mass", "patchy enhancement"],
    }
    for name, parts in terms.items():
        article = simple(xml(name).xpath("string(//article)"))
        for part in parts:
            assert part in article, (name, part)
    assert "CSF cleft" not in xml("PMC3483328").xpath("string(//fig[1]/caption)")
    for name, parts in {
        "PMC3743986h": ["iso to hyperintense on T2W"],
        "tyagi": ["anterior skull base", "loss of vision"],
        "Shao": ["脑脊液样信号包绕"],
        "Fu": ["right frontal"],
    }.items():
        s = simple(web(name).xpath("string(//body)"))
        assert all(x in s for x in parts), name
    for key, pmid, terms in [
        (
            "refs25",
            "12181708",
            [
                "female",
                "seizures",
                "hemiplegia",
                "fronto-parietal",
                "parieto-temporal",
                "recurred",
            ],
        ),
        ("refs37", "18976082", ["residual tumor enlarged"]),
        (
            "refs37",
            "15581026",
            ["gait imbalance", "hearing loss", "heterogeneously enhancing"],
        ),
        ("refs37", "34619870", ["Three patients had intracranial lesions"]),
    ]:
        s = next(
            r["abstractText"]
            for r in obj(key)["resultList"]["result"]
            if r["id"] == pmid
        )
        assert all(t in s for t in terms), pmid
    print(
        "Verified source digests, reported inputs, references, direct source passages and manual."
    )


if __name__ == "__main__":
    result = transcribed()
    print(
        "Replayed all 27 comparisons, independent freeze, location formula, exact sums and coding sensitivities."
    )
    if len(sys.argv) > 1:
        validate_sources(Path(sys.argv[1]), *result)
