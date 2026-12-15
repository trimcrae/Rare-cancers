"""Check numbered tables, attribution and the later trial supplement."""

import csv
import hashlib
import json
import sys
from pathlib import Path
from zipfile import ZipFile

from lxml import etree as et

here = Path(__file__).resolve().parent


def text(n):
    return " ".join(" ".join(n.itertext()).split())


def records(x, i):
    return [
        [text(c) for c in r]
        for r in x.xpath("//table-wrap")[i - 1].xpath(".//tr")
        if len(r) > 1
    ]


def docrows(x, i):
    return [
        [text(c) for c in r.xpath('./*[local-name()="tc"]')]
        for r in x.xpath('//*[local-name()="tbl"]')[i - 1].xpath(
            './*[local-name()="tr"]'
        )
    ]


def data(folder):
    q = et.parse(folder / "PMC5538848")
    a = records(q, 4)
    b = records(q, 5)
    for lines in [a, b]:
        assert [r[0] for r in lines if r[0].isdigit()] == [str(i) for i in range(1, 18)]
    assert "institutional pathologist to confirm CUP" in text(q.getroot())
    r = next(r for r in a if r[0] == "13")
    s = next(r for r in b if r[0] == "13")
    assert "EWSR1-NR4A3" in " ".join(r)
    assert "lung lesions" in " ".join(next(r for r in b if r[0] == "14"))
    yield ["CUP", r[0], r[3], r[5], s[2], s[4], s[5]]
    with ZipFile(folder / "mmc1.docx") as z:
        d = et.fromstring(z.read("word/document.xml"))
    row = docrows(d, 3)[1]
    assert row[0] == "Sarcoma" and "EWSR1-NR4A3" in row[1]
    ps = docrows(d, 4)[1:]
    assert len(ps) == 7 and all("PR" in r[2] for r in ps)
    assert not any("NR4A3" in " ".join(r) for r in ps)
    for p in ps:
        if "sarcoma" in p[0].lower():
            yield ["Trial", "S4", p[0], p[1], "VAN + EV", p[2], p[3]]
    m = next(r for r in records(et.parse(folder / "PMC7761870"), 1) if r[0] == "M2")
    yield ["Plasma", m[0], m[3], m[4], m[8], m[7], m[9]]
    assert "MEAF6-PHF1" in text(et.parse(folder / "ofmt").getroot())
    assert (
        json.loads((folder / "nct").read_text())["protocolSection"]["designModule"][
            "enrollmentInfo"
        ]["count"]
        == 123
    )


if __name__ == "__main__":
    rows = list(csv.reader((here / "extract.csv").open()))[1:]
    assert len(rows) == 4 and rows[0][1] == "13" and rows[0][5:] == ["PD", "2.7"]
    assert rows[-1][5] == "Lung" and "MEAF6" in rows[-1][3]
    assert len([r for r in rows if r[0] == "Trial" and "NR4A3" in r[3]]) == 0
    if len(sys.argv) > 1:
        d = Path(sys.argv[1])
        for k, r in json.loads((here / "sources.json").read_text()).items():
            if "sha256" in r:
                assert hashlib.sha256((d / k).read_bytes()).hexdigest() == r["sha256"]
        assert list(data(d)) == rows
    print("Checked phase I history, two partial response rows and M2 lung site")
