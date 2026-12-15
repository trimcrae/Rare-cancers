"""Reconstruct review cross-references and model inputs."""

import csv
import hashlib
import json
import re
import sys
from collections import Counter
from math import log
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

root = Path(__file__).resolve().parent


def txt(e):
    return " ".join("".join(e.itertext()).split())


def norm(last):
    return last.lower().removeprefix("da silva ").strip()


def read(f):
    return list(csv.reader((root / f).open()))[1:]


def markers(path):
    from PIL import Image

    im = Image.open(path).convert("RGB")
    assert im.size == (2802, 10000)
    colors = {"L": (0, 190, 0), "M": (235, 211, 0), "S": (193, 0, 0), "C": (129, 0, 0)}

    def label(x, y):
        votes = Counter()
        for u in range(-45, 46, 6):
            for v in range(-45, 46, 6):
                pixel = im.getpixel((x + u, y + v))
                match = min(
                    colors,
                    key=lambda k: sum(
                        (a - b) ** 2 for a, b in zip(pixel, colors[k], strict=True)
                    ),
                )
                votes[match] += 1
        return votes.most_common()[0][0]

    return [
        "".join(
            label(round(1023 + 233.25 * j), round(299 + 156.34 * i)) for j in range(8)
        )
        for i in range(58)
    ]


refs = {int(z[0]): z for z in read("references.csv")}
bias = read("bias.csv")
risk = {int(t[1]): t[3] for t in bias}
table = read("crosswalk.csv")
outcomes = read("survival.csv")
if not __debug__:
    raise RuntimeError("Re-run without -O")
assert set(refs) == set(risk) == {5, 11, 12, *range(21, 76)}
assert (
    len({t[4] for t in refs.values()}) == 58
    and len({t[5].lower() for t in refs.values() if t[5]}) == 56
)
assert [int(r[0]) for r in table] == list(range(1, 54))
assert Counter(risk.values()) == Counter(L=14, M=24, S=18, C=2)
assert {n for n in risk if risk[n] == "C"} == {51, 62}
assert {int(n) for _, n, domains, _ in bias if domains == "SLLLLLL"} == {
    24,
    51,
    54,
    58,
    64,
    71,
}
for row, name, y, printed, matched, *_ in table:
    candidates = [
        n
        for n, (_, code, last, yr, *_) in refs.items()
        if norm(last) == norm(name)
        and (yr == y or (last == "Charrier" and (yr, y) == ("2025", "2024")))
    ]
    assert candidates == [int(matched)] and int(refs[int(matched)][1][1:]) == 5 * int(
        printed
    )
assert {n for n in refs} - {int(r[4]) for r in table} == {21, 22, 23, 24, 74}
assert {int(r[3]) for r in table if r[3] == r[4]} == {5, 11, 12, 72}
assert len({r[3] for r in table}) == 53


def groups(col):
    return [risk[int(r[col])] for r in table]


pairs = list(zip(groups(3), groups(4), strict=True))
assert Counter(groups(3)) == Counter(groups(4)) == Counter(L=14, M=22, S=15, C=2)
assert sum(x != y for x, y in pairs) == 33
assert sum((x in "SC") != (y in "SC") for x, y in pairs) == 26
assert [sum(int(r[j]) for r in table) for j in (5, 6, 7)] == [5021, 4113, 608]
assert sum(int(r[8]) > 0 for r in table) == 18
assert [r[1] for r in table if r[9] == "1"] == ["Tetta", "Schur"]
assert {int(r[4]) for r in table if r[0] not in {t[0] for t in outcomes}} == {
    25,
    26,
    38,
    50,
    58,
    64,
}
print(
    "53 rows, 49 shifted numbers, 33 changed risk categories, 26 cross grouped boundary"
)
for col in (4, 3):
    counts = []
    for mode, j in [("surgery", 6), ("SBRT", 7)]:
        values = []
        for r in table:
            if risk[int(r[col])] == "C":
                continue
            ts = [
                (int(t), -log(float(s) / 100))
                for row, m, t, s in outcomes
                if row == r[0] and m == mode
            ]
            if not ts:
                continue
            size = int(r[j])
            assert size > 0
            rates = (
                sum(y / x for x, y in ts) / len(ts),
                sum(x * y for x, y in ts) / sum(x * x for x, _ in ts),
            )
            values.append((size, rates))
        n = sum(z[0] for z in values)
        counts.append((len(values), n))
        print(
            "author-year" if col == 4 else "printed",
            mode,
            len(values),
            n,
            [round(sum(k * p[l] for k, p in values) / n, 5) for l in range(2)],
        )
    assert counts == ([(35, 3570), (12, 539)] if col == 4 else [(34, 3014), (13, 561)])


