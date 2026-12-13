"""Reconcile two source rereads, then test the conditional assignment in Pollack."""

import csv
import hashlib
import io
import json
import sys
from collections import Counter
from pathlib import Path

BASE = Path(__file__).resolve().parent
CODES = {"Exact": "E", "Limited": "C", "Disputed": "Q", "No assignment": "-"}


def rows(name):
    with (BASE / name).open() as f:
        data = list(csv.DictReader(f))
    result = {r["pmcid"]: r for r in data}
    assert len(data) == len(result) == 44
    return result


def check():
    prior = rows("../reread/assessments.csv")
    first, deep = rows("blind-abstracts.csv"), rows("blind-full.csv")
    assert prior.keys() == first.keys() == deep.keys()
    assert all(prior[k]["abstract"] == CODES[x["decision"]] for k, x in first.items())
    changed = {k for k, x in deep.items() if prior[k]["deep"] != CODES[x["decision"]]}
    assert changed == {"PMC7489365", "PMC7286446", "PMC9187109"}
    terms = lambda val, field, crit: {k for k, r in val.items() if r[field] == crit}
    exact = terms(prior, "deep", "E")
    baseline = terms(prior, "abstract", "E")
    other = terms(deep, "decision", "Exact")
    assert exact == {
        "PMC11443219",
        "PMC2716936",
        "PMC4946242",
        "PMC7674086",
        "PMC8776602",
    }
    assert baseline == {"PMC4946242"} and other == exact | {"PMC7489365"}
    assert (terms(prior, "earlier_deep", "E") - exact) == {"PMC9187109"}
    assert len(terms(first, "decision", "Exact")) == 1
    print(
        "44 matched reports. Both AI passes assigned the same five groups. One conditional addition."
    )
    print(Counter(r["decision"] for r in deep.values()))


def verify(main, extra):
    from xml.etree import ElementTree

    import fitz
    from PIL import Image

    data = json.loads((BASE / "sources.json").read_text())

    def load(name):
        folder = extra if name == "f05590" else main
        buf = (folder / name).read_bytes()
        assert hashlib.sha256(buf).hexdigest() == data[name]["sha256"]
        return buf

    article = ElementTree.fromstring(load("PMC7489365"))
    table = article.findall(".//table-wrap")[0]
    hist = [
        "".join(row.itertext()).strip()
        for row in table.findall(".//tr")
        if "chondrosarcoma" in "".join(row.itertext()).lower()
    ]
    assert hist == [
        "Clear cell chondrosarcoma1 (3)",
        "Conventional chondrosarcoma3 (8)",
        "Extraskeletal myxoid chondrosarcoma1 (3)",
    ]
    with fitz.open(stream=load("f05590"), filetype="pdf") as pdf:
        assert "Brown" in pdf[6].get_text()
        raw = pdf.extract_image(pdf[6].get_images()[0][0])["image"]
    image = Image.open(io.BytesIO(raw)).convert("RGB")
    assert image.size == (1089, 1132)
    for x in [870, 871, 882, 884, 885, 886, 892, 893, 904, 905, 906, 908]:
        hits = []
        for y in range(949, 1003):
            r, g, b = image.getpixel((x, y))
            if 92 < r < 160 and r - b >= 8 and b < g < r:
                hits.append(y)
        assert len(hits) == 5, (x, hits)
        if x == 884:
            assert hits == [958, 962, 977, 981, 985]
        if x == 908:
            assert hits == [958, 963, 968, 987, 996]
    full = Image.open(
        io.BytesIO(load("PMC7489365_jamaoncol-e203689-g001.jpg"))
    ).convert("RGB")
    assert full.size == (3892, 1450)
    # Manually located endpoints in the supplement and the nearest corresponding main-plot line.
    for a, b, x, y in [
        (925, 972, 2783, 708),
        (931, 960, 2808, 644),
        (972, 932, 3015, 491),
        (1019, 974, 3250, 721),
        (1044, 967, 3372, 680),
    ]:
        assert abs((a - 819) / 0.398 - (x - 2259) / 1.966) < 5
        assert abs((974 - b) / 0.98 - (721 - y) / 5.27) < 2
        nearby = [full.getpixel((x + j, y)) for j in (-1, 0, 1)]
        assert any(r > 180 and r - g > 50 and g - bl > 35 for r, g, bl in nearby)
    print(
        "Verified rows, image sizes, cross-sections and orange pixels near the five manually paired endpoints."
    )


if __name__ == "__main__":
    check()
    if len(sys.argv) > 1:
        verify(Path(sys.argv[1]), Path(sys.argv[2]))
