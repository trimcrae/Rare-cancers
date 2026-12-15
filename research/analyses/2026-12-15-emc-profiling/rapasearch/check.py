"""Offline checks, optionally replay a local snapshot (lxml and xlrd)."""

import csv
import hashlib
import json
import re
import sys
import zipfile
from pathlib import Path

here = Path(__file__).resolve().parent


def t(x):
    return " ".join(" ".join(x.itertext()).split())


m = r"\b(sirolimus|rapamycin|temsirolimus|everolimus|ridaforolimus|rapalog|nab-sirolimus|deforolimus|Torisel|Rapamune|Afinitor|RAD001|CCI-779|AP23573)s?\b"
d = r"\b(?:E[S]?MCS?\b|NR4A3)|extra[- ]?skeletal myxoid|myxoid chondrosarcoma"


def replay(raw):
    import xlrd
    from lxml import etree as e
    from lxml import html

    for k, v in receipts.items():
        if "sha256" in v:
            b = (raw / k).read_bytes()
            assert (
                hashlib.sha256(b).hexdigest() == v["sha256"] and len(b) == v["bytes"]
            ), k

    def hits(n):
        a = json.loads((raw / n).read_text())["esearchresult"]
        assert len(a["idlist"]) == int(a["count"])
        return ["PMC" + s for s in a["idlist"]]

    assert hits("mtqTitle") == ["PMC5400622"]
    rows = []
    for n in hits("mtqBody"):
        q = next(q for q in [n, n + "ht", n + "alt", n + "ep"] if (raw / q).is_file())
        if q.endswith(("ht", "alt")):
            x = html.parse(str(raw / q))
            title = t(x.find(".//title"))
            body = t(x.find(".//article"))
        else:
            x = e.parse(str(raw / q))
            title = t(x.xpath("//article-title")[0])
            body = t(x.find("body"))
        rows.append(
            [
                n,
                q,
                str(len(re.findall(m, body, re.IGNORECASE))),
                str(len(re.findall(d, body, re.IGNORECASE))),
                title,
            ]
        )
    y = e.parse(str(raw / "PMC3342254"))
    a = [
        [t(c) for c in r.xpath("td")] for r in y.xpath("//table-wrap")[1].xpath(".//tr")
    ]
    s = xlrd.open_workbook(str(raw / "fig314590raw")).sheet_by_index(0)
    assert [[name, str(r), str(n)] for name, r, n in table] == [
        s.row_values(i) for i in range(7, 17)
    ]
    for name, r, n in table:
        assert [name, str(r), str(n)] in a, name
    for phrase in [
        "49 of the patients were participating in a phase II clinical study of cyclophosphamide and sirolimus",
        "41 patients at the University of Michigan after one cycle",
        "12 of 41 patients demonstrated stable disease after 4 cycles",
        "leiomyosarcoma (n = 18)",
    ]:
        assert phrase in t(y.getroot())
    p = e.parse(str(raw / "PMC7718495ep"))
    assert [
        t(r)
        for r in p.xpath("//table-wrap")[1].xpath(".//tr")
        if "chondrosarcoma" in t(r)
    ] == ["Extraskeletal myxoid chondrosarcoma 1"]
    with zipfile.ZipFile(raw / "mmc1.docx") as z:
        pars = [
            t(p)
            for p in e.fromstring(z.read("word/document.xml")).xpath(
                '//*[local-name()="p"]'
            )
        ]
    case = next(u for u in pars if "Patient # 3" in u)
    for phrase in [
        "myxoid chondrosarcoma",
        "pulmonary metastases at the time of diagnosis",
        "not employ systemic therapy until imaging-proven disease progression",
        "progression of pulmonary metastatic disease 8 months after local therapy",
        "started on systemic therapy with sunitinib",
    ]:
        assert phrase in case
    assert any(
        "Patient # 2" in u and "Ewing-like" in u and "temsirolimus" in u for u in pars
    )
    return rows


receipts = json.loads((here / "sources.json").read_text())
table = json.loads((here / "table.json").read_text())
assert [sum(r[i] for r in table) for i in (1, 2)] == [49, 22]
assert table[7] == ["Extraskeletal myxoid chondrosarcoma", 2, 1]
assert (max(0, 41 + 2 - 49), min(41, 2)) == (0, 2)
with (here / "screen.csv").open() as f:
    rows = list(csv.reader(f))[1:]
assert len(rows) == len({r[0] for r in rows}) == 89
assert all("sha256" in receipts[r[1]] for r in rows)
assert {"PMC3342254", "PMC5400622", "PMC7718495"} <= {r[0] for r in rows}
if len(sys.argv) > 1:
    assert rows == replay(Path(sys.argv[1]))
print("89 records, 2 refractory EMC, 1 naïve EMC. Snapshot replay:", len(sys.argv) > 1)