def carvesource(cache):
    for key, rec in json.loads((root / "sources.json").read_text()).items():
        if rec.get("sha256"):
            assert (
                hashlib.sha256((cache / key).read_bytes()).hexdigest() == rec["sha256"]
            ), key
    article = ET.parse(cache / "PMC12804006")
    people = {
        m.findtext("MedlineCitation/PMID"): m
        for m in ET.parse(cache / "included").findall("PubmedArticle")
    }
    assert set(people) == {r[4] for r in refs.values()}
    for n, (ref, identifier, name, yr, pmid, doi) in refs.items():
        z = article.findall(".//ref-list/ref")[n - 1]
        assert [
            z.findtext("label"),
            z.get("id"),
            z.findtext(".//surname"),
            z.findtext(".//year"),
            z.findtext('.//pub-id[@pub-id-type="pmid"]'),
            z.findtext('.//pub-id[@pub-id-type="doi"]') or "",
        ] == refs[n]
        m = people[pmid]
        assert norm(name) == norm(m.findtext(".//Author/LastName"))
        assert yr == m.findtext(".//JournalIssue/PubDate/Year")
        assert doi.lower() == (m.findtext('.//ArticleId[@IdType="doi"]') or "").lower()
    assert people["39477731"].findtext(".//ArticleDate/Year") == "2024"
    with ZipFile(cache / "mmc5.docx") as z:
        doc = ET.fromstring(z.read("word/document.xml"))
    rows = [[txt(c) for c in r.findall("{*}tc")] for r in doc.findall(".//{*}tr")][2:-1]
    points = []
    for record, r in zip(table, rows, strict=True):
        i, name, year, num = record[:4]
        assert r[0].startswith(year) and name in r[0] and r[0].endswith("[" + num + "]")
        assert record[5:] == [
            r[2],
            *(v.split("/")[0].strip() or "0" for v in r[4:6]),
            str(r[3].lower().count("chondrosarcoma")),
            str(int("myxoid" in r[3].lower())),
        ]
        for j, arm in [(18, "surgery"), (19, "SBRT")]:
            pts = re.findall(r"([\d.]+) \((\d+) yr\)", r[j])
            assert pts or r[j] in ("", "N/A")
            points.extend([i, arm, t, s] for s, t in pts)
    assert points == outcomes
    assert rows[4][19] == "37.0 (5 yr)"
    assert [d + v for _, _, d, v in bias] == markers(cache / "mmc2.jpg")
    ordered = [
        int(txt(x).strip("[]"))
        for x in article.findall('.//p[@id="p0340"]/xref[@ref-type="bibr"]')
    ]
    assert set(ordered[:38]) == {n for n in risk if risk[n] in "LM"}
    assert set(ordered[38:58]) == {n for n in risk if risk[n] in "SC"}
    assert ordered[58:60] == [51, 62]
    assert json.loads((cache / "upreview").read_text())["message"]["total-results"] == 0
    print(
        "Verified source hashes, references, article, outcomes, PubMed and bias cells."
    )


if len(sys.argv) > 1:
    carvesource(Path(sys.argv[1]))
lookup = [
    [
        "supplement_row",
        "study",
        "printed_number",
        "published_first_author_at_printed_number",
        "matched_number",
        "published_first_author",
        "pubmed",
        "bias_by_printed_number",
        "bias_by_name",
    ]
]
labels = {"C": "critical", "L": "low", "M": "moderate", "S": "serious"}
for i, name, year, p, m, *_ in table:
    wrong, right = refs[int(p)], refs[int(m)]
    lookup.append(
        [
            i,
            f"{name} {year}",
            p,
            wrong[2],
            m,
            right[2],
            f"https://pubmed.ncbi.nlm.nih.gov/{right[4]}/",
            labels[risk[int(p)]],
            labels[risk[int(m)]],
        ]
    )
assert lookup == list(csv.reader((root / "lookup.csv").open()))
