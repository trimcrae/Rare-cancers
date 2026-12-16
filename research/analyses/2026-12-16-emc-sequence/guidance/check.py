"""Reconcile the treatment row, paragraph, references, guidelines and possible counterexamples."""

import hashlib
import json
import sys
from pathlib import Path
from zipfile import ZipFile

here = Path(__file__).resolve().parent
links = json.loads((here / "sources.json").read_text())
target = "Myxoid extraskeletal chondrosarcoma"
regimen = "Ewing sarcoma-type chemotherapy"
guidance = "Mesenchymal CS is usually considered to be sensitive to adjuvant or neoadjuvant therapy [IV, C] and is treated using a Ewing-type ChT regimen"
review = "10.1007/s12254-026-01116-0"
old = "10.1093/annonc/mdy310"
new = "10.1016/j.annonc.2021.08.1995"
assert links["table"]["url"].endswith(review + "/tables/1")
assert links["paper1p0"]["url"].endswith(review + ".pdf")
assert links["oldoa"]["url"].endswith(old) and links["currentoa"]["url"].endswith(new)
assert links["guide181"]["sha256"] != links["guide188"]["sha256"]
assert all(len(x["sha256"]) == 64 for x in links.values() if "sha256" in x)


def check(raw):
    import pymupdf
    from lxml import etree, html

    def x(f):
        return etree.parse(raw / f)

    def j(f):
        return json.loads((raw / f).read_bytes())

    def t(n):
        return " ".join(" ".join(n.itertext()).split())

    def page(f, num):
        with pymupdf.open(raw / f, filetype="pdf") as d:
            return " ".join(d[num - 1].get_text().split())

    for k, r in links.items():
        if "sha256" in r:
            assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == r["sha256"], k
    table = html.parse(raw / "table")
    rows = [[t(c) for c in r.xpath("./td|./th")] for r in table.xpath("//tr")]
    assert rows[0][1] == "First-line standard"
    assert [target, regimen, "No standard regimen", "Sunitinib + nivolumab"] in rows
    assert not any("Mesenchymal chondrosarcoma" in s for r in rows for s in r)
    para = "mesenchymal chondrosarcomas are treated with Ewing sarcoma regimens"
    assert para in t(html.parse(raw / "paper1l0").getroot())
    p = page("paper1p0", 3)
    assert para + " [28]" in p
    assert (
        "Myxoid ex- traskeletal chondrosar- coma Ewing sar- coma-type chemotherapy" in p
    )
    assert "advanced extraskeletal myxoid chon- drosarcoma" in p
    refs = j("cr")["message"]["reference"]
    assert refs[27]["DOI"] == old
    assert refs[29]["DOI"].lower() == "10.1200/jco.2025.43.16_suppl.11513"
    assert (
        "extraskeletal myxoid chondrosarcoma"
        in j("abstract")["message"]["title"][0].lower()
    )
    assert not j("cor")["message"]["total-results"]
    assert not j("cr")["message"].get("update-to")
    for k in ["guide181", "guide188"]:
        assert guidance in page(k, 11)
    a = page("guide211", 3)
    assert (
        "Extraskeletal myxoid chondrosarcoma" in a
        and "soft tissue sarcomas" in a
        and "mesenchymal chondrosarcoma (MCS)" in a
    )
    assert "Localised MCSs are usually treated" in page("guide211", 13)
    for v in [x("PMC11723950").find("body"), html.parse(raw / "uk").getroot()]:
        assert (
            "Extraskeletal myxoid chondrosarcoma is considered a soft tissue sarcoma"
            in t(v)
        )
    assert "extraskeletal myxoid chondrosarcoma and solitary fibrous tumour" in t(
        html.parse(raw / "uks").getroot()
    )
    assert "HEY1::NCOA2" in t(x("PMC12919272").find(".//abstract"))
    assert "Thirty-five patients" in t(x("PMC12919272").find(".//abstract"))
    assert (
        "Vincristine, doxorubicin, cyclophosphamide × 1 cycle, Ifosfamide, etoposide × 1 cycle"
        in t(x("mich").find(".//table-wrap"))
    )
    with ZipFile(raw / "oncotarget-08-21770-s002.docx") as z:
        history = t(etree.fromstring(z.read("word/document.xml")))
        assert "demonstrated disease progression after 2 total cycles" in history
    assert "VAC-IE" in page("mar", 2)
    japan = [t(r) for r in x("PMC4946242").xpath("//tr")]
    assert any("EMCS" in r and "(IE)" in r for r in japan)
    assert any(" MCS " in r and "(VDC)" in r for r in japan)
    ohio = [t(r) for r in x("PMC5687737").xpath("//tr")]
    assert any("Small blue round cell tumor VAC/IE" in r for r in ohio)
    assert any("Extraskeletal myxoid chondrosarcoma Sunitinib" in r for r in ohio)
    assert "as single agent in 1 case, in combination with ifosfamide in 10" in t(
        x("ita").find("body")
    )
    assert any(
        "Extraskeletal myxoid chondrosarcoma" in t(r)
        and "NDLS plus cyclophosphamide" in t(r)
        for r in x("ndls").xpath("//tr")
    )
    for k, n in [
        ("truepm", 43),
        ("pmg", 61),
        ("pmu", 36),
        ("guides", 13),
        ("pms", 11),
        ("author", 11),
    ]:
        assert (
            len(x(k + "a").xpath("//PubmedArticle"))
            == int(j(k)["esearchresult"]["count"])
            == n
        )
    assert [len(j(k)["results"]) for k in ["eg0", "eg1"]] == [16, 7]
    assert "ifosfamide, carboplatin, and etoposide" in t(x("truepma").getroot())
    print("Publisher row and paragraph, guidance and counterexamples checked.")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        check(Path(sys.argv[1]))
    else:
        print("Source manifest checked. Supply raw cache to check clinical text.")
