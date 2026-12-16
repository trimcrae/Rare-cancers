"""Additional full text route, NCBI PMC including mixed reports."""

import json
import sys
from pathlib import Path

import fetch

if __name__ == "__main__":
    fetch.out = Path(sys.argv[1])
    query = " OR ".join(
        '"' + x + '"'
        for x in fetch.BODY
        + [
            "EWSR1-NR4A3",
            "TAF15-NR4A3",
            "EWS-CHN",
            "EWS-TEC",
            "NR4A3 rearranged sarcoma",
            "myxoid chondrosarcoma of soft parts",
        ]
    )
    j = json.loads(
        fetch.get(
            "pmc.json",
            fetch.API + "esearch.fcgi",
            {"db": "pmc", "retmode": "json", "retmax": 9999, "term": query},
        )
    )["esearchresult"]
    ids = j["idlist"]
    print("PMC", j["count"], j.get("warninglist"), flush=True)
    assert len(ids) == int(j["count"])
    for i in range(0, len(ids), 100):
        fetch.get(
            f"pmc{i:04d}.json",
            fetch.API + "esummary.fcgi",
            {"db": "pmc", "retmode": "json", "id": ",".join(ids[i : i + 100])},
        )
