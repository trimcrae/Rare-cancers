"""Pazopanib risk counts versus later IMMUNOSARC thresholds. No cross-trial efficacy contrast."""

import csv
import hashlib
import itertools
import json
import re
import subprocess
import sys
from pathlib import Path


def lower(n, successes, m):
    return max(0, successes - (n - m))


def count_checks():
    # At month ten the same 17 remain in all panels. Use 23 as the largest plotted population.
    for n, risk in ((22, (4, 13, 0)), (22, (12, 5)), (23, (16, 1))):
        assert sum(risk) == 17
        assert lower(n, 17, 20) >= 14 and lower(n, 17, 22) >= 16
    assert [(lower(23, s, 20), lower(23, s, 22)) for s in (17, 18, 19)] == [
        (14, 16),
        (15, 17),
        (16, 18),
    ]
    assert [(lower(26, s, 20), lower(26, s, 22)) for s in (18, 19)] == [
        (12, 14),
        (13, 15),
    ]
    # Envelope using all stroke pixels and 1 or 2 extra pixels on strokes, one on ticks.
    for extra in (1, 2):
        for p, need in (
            (168 * 12 / 365.25, [19] if extra == 1 else [18, 19]),
            (6, [18, 19]),
        ):
            values = set()
            for z, end, x in itertools.product(
                (91, 93), (536, 539), (156 - extra, 159 + extra)
            ):
                assert (
                    (139 + extra - z) * 40 / (end - z)
                    < p
                    < (176 - extra - z) * 40 / (end - z)
                )
                values.add(19 - int((x - z) * 40 / (end - z) <= p))
            assert sorted(values) == need
    assert lower(26, 18, 23) == 15 and lower(26, 18, 18) == 10
    assert 23 - 6 - 13 == 4
    assert round(100 * 4 / 22) == 18 and round(100 * 20 / 22) == 91
    assert not ({18, 91} & {round(100 * i / 26) for i in range(27)})
    print(
        "17 followed at month ten. At month six, 18 to 19 under the plotted scale. Threshold and denominator checks passed."
    )


def verify_plot(raw):
    import numpy as np
    import pymupdf

    f = raw / "a.pdf"
    t = subprocess.check_output(
        ["pdftotext", "-layout", "-f", "6", "-l", "6", str(f), "-"], text=True
    )
    assert [
        [int(k) for k in re.findall(r"(\d+)\s*\(0\)", l)[:2]]
        for l in t.splitlines()
        if "(0)" in l
    ] == [[4, 4], [16, 13], [2, 0], [12, 12], [10, 5], [20, 16], [3, 1]]
    with pymupdf.open(f) as doc:
        assert "previous antiangiogenic agents" in doc[2].get_text()
        assert "5 years" in doc[24].get_text()
        for i, ref in enumerate((8416, 8422, 8427)):
            p = pymupdf.Pixmap(doc, ref)
            a = np.frombuffer(p.samples, dtype=np.uint8).reshape(504, 629, 3)
            assert a[449, 92, 0] < 180 and a[449, 537, 0] < 180
            sat = np.ptp(a[:440], axis=2)
            for th, width in itertools.product((12, 15, 25, 40), (10, 11, 12)):
                pixels = sat[:, 92:203] > th
                cols = np.logical_and.reduce(
                    [pixels[k : k + 441 - width] for k in range(width)]
                ).any(axis=0)
                xs = np.flatnonzero(cols) + 92
                bands = np.split(xs, np.flatnonzero(np.diff(xs) > 1) + 1)
                assert len(bands) == 5 + (i == 2)
                assert max(bands[-3]) <= 139 and min(bands[-1]) >= 176
                assert min(bands[-2]) >= 156 and max(bands[-2]) <= 159
            # Per-stratum levels before and after the step near month six.
            for channel, n, left, right in [
                [(2, 4, 4, 4), (1, 16, 15, 14), (0, 2, 0, 0)],
                [(2, 12, 12, 12), (0, 10, 7, 6)],
                [(1, 20, 18, 17), (0, 3, 1, 1)],
            ][i]:
                for col, num in [(149, left), (165, right)]:
                    y = round(424 - 395 * num / n)
                    if num == 0:
                        # The refractory line stops at zero.
                        assert (
                            max(
                                np.where(
                                    (a[:440, 114, 0] > a[:440, 114, 1])
                                    & (sat[:, 114] > 15)
                                )[0]
                            )
                            >= 422
                        )
                    elif num != n:
                        assert any(
                            sat[j, col] > 15 and a[j, col].argmax() == channel
                            for j in range(y - 2, y + 3)
                        )
                    else:
                        # Curves at one can overlap.
                        assert sat[27:33, col].max() > 15


def readrows():
    with Path("screen.csv").open() as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == len({r["article"] for r in rows}) == 116
    assert sum(r["file"] == "unavailable" for r in rows) == 1
    assert [
        sum(int(row[k] or 0) > 0 for row in rows)
        for k in ("emc_pazopanib", "nivolumab", "therapy_line", "trial32")
    ] == [50, 25, 33, 21]
    return rows


