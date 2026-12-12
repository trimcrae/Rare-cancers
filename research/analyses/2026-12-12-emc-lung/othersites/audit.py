"""Reproduce the patient ID and tissue checks using public aggregate evidence.
Run python audit.py from this directory (Python 3, xlrd >= 2, scipy >= 1.10).
Downloads to memory only. With --local DIR read same bytes from the named files.
"""
from collections import Counter
import csv
from hashlib import sha256
import io
from pathlib import Path
import sys
from urllib.request import urlopen

import xlrd
from scipy.stats import fisher_exact
from scipy.stats.contingency import odds_ratio


def fetch(path, url, digest):
    data = ((Path(sys.argv[2]) / path).read_bytes() if sys.argv[1:2] == ["--local"]
            else urlopen(url, timeout=90).read())
    if sha256(data).hexdigest() != digest:
        raise ValueError(f"Unexpected file, check the source before reanalysis: {path}")
    return data


def hub(commit, name, local, digest):
    url = f"https://media.githubusercontent.com/media/cBioPortal/datahub/{commit}/public/sarcoma_msk_2022/{name}"
    data = fetch(local, url, digest)
    return list(csv.DictReader((s for s in io.StringIO(data.decode()) if not s.startswith("#")), delimiter="\t"))


def check(condition, message):
    if not condition:
        raise ValueError(message)


book = fetch("suppl", "https://pmc-oa-opendata.s3.amazonaws.com/PMC9200814.1/41467_2022_30496_MOESM2_ESM.xls",
             "88c1a0bab7509ffe3bcff955b89f3d60ddb58a68311cd4c56ca4b0c78506b475")
v, s = xlrd.open_workbook(file_contents=book).sheets()
check(v.row_values(0, 0, 4) == ["de-identified ID", "gene", "partner_gene", "alteration_type"], "variant headers")
check(s.row_values(0, 0, 4) == ["de-identified ID", "initial_diagnosis", "final_diagnosis", "tissue"], "clinical headers")
samples = {int(s.cell_value(i, 0)): s.row_values(i, 1, 4) for i in range(1, s.nrows)}
check(len(samples) == s.nrows - 1 == 7494, "clinical keys")
diagnosis = "extraskeletal myxoid chondrosarcoma"
emc = {k for k, (initial, final, site) in samples.items() if final == diagnosis}
print("EMC final", len(emc), "initial", sum(x[0] == diagnosis for x in samples.values()))
print("Initial labels of final EMC records", sorted(Counter(samples[k][0] for k in emc).items()))
events = [(int(k), a, b) for k, a, b, kind in (v.row_values(i, 0, 4) for i in range(1, v.nrows)) if kind == "RE"]
check(all(k in samples for k, a, b in events), "unmatched source ID")
partners = {k: [] for k in samples}
for k, a, b in events:
    if "NR4A3" in (a, b):
        partners[k].append(b if a == "NR4A3" else a)
print("All NR4A3 calls by final diagnosis and partner", sorted(Counter(
    (samples[k][1], gene) for k, genes in partners.items() for gene in genes).items()))
check(len(emc) == 75 and all(len(set(partners[k]) & {"TAF15", "EWSR1"}) == 1 for k in emc), "partner ambiguity")
dual = {k for k in emc if len(partners[k]) > 1}
check(len(dual) == 1 and all(set(partners[k]) == {"EWSR1", "SASH1"} for k in dual), "additional partner calls")
print("Additional SASH1 call in one EWSR1 record", sorted(samples[k][2] for k in dual))
sites = {gene: Counter(samples[k][2] for k in emc if gene in partners[k]) for gene in ("EWSR1", "TAF15")}
for gene, counts in sites.items():
    print(gene, sorted(counts.items()))
check(sum(c.total() for c in sites.values()) == 75, "counted each EMC once")

for name, keep, comparators in [
    ("All known sites", emc, None),
    ("Lung or soft tissue", emc, {"soft tissue"}),
    ("Known sites excluding dual", emc - dual, None),
]:
    table = []
    for gene in sites:
        tissues = [samples[k][2] for k in keep if gene in partners[k]]
        comparator = sum(t in comparators if comparators else t not in ("unknown", "lung") for t in tissues)
        table.append([tissues.count("lung"), comparator])
    est = odds_ratio(table, kind="conditional")
    ci = est.confidence_interval(confidence_level=.95)
    print(name, table, "conditional OR %.3f, 95%% CI %.3f to %.3f, two-sided Fisher p %.4f" %
          (est.statistic, ci.low, ci.high, fisher_exact(table).pvalue))

commit = "a022eca324072ce6575586e5ea5fda305fc90a90"
clinical = hub(commit, "data_clinical_sample.txt", "data_clinical_sample.txt",
               "ca98900d145c39e74b49f0f2a75d7f339e4e5afc283053bbf67685bb3f5cf83a")
prefix = "sarcoma_msk_2022-"
lookup = {prefix + str(k): k for k in samples}
check(len(clinical) == len(samples) == len({r["PATIENT_ID"] for r in clinical}) and
      {r["SAMPLE_ID"] for r in clinical} == set(lookup), "clinical IDs")
check(all(samples[lookup[r["SAMPLE_ID"]]][2] == r["SAMPLE_TISSUE"].lower() for r in clinical), "site disagreement")
portal_emc = {r["SAMPLE_ID"] for r in clinical if r["ONCOTREE_CODE"] == "EMCHS"}
check({lookup[k] for k in portal_emc} == emc, "clinical membership")
print("All 7494 clinical tissue labels and 75 EMC memberships agree by ID")
print("Original workbook rearrangements", len(events), "distinct IDs", len(set(k for k, _, _ in events)))
for rev, filename, checksum in [
    (commit, "data_sv.txt", "d9fc3fc8073104c3f364825972921f271b5e8793eefcf71331c3cff7d3882701"),
    ("b04d967a8c6436e2c5208c4e1ab9a508302aae0f", "old", "c1226c70a50e45e8c7edad6ee95740843216cd1e6dd64e363a09fa7d67ffd14e")
]:
    raw = hub(rev, "data_sv.txt", filename, checksum)
    rows = [(lookup[x["Sample_Id"]], x["Site1_Hugo_Symbol"], x["Site2_Hugo_Symbol"]) for x in raw]
    check([k for k, a, b in rows] == list(range(4, 3775)) and len(rows) == len(events), "ID sequence")
    calls = [k for k, a, b in rows if "NR4A3" in (a, b)]
    print(rev, "NR4A3 events", len(calls), "EMC IDs joined", len(emc.intersection(calls)))
    print("Same-row gene pairs", sum(x[1:] == y[1:] for x, y in zip(events, rows)),
          "same-row IDs", sum(x[0] == y[0] for x, y in zip(events, rows)))
