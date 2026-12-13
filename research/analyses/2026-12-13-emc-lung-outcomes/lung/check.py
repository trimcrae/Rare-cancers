"""Verify the reviewed records. Reading the panels is a separate manual step."""

import csv
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SITES = re.compile(
    r"\b(lungs?|pulmonary|pleur\w*|chest|thorac\w*|intrapulmonary|bronchopulmonary)\b",
    re.IGNORECASE,
)


def article(path):
    from lxml import etree, html

    if path.name.endswith("ht"):
        doc = html.fromstring(path.read_bytes()).xpath("//article")[0]
        for item in doc.xpath(
            './/script|.//style|.//aside|.//section[starts-with(@id,"ref-list") or @id="references"]|.//div[@class="ref-list"]|.//section[@class="ref-list"]'
        ):
            item.drop_tree()
        nodes = [doc]
    else:
        doc = etree.fromstring(path.read_bytes())
        nodes = doc.xpath("//body | //floats-group")
    return " ".join(" ".join(" ".join(n.itertext()) for n in nodes).split())


def main(cache=None):
    with (HERE / "evidence.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    manifest = json.loads((HERE / "sources.json").read_text())
    assert [r["id"] for r in rows] == ["JP", "CAB", "IM1", "SOR", "LI", "POL", "GOU"]
    assert [r["overall_evidence"] for r in rows] == ["Specific"] * 5 + [
        "Conditional",
        "Target lesions",
    ]
    assert [r["site_link"] for r in rows] == ["lung_targets", "lung_and_pleura"] + [
        "unresolved"
    ] * 5
    assert [(r["lung_target_change_pct"], r["month"]) for r in rows] == [
        ("-27", "4")
    ] + [("", "")] * 6
    assert all(None not in r and r["location"] and r["limit"] for r in rows)
    print("Seven studies. One measured lung target sum and one additional chest case.")
    if cache is None:
        return
    for name, meta in manifest.items():
        data = (cache / name).read_bytes()
        assert (
            len(data) == meta["bytes"]
            and hashlib.sha256(data).hexdigest() == meta["sha256"]
        ), name
    print(f"{len(manifest)} source hashes match.")
    body = {}
    for row in rows:
        key = row["source"].rstrip("/").split("/")[-1]
        filename = key if key in manifest else key + "ht"
        text = article(cache / filename)
        body[row["id"]] = text
        print(row["id"], "site terms for review", SITES.findall(text))
    assert "1 EMCS 15.6 13.0 SD −1" in body["JP"]
    assert "2 EMCS 8.9 7.4 SD −27" in body["JP"]
    assert "3 MCS 22.8 22.2 * PR −58" in body["JP"]
    assert re.search(
        r"subject No.2. CT images of target lesions in lung.{0,100}4.0 months after enrollment \(27 % decrease in sum of diameters\).{0,60}9.2 months",
        body["JP"],
    )
    person = re.search(
        r"Patient (\d+), with an EMC,.{0,500}PR after 10 cycles of therapy.{0,65}Figure 2C",
        body["CAB"],
    )
    assert person and re.search(
        "patient "
        + person[1]
        + r", extraskeletal myxoid chondrosarcoma. Multiple bilateral lung parenchymal nodules and non-calcified pleural masses.{0,180}after 98 cycles",
        body["CAB"],
    )
    print("Table, caption and within-report case checks passed.")


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else None)
