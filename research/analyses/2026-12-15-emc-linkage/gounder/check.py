"""Verify Gounder figure labels, terminal time, published reports and enrollment."""

import csv
import hashlib
import json
import subprocess
import sys
from datetime import date
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
receipts = json.loads((HERE / "sources.json").read_text())
rows = list(csv.DictReader((HERE / "figure3.csv").open()))
ticks = [1080.5, 1244.5, 1409, 1573, 1737.5]
medians = [1119, 1152]
end = 1768


def check():
    for arm, n, observed, previous in [("A", 34, 5, 4), ("B", 33, 7, 5)]:
        armrows = [r for r in rows if r["panel"] == arm]
        assert [int(r["row"]) for r in armrows] == list(range(1, n + 1))
        weeks = [int(r["treatment_weeks"]) for r in armrows]
        assert sum(w >= 24 for w in weeks) == observed
        assert sum(w > 24 for w in weeks) == previous
        chondro = [
            int(r["treatment_weeks"])
            for r in armrows
            if r["printed_diagnosis"] == "Chondrosarcoma"
        ]
        emc = [
            int(r["treatment_weeks"])
            for r in armrows
            if r["printed_diagnosis"] == "EMC"
        ]
        assert (chondro, emc) == (([6], [18]) if arm == "A" else ([9, 18, 12, 30], [6]))
        assert max(chondro + emc) < 56
    assert 6 + 4 - 1 == 9 and 9 - 3 == 6
    assert 3 + 8 != 9 and round(100 * 6 / 9, 1) == 66.7

    def months(x):
        return (x - ticks[0]) * 200 / (ticks[-1] - ticks[0])

    assert all(abs(months(x) - 50 * i) < 0.2 for i, x in enumerate(ticks))
    assert all(
        abs(months(x) - m) < 0.6 for x, m in zip(medians, [11.9, 21.5], strict=True)
    )
    assert 209 < months(end) < 210
    # To minimize the endpoint, shift the end left and stretch the tick interval.
    assert 200 * ((end - 4) - (ticks[0] - 4)) / ((ticks[-1] + 4) - (ticks[0] - 4)) > 206
    assert (date(2022, 4, 30) - date(2010, 6, 1)).days / (365.25 / 12) < 143
    print(
        "67 duration bars. Overall survival plot time estimates in labeled months",
        [round(months(v), 1) for v in [*medians, end]],
    )


def verify_images(raw):
    import numpy as np
    from PIL import Image

    def ocr(im, mode=6):
        buf = BytesIO()
        im.save(buf, format="PNG")
        val = subprocess.check_output(
            ["tesseract", "stdin", "stdout", "--psm", str(mode)], input=buf.getvalue()
        )
        return "".join(val.decode().split())

    def groups(mask):
        x = np.flatnonzero(mask)
        return [
            float((g[-1] + g[0]) / 2)
            for g in np.split(x, np.where(np.diff(x) > 1)[0] + 1)
            if len(g)
        ]

    p = Image.open(raw / "fig4")
    assert "Timesincerandomization(months)" in ocr(p.crop((1020, 751, 1800, 827)), 7)
    m = np.array(p.convert("L")) < 128
    assert groups(m[719:724].sum(axis=0) > 2)[-5:] == ticks
    y = groups(m[:, 1043:1049].sum(axis=1) > 4)
    assert len(y) == 6 and (y[0] + y[-1]) / 2 == 381
    assert groups(m[379:385].sum(axis=0) > 1)[-2:] == medians
    assert groups(m[590:606].sum(axis=0) > 10)[-1] == end
    p = np.array(Image.open(raw / "img3"))
    yellow = (p[:, :, 0] > 144) & (p[:, :, 1] > 95) & (p[:, :, 2] < 90)
    for r in rows:
        k = int(r["row"]) - 1
        left, y = (
            (305, round(89 + k * 704 / 33))
            if r["panel"] == "A"
            else (319, round(1016 + k * 706 / 32))
        )
        line = yellow[y - 4 : y + 5, left : left + 351].any(axis=0)
        length = np.flatnonzero(~line)[0]
        # Bar outlines, low resolution of short bars and whole-week rounding.
        assert abs(length - int(r["treatment_weeks"]) * 4.6) < 5, r
    p = Image.open(raw / "img5")
    assert "CCSChordomaRO429097RO429097+vismodegib" in ocr(p.crop((765, 47, 1680, 172)))
    a = p.crop((135, 10, 680, 284)).rotate(-62, expand=True, fillcolor="white")
    assert "EMC,SD,51wks" in ocr(a)


