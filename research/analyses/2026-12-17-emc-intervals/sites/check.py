"""Replay reported quantities and, with a cache, inspect underlying public sources."""

import csv
import hashlib
import json
import math
import re
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
from statistics import median
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent


def read(name):
    with (HERE / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def fit(t):
    # PFS means and uncertainty from Figure 2 of Dias et al.
    m = [5.65, 7.95, 9.07, 5.77]
    v = [
        ((u - l) / 3.92) ** 2
        for l, u in [(4.57, 6.73), (6.93, 8.96), (7.30, 10.84), (4.05, 7.49)]
    ]
    w = [1 / (x + t) for x in v]
    b = sum(x * y for x, y in zip(m, w)) / sum(w)
    q = sum(y * (x - b) ** 2 for x, y in zip(m, w))
    score = sum((y * (x - b)) ** 2 for x, y in zip(m, w)) - sum(w)
    return b, q, 1.96 / sum(w) ** 0.5, score, score + sum(x * x for x in w) / sum(w)


def numbers():
    days = [34, 56, 78, 84, 123, 162, 164, 164, 328]
    assert median(days[2:8]) == 142.5 and sum(x > 100 for x in days) == 5
    assert min(15.6, 8.9, 13, 7.4) * 28 > 180
    assert (
        25 + 4 == 4 + 17 + 4 + 4 == 29
        and round(21 / 29 * 100) == 72
        and round(20 / 29 * 100) == 69
    )
    assert 10 / 69 < 7 / 25 < 3 / 10 and (29 - 5, 14 - 3) == (24, 11)
    # Grade 2+ hypertension vs any confirmed partial response
    probs = [math.comb(30, k) * math.comb(24, 6 - k) for k in range(7)]
    assert sum(x for x in probs if x <= probs[3]) == math.comb(54, 6)
    assert (round(1 / 2.78, 3), round(1 / 6.81, 3), round(1 / 1.13, 3)) == (
        0.36,
        0.147,
        0.885,
    )
    assert 25 + 9 * 2 + 9 * 3 - (25 + 10 + 5 + 2 + 18) == 10
    assert 24 + 5 + 15 == 44 and 49 - 44 == 1 + 4
    p = math.erfc(abs(math.log(0.335)) * 3.92 / math.log(0.999 / 0.112) / math.sqrt(2))
    assert round(p, 3) == 0.050
    assert 31 + 682 + 16 == 729 and 729 - 38 - 676 - 1 - 2 - 4 == 8
    assert sum([13, 22, 23, 6]) == 64 and sum([18, 30, 29, 11]) == 88
    assert (
        1 + 8 == 9
        and 1 + 10 == 11
        and 1 + 10 < 22
        and (9 + 23 + 6, 12 + 29 + 11) == (38, 52)
    )
    assert round(100 * 23 / 28, 1) == 82.1 and round(100 * 23 / 29, 1) == 79.3
    assert 19 + 2 + 11 + 13 + 13 == 58 and 48 + 18 + 30 + 29 + 33 == 158
    assert abs(fit(0)[1] - 16.57) < 0.03
    for t, expected, i in [
        (1.4439, [7.07, 5.70, 8.44], 3),
        (2.1461, [7.08, 5.48, 8.68], 4),
    ]:
        b, _q, h, *_ = fit(t)
        assert [round(v, 2) for v in (b, b - h, b + h)] == expected
        assert abs(fit(t)[i]) < 0.005
    assert round(11.5 - 9.7, 1) == 1.8 and all(
        abs(x - y) < 0.11
        for x, y in [(31.2, 31.3), (13.7, 13.8), (27, 27), (55.8, 55.9), (39, 39.1)]
    )
    assert 27 - (8 + 4 + 4 + 2 + 2) == 7 and 27 - 24 == 3
    assert 6 + 4 + 3 + 3 + 2 + 2 + 8 == 28 and 27 - 5 == 22
    assert [round(k / 27 * 100) for k in [12, 13, 6]] == [44, 48, 22]
    assert 62 + 17 == 79 and round(25 / 29 * 100) == 86 and round(25 / 30 * 100) == 83
    assert 12 + 7 + 5 + 4 + 1 + 1 == 30 and round(20 / 30 * 100, 1) == 66.7
    assert 6 + 0 != 8


def images(pdf):
    from PIL import Image

    with tempfile.TemporaryDirectory() as temp:
        subprocess.run(
            ["pdfimages", "-f", "6", "-l", "6", "-png", str(pdf), temp + "/g"],
            check=True,
        )
        for n, labels, pts in [
            (
                2,
                ["UPS", "SS", "ASPS", "FS", "CCS", "ES", "AS", "EMC", "LPS", "LMS"],
                [
                    (280, 42),
                    (490, 42),
                    (671, 42),
                    (280, 95),
                    (490, 91),
                    (671, 91),
                    (280, 150),
                    (490, 145),
                    (671, 145),
                    (280, 205),
                ],
            ),
            (
                3,
                ["CCS", "UPS", "FS", "LPS", "SS", "AS", "ES", "ASPS", "EOS", "LMS"],
                [(458, 204 + 20.95 * i) for i in range(10)],
            ),
        ]:
            im = Image.open(Path(temp) / f"g-{n - 2:03d}.png").convert("RGB")
            assert im.size == ((1636, 901) if n == 2 else (1264, 1151))
            scale = im.width / (900 if n == 2 else 680)

            def pixel(x, y, im=im, scale=scale):
                return im.getpixel((round(x * scale), round(y * scale)))

            palette = [pixel(x, y) for x, y in pts]
            for threshold in (35, 40, 50):
                bars = []
                for i in range(39):
                    c = (
                        pixel(129.5 + 19.73 * i, 280 if i < 24 else 287)
                        if n == 2
                        else pixel(39, 11 + 14.42 * i)
                    )
                    dist = [math.dist(c, q) for q in palette]
                    bars.append(
                        labels[dist.index(min(dist))] if min(dist) < threshold else "?"
                    )
                if n == 2:
                    assert Counter(bars) == Counter(
                        SS=7,
                        LMS=6,
                        UPS=5,
                        ASPS=5,
                        FS=3,
                        LPS=3,
                        AS=3,
                        CCS=2,
                        EMC=2,
                        ES=1,
                    ) + Counter({"?": 2})
                    assert Counter(bars[-8:]) == Counter(
                        ASPS=3, SS=2, AS=1, LMS=1, ES=1
                    )
                else:
                    assert Counter(bars) == Counter(
                        SS=8,
                        LMS=6,
                        UPS=5,
                        ASPS=5,
                        FS=3,
                        LPS=4,
                        AS=3,
                        CCS=2,
                        EOS=2,
                        ES=1,
                    )
                    rows = []
                    for i in range(39):
                        # First 40 weeks. Legend excluded. Later portion checked by eye.
                        if any(
                            r > 180 and max(g, b) < 60
                            for r, g, b in (
                                im.getpixel((x, round(20 + 26.8 * i)))
                                for x in range(70, 390)
                            )
                        ):
                            rows.append(i)
                    assert Counter(bars[i] for i in rows) == Counter(
                        ASPS=3, SS=2, AS=1, EOS=1, LMS=1
                    )


anchors = {
    "7286446": ("32220056", "2 (3.0) 2 (5.4) 0 (0.0)"),
    "8776602": ("34716194", "29/54"),
    "9992731": ("36910639", "HR=0.361"),
    "10520347": ("37767191", "Other subtypes c 7 (14)"),
    "12578506": ("41143677", "ECM :4 (8%)"),
    "13584204": ("42675610", "TMB 4 mut/Mb"),
    "2395351": ("18521209", "EORTC"),
    "2395634": ("18521419", "GEIS"),
    "9791217": ("36578930", "HEY1::NCOA2"),
    "10093143": ("37046623", "a predilection for extremities"),
    "12650801": ("41294677", "29 patients received trabectedin"),
    "9662895": ("35675031", "20 (63%) patients"),
}


def clean(d):
    return " ".join(" ".join(d.itertext()).split())


def verify(raw, db):
    for k, a in db["items"].items():
        assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == a["sha256"], k

    def pdf(k):
        return " ".join(
            subprocess.check_output(
                ["pdftotext", "-layout", str(raw / k), "-"], text=True
            ).split()
        )

    import io

    assert "left atrium" in clean(ET.parse(raw / "PMC13584204").getroot())
    with (
        ZipFile(raw / "oyag348_supplementary_data.zip") as z,
        ZipFile(
            io.BytesIO(z.read(next(n for n in z.namelist() if n.endswith(".docx"))))
        ) as a,
    ):
        assert "Right Atrium" in "".join(
            ET.fromstring(a.read("word/document.xml")).itertext()
        )
    assert "Dose adjustment for proteinuria" in pdf("mmc2.pdf")
    dois = set()
    for number, (pm, anchor) in anchors.items():
        d = ET.parse(raw / ("PMC" + number))
        assert anchor.casefold() in clean(d.getroot()).casefold(), number
        assert d.find('.//article-id[@pub-id-type="pmid"]').text == pm
        doi = d.find('.//article-id[@pub-id-type="doi"]').text.lower()
        dois.add(doi)
        meta = json.loads((raw / (pm + "meta")).read_text())["message"]
        assert (
            meta["DOI"].lower() == doi
            and not meta.get("update-to")
            and not meta.get("updated-by")
        )
        assert db["identifiers"][doi].endswith(doi)
        cite = json.loads((raw / (pm + "cit")).read_text())
        assert cite["hitCount"] == len(cite.get("citationList", {}).get("citation", []))
        assert not re.search(
            r"\b(erratum|retraction|corrigendum|correction)\b",
            str(cite.get("citationList", {})),
            re.IGNORECASE,
        )
        text = pdf("PMC" + number + ".pdf")
        assert len(text) > 2000
        if number.startswith("239"):
            assert "chondrosarc" not in text.replace(" ", "").lower()
    assert dois == {a["report"] for a in read("checks.csv")}
    for k, t in [
        ("PMC4946242", "EMCS 15.6 13.0"),
        ("PMC5553952", "29 patients were analyzed"),
        ("PMC9662895", "10 (33.33) 8 (66.67)"),
        ("PMC13406894", "ORRs reaching 73%"),
        ("PMC13798157", "approximately 33%"),
        ("PMC6280406", "local treatment with EBRT"),
        ("PMC5837964", "conventional chondrosarcoma grade"),
        ("PMC2779719", "62% had a primary"),
        ("PMC7563993", "proximal extremities"),
        ("PMC12504171", "NR4A3"),
        ("PMC6248264", "slow-growing soft-tissue"),
        ("26845175abs", "Thirty patients crossed over"),
    ]:
        assert t in clean(ET.parse(raw / k).getroot()), k
    assert "13 of the first 18" in (raw / "grilley").read_text()
    assert "28 were evaluable" in (raw / "tan").read_text()
    assert "Blood bilirubin increased 8 ( 12)" in pdf("supp2.pdf")
    assert "0.335" in pdf("mmc1.pdf")
    assert "2.1461" in pdf("oyaf337_supplementary_data.pdf")
    assert "17/27" in pdf("PMC2395351.pdf")
    assert "GIST" in pdf("PMC2395634.pdf")
    with ZipFile(raw / "Table_1.docx") as z:
        assert "2.78" in clean(ET.fromstring(z.read("word/document.xml")))
    images(raw / "PMC9992731.pdf")


def main():
    db = json.loads((HERE / "sources.json").read_text())
    checks = read("checks.csv")
    cov = read("coverage.csv")
    assert [r["id"] for r in checks] == [f"sitesb-{i:02}" for i in range(1, 38)]
    assert len({r["report"] for r in checks}) == 12
    assert all(
        len(r) == 10
        and all(r.values())
        and r["status"]
        in {"compatible", "conditional", "unresolved", "conflict_as_printed"}
        for r in checks
    )
    assert {r["record"] for r in cov} == {"PMID:" + p for p, _ in anchors.values()}
    for p, _ in anchors.values():
        assert {r["area"] for r in cov if r["record"] == "PMID:" + p} == {
            "text",
            "tables",
            "figures",
            "supplements",
            "linked sources",
            "results",
        }
    assert all(r["outcome"] in {"Checked", "Unresolved", "Not applicable"} for r in cov)
    assert all(r["file"] in db["items"] for r in read("passages.csv"))
    numbers()
    if len(sys.argv) > 1:
        verify(Path(sys.argv[1]), db)
    print(
        "Verified",
        len(checks),
        "tests and",
        len(cov),
        "coverage rows",
        "with cache" if len(sys.argv) > 1 else "offline",
    )


if __name__ == "__main__":
    main()
