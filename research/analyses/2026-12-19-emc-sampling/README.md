---
id: DOC-EMC-SAMPLING-20261219
title: What can the published cases establish about spread, regression and prognosis?
kind: memo
status: live
date: 2026-12-19
last_verified: 2026-12-19
purpose: Distinguish local bone recurrence from distant spread, treatment intervals from observation and case findings from diagnostic or survival estimates.
scope: Packet 61. Twenty-one existing Tier 1 reports through 15 December 2026.
audience: [maintainers, external reviewers]
---

# What the published cases establish

**Distant bone involvement sometimes preceded lung involvement.** In [Ehara et al.](https://doi.org/10.1007/s00256-007-0303-9) one of the three patients with distant skeletal disease had bone findings recorded before lung findings. This series selected four patients with skeletal involvement. It cannot estimate how often either sequence occurs in EMC or establish how often to scan.

| Patient | Adjacent recurrence | Distant bone | Lung | Final reported state |
|---|---:|---:|---:|---|
| 1 | 21 | 23, 26 | 6 | Died of disease at 30 |
| 2 | — | 44, 58 | 90 | Died of disease at 113 |
| 3 | — | 23 | 22 | Died of disease at 60 |
| 4 | 150 | — | — | No evidence of disease at 187 |

Times in months from the [case table](https://link.springer.com/article/10.1007/s00256-007-0303-9/tables/1). Dashes mean no corresponding event listed. Patient 1 occupies two bone columns and contributes to both groups. On a common clock within each patient, the first distant bone finding followed lung detection by 17 months and one month in patients 1 and 3. In patient 2 it came 46 months earlier. Detection order does not establish biological onset.

We recovered both published tables, all four figures and their captions for a direct check against the [earlier comparison](../2026-12-15-emc-bone/spinecases/README.md). The four images match the earlier hashes. The [imaging table](https://link.springer.com/article/10.1007/s00256-007-0303-9/tables/2) switches the spinal levels between patients 1 and 2. [Figure 3](https://link.springer.com/article/10.1007/s00256-007-0303-9/figures/3) supports thoracic involvement for patient 2. Either listed distant date for either patient preserves the direction of the comparison. We withheld definitive level matching and graded the discrepancy **Not major**. We also retained the uncertainty about overlap with [Takeda](../2026-12-19-emc-head-neck/evidence.csv).

## Limits on other clinical interpretations

- [Kinoshita](https://pubmed.ncbi.nlm.nih.gov/26434451/) describes regression of an inguinal tumor and pulmonary nodules after biopsy. The recurrence-free year is dated from an operation. It cannot be cited as a documented year of untreated metastatic regression. The available text does not establish the extent of regression or tissue confirmation of every lung lesion.
- [Eguchi](https://pubmed.ncbi.nlm.nih.gov/21547635/) reports a massive effusion before emergency surgery and associates rupture with surgery. Death occurred 16 months after surgery. The recurrence date is unspecified. [Sawada](https://pubmed.ncbi.nlm.nih.gov/21651669/) reports residual tumor within a specimen with no viable cells at the margin. These observations are compatible.
- [Oliveira and Nascimento](https://pubmed.ncbi.nlm.nih.gov/10721413/) call age, size, proximal site and metastatic disease independent adverse survival predictors. The [117-case abstract](https://pubmed.ncbi.nlm.nih.gov/10366145/) explicitly links the first three to multivariable analysis and addresses metastasis separately. The [23-case report](https://pubmed.ncbi.nlm.nih.gov/10955458/) postdates the review and used univariate comparisons. We cannot identify the review’s model or rule out separate adjustment. Withhold the four-factor interpretation. No demonstrated Major defect.
- [Kumar](https://pubmed.ncbi.nlm.nih.gov/18925568/) describes rhabdoid cells in three of four cases. This does not quantify subsequent lung spread. The [later outcome attribution](https://pmc.ncbi.nlm.nih.gov/articles/PMC8645513/) needs the missing passage. [Chen](https://pubmed.ncbi.nlm.nih.gov/12672100/) comments on a [different tumor](https://pubmed.ncbi.nlm.nih.gov/12112816/). Do not pool the two records.
- [Salah](https://pubmed.ncbi.nlm.nih.gov/33075019/) mentions multiple tests. An isolated EWSR1 break would not identify the fusion partner. No diagnostic error is established. Conversely, absence of the usual EWSR1 fusion is compatible with a different NR4A3 fusion in the [knee case](https://pubmed.ncbi.nlm.nih.gov/32649120/). Its combined follow-up wording cannot be split into two endpoints.

## Evidence and verification

[Decisions](decisions.csv) cover all 21 reports, including the other clinical, imaging and pathology cases. Each remains partial with [documented limits](coverage.csv). The available original material ranges from bibliographic records for two letters to complete public display sets. We checked the letters’ indexing, comment or citation links and downstream uses. We withheld eligibility for the two letters and the ambiguous thoracic-wall diagnosis. No title alone earned credit.

Two groups of ten papers went to five strong AI readers, two assignments per reader per group. The lead reviewed the additional Day cytogenetic report. A separate reader independently assessed all reports. Prior paired screens matched all 21. No new screens. [All 36 checks](evidence.csv) have [challenge records](challenge.csv), covering the 34 routed tasks plus additional judgment calls. The [four comparisons](corrections.csv) routed for [binary grading](impact.csv) each fell below the Major threshold. This is an AI assessment of accessible evidence, with no estimate of error frequency.

[Source log](sources.json) records 124 distinct routes. Of 107 stored responses, many are metadata, previews or internal archive errors. Four image responses needed a second transfer to retain the bytes after format-only receipts. Both times were recorded. [Reused sources](versions.csv) include public batch records separately keyed to MED identifiers. We discarded unrelated OpenAIRE results for two PMID queries and checked matched title records instead. We also repaired an empty-DOI cache join in scratch before assigning the second group. Only nonempty DOI or exact PMID matches could pass. No disposition used the discarded matches. Neither the [Padua](https://www.research.unipd.it/handle/11577/3205796) nor [Sapienza](https://iris.uniroma1.it/handle/11573/249072) archived record lists a file.

Nineteen independently checked access closures reduced unfinished priorities from 217 to 198. No new full texts or full audits. Two specific leads remain open. The [Chen PDF](https://onlinelibrary.wiley.com/doi/pdfdirect/10.1002/dc.10271) and [Hirasawa online article](https://journals.lww.com/nuclearmed/fulltext/9900/fdg_pet_ct_and_mri_findings_of_extraskeletal.1036.aspx) are marked free in MED but could not be inspected. The [Teikyo record](https://teikyo-u.repo.nii.ac.jp/records/2017612) has no attached article. Check a released file, a distinct issue version or a changed access record. Skip unchanged failures and continue with the next Tier 1 sources.

Run `python -B research/analyses/2026-12-19-emc-sampling/replay.py` from the repository root, adding the scratch directory as an argument for source replay. [Run log](run.csv) distinguishes coverage from throughput. The five preceding net counts were 0, 0, 0, 1 and −1. The historical average of 27.2 included a different case mix. Usage per audit is unavailable.
