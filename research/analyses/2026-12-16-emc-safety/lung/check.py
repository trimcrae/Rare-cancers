"""Recalculate counts, test reversals, optionally re-open archived source files."""

import csv
import hashlib
import json
import re
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
book = json.loads((here / "sources.json").read_text())


def rows(name):
    with (here / (name + ".csv")).open() as handle:
        return list(csv.DictReader(handle))


claims = rows("checks")
ids = {p["doi"] or "pmid:" + m for m, p in book["identifiers"].items()}
assert len({p["id"] for p in claims}) == len(claims) == 34
assert all(p["report"] in ids and all(p.values()) for p in claims)
cohorts = rows("cohorts")
assert len(cohorts) == 8 and sum(int(x["sample"]) for x in cohorts) == 1004
assert sum(int(x["operated"]) for x in cohorts) == 940
assert 55 + 19 == 74 and 36 + 20 == 56 and 1004 - 56 == 948
assert 41 + 52 == 93 and 239 + 199 + 164 + 62 + 86 + 49 + 29 + 176 == 1004
assert sorted(
    int(p["reported_5y_subset"]) for p in cohorts if p["reported_5y_subset"]
) == [20, 32, 34, 35, 52, 58]
assert float(cohorts[1]["other_5y_surgical"]) == 8.6
assert [int(p["review_vats_pct"]) for p in cohorts] == [27, 24, 0, 4, 10, 29, 0, 0]
assert 383 + 156 == 490 + 18 + 31 == 539


def fits(total):
    return [
        (i, total - i)
        for i in range(384)
        if 0 <= total - i <= 156
        and round(100 * i / 383) == 10
        and round(100 * (total - i) / 156, 1) == 7.7
    ]


assert fits(490) == [] and fits(49) == [(37, 12)]
assert [round(n * 100 / 539) for n in (341, 184, 397)] == [63, 34, 74]
assert [round(n * 100 / 490, 1) for n in (341, 184, 397)] == [69.6, 37.6, 81]
assert not any(
    round(39700 / n) == 81 and round(18400 / n) == 34 for n in range(397, 540)
)
assert sum([29, 12, 5, 2, 1, 1, 1]) == 14 + 32 + 5 == 51
assert 15 + 14 == 29 and 15 - 9 == 20 - 14 == 6 and round(500 / 51) == 10
assert [round(100 * n / 77, 1) for n in (18, 7, 13, 16)] == [23.4, 9.1, 16.9, 20.8]
assert (
    43 + 20 + 14 == 29 + 30 + 18 == 77
    and 35 + 24 + 13 == 72
    and 35 + 2 * 24 + 3 * 13 == 122
)
assert round(273 / 122, 2) == 2.24 and round(273 / 77, 1) == 3.5
assert sum([126, 30]) == 156 and round(12600 / 156) == 81
passages = rows("passages")
assert len(passages) == 35 and sum(bool(r["xml"]) for r in passages) == 24
assert sum(bool(r["refs"]) for r in passages) == 23
assert sum(int(r["explicit_xrefs"] or 0) for r in passages) == 32
assert [r["pmid"] for r in passages if r["emc_word_or_full"] == "1"] == ["41055792"]
assert [r["pmid"] for r in passages if r["count_word_or_digits"] == "1"] == ["42352405"]


def curve(pdfpath):
    import fitz
    import numpy as np

    with fitz.open(pdfpath, filetype="pdf") as pdf:
        ref = pdf[2].get_images()[0][0]
        im = fitz.Pixmap(fitz.csRGB, fitz.Pixmap(pdf, ref))
    a = np.frombuffer(im.samples, np.uint8).reshape(im.height, im.width, 3).astype(int)
    black = a.max(axis=2) < 60
    green = (a[:, :, 1] > a[:, :, 0] + 30) & (a[:, :, 1] > a[:, :, 2] + 30)
    assert np.where(black.sum(axis=1) > 450)[0].tolist() == [107, 108, 970, 971]
    assert np.where(black.sum(axis=0) > 430)[0].tolist() == [176, 177, 1302, 1303, 1304]
    med = np.where(green[539])[0]
    assert med.tolist() == [472, 473, 474, 475]
    for m, expected in [(60, (671, 714)), (90, (781, 813))]:
        x = round(176.5 + 1126.5 * m / 140)
        y = np.where(green[:, x - 3 : x + 4].any(axis=1))[0]
        assert (min(y), max(y)) == expected
        print(
            m,
            "months, approximate percent",
            [(970.5 - v) * 100 / 863 for v in (max(y), min(y))],
        )
    assert 36.5 < (med.mean() - 176.5) * 140 / 1126.5 < 37.5


def archive(raw):
    from lxml import etree as et

    def clean(e):
        return " ".join("".join(e.itertext()).split())

    def read(k):
        return et.parse(str(raw / k))

    for key, meta in book["items"].items():
        if meta.get("sha256"):
            assert (
                hashlib.sha256((raw / key).read_bytes()).hexdigest() == meta["sha256"]
            ), key
    a = read("PMC8107546")
    assert "1,004 patients having undergone" in clean(a.find(".//body"))
    for i, row in enumerate(cohorts, 1):
        p = read("ful").getroot()[i]
        assert p.findtext(".//PMID") == row["pmid"]
        cells = [clean(e) for e in a.findall(".//table-wrap")[3].findall(".//tr")[i]]
        assert row["operated"] in cells[3] and row["review_vats_pct"] == cells[5]
    assert "Fifty-six (43%) were unoperated" in clean(read("ful").getroot()[2])
    assert "approximately 20 pulmonary nodules" in clean(read("mav").getroot()[0])
    assert "10% in open vs 7.7%" in clean(read("5521256").find(".//body"))
    assert "postoperative day 1" in clean(read("5147470").find(".//body"))
    assert "90-month overall survival rate for all patients was 34.7%" in clean(
        read("2954738").find(".//abstract")
    )
    assert "more than a thousand patients" in clean(read("PMC13296568").find(".//body"))
    assert "around 50% in sarcoma series" in clean(read("PMC12504171").find(".//body"))
    ar = et.HTML((raw / "r24").read_bytes())
    body = clean(ar.find(".//article"))
    assert "December 2008" in body and "2005 Mar" in body
    pages = {int(v) for v in re.findall(r"page (\d+)", body)}
    assert (min(pages), max(pages), len(pages)) == (632, 674, 17)
    names = list(
        dict.fromkeys(
            e.text.replace("’", "'") for e in ar.xpath('//span[@class="name western"]')
        )
    )
    p = next(p for p in read("linked").getroot() if p.findtext(".//PMID") == "20581298")
    last = [e.text for e in p.findall(".//Author/LastName")]
    assert len(names) == len(last) == 24 and all(
        b in a for a, b in zip(names, last, strict=True)
    )
    for r in passages:
        if not r["refs"]:
            continue
        b = read(r["xml"]).find(".//body")
        refs = set(r["refs"].split())
        assert sum(
            bool(set(x.get("rid", "").split()) & refs) for x in b.findall(".//xref")
        ) == int(r["explicit_xrefs"])
        for pat, col in [
            (r"\bEMC\b|extra.?skeletal myxoid", "emc_word_or_full"),
            (r"\b(?:1,?004|a thousand|one thousand)\b", "count_word_or_digits"),
        ]:
            assert bool(re.search(pat, clean(b), re.IGNORECASE)) == bool(int(r[col]))
    curve(raw / "2954738pdf")


if len(sys.argv) > 1:
    archive(Path(sys.argv[1]))
print("Verified", len(claims), "checks and", len(passages), "trace records")
