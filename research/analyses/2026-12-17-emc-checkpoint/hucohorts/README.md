---
id: DOC-EMC-CHECKPOINT-HUCOHORTS-20261217
title: Two MRI prognosis papers need different readings of their survival results
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Check the scales, risk groups, sample accounting and public evidence behind two mixed sarcoma reports.
scope: Two original MRI studies, linked clinical data, public supplements and subsequent uses.
audience: [external reviewers, maintainers]
---

# Two MRI prognosis papers need different readings of their survival results

Neither paper estimates progression, response to treatment or benefit of treatment for extraskeletal myxoid chondrosarcoma (EMC) separately. Both are mixed-cohort evidence. The earlier [Hu follow-up](../../2026-12-17-emc-guidance/huvalidation/README.md) identified the possible EMC labels. These checks extend that work to the original analyses. All findings are AI readings pending independent human review.

| Study | What could mislead a reader | Best supported reading | Remaining question |
|---|---|---|---|
| [Yu et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC11077743/) | Reading the height of the high-risk curve at two years in Figure 5b gives about 72% progression | Table 4 gives 48.7% progression-free, equivalent to **51.3%** with a progression-free survival event. The discussion also uses this subtraction for the pooled sample. | Does the plot show cumulative hazard, a running measure of risk with a different scale? |
| [Crombé et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC11161510/) | The last paragraph before Gene-expression analysis assigns a roughly sixfold hazard to high predicted survival in the combined model | Supplementary Table ST3 uses high predicted survival as the reference. **Low versus high** gives 6.04 before adjustment and **3.28** in the combined model. The endpoint is metastatic relapse. | Confirm the reference level and model output. Neither estimate measures an individual patient's probability. |

## Yu and colleagues

The 335 operated patients comprise 168 in training, 123 in hospital validation and 44 in the public imaging set. Additional file 1, Table S2 contains a misspelled apparent EMC row with 3, 3 and 0 respectively. No event breakdown identifies these patients. Follow-up starts at surgery. The definition includes recurrence, metastasis, death without progression and last negative follow-up. The public revision response discusses censoring. The analysis cannot establish whether a risk group benefits from more aggressive postoperative therapy.