def sources(raw, rows):
    import pymupdf
    from lxml import etree

    def data(k):
        return json.loads((raw / k).read_bytes())

    def join(p):
        return " ".join(" ".join(p.itertext()).split())

    def abstract(k):
        return " ".join(re.sub("<[^>]*>", " ", data(k)["message"]["abstract"]).split())

    for k, s in json.loads(Path("sources.json").read_bytes()).items():
        if s.get("sha256"):
            assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == s["sha256"], k
    assert [data(k)["hitCount"] for k in ["pair1", "pair2", "pair3", "citing"]] == [
        19,
        49,
        29,
        61,
    ]
    assert data("open")["meta"]["count"] == 87
    assert data("ds")["meta"]["total"] == 0 and data("bs")["totalHits"] == 9
    assert len(data("gov")["studies"]) == 1
    assert "18 (86%) naive" in abstract("jco") and "24 advanced EMC" in abstract("jco")
    assert "6/23" in abstract("jco2025") and "16/23" in abstract("jco2025")
    s = join(etree.parse(str(raw / "full")).find(".//Abstract"))
    for v in [
        "11 study sites",
        "22 patients",
        "26 patients",
        "previous 6 months",
        "23 met the eligibility criteria",
    ]:
        assert v in s
    for k, n in [("ct", 7), ("ct2", 13)]:
        assert (
            len(data(k)["protocolSection"]["contactsLocationsModule"]["locations"]) == n
        )
    panel = subprocess.check_output(
        ["pdftotext", "-layout", "-f", "8", "-l", "8", str(raw / "a.pdf"), "-"],
        text=True,
    )
    names = [
        (" ".join(title.split()), country, int(count))
        for title, country, count in re.findall(
            r"^ +([^\n]+?) \((Italy|Spain|France)\) +.*? +([0-9]+) *$",
            panel,
            re.MULTILINE,
        )
    ]
    assert len(names) == 11
    assert [
        sum(n for _, c, n in names if c == s) for s in ("Italy", "Spain", "France")
    ] == [13, 9, 4]

    def sites(key):
        return {
            x["facility"]
            for x in data(key)["protocolSection"]["contactsLocationsModule"][
                "locations"
            ]
        }

    assert sum(v for n, _, v in names if n in sites("ct2")) == 19
    assert all(
        l["country"] == "Spain"
        for l in data("ct")["protocolSection"]["contactsLocationsModule"]["locations"]
    )
    assert "Hospital de la Santa Creu i Sant Pau" in sites("ct") & sites("ct2")
    with pymupdf.open(raw / "supplement.pdf") as d:
        assert "11 of 52 patients" in " ".join(d[8].get_text().split())
    with pymupdf.open(raw / "v8.pdf") as d:
        s = " ".join(d[63].get_text().split())
        assert (
            "13 cases over the 20" in s
            and "at least 15 patients" in s
            and "13 months" in s
        )
    assert "Extraskeletal myxoid chondrosarcoma 0 4" in join(
        etree.parse(str(raw / "trial.xml")).find(".//table-wrap")
    )
    for r in rows:
        k = r["file"]
        if k == "unavailable":
            continue
        assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == r["sha256"]
        if k.endswith("pdf"):
            with pymupdf.open(raw / k, filetype="pdf") as d:
                pars = [p.get_text() for p in d]
        else:
            d = etree.parse(str(raw / k))
            pars = [
                join(q) for q in d.xpath("//body//p | //body//tr | //body//caption")
            ]
        broad = r"\b(?:e?mcs?|e?smc|ems|ecm)\b|myxoid chondro|nr4a3|extraskeletal chondro|extra[- ]skeletal myxoid"
        anti = r"pazopanib|angiogeni|angiogenic|votrient|nct02066285|geis[- ]32"
        nextd = r"second.line|subsequent|followed by|pre[ -]?treated|na[iï]ve|prior|previous|first.line|third.line|after|therapy line|salvage"
        imm = r"sunitinib|nivolumab|immunosarc|nct03277924|geis[- ]52"
        tr = r"nct02066285|geis[ -]32"
        bits = [
            sum(
                bool(re.search(b, z, re.IGNORECASE)) << i
                for i, b in enumerate([broad, anti, imm, nextd, tr])
            )
            for z in pars
        ]
        assert [sum(g & mask == mask for g in bits) for mask in [3, 7, 11, 16]] == [
            int(r[u]) for u in ("emc_pazopanib", "nivolumab", "therapy_line", "trial32")
        ]
    t = etree.parse(str(raw / "PMC12955024"))
    row = t.xpath(
        '//table-wrap[@id="Tab4"]//tr[contains(.,"Stacchiotti") and contains(.,"2019")]'
    )[0]
    assert "26 0 - 18 Extraskeletal myxoid chondrosarcoma 91" in join(row)


if __name__ == "__main__":
    count_checks()
    screen = readrows()
    if len(sys.argv) > 1:
        path = Path(sys.argv[1])
        verify_plot(path)
        sources(path, screen)
        print("Curves, primary records and text checks passed.")
