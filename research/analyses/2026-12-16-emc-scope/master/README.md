---
id: DOC-EMC-GEIS-ENROLLMENT-20261216
title: What could the 197 in the US trial record include?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Test the coverage of a registry total before using it to interpret an EMC subgroup.
scope: Published GEIS-52 cohorts, trial dates and public information for patients.
audience: [external reviewers, maintainers]
---

# Which groups could the registry total cover?

**Eight sets of reported entries add to 222.** The [US registry](https://clinicaltrials.gov/study/NCT03277924) describes both stages and lists 197 participants as actual. Those numbers cannot both describe the same complete population on the same date if every entry represents a distinct person. We have no common cutoff or participant crosswalk. The 25-entry difference does **not** show 25 people went unreported.

## Count each report once

The inclusion rule here is a primary report linked to GEIS-52 with an observed enrollment or treatment count. Keep one report per group, using the later update where possible. Do not add exclusions, planned sizes or people whose only evidence is a review. [Machine-readable counts](groups.csv) link to the source sections below.

| Study component | Entries counted | Selection |
|---|---:|---|
| [Shared dose finding](../initial/README.md) | 16 | Counted once across both early reports |
| [Original soft tissue and bone cohorts](../initial/README.md) | 52 + 40 | Treated, including four EMC cases in soft tissue |
| [Dedifferentiated chondrosarcoma and clear cell sarcoma](../arms/README.md) | 24 + 26 | Enrolled and safety populations respectively. Omit the five CCS screening exclusions |
| [Dedicated EMC cohort](https://doi.org/10.1200/JCO.2025.43.16_suppl.11513) | 24 | Accrued, 23 in primary analysis, 22 classified responses |
| [Chemotherapy groups 7A and 7B](../chemo/README.md) | 16 + 24 | Two different diagnoses and drug regimens, both with nivolumab |

The original 108 would leave 89 places among 197. The five expansion groups above account for 114 entries. The [other expansion leads](../arms/README.md) and group 8 remain outside this calculation. Counts of people, treatments and eligible patients are different. The [US definitions, PDF pp. 3–4](https://www.govinfo.gov/content/pkg/CFR-2024-title42-vol1/pdf/CFR-2024-title42-vol1-sec11-10.pdf) distinguish enrollment after consent from screening alone. Some papers give treated populations only. No regulatory inference is intended.

## Try to explain the difference

- **Scope.** Removing groups 7A and 7B leaves 182. Counting only the identified expansion groups gives 114. Either could fit within 197 with room for other groups. Neither restriction is stated in the US total. The [older US snapshot](../../2026-12-16-emc-context/landmark/README.md) anticipated 270 in July 2023. An earlier projection cannot settle actual enrollment.
- **Dates.** Exclude the entire expansion EMC cohort because its final accrual month is in question and 198 entries remain. That one-entry margin is fragile. In the full calculation using the earlier 20 for 7B gives 218. The [7B start date](../chemo/README.md) itself needs clarification.
- **Repeat patients.** Drop all 16 in the first dose study and 206 remain. Also remove all three original soft tissue patients who missed nivolumab and 203 remain, or 199 using the smaller 7B count. The retained 89 earlier recipients got nivolumab. Prior PD-1 treatment was excluded in the later groups. Treating these entries as distinct depends on enforcement, stable diagnoses, separate cohorts and correct linkage. Without those assumptions a lower unique count is possible. The comparison also needs the same reporting date.
- **An exact but misleading match.** A post hoc sum of 49 receiving both drugs, 40 with local assessment, 23 each in three expansion analyses, 16 and 23 assessable in 7A and 7B is exactly 197. That mixes definitions, drops the original dose study, keeps later dose studies and leaves no room for other cohorts. It illustrates why solving for the total cannot identify its components.

## The later clinical observations matter more

[ClinicalTrials.gov](https://clinicaltrials.gov/api/v2/studies/NCT03277924), updated 13 August 2024, labels both completion dates 30 June 2024 as actual. Study completion refers to final data collection for the primary and secondary outcomes and adverse events. Recruitment can end earlier.

- [European trial events](https://euclinicaltrials.eu/ctis-public-api/retrieve/2024-514776-40-00) show recruitment ending on 7 February 2024 in Italy and 30 June 2024 in Spain. The corresponding trial ends are 30 September 2025 and 30 June 2026. The [UK listing](../uk/README.md) gives 28 June 2024 as the recruitment end. The EMC report gives July 2024 as the last accrual month. No country-specific account reconciles those descriptions.
- [Group 7A](../chemo/README.md) had four people still receiving study treatment on 9 January 2025. [Clear cell sarcoma](../arms/README.md) had three on 3 March 2025. These observations challenge using June 2024 as a common final clinical cutoff. Continued access after data collection, different reporting scopes or a record awaiting revision could matter. The [revised sponsor calendar](../sponsor/README.md) supplies an estimate only.

## Patient information differs on prior therapy

The [Italian adult information sheet, version 4.0, 15 January 2024, p. 2](https://euclinicaltrials.eu/ctis-public-api/documents/2024-514776-40-00/35d4bea7-d1e0-4686-baf5-323ebfd7b879/download) includes EMC and says only patients without prior antiangiogenic or immunologic drugs and with at most two prior lines for advanced disease can participate. Antiangiogenic drugs interfere with blood vessel growth. The [Italian synopsis, version 8, pp. 9–10](https://euclinicaltrials.eu/ctis-public-api/documents/2024-514776-40-00/79839693-1ce1-4dc4-a1d6-794ab2fc36a8/download) explicitly permits prior antiangiogenic therapy in Stage 2, excludes prior PD-1 drugs and excludes four or more lines of chemotherapy for advanced disease. Treatment and chemotherapy need not cover the same drugs. The [Italian trial register, E.3](https://www.clinicaltrialsregister.eu/ctr-search/trial/2016-004040-10/IT), [version 11, p. 13](https://euclinicaltrials.eu/ctis-public-api/documents/2024-514776-40-00/af39e2b1-541d-43b6-89c1-055ea3532980/download) and US criteria also allow prior antiangiogenic treatment.

The EMC abstract reports six previously treated with an antiangiogenic drug among 23 evaluable. It gives no breakdown by country, document version or recruitment period. These forms cannot identify who received which instructions. The difference could reflect local restrictions, revisions or wording. It supports checking site selection before interpreting the small prior-treatment comparison. It supplies no evidence that any individual was enrolled incorrectly.

The Italian sheet and [Spanish adult sheet for groups 1–6](https://euclinicaltrials.eu/ctis-public-api/documents/2024-514776-40-00/02975bc1-b485-468d-9c81-9e1fa9c5b498/download) both anticipate 160 participants and call for imaging every eight weeks. The third scheduled assessment at week 24 is day 168, earlier than six calendar months. The Spanish sheets for [group 7](https://euclinicaltrials.eu/ctis-public-api/documents/2024-514776-40-00/c80a6cc6-5526-4080-b4d1-bd9ebdab78ac/download) and [group 8](https://euclinicaltrials.eu/ctis-public-api/documents/2024-514776-40-00/38a96bee-a916-44ad-a16e-0a31981b020c/download) give 40 and 43 as plans. None supplies an enrollment denominator or confirms a patient's actual scan date.

## Verification and next check

[Source records](sources.json) include original download links and hashes. Run `python -B check.py` for reconciliation and add a directory of snapshots named by key for registry and PDF checks with Poppler. The other sections check their own inputs. AI screening covered the four relevant public adult forms described above. Translations and cohort matching await human review. Seek the final enrollment and disposition table by cohort at a common cutoff, including the definition of enrollment, prior-treatment rules by site and continued access after follow-up.
