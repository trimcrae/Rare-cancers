"""Reconcile published category totals. No individual record linkage."""

import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
receipts = json.loads((here / "sources.json").read_text())


def counts():
    first = (4, 16, 2)
    later = (2, 18, 2)
    assert sum(first) == sum(later) == 22
    assert [round(100 * r / 22) for r, s, p in (first, later)] == [18, 9]
    assert [round(100 * (r + s) / 22) for r, s, p in (first, later)] == [91, 91]
    assert not any(round(100 * i / 26) == 91 for i in range(27))
    for allowed in (6, 7):
        # Number shared in the two sets of 22. If a shared entry is
        # outside one of the 20s it must use one of the four remaining places.
        totals = set()
        for k in range(allowed + 1):
            for both in range(k + 1):
                for old_only in range(k - both + 1):
                    for new_only in range(k - both - old_only + 1):
                        neither = k - both - old_only - new_only
                        if max(old_only, new_only) + neither > 2:
                            continue
                        totals.add((44 - k, 40 - both))
        assert min(x for x, y in totals) == 44 - allowed
        assert min(y for x, y in totals) == 40 - allowed
        assert max(x for x, y in totals) == 44 and max(y for x, y in totals) == 40
        assert min(40 - y for x, y in totals if x == 44 - allowed) == allowed - 4
    assert min(first[0], later[0]) == 2
    print(
        "Two distinct labels fit 20/22. Up to six or seven shared classifications under stated assumptions."
    )


def verify(raw):
    from lxml import etree, html

    def norm(text):
        return " ".join(text.split())

    def pdf(key, p):
        return norm(
            subprocess.check_output(
                ["pdftotext", "-layout", "-f", str(p), "-l", str(p), raw / key, "-"],
                text=True,
            )
        )

    def terms(text, *strings):
        for x in strings:
            assert x in text, x

    for k, v in receipts.items():
        if "sha256" in v:
            assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == v["sha256"], k
    full = norm(" ".join(etree.parse(str(raw / "full")).find(".//Abstract").itertext()))
    terms(
        full,
        "pazopanib, an antiangiogenic drug",
        "Jan 17, 2017, 26 patients",
        "23 met the eligibility criteria",
        "22 patients",
        "had a RECIST objective response",
    )
    terms(
        pdf("a.pdf", 6),
        "Partial response: 4 (0)",
        "Stable disease: 16 (0)",
        "Refractory: 2 (0)",
    )
    trial = norm(
        re.sub(
            "<[^>]+>",
            " ",
            json.loads((raw / "jco2025").read_bytes())["message"]["abstract"],
        )
    )
    terms(
        trial,
        "Twenty-four pts were accrued from May 2020 to July 2024 in 9 centres from Spain, Italy and UK",
        "23 evaluable pts",
        "16/23",
        "6/23) previously treated with antiangiogenic",
        "Two (9%)",
        "18 (82%) and 2 pts (9%)",
    )
    intro, results = trial.split("Results:")
    assert "specifically pazopanib" in intro.lower()
    assert "pazopanib" not in results.lower()
    t = etree.parse(str(raw / "PMC12955024")).xpath("//table-wrap")[3]
    terms(
        norm(" ".join(t.itertext())),
        "Table 4",
        "DCR (%)",
        "Stacchiotti S 2019 26 0 - 18 Extraskeletal myxoid chondrosarcoma 91",
    )
    paper = norm(
        subprocess.check_output(
            ["pdftotext", "-layout", raw / "paper1p0", "-"], text=True
        )
    )
    terms(
        paper,
        "IMMUNOSARC II, sunitinib",
        "benefit rate (CBR) of 91%",
        "30. Hindi",
        "2025;43(16_suppl)11513.",
    )
    earlier = norm(
        " ".join(etree.parse(str(raw / "trial.xml")).find(".//table-wrap").itertext())
    )
    terms(earlier, "Extraskeletal myxoid chondrosarcoma 0 4")
    terms(pdf("supplement.pdf", 9), "11 of 52 patients")
    assert (
        len(
            json.loads((raw / "ct2").read_bytes())["protocolSection"][
                "contactsLocationsModule"
            ]["locations"]
        )
        == 13
    )
    kelly = norm(
        " ".join(html.parse(str(raw / "pmc")).xpath("//article")[0].itertext())
    )
    terms(
        kelly,
        "Other b 7 (35)",
        "Pazopanib 9 (45)",
        "Other included chondrosarcoma, extraskeletal myxoid chondrosarcoma",
    )
    assert not re.search(
        r"GEIS.?32|GEIS.?52|NCT02066285|NCT03277924", kelly, re.IGNORECASE
    )
    print("Verified source hashes, trial counts, review labels and Kelly Table 1.")


if __name__ == "__main__":
    counts()
    if len(sys.argv) > 1:
        verify(Path(sys.argv[1]))
