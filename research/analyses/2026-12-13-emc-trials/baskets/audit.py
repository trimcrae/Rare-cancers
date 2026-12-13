"""python audit.py [/path/to/cache] > counts.csv. Without cache, read five public sources."""

import csv
import hashlib
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.request import urlopen

sources = json.loads(Path(__file__).with_name("sources.json").read_text())


def read(name):
    m = sources[name]
    if len(sys.argv) == 2:
        data = Path(sys.argv[1], name).read_bytes()
    else:
        with urlopen(m["url"], timeout=50) as response:
            data = response.read()
    assert hashlib.sha256(data).hexdigest() == m["sha256"], name + " version changed"
    return data


def txt(e):
    return " ".join("".join(e.itertext()).split())


kw, td = [ET.fromstring(read("PMC" + x)) for x in ["4832855", "8292921"]]
k, t = [json.loads(read(x)) for x in ["kw", "td"]]
for doc, record, nct in [(kw, k, "NCT00921336"), (td, t, "NCT02564900")]:
    assert record["protocolSection"]["identificationModule"]["nctId"] == nct
    assert nct in txt(doc)
assert not k["hasResults"]
for phrase in [
    "Extraskeletal myxoid chondrosarcoma1 (7.7)",
    "All 13 patients received at least one dose",
    "Three patients did not have an on‐study response assessment",
    "10 patients evaluable for response, there were no complete or partial responses, four patients (40%) had stable disease",
    "remaining patients had progressive disease",
    "66.5 days",
]:
    assert phrase in txt(kw), phrase
assert "Ex, extraskeletal myxoid chondrosarcoma" in txt(td.findall(".//fig")[2])
assert "other, n = 21" in txt(td)
table = [[txt(e) for e in r] for r in td.findall(".//table-wrap")[2].iter("tr")]
assert table[0][3] == "Other cancers" and table[1][2] == "n = 22"


def column(start):
    rows = table[start : start + 5]
    assert [r[0] for r in rows] == ["CR", "PR", "SD", "PD", "Not evaluable"]
    counts = [int(r[3].split()[0]) for r in rows]
    assert sum(counts) == 22
    assert table[start + 5][3].startswith(str(sum(counts[:2])) + "/22")
    return counts


results = t["resultsSection"]
flow = results["participantFlowModule"]["periods"][1]
f = {
    m["type"]: a["numSubjects"]
    for m in flow["milestones"]
    for a in m["achievements"]
    if a["groupId"] == "FG014"
}
assert f["STARTED"] == "22" and f["Enrolled, But Not Dosed"] == "1"
o = results["outcomeMeasuresModule"]["outcomeMeasures"][2]
assert "1 extraskeletal myxoide chondrosarcoma" in o["description"]
assert "HER2-low gastric/GEJ" in o["description"]
assert {"groupId": "OG014", "value": "23"} in o["denoms"][0]["counts"]
assert [c["title"] for c in o["classes"]] == [
    "Complete response",
    "Partial response",
    "Stable disease",
    "Progressive disease",
    "Non-evaluable",
]
pool = [
    int(m["value"])
    for c in o["classes"]
    for z in c["categories"]
    for m in z["measurements"]
    if m["groupId"] == "OG014"
]
assert [a - b for a, b in zip(pool, column(27))] == [1, 0, 0, 0, 0]

# Figure 3C, manually identified pixels in 1475 x 1800 source, origin top left.
jpg = read("td3direct")
assert jpg.startswith(b"\xff\xd8")
assert (
    hashlib.sha256(jpg).hexdigest()
    == "0320ad596a405ffb0c3ee6091d4202c482c6ee9251afba6fb1fed8886202519d"
)
bar = 20 * (1339 - 1315) / (1339 - 1293)
last = 20 * (1384 - 1328) / (1384 - 1346)
months = 24 * (1096 - 990) / (1467 - 990)
print(f"Ex best {bar:+.1f}%, last {last:+.1f}% at {months:.1f} months", file=sys.stderr)
w = csv.writer(sys.stdout, lineterminator="\n")
w.writerow(
    ["trial", "group", "N", "CR", "PR", "SD", "PD", "unassessed_or_not_evaluable"]
)
for name, group, counts in [
    ("NCT00921336", "all dosed", [0, 0, 4, 10 - 4, 3]),
    ("NCT02564900", "other investigator", column(6)),
    ("NCT02564900", "other central", column(27)),
    ("NCT02564900", "pooled central OG014", pool),
]:
    w.writerow([name, group, sum(counts), *counts])
