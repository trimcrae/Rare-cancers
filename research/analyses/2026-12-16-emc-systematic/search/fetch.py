"""Collect public search results to a new external directory. Keep article text out of git."""

import hashlib
import json
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from xml.etree import ElementTree as ET

PHRASES = [
    "myxoid chondrosarcoma",
    "myxoid chondrosarcomas",
    "chordoid sarcoma",
    "chordoid sarcomas",
    "myxoid extraskeletal chondrosarcoma",
    "extraskeletal chondromyxosarcoma",
    "extraskeletal myxoid chondrosarcoma",
    "extra-skeletal myxoid chondrosarcoma",
    "extraskeletal myxoid chondrosarcomata",
]
BODY = [
    "extraskeletal myxoid chondrosarcoma",
    "extra-skeletal myxoid chondrosarcoma",
    "extraskeletal myxoid chondrosarcomas",
    "extra-skeletal myxoid chondrosarcomas",
]


def query(pubmed):
    def term(t):
        return f'"{t}"[tiab]' if pubmed else f'TITLE_ABS:"{t}"'

    return " OR ".join(
        [term(t) for t in PHRASES]
        + [
            "("
            + term("NR4A3")
            + " AND ("
            + " OR ".join(
                term(t)
                for t in ("sarcoma", "chondrosarcoma", "sarcomas", "chondrosarcomas")
            )
            + "))"
        ]
    )


API = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"


def get(name, base, params):
    url = base + "?" + urlencode(params)
    f = out / name
    info = out / (name + ".receipt")
    if info.exists():
        assert json.loads(info.read_text())["url"] == url
        return f.read_bytes()
    for trial in range(5):
        time.sleep(0.55 + trial * 4)
        try:
            with urlopen(
                Request(url, headers={"User-Agent": "EMC-report-search/1.0"}),
                timeout=65,
            ) as res:
                b = res.read()
            if name.endswith(".xml"):
                assert ET.fromstring(b).tag == "PubmedArticleSet"
            else:
                assert "error" not in json.loads(b)
            f.write_bytes(b)
            info.write_text(
                json.dumps(
                    {
                        "url": url,
                        "retrieved": datetime.now(UTC).isoformat(),
                        "sha256": hashlib.sha256(b).hexdigest(),
                    }
                )
            )
            print(name, len(b), flush=True)
            return b
        except (OSError, ValueError, ET.ParseError, AssertionError) as exc:
            print(name, exc, flush=True)
    raise RuntimeError(name)


def pm():
    j = json.loads(
        get(
            "pubmed.json",
            API + "esearch.fcgi",
            {"db": "pubmed", "retmode": "json", "retmax": 9999, "term": query(True)},
        )
    )["esearchresult"]
    print("PubMed", j["count"], j.get("warninglist"), flush=True)
    ids = j["idlist"]
    assert int(j["count"]) == len(ids)
    for i in range(0, len(ids), 100):
        get(
            f"pm{i:04d}.xml",
            API + "efetch.fcgi",
            {"db": "pubmed", "retmode": "xml", "id": ",".join(ids[i : i + 100])},
        )


def ep():
    for prefix, q in [
        ("abstract", query(False)),
        (
            "anywhere",
            " OR ".join(
                '"' + t + '"'
                for t in BODY
                + [
                    "EWSR1-NR4A3",
                    "TAF15-NR4A3",
                    "EWS-CHN",
                    "EWS-TEC",
                    "extraskeletal mixoid chondrosarcoma",
                    "extrasceletal myxoid chondrosarcoma",
                    "extra skeletal myxoid chondrosarcoma",
                    "extraskelletal myxoid chondrosarcoma",
                ]
            ),
        ),
    ]:
        cursor = "*"
        n = 0
        while True:
            data = json.loads(
                get(
                    f"{prefix}{n:05d}.json",
                    "https://www.ebi.ac.uk/europepmc/webservices/rest/search",
                    {
                        "query": q,
                        "format": "json",
                        "pageSize": 1000 if prefix == "abstract" else 100,
                        "cursorMark": cursor,
                    },
                )
            )
            n += len(data["resultList"]["result"])
            print(prefix, n, data["hitCount"], flush=True)
            if n >= data["hitCount"]:
                break
            assert cursor != data["nextCursorMark"]
            cursor = data["nextCursorMark"]


if __name__ == "__main__":
    out = Path(sys.argv[1])
    out.mkdir(exist_ok=True, parents=True)
    with ThreadPoolExecutor(max_workers=2) as pool:
        for task in [pool.submit(pm), pool.submit(ep)]:
            task.result()
