"""Replay targeted article triage and verify the source passages, without network access."""

import csv
import hashlib
import json
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
files = json.loads((root / "sources.json").read_text())
cues = [
    r"\bEMCs?\b|extra[- ]?skeletal myxoid|myxoid chondrosarcoma|NR4A3|NCT02066285|GEIS.?32",
    r"pazopanib|votrient|NCT02066285|GEIS.?32",
    r"clinical benefit|disease control|symptom|pain relief|patient.report|quality of life|\bCBR\b|\bDCR\b|\b65\s?%|\b91\s?%|dyspn|breathl|cough|shortness of breath",
]
anchors = {
    "PMC5837964": [
        "conventional chondrosarcoma grade 2",
        "improvement of symptoms",
        "NCT02066285",
    ],
    "PMC6280406": [
        "EWSR1–NR4A3",
        "shortness of breath or cough for several years",
        "worsening diarrhea",
        "24 patients",
        "prolonged disease stabilization from pazopanib",
    ],
    "PMC9830299": [
        "extra-skeletal myxoid chondrosarcoma",
        "received pazopanib in 2016",
        "progressive breathlessness since starting treatment",
        "eight cycles of trabectedin",
    ],
    "PMC7308468": [
        "clinical benefit in 50%",
        "Control rate with chemotherapy of all assessable patients was 50%",
        "pazopanib was administered to one patient with stable disease",
    ],
    "PMC8368095": ["myxoid chondrosarcoma", "Other sarcoma includes"],
    "PMC5568712": ["GEIS-32", "Preliminary results of the EMC cohort"],
    "PMC12955024": ["Stacchiotti S2019260-18Extraskeletal myxoid chondrosarcoma91"],
    "PMC11816224": ["Pain Interference", "NR4A3"],
}


def norm(s):
    return " ".join(s.split())


def read_body(f):
    import pymupdf
    from lxml import etree, html

    def text(n):
        return norm("".join(n.itertext()))

    b = f.read_bytes()
    if b.startswith(b"%PDF"):
        with pymupdf.open(stream=b, filetype="pdf") as pdf:
            return [norm(p.get_text()) for p in pdf]
    if f.name.endswith(("html", "alt")):
        tree = html.fromstring(b)
        return [
            text(n)
            for n in tree.xpath("//article//p|//article//tr|//article//figcaption")
        ]
    tree = etree.fromstring(b, etree.XMLParser(recover=True))
    return [
        text(n)
        for n in tree.xpath("//abstract//p|//body//p|//body//tr|//body//caption")
    ]


def count(ps):
    marks = [
        sum(bool(re.search(c, t, re.IGNORECASE)) << i for i, c in enumerate(cues))
        for t in ps
    ]
    return [sum(1 for n in marks if n & b == b) for b in [1, 2, 4, 7]] + [
        sum(
            bool(m & 4 and any(x & 1 for x in marks[max(i - 1, 0) : i + 2]))
            for i, m in enumerate(marks)
        )
    ]


def search(raw):
    def j(k):
        return json.loads((raw / k).read_bytes())

    with (raw / "previous").open() as f:
        ids = {r["article"] for r in csv.DictReader(f)}
    assert len(ids) == 116
    for i in range(5):
        e = j(f"e{i}")
        p = j(f"p{i}")["esearchresult"]
        assert len(e["resultList"]["result"]) == e["hitCount"]
        assert len(p["idlist"]) == int(p["count"])
        ids.update(r["pmcid"] for r in e["resultList"]["result"] if r.get("pmcid"))
        ids.update("PMC" + s for s in p["idlist"])
    for k in ("o0", "o1", "o2", "earlycites"):
        q = j(k)
        assert len(q["results"]) == q["meta"]["count"]
        ids.update(
            "PMC" + r["ids"]["pmcid"].split("/")[-1].removeprefix("PMC")
            for r in q["results"]
            if r["ids"].get("pmcid")
        )
    return ids


def check(raw=None):
    with (root / "screen.csv").open() as f:
        rows = list(csv.DictReader(f))
    ids = {r["article"] for r in rows}
    assert len(ids) == len(rows) == 246 and set(anchors) <= ids
    assert len({r["file"] for r in rows}) == len(rows)
    assert sum(r["status"] == "limited" for r in rows) == 4
    for s in files.values():
        assert re.fullmatch("[0-9a-f]{64}", s["sha256"])
    assert sum(int(r["all_three"]) > 0 for r in rows) == 19
    assert sum(int(r["adjacent"]) > 0 and int(r["drug"]) > 0 for r in rows) == 66
    assert {r["article"] for r in rows if r["status"] == "source check"} == set(anchors)
    if raw:
        for key, record in files.items():
            assert (
                hashlib.sha256((raw / key).read_bytes()).hexdigest() == record["sha256"]
            ), key
        assert search(raw) == ids
        for r in rows:
            ps = read_body(raw / r["file"])
            assert list(
                map(
                    int,
                    [
                        r[k]
                        for k in (
                            "disease",
                            "drug",
                            "endpoint",
                            "all_three",
                            "adjacent",
                        )
                    ],
                )
            ) == count(ps), r["file"]
            for phrase in anchors.get(r["article"], []):
                assert phrase.lower() in " ".join(ps).lower(), phrase
    print(
        len(rows),
        "candidates,",
        sum(int(r["all_three"]) > 0 for r in rows),
        "same block,",
        sum(int(r["adjacent"]) > 0 and int(r["drug"]) > 0 for r in rows),
        "with drug in document and outcome by disease cue.",
    )


if __name__ == "__main__":
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else None)