def verify(raw):
    from lxml import etree

    def t(x):
        return " ".join(" ".join(x.itertext()).split())

    def read(k):
        return json.loads((raw / k).read_bytes())

    for key, r in receipts.items():
        if "sha256" in r:
            assert (
                hashlib.sha256((raw / key).read_bytes()).hexdigest() == r["sha256"]
            ), key
    for k in ["asco", "cross"]:
        assert read(k)["message"]["DOI"] == receipts[k]["doi"]
    abstract = read("asco")["message"]["abstract"]
    assert "34 pts" in abstract and "chondrosarcoma (7)" in abstract
    phrase = "Durable SD was seen in both arms: myxoid chondrosarcoma (56 wks)"
    idx = read("alt")["abstract_inverted_index"]
    assert phrase in abstract and phrase in " ".join(
        w for _, w in sorted((i, w) for w, ii in idx.items() for i in ii)
    )
    assert "21 days" in abstract and "extraskeletal" not in abstract.lower()
    assert read("cross")["message"]["published-print"]["date-parts"][0] == [2022, 4, 14]
    assert (
        read("det")["message"]["total-results"] == 0
        and not read("correction")["esearchresult"]["idlist"]
    )
    assert len(read("sem")["citations"]) == 8 and len(read("citedby")) == 7
    assert len(etree.parse(str(raw / "cita")).xpath("//PubmedArticle")) == 39
    assert [
        a["protocolSection"]["identificationModule"]["nctId"]
        for a in read("sy")["studies"]
    ] == ["NCT01154452"]
    study = read("reg")
    assert (
        study["protocolSection"]["statusModule"]["startDateStruct"]["date"] == "2010-06"
    )
    res = study["resultsSection"]
    ib, ii = res["participantFlowModule"]["periods"]

    def counts(period):
        return [int(i["numSubjects"]) for i in period["milestones"][0]["achievements"]]

    assert counts(ib) == [6, 4, 0, 0] and counts(ii) == [0, 0, 35, 33]
    assert {
        x["type"]: sum(int(y["numSubjects"]) for y in x["reasons"])
        for x in ib["dropWithdraws"]
    } == {"Not Treated": 1, "Adverse Event": 3}
    measure = res["outcomeMeasuresModule"]["outcomeMeasures"][2]
    assert [int(v["value"]) for v in measure["denoms"][0]["counts"]] == [3, 3, 30, 27]
    doc = etree.parse(str(raw / "xml"))
    body = t(doc.find("body"))
    for part in (
        "9 were treated in the phase Ib",
        "6/10 (phase 1)",
        "Three patients experienced progression of disease before the DLT window was complete",
        "6 patients (18%) remained on treatment for ≥ 24 weeks",
        "5 patients (15%) remained on treatment for ≥ 24 weeks",
        "11.9 months",
        "21.5 months",
        "had clear cell sarcoma, was randomized to the combination arm",
        "the other had chordoma, received RO4929097 monotherapy",
    ):
        assert part in body, part
    assert "Other * 8 (66.7%)" in t(doc.find(".//table-wrap"))
    assert "after two weeks" in t(doc.xpath("//fig")[0])
    assert "combination therapy arm (left)" in t(doc.xpath("//fig")[4])
    assert "best response of target lesion" in t(doc.xpath("//fig")[4])
    assert [i["id"] for i in read("ge")] == [22487940]
    assert read("fas")["files"][0]["id"] == 39939546
    with ZipFile(raw / "tab1") as z:
        table = etree.fromstring(z.read("word/document.xml")).xpath(
            '//*[local-name()="tbl"]'
        )[0]
        cells = [
            t(x).lower().replace(" ", "")
            for x in table.xpath('.//*[local-name()="tr"]')
        ]
    for label in (
        "extra-skeletalmyxoidchondrosarcoma112",
        "clearcellsarcoma011",
        "chondrosarcoma134",
        "clearcellchondrosarcoma011",
    ):
        assert label in cells, label
    verify_images(raw)


if __name__ == "__main__":
    check()
    if len(sys.argv) > 1:
        verify(Path(sys.argv[1]))
        print("Checked sources, labels and coordinates.")
