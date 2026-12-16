---
id: DOC-EMC-LANDMARKS-FRENCH-20261216
title: Radiation and 41 patients with EMC
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Distinguish postoperative treatment allocation, recurrence, survival and exclusion totals.
scope: Partial review of a mixed surgical cohort and two subsequent uses.
audience: [external reviewers, maintainers]
---

# Radiation and 41 patients with EMC

[PMID:32289473](https://pubmed.ncbi.nlm.nih.gov/32289473/) · [journal](https://doi.org/10.1016/j.ijrobp.2020.03.041) · [public Madrid copy](https://repositoriosaludmadrid.es/bitstreams/ae55a253-e4c7-4ee4-87a5-da3a1825de48/download) · [comparisons](checks.csv) · [coverage](coverage.csv)

**Twenty-one of 41 had postoperative radiation.** Figure 2 records 17 disease-free survival events among those 41. Relapse and death count from diagnosis. No breakdown by treatment arm or lung site was recovered for those 17. The printed totals alone allow all 18 integer allocations. The plotted time-to-event comparison contains additional information, so this is a demonstration about margins only.

Page 733 shows a favorable association in the EMC row, with a smaller estimated hazard ratio than for other histologies. A formal test for a difference between the groups gives P = .443. This does little to establish the Discussion's suggestion of greater benefit. Differences in treatment selection also remain possible after weighting. Table 4’s similar-looking 0.33 concerns histology and overall survival. No treatment recommendation follows.

### What to verify

| Printed evidence | Best supported reading | Open check |
|---|---|---|
| Results p 729 gives 130 after excluding EMC. Discussion p 734 gives 141. | 141 remained if only the 41 EMCs were removed. Figure 2 explicitly shows 49 events in 141 others. | Removing all 52 myxoid cases would leave 130. Eleven additional omissions would also do it. Check the flowchart, missing predictors and each endpoint model before attributing a cause. |
| Page 730 gives a hazard ratio of .51 with interval .28–.93 and P below .001 after exclusion. | Under a common two-sided log Wald calculation this would be around .028. | A different test or error estimate could change this. Check Table E2 and analysis output. |
| Page 728 prints 32% of 25 as 18 receiving chemotherapy. | Eight fits both that percentage and the independent total in Table 1. | Verify grade rows against the clinical data. |

For Figure 2, extract the 1,595 × 1,211 raster on PDF page 8. Use ticks at 714.5, 1057 and 1399.5 pixels for 0, 1 and 2. At rows 538 and 568 the centers of the blue squares are 893.5 and 826.5. Shifting centers and anchors by two pixels leaves estimates near .52 and .33. Treat the graph as approximate. Do not substitute these values for model output.

The [laboratory article near ref 22](https://pmc.ncbi.nlm.nih.gov/articles/PMC8045153/) transmits crude disease-free percentages. The [meningioma study near refs 52–53](https://pmc.ncbi.nlm.nih.gov/articles/PMC12559311/) uses a broad survival analogy. Neither passage establishes an overall survival benefit or repeats the disputed 130. No linked update appeared in the captured Crossref query. That check is incomplete.

Run `python -B check.py` for arithmetic or add an archival directory for [receipt](sources.json), PDF text and pixel checks using pdftotext, PyMuPDF, NumPy and Pillow. The Madrid copy ends with references. Attempts to access publisher assets were unsuccessful. Prioritize Fig E1 and Tables E1–E2 via a library or a new open deposit. AI assessment only.
