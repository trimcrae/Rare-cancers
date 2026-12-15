"""Check site overlap bounds, radiation denominators and source coverage."""

import csv
import hashlib
import json
import re
import subprocess
import sys
from collections import Counter
from itertools import product
from pathlib import Path
from statistics import median
from zipfile import ZipFile

base = Path(__file__).resolve().parent
refs = json.loads((base / "sources.json").read_text())


def read(name):
    with (base / name).open() as f:
        return list(csv.reader(f))[1:]


def key(s):
    return re.sub("[^a-z]", "", s.lower())


def extract(raw):
    from lxml import etree as et

    def txt(e):
        return " ".join("".join(e.itertext()).split()) if e is not None else ""

    def tabs(k):
        return [
            [[txt(c) for c in r] for r in t.xpath(".//tr")][1:]
            for t in et.parse(str(raw / k)).xpath("//table-wrap")
        ]

    def supp(i):
        with ZipFile(raw / f"s{i}") as z:
            d = et.fromstring(z.read("word/document.xml"))
            return [
                [txt(c) for c in r.xpath('./*[local-name()="tc"]')]
                for r in d.xpath('//*[local-name()="tr"]')
            ][1:]

    main = tabs("PMC9303001")[0]
    sites = [{key(r[0]): r[1:] for r in supp(i)} for i in [3, 4, 5, 6]]
    assert len(main) == 39
    assert all(len(m) == 38 for m in sites)
    result = []
    for label, neg, pos, n, pct in main:
        if key(label) == "epithelioidsarcoma":
            assert [pos, n] == ["30", "171"]
            continue
        row = [label, n, pos]
        assert int(neg) + int(pos) == int(n)
        for m in sites:
            no, yes, total, _ = m[key(label)]
            assert total == n and int(no) + int(yes) == int(n)
            row.append(yes)
        result.append(row)
    assert [r[2:4] for r in supp(1) if "myxoid chondrosarcoma" in r[1].lower()] == [
        ["9231", "459"]
    ]
    assert [r[1:4] for r in supp(7) if "myxoid chondrosarcoma" in r[0].lower()] == [
        ["92", "7", "99"]
    ]
    t = tabs("PMC11544818")
    assert len(t[3]) == 20 and sum(x[1] == "STS" for x in t[3]) == 11
    assert Counter(
        sum(bool(y) for y in x[4:16]) for x in t[3] if x[2] == "Metastatic"
    ) == Counter([1, 2, 3, 3])
    return result, t[2]


def endpoints():
    rows = read("sites.csv")
    assert len(rows) == 38 and [sum(map(int, col)) for col in list(zip(*rows))[1:]] == [
        35987,
        4299,
        1160,
        205,
        1571,
        2744,
    ]
    for r in rows:
        n, u, *v = map(int, r[1:])
        assert n >= u and max(v) <= u <= sum(v)
    (emc,) = [r for r in rows if "myxoid chondrosarcoma" in r[0].lower()]
    n, u, b, br, li, l = map(int, emc[1:])
    assert (n, u, b, br, li, l) == (164, 25, 6, 1, 1, 23)
    assert (max(0, l + b - u), min(l, b)) == (4, 6)
    # For every candidate intersection, place each singleton organ event
    # anywhere among the 25. Require all 25 to appear at a recorded site.
    sol = set()
    for j in range(b + 1):
        lungs = set(range(l))
        bone = set(range(j)) | set(range(l, l + b - j))
        for x, y in product(range(u), repeat=2):
            if lungs | bone | {x, y} == set(range(u)):
                sol.add((len(lungs & bone), len(lungs - (bone | {x, y}))))
    assert {z[0] for z in sol} == {4, 5, 6}
    print("Liu, feasible (bone plus lung, lung alone among four sites)", sorted(sol))
    episodes = read("episodes.csv")
    sizes = [int(x[1]) for x in episodes] + [0]
    assert all(sum(map(int, r[2:])) == int(r[1]) for r in episodes)
    counts = [i + 1 for i in range(12) for _ in range(sizes[i] - sizes[i + 1])]
    assert (
        len(counts) == 102
        and sum(counts) == 546
        and median(counts) == 5
        and sizes[4] == 61
    )
    a = [168, 18, 24, 61, 3]
    assert sum(a) == 274
    matches = [
        n
        for n in range(168, 277)
        if [round(100 * x / n, p) for x, p in zip(a, [1, 1, 1, 0, 1])]
        == [61.3, 6.6, 8.8, 22, 1.1]
    ]
    assert matches == [274] and 276 - sum(a[:-1]) == 5
    assert 102 - 60 == 22 + 20 == 42
    print(
        "Longhi, common denominator", matches, "median relapse number", median(counts)
    )
    fig = [3, 7, 11, 18, 15, 14, 11, 12, 8, 0, 2, 1]
    v = [i for i, n in enumerate(fig, 1) for _ in range(n)]
    assert len(v) == 102 and median(v) == 5
    delta = [sum(fig[i:]) - sizes[i] for i in range(12)]
    assert delta == [0, 0, 0, 4, 2, 4, 1, 2, 1, 0, 0, 0] and sum(delta) == 14
    assert all(
        median([n - 1 for n in hist]) == 4 and min(hist) == 1 for hist in [counts, v]
    )
    assert all(z <= c for z, c in zip(delta, fig))
    print("Figure 1 total, events, >=5:", len(v), sum(v), sum(fig[4:]))


