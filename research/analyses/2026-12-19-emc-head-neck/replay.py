"""Audit decision joins, clinical denominators and an optional local source replay."""
from collections import Counter
import csv
from hashlib import sha256
import json
from pathlib import Path
import sys
from xml.etree import ElementTree as ET


def check_markers(scratch):
    def rows(pmc, label):
        doc = ET.parse(scratch / "emc-1216-18/cranial/raw" / pmc)
        table, = [t for t in doc.findall(".//table-wrap") if t.findtext("label") == label]
        assert [c.text for c in table.find(".//thead/tr")][1:6] == [
            "GFAP", "Cytokeratin", "EMA", "S-100", "Vimentin"]
        return [["".join(c.itertext()).strip() for c in tr] for tr in table.findall(".//tbody/tr")]

    prior = rows("PMC12750061", "Table II.")
    assert prior.pop()[:6] == ["Present case", "(−)", "(−)", "(−)", "(−)", "(+)"]
    assert len(prior) == 12
    park, = [r for r in prior if r[0] == "Park et al, 2012"]
    assert park[1:6] == ["(−)", "(+), focal strong", "(+)", "(+)", ""]
    assert park[-1] == "(26)"
    hong, = [r for r in rows("PMC8561226", "Table 2") if r[0] == "Park et al. [12]"]
    assert hong[1:6] == ["(−)", "", "(+), focal strong", "(−)", "(+)"]
    doc = ET.parse(scratch / "emc-1217-1102/cerebellum/raw/PMC3483328")
    p, = ["".join(p.itertext()) for p in doc.findall(".//body//p")
          if "focally and strongly positive for epithelial membrane antigen" in "".join(p.itertext())]
    assert "and positive for vimentin" in p
    assert ("negative for S-100 protein (1 : 1000, Zymed, San Francisco, CA, USA), "
            "cytokeratin (1 : 250, Zymed San Francisco, CA, USA), and glial fibrillary acidic protein") in p

    def counts(data):
        def positive(i):
            cells = [r[i] for r in data if r[i]]
            assert all(c == "(−)" or c.startswith(("(+)", "(++)")) for c in cells)
            return sum("+" in c for c in cells), len(cells)

        pairs = [(r[2], r[4]) for r in data if r[2] and r[4]]
        return dict(CK=positive(2), S100=positive(4), vimentin=positive(5),
                    both_positive=(sum("+" in a and "+" in b for a, b in pairs), len(pairs)),
                    both_negative=(pairs.count(("(−)", "(−)")), len(pairs)))

    printed = counts(prior)
    assert printed == dict(CK=(2,10), S100=(7,10), vimentin=(7,8), both_positive=(1,9), both_negative=(3,9))
    park[1:6] = ["(−)", "(−)", "(+), focal strong", "(−)", "(+)"]
    sensitivity = counts(prior)
    assert sensitivity == dict(CK=(1,10), S100=(6,10), vimentin=(8,9), both_positive=(0,9), both_negative=(4,9))
    return {"printed": printed, "park_only": sensitivity}


here = Path(__file__).resolve().parent


def rows(name):
    with (here / (name + ".csv")).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def verify():
    evidence = rows("evidence")
    checks = {r["id"]: r for r in evidence}
    assert len(checks) == len(evidence) == 23
    decisions = {r["record"]: r for r in rows("decisions")}
    assert len(decisions) == len(rows("decisions")) == 9
    assert Counter(r["decision"] for r in decisions.values()) == {
        "Access exhausted": 7, "Open": 1, "Audited to available evidence": 1}
    assert all(r["status"] == "Partial" and r["tier"] == "Tier 1" for r in decisions.values())
    assert decisions["PMID:10439798"]["decision"] == "Open"
    assert decisions["PMID:41476450"]["decision"] == "Audited to available evidence"
    assert Counter(c["id"] for c in rows("challenge")) == Counter(checks.keys())
    for c in rows("challenge"):
        d = decisions[c["record"]]
        assert c["reader"] == d["challenger"] != d["reader"]
        assert checks[c["id"]]["record"] == c["record"]
    for key, d in decisions.items():
        assert sum(x["record"] == key for x in evidence) == int(d["new_checks"])
        assert {r["area"] for r in rows("coverage") if r["record"] == key} == {
            "text", "tables", "figures", "supplements", "linked sources", "results"}
    major, = rows("impact")
    correction, = rows("corrections")
    assert major["grade"] == major["first_grade"] == major["second_grade"] == "Major"
    assert major["reader"] != major["challenger"]
    assert major["root"] == correction["finding"] == checks[major["support"]]["root"]
    assert checks[major["support"]]["status"] == "conflict_as_printed"
    assert 2 + 6 + 6 + 3 + 2 + 6 == 25 and 2 + 4 == 6
    assert (5 + 2 + 5 + 3, 6 + 2 + 6 + 3) == (15, 17)
    assert 6 * 12 == 72  # strict upper bound on stated remission, not a date
    sources = json.loads((here / "sources.json").read_text())
    assert len(sources) == len({r["url"] for r in sources.values()}) == 50
    assert sum(bool(r["sha256"]) for r in sources.values()) == 47
    assert len(rows("versions")) == 65
    return sources


def local(scratch, sources):
    files = {}
    for r in rows("versions"):
        data = (scratch / r["file"]).read_bytes()
        assert sha256(data).hexdigest() == r["sha256"] and len(data) == int(r["bytes"])
        if r["item"].startswith("MED"):
            pmid = r["item"][3:]
            entry, = [v for v in json.loads(data)["resultList"]["result"] if v["id"] == pmid]
            files[r["item"]] = entry["abstractText"].lower()
        else:
            files[r["item"]] = data
    for name, r in sources.items():
        if r["sha256"]:
            b = (scratch / "emc-source-pool/priority1635/objects" / r["sha256"]).read_bytes()
            assert sha256(b).hexdigest() == r["sha256"] and len(b) == int(r["size"])
            files[name] = b
    for tag in ["S21", "S22"]:
        assert all(s in files[tag].lower() for s in [b"purchase", b"20 weeks"])
    assert "plantar surface of the left foot" in files["MED273676"]
    assert "less than six-year remission" in files["MED273676"]
    issue = json.loads(files["S49"])
    assert issue["metadata"]["access-restricted-item"] == "true"
    assert issue["metadata"]["title"].endswith("1978-05: Vol 36 Iss 5")
    assert {"Text PDF", "JPEG 2000", "DjVuTXT"} <= {
        f["format"] for f in issue["files"] if f.get("private") == "true"}
    assert all(s in files["MED10439798"] for s in
               ["(2/2)", "(4/6)", "(5/6)", "(3/3)", "perichondrial"])
    assert b"24980082" in files["S48"] and b"302" in files["S50"]
    assert "20 months later" in files["MED10982652"]
    assert "fracture of the right femur" in files["MED10982652"]
    assert all(files[f"bf{i}img"].startswith(b"\x89PNG") for i in (1, 2, 3))
    assert "below-the-knee amputation" in files["MED22438126"]
    assert "right frontal mass" in files["MED22426765"]
    print(check_markers(scratch))


if __name__ == "__main__":
    manifest = verify()
    if len(sys.argv) == 2:
        local(Path(sys.argv[1]), manifest)
    print("Packet 60 verified. Nine decisions, 23 challenged checks, one Major finding.")
