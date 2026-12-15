"""Offline aggregate-count checks. Pass a saved receipts directory to recheck sources."""

import csv
import hashlib
import json
import re
import subprocess
import sys
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

HERE = Path(__file__).resolve().parent
receipts = json.loads((HERE / "sources.json").read_text())
with (HERE / "margins.csv").open() as f:
    rows = list(csv.DictReader(f))
assert len(rows) == 6
for row in rows:
    n, k, a = map(int, (row["total"], row["other_soft_tissue"], row["lung"]))
    assert 0 <= k <= int(row["soft_tissue"]) <= n - int(row["bone_chondrosarcoma"])
    # Enumerate all possible overlaps given the two positive counts.
    compatible = [x for x in range(k + 1) if 0 <= a - x <= n - k]
    assert [min(compatible), max(compatible)] == [
        int(row["min_other_and_lung"]),
        int(row["max_other_and_lung"]),
    ]
for i, expected in enumerate(
    [(134, 134, 34, 0, 94), (339, 218, 67, 41, 255), (289, 175, 67, 40, 235)]
):
    assert (
        tuple(
            sum(int(r[k]) for r in rows[2 * i : 2 * i + 2])
            for k in (
                "total",
                "soft_tissue",
                "other_soft_tissue",
                "bone_chondrosarcoma",
                "lung",
            )
        )
        == expected
    )
assert round(25500 / 339, 1) == 75.2 and round(23500 / 289, 1) == 81.3
assert round(18200 / 339, 1) == 53.7
assert len(receipts) == 32
assert {k for k, v in receipts.items() if v.get("status") != 200} == {
    "cites",
    "europe",
    "europe2",
}
print("Six arm margins and set bounds verified. No subtype or response inferred.")


def text(el):
    return " ".join("".join(el.itertext()).split())


def raw_check(root):
    for key, rec in receipts.items():
        if rec.get("status") == 200:
            data = (root / key).read_bytes()
            assert (
                len(data) == rec["bytes"]
                and hashlib.sha256(data).hexdigest() == rec["sha256"]
            ), key
    mir = subprocess.check_output(
        ["pdftotext", "-layout", str(root / "appendix"), "-"], text=True
    )
    assert re.search(r"Soft tissue chondrosarcoma\s+1\s+0", mir)
    assert re.search(r"Regorafenib arm\s+Placebo arm", mir)
    b, q, c = [
        ET.parse(root / name).getroot()
        for name in ("PMC7763753", "PMC5485075", "PMC12152544")
    ]
    foot = text(b.find(".//table-wrap-foot")).lower()
    emc = "extraskeletal myxoid chondrosarcoma"
    assert text(b).lower().count(emc) == 1
    assert all(
        s in foot
        for s in (
            "eligible in cohort d",
            emc,
            "mesenchymal chondrosarcoma (soft tissue)",
        )
    )
    assert "134 of the 182" in text(b) and "182 patients were randomized" in text(q)
    assert "the last six months before the enrolment" in text(b)
    with zipfile.ZipFile(root / "corego.docx") as archive:
        appendix = ET.fromstring(archive.read("word/document.xml"))
    assert not any(
        re.search(r"myxoid chondrosarcoma|nr4a3|\bEMC\b", text(x), re.IGNORECASE)
        for x in (q, c, appendix)
    )
    supp = subprocess.check_output(
        ["pdftotext", "-layout", str(root / "s1"), "-"], text=True
    )
    assert (
        "Table S1." in supp
        and "Others" in supp
        and "N=34" in supp
        and supp.count("\f") == 2
    )
    assert not re.search(r"lung|chondrosarcoma|nr4a3|\bEMC\b", supp, re.IGNORECASE)
    for i, t in enumerate(
        [b.find(".//table-wrap"), c.find(".//table-wrap"), appendix.find(".//{*}tbl")]
    ):
        labels = [[text(z) for z in tr] for tr in t.findall(".//{*}tr")]

        def line(name, labels=labels):
            (match,) = [r[r.index(name) + 1 :] for r in labels if name in r]
            return match

        pair = rows[2 * i : 2 * i + 2]
        for j, r in enumerate(pair):
            assert r["arm"] == ["regorafenib", "placebo"][j]
            pos = [j * 2, 4 - j * 2, 4 - j * 2][i]
            assert line("Lung")[pos : pos + 2] == [
                r["lung"],
                r["printed_lung_percent"] + "%",
            ]
            label = [
                "Other sarcomas (Cohort D) *",
                "Other soft-tissue sarcoma",
                "Other soft tissue sarcoma",
            ][i]
            assert line(label)[pos] == r["other_soft_tissue"]
            if i:
                assert line("Chondrosarcoma")[pos] == r["bone_chondrosarcoma"]
                assert (
                    line(["", "Soft-tissue sarcoma", "Soft tissue sarcoma"][i])[pos]
                    == r["soft_tissue"]
                )
            head = [x for x in labels[int(i > 0)] if "=" in x]
            assert re.search(r"=\s*" + r["total"] + r"\b", head[j if i == 0 else 2 - j])
        if i == 1:
            assert line("Male")[:2] == ["182", "547%"]
            assert line("Lung")[:2] == ["255", "83%"]
        if i == 2:
            assert line("Lung")[:2] == ["235", "88.0%"]

    def obj(k):
        return json.loads((root / k).read_text())

    for k, n in [
        ("gds", 0),
        ("sra", 0),
        ("bioproject", 0),
        ("pubmed", 8),
        ("pmc2", 18),
        ("pubmed2", 0),
    ]:
        assert int(obj(k)["esearchresult"]["count"]) == n
    assert (
        obj("figshare") == []
        and obj("datacite")["meta"]["total"] == obj("zenodo")["hits"]["total"] == 0
    )
    assert obj("updates")["message"]["total-results"] == 0
    print(
        "Original hashes, tables, eligibility wording, supplement text and search counts verified."
    )


if __name__ == "__main__" and len(sys.argv) > 1:
    raw_check(Path(sys.argv[1]))
