---
id: DOC-EMC-TRIAL-MIXED-OUTCOMES
title: Two EMC observations in early trials across cancers
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Recover a reported duration and a response constraint from separate trials of combinations.
scope: Supplemental, outside the fixed sarcoma frame. No pooled estimate or attribution to individual agents.
audience: [external reviewers, maintainers]
---

# Two trials outside the sarcoma search

Both trials enrolled people with a range of cancers. Neither title or abstract pairs these observations with EMC. These reports entered through the supplemental PMC search and sit outside both the 659-paper frame and the original 59-paper screen.

## One reported case of stable disease for 15 months

[Von Mehren and colleagues, Tumor response and Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC4978949/), 2015. The phase I study enrolled 49 people taking trabectedin plus docetaxel. The text singles out **15 months of stable disease in EMC** and a separate 12 months for unspecified chondrosarcoma. It describes increasing tumor volume on baseline scans for all listed cases except the small-cell lung cancer case. The study assessed response using RECIST. The discussion also describes prolonged stability. There is no individual series of pretrial scans from which to calculate a change in growth rate.

An internal discrepancy prevents stronger conclusions. The abstract and Results give 11 people with stable disease for at least six months. The [published table](https://link.springer.com/article/10.1007/s00280-015-2705-z/tables/4) independently sums to 11 across nine dose cohorts. But the [list](durations.csv) contains **13 durations under 11 diagnostic labels**. Two each appear under liposarcoma and prostate cancer. The prose refers to multiple prostate cases and nine sarcoma patients, consistent with counting both liposarcoma durations separately.

- Dropping the two entries printed as exactly six months yields 11 overall, but only seven sarcoma entries. The threshold is printed as inclusive, and the discussion refers to a six-month duration. Underlying dates and rounding could matter.
- Counting diagnostic labels instead of cases also yields 11, but the table specifies patients. Neither explanation establishes the intended total. The EMC value is well away from six months under either rule.
- Treat this as a reported observation with a count warning. No subtype denominator, progression-free survival estimate or comparison with other drugs follows. Keep it separate from the two Japanese monotherapy cases. Disease stabilization after a combination cannot be assigned to either drug alone.

The clarification needed is the count of distinct patients contributing each listed duration, whether exact scan intervals were rounded, and whether the 15 months denotes the same interval as the other cases. PubMed and Crossref showed no linked correction in the checks here. No matching study-specific registry table was verified. A different gynecologic cancer trial of the combination is ineligible.

## One case with only two possible best responses

[Chénard-Poirier and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC11164811/), 2024. In a phase I trial of selumetinib plus pembrolizumab, [Table 1, note c](https://link.springer.com/article/10.1007/s10637-024-01428-0/tables/1) places one EMC case in the highest study cohort. All 14 had assessments. [Table 4](https://link.springer.com/article/10.1007/s10637-024-01428-0/tables/4) lists one partial response, seven stable cases, six progressions and no complete responses. The partial response involved anaplastic thyroid carcinoma. The EMC case must have had **stable or progressive disease** under the investigator’s RECIST 1.1 assessment if these tables refer to the same participants.

The Results name all three cases at that level with at least 30% target-lesion shrinkage. None was EMC. Smaller changes cannot be excluded. Online Resource 3 confirms cohort coverage. Resource 4, pages 8–10, shows individual trajectories and treatment durations without a diagnosis key. Its response markers do not supply the missing link. The [registry](https://clinicaltrials.gov/study/NCT03833427?tab=results) cannot settle the category. A prior October repository note already identified this cohort. The contribution here is the deduction and its limits.

## Other relevant leads

The [imaging study](https://pubmed.ncbi.nlm.nih.gov/38213860/) of radiation and pharmacological ascorbate gives 48% tumor necrosis in the single EMC entry of Table 1. This measures tissue after local treatment. It is distinct from the navtemadlin study and from a best scan response. Retrospective mixed series including [SAMBA-102](https://pmc.ncbi.nlm.nih.gov/articles/PMC9843435/), [a biomarker matching study](https://pmc.ncbi.nlm.nih.gov/articles/PMC10150251/) and [a fruquintinib series](https://pmc.ncbi.nlm.nih.gov/articles/PMC11456709/) were checked for linked outcomes and supplements. They are outside the prospective comparison. Keep unlinked entries out of response denominators. [Diagnosis checks](../diagnosis/README.md) explain three additional exclusions.

Run `python replay.py` for arithmetic. With the two XML files named by their PMC IDs, `python replay.py DIRECTORY` verifies the hashes, table counts and duration sequence. [Source receipts](sources.json) include the supplement archive and member digest. [Record linkage](../identifiers.json) and [search frame](../survey/frame.csv) supply identifiers and the source of each lead.
