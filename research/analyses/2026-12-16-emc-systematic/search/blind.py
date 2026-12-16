"""Make private reading batches from PubMed XML. Do not redistribute abstracts."""

import json
import sys
from pathlib import Path
from xml.etree import ElementTree as ET


def clean(node):
    return " ".join("".join(node.itertext()).split()) if node is not None else ""


def items(raw):
    for path in sorted(raw.glob("pm*.xml")):
        for record in ET.parse(path).getroot():
            article = record.find("MedlineCitation/Article")
            if article is None:
                article = record.find("BookDocument")
            title = clean(article.find("ArticleTitle")) or clean(
                article.find("VernacularTitle")
            )
            abstract = " ".join(
                clean(n) for n in article.findall("Abstract/AbstractText")
            )
            yield record.findtext(".//PMID"), title, abstract


def batches(raw):
    ids = json.loads((raw / "pubmed.json").read_bytes())["esearchresult"]["idlist"]
    data = list(items(raw))
    assert ids == [m[0] for m in data]
    for i, (pmid, title, abstract) in enumerate(data):
        yield (i % 6) + 1, i + 1, pmid, title, abstract


if __name__ == "__main__":
    dest = Path(sys.argv[2])
    dest.mkdir(parents=True, exist_ok=True)
    for i in range(1, 7):
        rows = [
            f"{n} {pmid} {title} | {abstract or '[abstract absent]'}"
            for k, n, pmid, title, abstract in batches(Path(sys.argv[1]))
            if k == i
        ]
        (dest / f"{i}.txt").write_text("\n".join(rows) + "\n")
