---
id: DOC-EMC-DUR-POOL-20261218
title: Seven checkpoint trial registrations and one pooled EMC entry
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Test clinical claims against public evidence and identify limits on attribution to EMC.
scope: Seven checkpoint trial registrations and one pooled EMC entry. AI source checks pending human review.
audience: [external reviewers, maintainers]
---

# Seven checkpoint trial registrations and one pooled EMC entry

AI source review, 18 December 2026. The target is the registration behind each row of [Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC13283910.1/CAM4-15-e72066-s001.docx) in [PMID 42324568](https://doi.org/10.1002/cam4.72066). The earlier therapy18 checks on the paper stand separately.

**No registry identifies the participant.** Keep the one reported pooled checkpoint exposure. Withhold agent, combination, administration schedule, response, toxicity, survival and molecular subtype. Pooled eligibility requires checkpoint dosing. Some parent cohorts began with chemotherapy or kinase inhibition alone. Neither a signed consent nor a parent efficacy assessment establishes that dose.

| Registration | S1 N | Registry N | Most useful comparison and reason to reopen |
|---|---:|---:|---|
| [T-VEC](https://clinicaltrials.gov/study/NCT03069378) | 20 | 41 | [Early report](https://pubmed.ncbi.nlm.nih.gov/31971541/) and attached protocol identify the initial mixed group and restricted extensions. Seek full initial baseline table and extension flow. |
| [Epacadostat](https://clinicaltrials.gov/study/NCT03414229) | 30 | 30 | [Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC10752758/) accounts for all 30, including two unclassified. Check pathology revisions and reconcile mortality below. |
| [Bempegaldesleukin](https://clinicaltrials.gov/study/NCT03282344) | 84 | 88 | [Table 1 and supplementary data](https://pmc.ncbi.nlm.nih.gov/articles/PMC9203519/) specify conventional or dedifferentiated chondrosarcomas. Resolve 14 Other, two-center accrual and the additional four registrations. |
| [Vimseltinib](https://clinicaltrials.gov/study/NCT04242238) | 32 | 32 | [Escalation](https://doi.org/10.1200/JCO.2021.39.15_suppl.11549) is contained in the [final series](https://pmc.ncbi.nlm.nih.gov/articles/PMC12314374/). No unassigned histology slot as reported. Recheck on diagnostic revision. |
| [Palbociclib](https://clinicaltrials.gov/study/NCT04438824) | 28 | 42 | [Amendment](https://doi.org/10.1200/JCO.2023.41.16_suppl.TPS11590), [sequential](https://pmc.ncbi.nlm.nih.gov/articles/PMC13037771/) and [concurrent](https://pmc.ncbi.nlm.nih.gov/articles/PMC13141240/) schedules all concern DDLPS. S1 needs its own dated analysis. Ref 14 prints the meeting abstract while XML identifiers point to the concurrent paper. |
| [Gemcitabine/docetaxel](https://clinicaltrials.gov/study/NCT04577014) | 13 | 98 planned | [Interim results](https://doi.org/10.1200/JCO.2023.41.16_suppl.11518) already describe 43. Obtain the dated Other roster and document whether monotherapy was open in the pooled window. |
| [Lenvatinib](https://clinicaltrials.gov/study/NCT04784247) | 44 | 48 | [Primary analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC11730159/) separates safety-only and response populations. Confirm the revised subtype and who actually reached day 15. |

The 251 in S1 are not a partition of 321. Substitution of later registry enrollment for individual treatment records would mix planned and observed numbers. A narrow histology list lowers plausibility only if diagnoses and inclusion rules held over time. A [prior MSK analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC8898277/) explicitly counted multiply enrolled patients under their first trial. Its Table 1 Other footnotes account for 14 without naming EMC. Equal counts of Other in a parent report do not demonstrate identity. Avoid summing pooled and trial reports or transferring that deduplication rule.

## Mortality requires a separate clock

[Posted adverse events](https://clinicaltrials.gov/study/NCT03414229?tab=results) have a single 24-week time frame. Under a shared baseline with complete early death ascertainment, 22 deaths by week 24 leave a maximum survival of 8/30. Earlier censoring shrinks the risk sets and can only lower the ordinary Kaplan–Meier product for fixed death count. To reach even 55.55% at month 12, at most 13 deaths could have been counted by then. At least nine of 22 need a different timing or ascertainment explanation. The last reported enrollment on 22 August 2019 precedes the article cutoff on 17 November 2020 by over a year. This permits observation but does not guarantee follow-up. The registry followed later. Determine whether its mortality field covers longer surveillance than toxicity reporting. The conflict concerns the literal common-window reading. Neither treatment causality nor an error in the published curve follows. The paper's zero fatal treatment-related adverse events answer a different question.

## Scope and replay

Recommend Tier 3 targeted verification and pending EMC eligibility throughout. All seven current records inspected, including sponsor and oversight, status, identification, conditions, descriptions, design, eligibility, interventions, outcomes, contacts and sites, references, sharing fields where present and derived indexing. All are MSK-sponsored open-label drug studies. Sharing intentions and generic institutional links provide no public trial roster. Three posted result sets include disposition, demographic tables, outcome denominators, AE terms and more-info fields. All four listed registry documents retrieved. Read for design, cohort, administration and analysis constraints. See [coverage](coverage.csv) and [checks](checks.csv) for exact versions, tests and limitations. Related papers were used for targeted comparisons only.

No claim about the complete amendment sequence. ClinicalTrials.gov history list calls returned 403. HTML and an unsupported API version parameter did not supply archived versions. The dated documents, intervention amendments and published cuts are the recoverable version evidence here. The T-VEC article body remained unavailable through attempted open routes, including a challenge page and front matter only. Its linked [neoadjuvant report](https://pmc.ncbi.nlm.nih.gov/articles/PMC9953754/) cites the trial in discussion. [PubMed commentary](https://pubmed.ncbi.nlm.nih.gov/32005672/) is a separate lead. PubMed XML for eight comparison papers yielded that CommentIn and no indexed correction association. The epacadostat and lenvatinib manuscript supplements were absent from the queried PMC open bucket. Meeting abstracts came from Crossref metadata and omitted table images. Search responses are discovery aids only.

Run `python check.py` or `python check.py /path/to/raw`. The latter checks all [source](sources.json) hashes including failures, S1, registry identity, document sizes, flow, baseline, outcome and adverse-event consistency. Manifests retain exact request URLs and original timestamps including reused courses18 files. HTTP success alone does not imply usable full text. Reopen on registry changes, version recovery, new linked results or a deidentified trial-by-histology and first-dose reconciliation. No participant linkage attempted and no independent human adjudication.
