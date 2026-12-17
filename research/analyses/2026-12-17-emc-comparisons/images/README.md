---
id: DOC-EMC-COMPARISONS-IMAGES-20261217
title: Which intracranial imaging differences survive a second reading?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Reproduce the location comparison, correct a review error and check the original imaging descriptions.
scope: Shi literature comparisons, all 49 S1 links and the two other myxoid references in Table 1.
audience: [external reviewers, maintainers]
---

# Which intracranial imaging differences survive a second reading?

[Shi and colleagues](https://pubmed.ncbi.nlm.nih.gov/40668466/) use **IEMC for mesenchymal** and **IEMYC for myxoid**. Their [clinical table](https://link.springer.com/article/10.1007/s10072-025-08362-w/tables/1) and [Word supplement S1](https://static-content.springer.com/esm/art%3A10.1007%2Fs10072-025-08362-w/MediaObjects/10072_2025_8362_MOESM1_ESM.docx) describe historical reports. The location comparison has a plausible statistical explanation. Several imaging comparisons still depend on uncertain classification of the cited cases. This is a partial AI review. Human review is pending.

**Correction to our review.** The [earlier audit](../../2026-12-17-emc-checkpoint/cranialaudit/checks.csv), entry cranialaudit-15, misread Table 1. Reference 77 links to **female**, headache, epilepsy or convulsion, and recurrence. The [source abstract](https://pubmed.ncbi.nlm.nih.gov/12181708/) supports those entries. Withdraw the earlier sex discrepancy and the attribution of behavioral change. The temporal site still differs from the frontoparietal lesion described in the abstract. A parietotemporal surgical approach could explain that label.

## Why 55.550 is reproducible

The [independent reading](blind.txt) and its [inputs](blind.csv) were [frozen](freeze.txt) before consulting the prior audit. It reproduced the rounded-percentage pattern in all 15 S1 tests, the symptom pattern and the controls. The earlier location check, cranialaudit-13, left 55.550 unexplained. A separate reconstruction now matches it.

Table 1 lists seven locations. Giving the two diagnoses their actual totals yields 82 and 20 observations. Treating the displayed percentages rounded to integers as frequencies yields 99 and 100. The first group falls short of 100 because each percentage is rounded independently.

| Input | Pearson statistic | Fisher–Freeman–Halton statistic | Two-sided exact P |
|---|---:|---:|---:|
| Printed case counts | 21.907 | 18.504 | .001573 |
| Rounded percentages | 52.875 | **55.550** | 8.45 × 10⁻¹¹ |

The last column sums fixed-margin tables no more probable than the observed table, including ties. The statistic in the preceding column uses Mehta and Patel’s [IBM SPSS Exact Tests](https://public.dhe.ibm.com/software/analytics/spss/documentation/statistics/25.0/en/client/Manuals/IBM_SPSS_Exact_Tests.pdf#page=161), printed p. 151, equations 10.5–10.6. That formula scales the probability of the observed table by a factor fixed by the margins before taking minus twice its natural logarithm. The code also reproduces 19.721 from the manual’s Figures 10.1 and 10.6. This independently sourced formula confirms the exploratory calculation. The match cannot establish which software, inputs or symbol convention the authors used. The other hash-marked entry, metastasis, remains compatible with a continuity-corrected statistic and a separate exact probability.

An association with location can persist on the original scale. Moving the myxoid case at ref 77 from temporal to frontoparietal yields exact P = .001120. Dropping only the mesenchymal ventricular observation linked to [Scott’s single case](https://pubmed.ncbi.nlm.nih.gov/1249620/) gives .000372. Doing both and moving ref 85 to the skull base group gives .000089. [Tyagi and Gupta](https://doi.org/10.5958/0974-1283.2018.00035.x) describe anterior skull base and sinonasal involvement. These are sensitivity tests. A displaced citation could leave the counts unchanged.

## Case descriptions change what readers can infer

* **Calcification.** The sole myxoid observation classified as spotted on CT in S1 cites [Zhu, imaging examinations and Figure 1A](https://pmc.ncbi.nlm.nih.gov/articles/PMC9131214/). The text explicitly denies CT calcification. The illustrated slice does not settle a separate image reading. Without this observation no myxoid calcification pattern remains to compare. It would be wrong to count it as another pattern.
* **Comparators.** S1 ref 13 and main ref 71 enter 11 and five rows respectively. [Garay Buitron, case presentation near Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC8672547/) gives conventional grade II dural chondrosarcoma. The discussion uses mesenchymal in a broader sense but distinguishes the specific histological subtypes. S1 ref 17 and main ref 64 instead cite [Bohra on a cholesterol granuloma](https://pubmed.ncbi.nlm.nih.gov/22234224/). [Ramesh’s mesenchymal report](https://pubmed.ncbi.nlm.nih.gov/22234225/) starts on the same journal page, 929. A citation mismatch is plausible. Neither the underlying case nor its inclusion can be reconstructed from pagination.
* **T2 signal.** S1 lists eight references for seven mesenchymal iso-to-high observations and eight for nine mixed observations. Multiple cases can explain the latter. On the myxoid side, Zhu and [Park, Figure 1B](https://pmc.ncbi.nlm.nih.gov/articles/PMC3483328/) describe heterogeneous high signal. [Akakin, case report and Figure 1d](https://pmc.ncbi.nlm.nih.gov/articles/PMC5820899/) describes high signal with low zones. S1 calls only Akakin mixed. If Zhu alone moved to mixed, exact P would rise from .000324 to .001110. Moving both high readings gives .003543, above .05/15. A difference in the extent of low signal could justify the original categories.
* **Fluid cleft.** [Chu, Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC9552257/) and [Shao’s abstract](https://doi.org/10.3760/cma.j.issn.1005-1201.2016.05.020) support a surrounding fluid signal. The caption of Park’s Figure 1 does not explicitly identify the sole myxoid cleft. Removing one mesenchymal entry for the conventional case leaves exact P = .002229 for cleft and .000328 for T2. Changing one mesenchymal cleft from positive to negative instead gives .003607.

These tests assume independent observations within each comparison. The .05/15 benchmark is exploratory. Differential reporting, incomplete diagnostic confirmation and possible case overlap remain. The results cannot establish a diagnostic rule or treatment effect.

## Coverage and replay

The [passage map](passages.csv) numbers data rows from 1 after headers. Column 1 is mesenchymal, column 2 myxoid. The row numbers identify citations. Individual patient assignments remain open. All 49 local references are paired to the main bibliography. Scott and Sala add two Table 1 myxoid citations. Evidence depth ranges from index records through full case descriptions. The [checks](checks.csv) record new tests and the review correction. The [coverage log](coverage.csv) distinguishes prior reading of [Figure 1](https://link.springer.com/article/10.1007/s10072-025-08362-w/figures/1), [Figure 2](https://link.springer.com/article/10.1007/s10072-025-08362-w/figures/2) and [Figure 3](https://link.springer.com/article/10.1007/s10072-025-08362-w/figures/3) from this caption check. No independent radiology diagnosis was made.

On 17 December 2026 the alternate PDF route still returned a preview. OpenAIRE and Europe PMC provided no accessible main text in the retrieved records. The PubMed and Crossref checks identified no correction. Europe PMC returned zero indexed citing records on that query. Failed requests and cached inputs are distinguished in the [receipts](sources.json). These are bounded searches.

Run `python -B check.py` here with SciPy. Add the path to the external raw cache as the sole argument to verify receipts and source contents with lxml, python-docx and PyMuPDF. The [frozen results](blind-results.txt) use full count-derived percentages for the fractional sensitivity except the two explicitly substituted discrepant cells and the visual complement. The last column applies a continuity correction only for 2 × 2 tables. The new exact calculation uses integer products and verifies the full fixed-margin probability sum.

The next step is human comparison with the complete methods, Table 1 legend, case allocation and original image-reading criteria. Until then, retain these historical observations as exploratory and keep Shi partially reviewed.
