"""Apply four saved client filters to public, aggregate sample counts."""

import csv
import json
import sys
from pathlib import Path
from urllib.parse import parse_qs, urlparse

HERE = Path(__file__).resolve().parent
PREVIOUS = HERE.parents[1] / "2026-12-13-emc-cohort-labels" / "labels"


def run(path=PREVIOUS):
    data = json.loads((HERE / "sources.json").read_text())
    attrs = data["attributes"]["data"]
    assert len(attrs) == 6
    with (path / "cross-tab.csv").open(newline="", encoding="utf8") as f:
        raw = list(csv.DictReader(f))
    assert sum(int(x["records"]) for x in raw) == 42714
    terms = json.loads((path / "terms.json").read_text())
    counts = {}
    for req in json.loads((HERE / "requests.json").read_text()):
        query = parse_qs(urlparse(req["url"]).query)
        assert query["id"] == ["msk_ch_2023"]
        (single,) = req["filters"]["clinicalDataFilters"]
        (field,) = query["filterAttributeId"]
        (value,) = query["filterValues"]
        assert single == {"attributeId": field, "values": [{"value": value}]}
        (a,) = (r for r in attrs if r["clinicalAttributeId"] == field)
        assert (
            a["datatype"] == "STRING"
            and not a["patientAttribute"]
            and int(a["priority"]) > 0
        )
        assert not any(w in value for w in "%_") and value.upper() != "NA"
        # Only literal English strings, without SQL wildcard characters or null selection.
        selected = [x for x in raw if x[field].upper() == value.upper()]
        counts[field, value] = (
            sum(int(x["records"]) for x in selected),
            sum(int(x["records"]) for x in selected if x["ONCOTREE_CODE"] == "EMCHS"),
        )
    detail = "CANCER_TYPE_DETAILED"
    assert counts == {
        ("ONCOTREE_CODE", "EMCHS"): (10, 10),
        (detail, terms["EMCHS"][0]): (0, 0),
        (detail, terms["ES"][0]): (452, 10),
        (detail, "EMCHS"): (0, 0),
    }
    for key, pair in counts.items():
        print(*key, *pair, sep=" | ")


if __name__ == "__main__":
    run(Path(sys.argv[1]) if len(sys.argv) > 1 else PREVIOUS)
