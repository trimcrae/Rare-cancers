---
id: DOC-EMC-CHECKPOINT-20261217
title: EMC trial participants, imaging denominators and case attribution
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Extend the systematic review with verifiable clinical and diagnostic comparisons.
scope: Public evidence through 15 December 2026, with discovery date and study overlap tracked separately.
audience: [external reviewers, maintainers]
---

# EMC trial participants, imaging denominators and case attribution

[Progress tracker](../../emc-review-progress/README.md) · [Correction and evidence table](evidence.csv) · [Report crosswalk](reports.csv) · [Human verification](priorities.csv) · [Next work](handoff.txt)

## Which clinical conclusions change?

| Source and original claim | Best-supported reading | What remains uncertain and why it matters |
|---|---|---|
| [Gounder, Figure 1C](perifosine/README.md). Earlier review of trial records left EMC enrollment unresolved. | Positions 15 and 23 explicitly label EMC. Each has stable disease. Neither supplies a site-specific response. | A waterfall plot may omit participants. No EMC rate, duration, untreated growth or pediatric enrollment follows. Cohort 3 has 22 deaths in the article and five in registry mortality. Reconcile windows before interpreting this mixed group. See the US withdrawal notice linked in the packet. |
| [Starzer, Figure 1B](starzer/README.md). The first response bar labels 27 people as progressing. | The 35 mixed-sarcoma patients comprise three complete responses, five partial responses, eight stable and 19 progressive. The overall response fraction holds. | The explicit EMC case with lung and soft tissue disease progressed on pembrolizumab. The organ responsible is unknown. Keep a separate ambiguous myxoid case apart. A reconstructed molecular cluster is tentative. |
| [Shi, Table 1 and S1](cranialaudit/README.md). Visual impairment 3.04% vs 21.05%, ten imaging tests below .001. | If counts hold, 14/46 is 30.43% vs 4/19 at 21.05%. The myxoid group is second. Rounded percentages reproduce all 15 imaging statistics. Case counts reproduce none. Only one exact test remains below .001. | Main methods still needed. The discrepancy affects apparent diagnostic certainty. It does not prove an analysis workflow, differential diagnosis or intent. [All 27 tests](cranialaudit/tests.csv) preserve positive findings and controls. |
| [Breast case tables](breastpath/README.md). One positive node. | The only positive entry comes from metaplastic carcinoma. Align the two table halves by the original patient descriptions before attributing lung spread. | No axillary risk estimate. A Spanish case adds CT-suspected lung and bone involvement. Verify pathology and distinct patients. |
| [Maxillary case](casejaw/README.md). A later paper reports a disease-free year. | The original reports early regrowth and a period of good health. | No documented clearance establishes that disease-free interval. The separate neck notice corrects an identifier only. |
| [Metastatic reports](lungcases/README.md). A neuroendocrine example is attributed to chromosomes 9 and 22 and repeated downstream. | The cited source describes 9 and 17. An unrelated PubMed abstract also appears under a cardiac report. | Keep molecular claims tied to specimens. Recheck the cardiac paper against the publisher before including it. |
| [Mixed imaging cohorts](hucohorts/README.md). A 6.04 ratio is presented as independent and attached to high predicted survival. | ST3 places it with low versus high in the single-variable model. The combined model gives 3.28. Another plot may show cumulative hazard. | These cannot supply an EMC-specific prognosis. External model files remain outstanding. |

The [earlier 2013 comparison](../2026-12-16-emc-systematic/evidence.csv) now has another direct repetition in breastpath-21. That report supplies no independent estimate. Censoring at surgery retains the time already observed. The repeated figure and the original remain under surgery-pfs. Reviewed source links also connect casejaw-36 with notices-09, lungcases-64 with dosecheck-13, and cranialaudit-15 with the earlier displaced profiles. Links identify related issues to adjudicate, without asserting a common causal history. Preserve separate publication versions. The original packets remain unchanged.

## Progress since guidance

**165 fully audited by AI and 35 excluded** give 200 resolved records among 5,747 tracked (3.48%). The previous snapshot had 135 fully audited and 35 excluded among 5,424. Thirty additional reports reached full public coverage, including six previously partial, 23 previously pending and one new record. See the [record-by-record changes](transitions.csv). Three in this packet remain partial. Overall there are 5,257 pending, 288 partial and two inaccessible. The number of eligible papers remains unknown. The percentage measures resolution of the current candidate list. No human verification is recorded.

The [intake](additions/README.md) added 323 records. [Two AI readers per record](screen/README.md) supplied 646 decisions. Of 309 new checks on 33 records, 94 were compatible, 99 conditional, 47 unresolved, 68 conflicting as printed and one a documented public correction. A table may generate many checks under a single issue. Neither these comparisons nor the selected papers estimate error prevalence. There are now 5,109 checks on 466 records. The [21 new questions](priorities.csv) need independent human review with original articles open and the proposed answers concealed.

## Reproduce the checks

Follow the [protocol](../2026-12-16-emc-systematic/protocol.md) and [plan](plan.txt). Run `python -B replay.py` in this folder for offline validation. Add a source archive root as an argument for file hashes, full text and table checks. Each section’s sources.json records public locations and receipts. Source articles and large data files remain external. For the cumulative workbook use `python -B workbook.py /path/to/EMC-checkpoint.xlsx` after rebuilding the tracker from the repository root. Rebuild the packet with `python -B catalogue.py --write`. Python 3.12, NumPy, SciPy, Pillow, lxml, python-docx, openpyxl, XlsxWriter and Poppler support these checks. Consult each section for additional requirements. See the [previous checkpoint](../2026-12-17-emc-guidance/README.md) for earlier controls and open questions.
