---
id: DOC-EMC-THERAPY-SERIES-20261219
title: What do the original EMC series establish about response and late relapse?
kind: memo
status: live
date: 2026-12-19
last_verified: 2026-12-19
purpose: Check response attribution, censoring, cohort overlap and historical diagnosis in nine existing reports.
scope: Packet 51. Original search cutoff 15 December 2026. No new candidates or ranking change.
audience: [maintainers, external reviewers]
---

# What do the original EMC series establish about response and late relapse?

**Six partial responses in ten patients are supported. The number that occurred without dose escalation is unknown.** The [2014 sunitinib article](https://pubmed.ncbi.nlm.nih.gov/24703573/) describes treatment at 37.5 mg/day. The [2016 meeting update](https://doi.org/10.1200/JCO.2016.34.15_suppl.11059) describes eleven patients, with four responses at 37.5 mg and two at 50 mg. The two reports may include the same responders. They cannot provide a comparison between doses or two independent groups of responders. See [the update's dose counts](../2026-12-17-emc-local/paioli/checks.csv) and [the failure rule after escalation](../2026-12-18-emc-eligibility/meeting/checks.csv).

[Evidence and limits](evidence.csv) · [Coverage by report](coverage.csv) · [Independent comparisons](challenge.csv) · [Impact decisions](impact.csv) · [Access and reopening decisions](decisions.csv) · [Tracker](../../emc-review-progress/README.md)

## Clinical interpretation

| Source | What the evidence supports | Remaining limit |
|---|---|---|
| [Stacchiotti](https://pubmed.ncbi.nlm.nih.gov/24703573/) | Six of ten had RECIST partial responses. PET was consistent in six evaluable patients. | The two sets of six can share two to six patients. Do not assume six PET-confirmed responses. The surgery rule and progression times are unknown. |
| [Patel](https://pubmed.ncbi.nlm.nih.gov/7900708/) | Ten of eleven received chemotherapy. No objective response was reported. | Response evaluability is missing. Sex counts allow zero to eight shared patients with [Saleh](https://pubmed.ncbi.nlm.nih.gov/1451062/) under consistent recording. Do not pool the studies as 21 independent patients. |
| [McGrory](https://pubmed.ncbi.nlm.nih.gov/11153986/) | One complete and one partial response among six treated for systemic disease. Three presented with pulmonary metastases. Six of 13 initially localized patients developed metastases. | The treatment and later metastasis groups need not coincide. The later sites are unspecified. The two responses cannot establish a survival advantage. |
| [Ogura](https://pubmed.ncbi.nlm.nih.gov/22678528/) | Twenty of 23 initially had no reported metastasis. Eight developed metastases later. Ten-year metastasis-free survival for localized disease was 61%. | Eight failures by ten years would cap ordinary Kaplan–Meier survival at 60% starting with 20. The abstract gives an eventual count. A later eighth failure reconciles the figures. No change to the published estimate is justified. |
| [González-Lois](https://pubmed.ncbi.nlm.nih.gov/12181708/) | Two recurrences at 16 and 19 months from first surgery. The third specimen contained higher-grade areas. | Do not time control after repeat surgery by subtracting rounded dates. Retain the previously [documented omission in a later table](../2026-12-17-emc-sunitinib/cerebellum/checks.csv) once. The timing uncertainty does not erase the second relapse. |

**Checks against apparent contradictions.** The five patients continuously disease free in the Mayo series can coexist with 43% and 14% event-free survival. For a feasibility test, suppose 13 initially localized patients contributed to that endpoint. Events at risk sets 13, 12, 11, 10, 6 and 4 yield 43.27% at five years. Two more at 3 and 2 yield 14.42% at ten. Four earlier censors and one remaining patient give five without observed events. The example cannot identify the study's actual eligibility, events or time at risk. All numerical examples in the [replay](replay.py) test specific assumptions. No patient history has been imputed.

## Diagnosis and imaging

- [Dardick](https://pubmed.ncbi.nlm.nih.gov/6402851/) describes recurrent or metastatic specimens from two of six atypical cases in a twelve-case series. The two clinical events cannot be separated. Retain a single historical report despite disagreement between the publisher's January 1982 issue date, November 1982 acceptance and MED's 1983 year.
- [Salcman](https://pubmed.ncbi.nlm.nih.gov/1513440/) remains a single diagnostic uncertainty despite two DOI records. The [earlier identification checks](../2026-12-18-emc-attribution/diagnostic/coverage.csv) and thirteen existing comparisons stand. The discordant screen remains visible. The recurrence, repeat surgery and radiation implant are documented. Do not infer subtype or benefit.
- [Tateishi](https://pubmed.ncbi.nlm.nih.gov/16220270/) reports MRI and local invasion across 19 cases. From [Table 1 and the three figures](../2026-12-17-emc-registry/joint/coverage.csv), between eight and fourteen patients could have at least one type of invasion. Accepting the abstract's statement for all TAF2N cases raises the minimum to nine. Separate counts of extension, bone and vascular involvement cannot be added as unique patients.
- [Mehio and Ferenczy](https://pubmed.ncbi.nlm.nih.gov/707436/) document a gastrocolic lesion and pathology. The [later site citation](../2026-12-18-emc-focus/evidence.csv) supplies no treatment history. The current evidence supports Tier 2 by rank 56. Return to Tier 1 on documentation of treatment or outcome. This is the only tier move.

## Access, verification and next work

All nine were previously assigned to Tier 1. Two AI readers per access decision found no remaining specific lead to a free full article on 19 December. Nine access closures reduce unfinished work from 287 to 278. All remain partial. No new full audits, newly verified copies, exclusions, Major findings or new screens. The 19 impact decisions concern published conflicts and conditional checks. The 33 new comparisons include compatible and unresolved results. Access closure implies neither correctness nor permanent absence. The earlier [screening decisions](../2026-12-16-emc-systematic/screening/decisions.csv) were reused. Of 38 routed tasks, 29 concern checks and nine concern access. Three extra compatible comparisons were independently tested. A repeated sentence in a draft quantitative check tripped the impact digest before publication. Removing the duplicate restored the reviewed version.

The [MED records](versions.csv), [index receipts](indexes.json), [Semantic Scholar checks](semantic.json), [previous attempts](../2026-12-19-emc-text-access/sources.json) and [seven new requests](sources.json) support the access review. The [Teikyo record](https://teikyo-u.repo.nii.ac.jp/api/records/2065557) marked open in OpenAIRE is an abstract record without a file. The [earlier API receipt](../2026-12-14-emc-interferon/citing/sources.json) preserves its identity. Publisher issue listings led to the same three articles. The Ottawa search returned zero matches. The Laval request returned a rejection page with HTTP 200, and the Madrid request failed. Neither supports a negative search result. We stopped at the rejection and tested a cache guard for that title. The 1978 American Journal of Clinical Pathology archive result indexed volume 69. The case appeared in volume 70.

Run `python -B research/analyses/2026-12-19-emc-therapy-series/replay.py` from the repository root. Supply the local emc-source-pool directory as an optional argument to check cached responses. The [run log](run.csv) distinguishes coverage from throughput. AI review alone cannot validate unpublished event data or replace the missing reports.

**Next** check the existing Tier 1 records at ranks 64, 66, 67 and 68. Reuse available evidence, particularly the 27 prior checks at rank 66. Seek only distinct public routes. Keep ranks 27 and 48 on hold unless new evidence resolves the missing article or indexed PDF.
