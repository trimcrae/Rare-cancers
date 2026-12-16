---
id: DOC-EMC-SAFETY-PHASE-20261216
title: Three EMC trial entries in France and a response denominator that changes
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Reconcile EMC attribution, pooled safety, response and survival and trace later uses of the comparisons.
scope: Diagnosis screen rank 255, its ten supplements and selected comparisons in seven citing reports.
audience: [external reviewers, maintainers]
---

# What happened to the EMC patients?

[Nassif et al.](https://doi.org/10.1016/j.esmoop.2022.100425) studied early trials at two French centres from 2012 to 2020. The body of the [paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC9058915/) identifies one entry with extraskeletal myxoid chondrosarcoma (EMC) in trials open to multiple tumour types without molecular or histology screening. **The detailed supplement establishes three EMC trial entries altogether. No individual response or lung outcome can be assigned.** Several published numbers need clarification for the larger group of soft tissue sarcomas. None establishes an EMC treatment effect or an error in an EMC outcome.

## Which patients were counted?

* [Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC9058915.1/mmc4.docx) spells the label “Extraskelettal Myxoid Chondrosarcoma”. Two entries are advanced and one is localized. Results and the abstract reconcile 225 people with 240 entries. Fourteen repeat participants account for 15 extra entries, all advanced. The two advanced EMC entries might belong to one person. Count two to three people overall, subject to diagnosis verification.
* The single case in the Distribution of population paragraph checks out as a subset. [Table S2](https://pmc-oa-opendata.s3.amazonaws.com/PMC9058915.1/mmc5.docx) gives three unscreened entries among the 34 grouped as Other histology. The paper names one each with clear cell sarcoma, histiocytoid tumour and EMC. [S3](https://pmc-oa-opendata.s3.amazonaws.com/PMC9058915.1/mmc6.docx) puts those without screening in targeted therapy, immunotherapy or Other treatment. Other treatment has zero entries in Other histology. [S4](https://pmc-oa-opendata.s3.amazonaws.com/PMC9058915.1/mmc7.docx) has zero unscreened first-line entries. Subject to the same classification throughout, the unscreened EMC entry therefore received second-line or later treatment with one of the first two main classes, potentially in combination. The histology by drug, histology by line and drug by line counts transpose correctly across S2–S4, reading empty count cells as zero.
* The other advanced EMC entry could have been first line. The text lists diagnoses for 20 of 21 first-line entries. S4 accounts for all 21, including five Other of whom the text describes four. The omission does not identify the missing diagnosis. [Figure 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC9058915.1/gr1.jpg) and [Figure S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC9058915.1/mmc1.pdf) cannot link a particular bar or course to EMC. Both advanced EMC entries could fit on either side of the 22 with and 12 without lung metastases in Other.
* The single localized EMC falls in the first-line group selected by histology. All 26 were reported to end treatment for planned surgery, with 25 receiving radiation beforehand. Which one missed radiation is unknown. A 69% response rate and 100% control rate do not establish individual shrinkage. Even the common denominator could be 13, 16 or 26 under ordinary whole percent rounding.

## Two potentially misleading rates

**Response.** The Response rate paragraph gives 19/214 as 9.5%. That division yields **8.9%**. Its accompanying disease control result of 123 at 61.5% would be **57.5%** over 214. If both percentages describe a common subgroup with those counts, its size must be **200** under nearest tenth rounding. This is an inference. The report does not establish who was assessed. The difference of 14 happens to equal the number of repeat participants, but removing repeat entries would leave 199. Trial protocols allowed RECIST 1.1 or immune-related RECIST.

[Table S5](https://pmc-oa-opendata.s3.amazonaws.com/PMC9058915.1/mmc8.docx) provides independent arithmetic checks. For each partition, constrain the denominator in each row by its number enrolled. Require responses to be a subset of disease control. Retain all integer allocations summing to 200 assessed, 19 responding and 123 controlled. Allow half a percentage point either way for whole percentages, half a tenth for decimal percentages including 7.70%, both ties included. Treat the printed zero as zero. Every partition has a solution. The first four have unique **margins** under these assumptions. A joint table is unverified.

| S5 groups in source order | Enrolled | Possible assessed | Responses | Disease control |
|---|---|---|---|---|
| First, second, third or later | 21, 50, 143 | 20, 47, 133 | 5, 5, 9 | 17, 33, 73 |
| Molecular, histology, neither | 53, 132, 29 | 48, 124, 28 | 4, 15, 0 | 30, 83, 10 |
| Other histology alone | 34 | 32 | 5 | 24 |

Two-sided Fisher tests sum probabilities of allocations no more likely than observed, conditional on row and column totals. The line comparisons give 0.03833 and 0.01253, agreeing with the paper. For prior anthracycline use, two allocations survive percentage checks. One reproduces both P values. The relevant rates appear in S5 despite a pointer to [S6](https://pmc-oa-opendata.s3.amazonaws.com/PMC9058915.1/mmc9.docx). Some tests for screening, first-in-human trials and dose escalation do not round to the reported values under this reconstruction. Methods allowed simulated tests in some circumstances. Keep open alternative assessment sets, rounding, tests and simulation. The code evaluates exact tests for two or three rows only. These checks assume independent entries for reproduction. They cannot account for patient clustering. **The unscreened EMC entry could be the one without a response result.**

**Deaths.** S3 reports 5 (41%) under targeted therapy for death as the reason for stopping. The five categories total 115 with two unknown. That gives **5 of 115 known reasons (4.35%)**, or 5 of 117 entries (4.27%). The five drug classes account for 11 deaths, matching the text. The authors report no deaths from treatment toxicity. The 14 unknown stopping reasons across the full cohort cannot simply be identified with the 14 potentially missing response assessments. Their class margins differ.

[Table S7](https://pmc-oa-opendata.s3.amazonaws.com/PMC9058915.1/mmc10.docx) gives 87 entries with grade 3–4 toxicity among 240. If each entry carries a binary indicator, at most 15 positive entries could be repeats. That leaves an outer bound of 72–87 people. The uncorrected Pearson tests agree with all five printed comparisons. The scoring comparison uses 220 entries with a Royal Marsden Hospital (RMH) score, excluding 20 with unknown scores. The histology test is unprinted and has sparse cells. No independent significance claim follows.

## Checking the survival figures

* [Figure 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC9058915.1/gr2.jpg), [Figure 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC9058915.1/gr3.jpg) and [S2](https://pmc-oa-opendata.s3.amazonaws.com/PMC9058915.1/mmc2.pdf) all start with **211** entries at risk for progression or death versus 214 for overall survival. The three-entry gaps are in third or later line, histology-driven screening and prior anthracyclines. A shared omitted group is plausible. The curves cannot explain the gaps or establish how many observations entered each model. Lung disease was associated with progression or death in the unadjusted comparison. The adjusted interval includes no effect.
* [Figure S3](https://pmc-oa-opendata.s3.amazonaws.com/PMC9058915.1/mmc3.pdf) shows disease-free and overall survival in localized disease. Its vector paths have 26 successive segments per panel. Use the 0 and 96 month tick centres in PDF points, a 540 point offset between plots, and the ends of descending segments for events. This reproduces all four printed relapse times, all 14 risk counts, event step heights and unreached median disease-free survival. The plotted connecting lines slope before event times. Reading intermediate heights as Kaplan–Meier steps would shift events earlier. Under one exit per vertex, reverse Kaplan–Meier follow-up is about 49.4 months on the overall survival panel, as reported.
* Methods start disease-free survival at surgery and overall survival at first treatment. **21 rounded censor times coincide across panels** at 0.1 month precision. This deserves verification because most patients received preoperative radiation. Timing conventions, rounding and unlinked aggregates prevent declaring an incorrect origin. No exits can be assigned to EMC.

## What did readers carry forward?

[The comparison in SAMBA-101](https://pmc.ncbi.nlm.nih.gov/articles/PMC10150251/) matters most. The American study's Results explicitly identify one EMC among 75 people with no previous systemic therapy. This is a subgroup of a potentially overlapping [MD Anderson study family](../../2026-12-16-emc-tables/samba/README.md). In Discussion, reference 22 compares that subgroup to French median progression-free and overall survival of 6.5 and 32.5 months. Those estimates describe **41 entries without prior anthracyclines**, 20 of which were second line or later. The closer French comparison is **21 first-line entries**, with medians of 8.3 months (95% interval 5.3 to unreached) and 36.3 months (17.5 to unreached). Differences in selection and disease mix preclude a causal comparison.

The same Discussion calls the 214 advanced entries patients in one passage, and attaches the French advanced outcomes to the full 225 patients in another. It repeats 9.5% without repeating 19/214. [Pestana et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC9890057/) also call 214 patients in Discussion, reference 39. Keep these linked as uses of a shared source. Do not count the same numerical issue repeatedly.

* [Siontis et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC12365955/) narrow the 18% six-month estimate to third line. It includes later lines.
* [Sahin et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC11120545/) carry the adjusted RMH hazard ratio into Figure 2b. A fixed-effect inverse variance calculation from the six displayed log ratios and standard errors gives 1.80 (1.48–2.18). Omitting the French report as a sensitivity check gives 1.75 (1.43–2.15). The result is compatible with the source. Neither analysis supplies an EMC prognosis.
* [Spanish guidelines](https://pmc.ncbi.nlm.nih.gov/articles/PMC12000159/) and a [review](https://pmc.ncbi.nlm.nih.gov/articles/PMC13406611/) discuss earlier entry or trial design. [Isezaki et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC12359733/) cite the study for three covariates. Recurrence status requires separate support. These are context checks only.

## A linked molecular report

Pestana's [GENIE v12.0-Public analysis](https://doi.org/10.3389/fonc.2022.1079909) also contains relevant original data. Section 4.2.1 reports one patient labelled EMC among four bone-cohort patients with NTRK fusions. The gene breakdown is pooled. [Supplementary Table 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC9890057.1/Table_1.docx) lists **16 EMC samples** in that cohort. Its 22 rows add to 1,090 versus Table 1's 1,088 samples in 978 people. Table 1's sample total across cohorts and the patient total after seven dual memberships agree. Two bone and soft tissue dual memberships concern separate primary cancers and cannot on their own explain two additional sample counts.

Do not turn this into one fusion per 16 patients. Keep the 13 samples labelled myxoid chondrosarcoma separate. The bone grouping differs from the [CTOS clinical classification](https://doi.org/10.1002/cncr.33618) and does not prove a wrong diagnosis. The report itself notes limited pathological confirmation and absence of treatment outcomes. Confirm the assay, fusion and EMC diagnosis and check overlap with [another GENIE analysis](https://doi.org/10.1158/1078-0432.CCR-23-0876) before counting independent cases. No patient matching was attempted.

## Reproduce and challenge

This is an AI audit on 16 December 2026. [The plan](plan.txt) preceded the arithmetic. The linked checks arose during citation tracing. [Checks](checks.csv) include agreements and unresolved questions. [Receipts](sources.json) include original URLs, retrieval times, versions and digests. PubMed cited-in returned seven records. OpenCitations and Semantic Scholar supplied subsets. Europe PMC and OpenAlex citation attempts failed. Crossref update lookups and PubMed linked notice checks identified no public correction here. Coverage remains open.

Run `python -B check.py` with Python 3.11+ and SciPy. [Inputs](inputs.json) use table order. S5 entries hold enrollment limits, percentages and reported tests. S7 holds pairs of negative and positive counts and the reported test. S3 figure points are segment endpoints in PDF units. To test the archive with PyMuPDF installed, save each successful source under its receipt key and run `python -B check.py /path/to/raw`. This verifies digests, selected text and table anchors, cross-tabulations and the vector points. Printed image risk counts and interpretation require visual review. Full model reproduction needs the unavailable analysis data and code.

**Independent review next.** Read S1, S3 and S5 beside the Results. Confirm the death cell, individual trial entry versus patient counts, and whether the assessment subset is specified anywhere. Check both time origins in S3 against the methods. Then examine the two distinct French treatment-history groups against SAMBA-101 reference 22. Leave the exact response denominator, survival exclusions and EMC attribution open pending direct verification.
