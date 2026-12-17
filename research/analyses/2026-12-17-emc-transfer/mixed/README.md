---
id: DOC-EMC-TRANSFER-MIXED-20261217
title: Can we recover an individual immunotherapy outcome?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Separate the plotted time for one myxoid chondrosarcoma case from overall response.
scope: Partial mixed sarcoma audit and checks on five related screening leads.
audience: [external reviewers, maintainers]
---

# Can we recover an individual immunotherapy outcome?

[PMID:42675610](https://pubmed.ncbi.nlm.nih.gov/42675610/) · [Snyder et al.](https://doi.org/10.1093/oncolo/oyag348) · [full report and supplement](https://pmc.ncbi.nlm.nih.gov/articles/PMC13584204/) · [claim comparisons](checks.csv) · [coverage](coverage.csv)

**A possible EMC case appears only at the subtype level in Table 1 and in two graphs.** The abstract screening pair was uncertain. The text pattern missed the case because “Myxoid” appears on its own line under “Chondrosarcoma.” Seven cases include four conventional, one dedifferentiated, one mesenchymal and one myxoid. Other myxoid liposarcomas are separate. The label does not establish extraosseous origin or an NR4A3 rearrangement. Keep eligibility pending.

### What was observed

Both graphs use months since immunotherapy began. Count down from the first bar. Figure 2 row 9 is black, indicating death, at about 29.4 months. Figure 3 row 17 gives about 29.3 months overall survival. The same subtype occurs once in each. Under the paper's definitions this is consistent with death without earlier recorded progression. Neither graph identifies objective response. The group had one response and four patients meeting the clinical benefit definition. The supplement's prolonged chondrosarcoma case is **dedifferentiated**, so the 46.8 months there cannot be substituted for the myxoid observation. There is no individual lung or untreated growth series for this case.

The [pixel ledger](plot.csv) records row centers and ends in the embedded 2050-pixel images, origin upper left. Compare 0 and 75 months at x = 188 and 2035.5 in Figure 2, and 0 and 80 at x = 169 and 2028 in Figure 3. Varying all three x readings by two pixels leaves the two intervals overlapping near 29.3 months. This describes reading precision only. The final conventional PFS row cannot be distinguished from the axis.

A possible explanation for the reported two-year median in the seven-person subgroup is worth retaining. Figure 1 starts with 89 at risk for progression-free survival versus 90 for overall survival. If the conventional row at the axis contributed no follow-up, three of six had events by about 17.7 months. There is one intervening censoring before the next event around 29.4. Taking the midpoint of the half-survival plateau gives about 23.6 months, rounding to two years. Earlier-event definitions of the median or a seventh event near zero change this calculation. Do not infer actual exclusions, exact times or a corrected median.

### Why the totals need clarification

| What to verify | Reading of the public evidence |
|---|---|
| Abstract, Results, Table 2, Figure 1 | Of 90 people, 15 reportedly responded. The three abstract percentages for partial response, stable and progressive disease imply 13, 21 and 56, already totaling 90. Adding two complete responses would overcount. The body describes the last group differently. Preserve the 15 with a warning about the categories. |
| Table 3 | The header adds to 91. Figure 1D and the safety percentages favor 15 and **75**. The treatment delay row is based on a smaller group. Recalculation using both stated tests resolves an apparent colitis P value discrepancy. |
| Figure 4 and supplement | The text implies 56 people with an immune adverse event. The corresponding survival graph starts with 48 affected and 40 unaffected. Timing and completeness matter. Patients must survive long enough to develop the adverse event. The association alone cannot establish a survival benefit. |
| Mutation burden | The [FDA threshold](https://www.fda.gov/drugs/drug-approvals-and-databases/fda-approves-pembrolizumab-adults-and-children-tmb-h-solid-tumors) includes exactly ten. Verify coding against both displayed counts and Table 1 before claiming an impact. |

The archived Crossref updates and cited-by searches returned no linked correction or later explanation. This leaves the issue open. Next compare the protocol or earlier report, verify case origin, obtain the disposition of missing tests and the 90 response categories, and complete the remaining linked references and plots. The registry query and retrieved reference metadata are leads only.

### Other scope checks

- [PMID:22914439](https://pubmed.ncbi.nlm.nih.gov/22914439/) describes dulanermin and lung metastases. The case developed in synovial chondromatosis. The article identifies no independent EMC observation. Exclude for disease, preserving the timeline comparison. The [public manuscript](https://pmc.ncbi.nlm.nih.gov/articles/PMC3496030/) refers to progression after 62 and 65 months and subsequent resection. Surgery precludes attributing later absence of disease solely to treatment.
- [PMID:38765008](https://pubmed.ncbi.nlm.nih.gov/38765008/) uses EMC for effector memory cells. The material check remains open for other reasons. The [pediatric study](https://doi.org/10.1093/jnci/djag211), [oral etoposide trial](https://doi.org/10.1080/13577149778371) and [liposomal doxorubicin trial](https://doi.org/10.1080/13577140500287024) illustrate why source checking follows screening. Sixty **single** sites appear in Table 1 versus 60 multiple in the first abstract. The remaining discrepancies concern fractions and survival landmarks. These studies require independent evidence of EMC before any inference for this review. The [scope log](leads.csv) gives the other leads and coverage gaps.

Run `python -B check.py` with SciPy. Adding the external inputs directory rechecks [hashes](sources.json), table cells, plotted readings, US regulatory definition and selected source text with PyMuPDF, Pillow, NumPy and pdftotext. This is an AI reading only.