def search(raw):
    from lxml import etree as et

    def j(k):
        return json.loads((raw / k).read_text())

    ids = {}
    for k in ("pm0", "pm1"):
        for x in j(k)["esearchresult"]["idlist"]:
            ids.setdefault("PMC" + x, []).append(k)
    for k in ("long0", "long1"):
        for x in j(k)["resultList"]["result"]:
            ids.setdefault(x.get("pmcid") or x["source"] + x["id"], []).append(k)
    pm = {}
    for k in ("pub0", "pub90", "pub180"):
        for a in et.parse(str(raw / k)).findall("PubmedArticle"):
            p = a.findtext("MedlineCitation/PMID")
            pm[p] = a.findtext('.//ArticleId[@IdType="pmc"]') or "MED" + p
    for k in ["q1", "q2", "q3"]:
        for x in j(k)["esearchresult"]["idlist"]:
            ids.setdefault(pm[x], []).append(k)
    result = []
    for k, queries in sorted(ids.items()):
        flag = "unavailable" if k.startswith("PMC") else "index only"
        if (raw / k).exists():
            body = et.parse(str(raw / k)).find("body")
            if body is None:
                flag = "no body"
            else:
                s = " ".join("".join(body.itertext()).split())
                flag = (
                    "flag"
                    if re.search(
                        r"(?:myxoid|extraskeletal)[ -]+chondrosarcoma|\bNR4A3\b|\bEMCs?\b",
                        s,
                        re.IGNORECASE,
                    )
                    else "no flag"
                )
                extended = " ".join(
                    " ".join(t.itertext())
                    for t in body.getroottree().xpath(
                        "//floats-group|//table-wrap|//fig/caption"
                    )
                )
                if flag == "no flag" and re.search(
                    r"(?:myxoid|extraskeletal)[ -]+chondrosarcoma|\bNR4A3\b|\bEMCs?\b",
                    extended,
                    re.IGNORECASE,
                ):
                    flag = "additional table or caption"
        result.append([k, " ".join(queries), flag])
    return result


if __name__ == "__main__":
    endpoints()
    inv = read("screen.csv")
    assert len({r[0] for r in inv}) == len(inv)
    print("Screen", len(inv), Counter(r[2] for r in inv))
    if len(sys.argv) > 1:
        from lxml import etree as et
        from lxml import html

        raw = Path(sys.argv[1])
        for k, r in refs.items():
            if r.get("sha256"):
                assert (
                    hashlib.sha256((raw / k).read_bytes()).hexdigest() == r["sha256"]
                ), k
        assert search(raw) == inv
        assert extract(raw) == (read("sites.csv"), read("episodes.csv"))
        art = et.parse(str(raw / "PMC11544818"))
        assert not art.xpath("//supplementary-material")
        assert (
            sum(
                int(x.xpath("./td[last()]")[0].text)
                for x in art.xpath("//table-wrap[2]//tr")
                if "Myxoid Chondrosarcoma" in "".join(x.itertext())
            )
            == 5
        )
        pdf = subprocess.check_output(
            ["pdftotext", "-layout", str(raw / "PMC11544818pdf"), "-"], text=True
        )
        for source in (
            pdf,
            "".join(art.getroot().itertext()),
            html.parse(str(raw / "longpub")).getroot().text_content(),
        ):
            s = " ".join(source.split())
            for bit in (
                "All 102 patients received SBRT",
                "168 (61.3%)",
                "18 (6.6%)",
                "24 (8.8%)",
                "61 (22%)",
                "three patients",
                "276 nodules",
                "Extra-skeletal Myxoid Chondrosarcoma",
            ):
                assert bit in s, bit
        assert json.loads((raw / "upd").read_text())["message"]["total-results"] == 0
        print("Raw extraction and source checks passed")
        for k, want in [
            ("PMC10073839", ["Extraskeletal myxoid chondrosarcoma", "1", "0", "1"])
        ]:
            src = et.parse(str(raw / k))
            assert want in [
                [" ".join("".join(c.itertext()).split()) for c in row]
                for row in src.xpath("//tr")
            ]
