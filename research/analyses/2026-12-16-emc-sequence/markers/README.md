---
id: DOC-EMC-IMMUNOSARC-HISTOLOGY
title: How much does the mix of sarcoma types matter in IMMUNOSARC I?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Check the rationale for leaving diagnosis out of the biomarker analysis and test whether it supplies previous treatment history.
scope: First IMMUNOSARC soft tissue study, its 49 plotted central assessments and related molecular cohorts.
audience: [external reviewers, maintainers]
---

# How much does the mix of sarcoma types matter?

**The four EMC observations materially affect the comparison.** After excluding alveolar soft part sarcoma (ASPS), our reading of the chart gives six-month progression-free survival of 60% in diagnoses described as sensitive to drugs targeting tumor blood supply and 26% in other diagnoses. Removing EMC too reduces the first estimate to 51%. Both groups received the combination. Differences in natural history or earlier treatment could contribute.

The [2024 correlative manuscript, PDF pp. 12–13](https://iris.unito.it/bitstream/2318/2019431/1/ccr-24-1782.pdf#page=12) says the investigators left histology out of the bioinformatics analysis because the clinical study found no association for indolent or antiangiogenic-sensitive diagnoses. That reasoning merits a sensitivity check. The later paper does not independently identify who received earlier antiangiogenic treatment.

## Why the grouping matters

The [original study, p. 9](https://pmc-oa-opendata.s3.amazonaws.com/PMC7674086.1/PMC7674086.1.pdf#page=9) reports no statistically significant difference in progression-free survival (PFS) after excluding ASPS. We used the list in [Methods, p. 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC7674086.1/PMC7674086.1.pdf#page=2). In [Figure 3](https://jitc.bmj.com/content/jitc/8/2/e001561/F3.large.jpg), the group contains solitary fibrous tumor (7), EMC (4), clear cell sarcoma (7), ASPS (4) and angiosarcoma (5). Epithelioid hemangioendothelioma is also named but has no separate plotted bar. The other diagnoses are synovial sarcoma (9), epithelioid sarcoma (7) and undifferentiated pleomorphic sarcoma (6).

| Reconstruction | Group sizes | Six-month PFS | Median PFS in months | Six-month P | Log-rank P |
|---|---:|---:|---:|---:|---:|
| All plotted cases | 27 vs 22 | 66% vs 26% | 11.9 vs 3.3 | .003 | .010 |
| Exclude ASPS | 23 vs 22 | 60% vs 26% | 11.9 vs 3.3 | .016 | .020 |
| Exclude ASPS and put angiosarcoma in the other group | 18 vs 27 | 60% vs 33% | 7.5 vs 3.7 | .068 | .069 |
| Exclude ASPS and EMC, retaining original angiosarcoma grouping | 19 vs 22 | 51% vs 26% | 7.3 vs 3.3 | .094 | .093 |

Angiosarcoma appears under two selection rationales in the original Methods. It is absent from the sensitive list for a different purpose in [version 8, p. 30, Stage 2 eligibility](https://euclinicaltrials.eu/ctis-public-api/documents/2024-514776-40-00/081464dc-a989-47db-8751-8540302b10c4/download#page=30). This later list motivates a sensitivity check only. We do not know the exact grouping used for the original comparison. The authors mention false discovery rate adjustment and do not specify the comparison family, exact subset, assessment source or adjusted result for this statement. Any of these could explain the apparent discrepancy. The separate discussion of overall survival on p. 8 cannot be tested with these PFS bars.

**All P values here are nominal, exploratory and approximate.** The [full results](results.csv) include dropping every remaining diagnosis in turn after excluding ASPS. The six-month difference stays positive, ranging from 24 to 52 percentage points. The unadjusted log-rank P ranges from .0008 to .159. The diagnoses within each group also differ. Of seven clear cell sarcomas just one remains under observation without an event beyond six months and one was censored earlier. All four EMC cases extend beyond 11 months. Seek the exact grouping, numbers at risk, method and adjusted results before considering a correction.

## Implications for the biomarker study

[Table 1 of the later paper, PDF p. 45](https://iris.unito.it/bitstream/2318/2019431/1/ccr-24-1782.pdf#page=45) combines soft tissue participants from both phases. Using the original six-diagnosis list, 37/65 were in this group overall, 21/34 among those with paired tumor profiles, and 25/35 among those with paired blood measurements. ASPS and EMC together contributed 11/65 overall, 9/34 and 9/35 respectively. Selection into a second sample at week 13 can depend on remaining under observation.

If the [23 dynamic combined scores](../../2026-12-14-emc-pediatric/immune/README.md) encompass **everyone** with both paired measurements, the nine diagnosis margins permit 13 to 21 from the six listed diagnoses, including seven to nine with ASPS or EMC. If further exclusions apply, as few as one of those 23 must have ASPS or EMC under the margins alone. This cannot establish the diagnoses in either score group. The [later SIGNIOS study](https://doi.org/10.1158/1078-0432.CCR-25-2580) used baseline samples and different trials. Its [supplements](https://api.figshare.com/v2/collections/8395781/articles) and the [earlier assessment](../../2026-12-13-emc-response/sarcoma/sarcoma-review.md) do not establish an EMC-specific treatment predictor here. Seek score analyses stratified by diagnosis and previous treatment, with an explicit rule for early progressors. Do not infer that diagnosis explains the entire molecular association.

## Verification and limits

[Plan and amendment](plan.txt) · [Chart values](bars.csv) · [Sources](sources.json). We reused the [published figure calibration](../../2026-12-14-emc-lung-growth/mixed/README.md) and [later allocation check](../../2026-12-15-emc-criteria/esmo/README.md). Each colored bar runs from column 36 to the recorded last pixel. Use the next edge and 961 pixels per 25 months. Arrows mark censoring (12 among 49). The two before month six belong to different groups. Kaplan–Meier medians use the first crossing of 50%. For the six-month contrast we used a two-sided Wald test with independent Greenwood variances. After ASPS exclusion the estimated difference is 34.1 points with standard error 14.1, giving an approximate unadjusted 95% interval of 6.4–61.8 points. A complementary log-log scale test gives P = .026. Log-rank uses the full curves with tied events before censoring.

The 81 perturbations independently assign −3, 0 or +3 pixels to each group's event and censoring times. After ASPS exclusion this gives differences of 34–39 points and log-rank P of .017–.024. At the [scheduled 24-week time](../../2026-12-15-emc-criteria/registry/README.md) the same central reconstruction gives 65% vs 26%. We cannot recover exact ties, original censoring dates, individual pretrial growth, previous drugs or organ response. A diagnosis group does not identify prior treatment.

On 16 December we checked the clinical report, supplement, [trial record](https://clinicaltrials.gov/study/NCT03277924), repository manuscript and previous assessment of its nine supplements. Searches included six PubMed records, 11 OpenAlex title hits, 90 Crossref results, 72 Europe PMC trial hits, 150 of 156 broader results, six citing records on Semantic Scholar and DataCite. Counts overlap. The [2021 correlative abstract 1536P](https://doi.org/10.1016/j.annonc.2021.08.866) was identified but its indexed record lacked an abstract and publisher retrieval was blocked. It remains a lead. Several searches timed out. The 2024 manuscript states the individual data were not public. The final typeset version remains unverified. Recheck it before interpreting the rationale as a published discrepancy.

Run `python -B check.py` on stored data. Add the raw directory to verify source digests, selected passages and bar positions and to reproduce six-month estimates and log-rank tests with SciPy as a second implementation. Image readings and computations are AI-assisted. Independent human statistical review is pending.
