"""Capture selected public title metadata only, once per URL. Run in a new cache."""

import concurrent.futures
import datetime
import hashlib
import json
import pathlib
import sys
import time
from urllib.parse import urlencode
from urllib.request import urlopen

UNTIL = "2026-12-15"
BASE = "extraskeletal myxoid chondrosarcoma"
ALT = [
    "myxoid chondrosarcoma",
    "chordoid sarcoma",
    "myxoid sarcoma of soft parts",
    "condrosarcoma mixoide",
    "chondrosarcome myxoïde",
    "myxoides chondrosarkom",
    "kondrosarkom miksoid",
    "миксоидная хондросаркома",
    "骨外黏液样软骨肉瘤",
    "骨外粘液样软骨肉瘤",
    "骨外性粘液型軟骨肉腫",
    "골외 점액성 연골육종",
    "chondrosarcoma myxoides",
    "condrosarcoma mixóide",
    "NR4A3 sarcoma",
    "chondrosarcoma myxoid",
    "extraosseous chondrosarcoma",
]
# Quoted alternatives in OpenAlex. Also search broad two word variants.
GROUPS = [
    BASE,
    "myxoid chondrosarcoma",
    'chordoid sarcoma OR "myxoid sarcoma of soft parts"',
    'NR4A3 sarcoma OR "extraosseous chondrosarcoma"',
    '"condrosarcoma mixoide" OR "condrosarcoma mixóide" OR "condrossarcoma mixoide" OR "condrossarcoma mixóide" OR "chondrosarcome myxoïde" OR "chondrosarcome myxoide"',
    '"myxoides chondrosarkom" OR "myxoiden chondrosarkoms" OR "chondrosarcoma myxoides" OR "miksoid kondrosarkom" OR "kondrosarkom miksoid" OR "миксоидная хондросаркома"',
    '"骨外黏液样软骨肉瘤" OR "骨外粘液样软骨肉瘤" OR "骨外性粘液型軟骨肉腫" OR "骨外性粘液性軟骨肉腫" OR "골외 점액성 연골육종"',
]
GROUPS += [
    "NR4A3 sarcoma",
    "extraskeletal chondrosarcoma",
    '"myxoid sarcoma of soft parts"',
    '"extraskeletal myxoid chondrosarcomas" OR "extra-skeletal myxoid chondrosarcoma" OR "extraosseous myxoid chondrosarcoma" OR "extraskeletal myxoid chondrosarcoma"',
    '"myxoide Chondrosarkome" OR "myxoiden Chondrosarkom" OR "chondrosarcome myxoide" OR "condrosarcoma mixoideo" OR "condrosarcoma mixóide" OR "condrosarcoma mixoide" OR "condrossarcoma mixoide"',
    '"黏液样软骨肉瘤" OR "粘液样软骨肉瘤" OR "黏液樣軟骨肉瘤" OR "粘液型軟骨肉腫" OR "粘液性軟骨肉腫" OR "점액성 연골육종" OR "점액양 연골육종"',
    '"myxoid condrosarcoma" OR "myxoid chondrosarkoma" OR "myxoid chondrosacroma" OR "myxoid chondrosaroma" OR "myxoid chondrosacoma" OR "extraskeletal myxoid sarcoma" OR "extraskeletal mixoid chondrosarcoma" OR "chondrosarcoma mixoide"',
]


def request(db, q, page):
    if db == "oa":
        return "https://api.openalex.org/works?" + urlencode(
            {
                "filter": f"title.search:{q},to_publication_date:{UNTIL}",
                "select": "id,doi,title,ids,publication_year,publication_date,language",
                "per_page": 200,
                "page": page,
            }
        )
    return "https://api.crossref.org/works?" + urlencode(
        {
            "query.title": q,
            "filter": f"until-pub-date:{UNTIL}",
            "select": "DOI,title,published,published-online,published-print",
            "rows": 1000 if q == BASE else 200,
        }
    )


def unpack(db, b):
    x = json.loads(b)
    if db == "oa":
        return x["meta"]["count"], x["results"]
    return x["message"]["total-results"], x["message"]["items"]


def collect(db):
    for i, q in enumerate(GROUPS if db == "oa" else [BASE] + ALT):
        for p in range(1, 51):
            url = request(db, q, p)
            key = db if i == 0 and p == 1 else f"{db}{i}_{p}"
            target = cache / (key + ".json")
            u = target.with_suffix(".url")
            row = {
                "db": db,
                "q": q,
                "page": p,
                "url": url,
                "date": datetime.datetime.now(datetime.UTC).date().isoformat(),
            }
            try:
                if target.is_file():
                    assert u.read_text() == url
                    b = target.read_bytes()
                else:
                    time.sleep(0.6 if db == "oa" else 0.85)
                    b = urlopen(url, timeout=30).read()
                    unpack(db, b)
                    target.write_bytes(b)
                    u.write_text(url)
                n, items = unpack(db, b)
                row.update(
                    total=n,
                    rows=len(items),
                    sha256=hashlib.sha256(b).hexdigest(),
                    file=target.name,
                )
                print(key, n, len(items), flush=True)
            except (OSError, ValueError) as e:
                row.update(error=str(e))
                print(key, e, flush=True)
            (cache / (key + ".meta")).write_text(json.dumps(row, ensure_ascii=False))
            if "error" in row or db == "cr" or not items or n <= p * 200:
                break


if __name__ == "__main__":
    cache = pathlib.Path(sys.argv[1])
    cache.mkdir(exist_ok=True)
    with concurrent.futures.ThreadPoolExecutor(2) as ex:
        list(ex.map(collect, ["oa", "cr"]))
