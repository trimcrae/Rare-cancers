"""Check the laboratory calibration from this directory, with optional local archive."""

import csv
import hashlib
import json
import math
import subprocess
import sys
from pathlib import Path

# Displayed means then SEMs, common precision in decimal places, reported p.
TABLE = {
    "T-bil": (0.09, 0.10, 0.02, 0.01, 2, 0.52),
    "ALT": (40.3, 42.7, 3.4, 3.3, 1, 0.63),
    "BUN": (24.1, 24.1, 1.7, 1.7, 1, 0.99),
    "Creatinine": (0.13, 0.12, 0.03, 0.02, 2, 0.76),
}


def p10(t):
    # Two tails, df 10. The substitution u=t/sqrt(10+t^2) gives (1-u^2)^4.
    def integral(x):
        return sum(
            (-1) ** i * math.comb(4, i) * x ** (2 * i + 1) / (2 * i + 1)
            for i in range(5)
        )

    return 1 - integral(abs(t) / math.sqrt(10 + t * t)) / integral(1)


def check_table():
    assert abs(p10(2.228138852) - 0.05) < 1e-8
    for key, (a, b, e, f, d, p) in TABLE.items():
        r = 0.5 * 10 ** (-d)
        delta = abs(a - b)
        low = p10((delta + 2 * r) / math.hypot(e - r, f - r))
        high = p10(max(0, delta - 2 * r) / math.hypot(e + r, f + r))
        assert low < p < high
        print(key, f"{low:.4f}–{high:.4f} contains {p:.2f}")
    assert round(p10(abs(24.085 - 24.115) / math.hypot(1.7, 1.7)), 2) == 0.99


def verify(folder, manifest):
    from lxml import etree, html

    for item in manifest["sources"]:
        assert (
            hashlib.sha256((folder / item["file"]).read_bytes()).hexdigest()
            == item["sha256"]
        ), item["file"]
    article = html.parse(str(folder / "main.html"))

    def section(name):
        return " ".join(
            article.getroot().get_element_by_id(name).text_content().split()
        )

    assert "H-EMC-SS" in section("s0002-s2002")
    methods = section("s0002-s2008")
    assert (
        "H-EMC-SS" in methods and "30 mL/kg" in methods and methods.count("n = 6") == 2
    )
    assert (
        "TUNEL-stained area was measured" in methods
        and "Ki-67-positive cells were counted" in methods
    )
    assert section("f0006").count("CMC, 30 mg/kg") == 1
    assert section("f0007").count("CMC, 30 mg/kg") == 2
    assert "average TUNEL-positive area" in section(
        "f0007"
    ) and "percentage of Ki-67-positive cells" in section("f0007")
    results = section("s0003-s2003")
    assert all(
        z in results
        for z in (
            "H-EMC-SS",
            "all time points",
            "0.032",
            "more TUNEL-positive tumor cells",
            "0.024",
            "0.005",
            "0.014",
        )
    )
    assert "more TUNEL-stained cells" in section("s0004")
    assert "radiation and chemotherapy are ineffective" in section("s0001")
    assert len(article.xpath("//article//figure")) == 8
    table = [" ".join(k.text_content().split()) for k in article.xpath("//article//tr")]
    assert table[0].count("n = 6") == 2
    for key, (a, b, e, f, d, p) in TABLE.items():
        assert f"{key} {a:.{d}f} ± {e:.{d}f} {b:.{d}f} ± {f:.{d}f} {p:.2f}" in table
    pre = (
        subprocess.check_output(["pdftotext", "-layout", folder / "pre.pdf", "-"])
        .decode()
        .split("\f")
    )
    assert (
        "10 mL/kg" in pre[3]
        and "necrosis of tumors" in pre[6]
        and "average TUNEL-positive area" in pre[14]
    )
    cell = (folder / "cell.txt").read_text()
    assert all(
        x in cell for x in ("RCB0508", "CVCL_1238", "Caution:", "34413129", "C27502")
    )

    def xmltext(name, xpath="/*"):
        return " ".join(
            " ".join(
                "".join(el.itertext())
                for el in etree.parse(str(folder / name)).xpath(xpath)
            ).split()
        )

    assert "did not detect a EWSR1-translocation" in xmltext(
        "8571037.xml", '//fig[@id="F2"]'
    )
    assert "OUMS27, and SW1353" in xmltext("5943440.xml")
    assert "not be considered a specific marker" in xmltext("tun.xml")
    assert "63% vs. 100%" in xmltext("bishop.xml")
    assert "10 patients" in xmltext("full.xml") or "Ten patients" in xmltext("full.xml")
    assert "Thirty-five (52%) patients relapsed" in xmltext(
        "pm0100.xml", '//MedlineCitation[PMID="32572850"]'
    )
    assert "recurrence rate of 14%" in xmltext(
        "pm0400.xml", '//MedlineCitation[PMID="12599237"]'
    )
    assert xmltext("pm0000.xml", '//MedlineCitation[PMID="36636023"]')
    assert not xmltext(
        "pm0000.xml", '//MedlineCitation[PMID="36636023"]//CommentsCorrections'
    )
    for name in ["p.cr", "j.cr"]:
        m = json.loads((folder / name).read_text())["message"]
        assert not any(m.get(x) for x in ["update-to", "updated-by", "relation"])
    print(
        "Archive hashes and source anchors matched. Figure readings require visual review."
    )


if __name__ == "__main__":
    manifest = json.loads(Path("sources.json").read_text())
    with Path("checks.csv").open() as handle:
        rows = list(csv.DictReader(handle))
    assert len(rows) == len({r["id"] for r in rows}) == 14
    assert all(r["report"] == manifest["records"]["article"][1] for r in rows)
    assert [r["id"] for r in rows if r["status"] == "conflict_as_printed"] == [
        "laboratory-metric"
    ]
    check_table()
    if len(sys.argv) > 1:
        verify(Path(sys.argv[1]), manifest)