**Human check 1.** On [page 9](https://pmc-oa-opendata.s3.amazonaws.com/PMC11077743.1/PMC11077743.1.pdf#page=9), compare the cyan line against Table 4 in the same panel order. Every risk column adds across cohorts. The pooled event counts are 31 of 191 and 108 of 144. Compare the table proportions with the six percentages in the Discussion. The published complements agree.

For ordinary Kaplan–Meier survival starting with everyone at risk, survival at an earlier time must be at least the fraction still under observation and event-free at a later time. Each censor reduces that fraction without lowering the survival curve. Thus the cumulative event probability before 24 months cannot exceed one minus the 24-month at-risk fraction.

| High-risk panel | Approximate reading on labeled axes | Check against a probability interpretation |
|---|---|---|
| a, training | 0.93 at 20 months | 14/63 still at risk at month 24 gives upper bound 0.778 |
| b, hospital validation | 0.72 at 24 months | 1 − 0.487 = 0.513, with 95% limits 0.334 to 0.644 by complement |
| c, public | 0.79 at 16 months | 10/35 still at risk at month 24 gives upper bound 0.714 |
| d, pooled | 0.82 at 20 months | 41/144 still at risk at month 24 gives upper bound 0.715 |

A plausible alternative is **−log(survival)**. This gives 0.720 for panel b at month 24 and 0.304 for its low-risk curve at month 60, close to the figure. For the other three high-risk panels it exceeds 1 by month 24, consistent with lines disappearing above the plot. This explains how the risk rows could be correct. It does not identify the actual plotting function or verify every step. No individual event times were reconstructed.

Other checks worth resolving follow.

- In [Table 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC11077743.1/PMC11077743.1.pdf#page=6), validation logistic regression on combined features has sensitivity 0.650 and specificity 0.961 but accuracy 0.626. A weighted average cannot fall below both. The other four metrics support 3/46 true positives and 74/77 true negatives, suggesting **0.065**. This concerns a comparator. The selected decision tree's validation and public accuracies reconcile.
- Additional file 1 Table S3 assigns grades totaling 44 to 24 progressions. If that column gives overall totals, subtraction gives 0, 8 and 16 events by grade. The two-sided conditional exact test then gives 0.02977, matching the reported 0.030. The reconstruction remains provisional.
- The [51-person public archive](https://www.cancerimagingarchive.net/collection/soft-tissue-sarcoma/) has 19 lung metastases. Its [clinical sheet](https://www.cancerimagingarchive.net/wp-content/uploads/INFOclinical_STS.xlsx) has 27 recorded recurrence or metastasis outcomes, with times from diagnosis. Coding any such outcome as progression cannot reproduce the sex strata in S3 by simple subsetting. Cutoffs, recoding, deaths and surgery dates require reconciliation.
- Three prior reports used this archive for [MRI prognosis](https://pmc.ncbi.nlm.nih.gov/articles/PMC8484956/), [metastasis and recurrence](https://pmc.ncbi.nlm.nih.gov/articles/PMC10097456/) and [lung metastases](https://pmc.ncbi.nlm.nih.gov/articles/PMC10572878/). The broad first-use claim is untenable. The [Liang paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC9265249/) really did examine progression-free survival in addition to lung status. Similar centers and recruitment dates raise potential overlap. Do not sum the hospital series.

## Crombé and colleagues

**Human check 2.** Compare the [combined-model paragraph on page 4](https://pmc-oa-opendata.s3.amazonaws.com/PMC11161510.1/PMC11161510.1.pdf#page=4) to [Supplementary Table ST3 on page 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC11161510.1/41698_2024_616_MOESM1_ESM.pdf#page=3). SARCULATOR estimates 10-year overall survival. ST3 gives 7 metastatic relapses among 53 high predicted survivors, 9 among 26 intermediate and 16 among 29 low. The interval 2.48–14.73 identifies the univariable low-versus-high estimate even though the narrative uses a slash in 6/04. The combined low-versus-high interval is 1.26–8.77. The counts total 108, compatible with two missing grades among 110. The improvement from adding imaging and RNA to the clinical score was statistically inconclusive (P = 0.1458).

- [Figure 2 and Table 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC11161510.1/PMC11161510.1.pdf#page=6) use 225 patients in panels a and b despite a 110-person caption. All seven columns of the two risk tables reconcile. Panel a and Table 3 disagree on the global log-rank P. Panels c–f concern the molecular subset. The 25 held-out scans tested image reconstruction and assignment. Every EMC case is in the 200 training patients and four are also among the 110. The 25 have no EMC and all received chemotherapy. A random 25 of 225 with 124 treated would all be treated with probability about one in ten million under uniform sampling. This is a reason to clarify the split and its constraints.
- The [earlier clinical score study](https://pmc.ncbi.nlm.nih.gov/articles/PMC9198343/) includes surgery in 1991–2006, distinct from this 2008–2020 series. [Earlier baseline MRI](https://pubmed.ncbi.nlm.nih.gov/30964422/) and [serial MRI](https://pubmed.ncbi.nlm.nih.gov/36029343/) series have compatible periods and institutional context. Patient overlap remains unknown.
- **Partial audit.** ST4–7 and detailed method M1 link to external files. Both standard and download links returned HTML or access errors. The [public GEO viewer](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE262937&targ=all&form=text&view=quick) said the accession had yet to be approved. Deposition status and sample labels are unresolved. The 292 versus 262 pathway count and reversed ST6/ST7 descriptions require the missing files.

## Scope and replay

[Checks and reader guidance](checks.csv) group related problems by root. [Coverage](coverage.csv) records examined areas and gaps. [Passages](passages.csv) records 20 edges among 19 citing items from PubMed, Europe PMC and OpenCitations, including 14 readable contexts. Body paragraph numbers count XML p elements under body. The broad description of progression as recurrence in [reference 43's citing passage](https://pmc.ncbi.nlm.nih.gov/articles/PMC12650643/) may narrow the endpoint. [A later comparison](https://pmc.ncbi.nlm.nih.gov/articles/PMC13551980/) juxtaposes an overall-survival hazard with deep imaging results for metastatic relapse. No inspected passage clearly reproduced the figure scale or clinical-score reversal. The WHO reference carries the source paper's own DOI, explaining one apparent self-citation. PubMed correction links and Crossref updates yielded no matched public correction in this snapshot.

Run `python -B check.py` here for [aggregate replay](numbers.json). The binary metric audit uses the S3 strata and tolerates 0.001 or half the last displayed unit for coarser cells. For Crombé Table 2, assuming a very small size-test P and applying Benjamini–Hochberg adjustment within six tests per clustering matches all categorical entries. Raw Pearson discrepancies alone are weak evidence. Adjustment scope remains uncertain.

Run `python -B check.py /path/to/raw` for [source hashes and locators](sources.json), source-table checks, citation joins and selected plot readings. This mode needs Pillow, openpyxl and pdftotext. The figure check samples a five-pixel strip around each selected month on the original 762 × 719 image. It allows approximately 0.03 vertical uncertainty. Raw reports and patient sheets stay outside the repository.

Next obtain a stable public copy of the missing annexes or a corrected deposit. Independently confirm the Figure 5 transform, the ST3 comparison and the exact grade column before proposing any correction. Retain the original review cutoff and treat the access checks as later observations.
