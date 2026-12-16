---
id: DOC-EMC-PAZ-SYMPTOMS-REGISTRIES-20261216
title: Did clinical benefit require improvement in symptoms?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Check whether a trial percentage can tell patients how often people felt better.
scope: GEIS-32 EMC secondary outcome, multilingual trial records and GEIS-52 comparisons.
audience: [external reviewers, maintainers]
---

# Did clinical benefit require improvement in symptoms?

**We cannot tell how many people felt better from the reported 65%.** The [2017 EMC abstract](https://doi.org/10.1200/JCO.2017.35.15_suppl.11062) describes clinical benefit as “RECIST CR+PR+SD≥6mos” and gives 65%. CR and PR mean complete and partial response, SD means stable disease. These are scan categories. The shorthand leaves open whether six months applies to stable disease alone or also to responses. No symptom criterion is stated.

The [earlier registration check](../../2026-12-13-emc-pazopanib-stability/protocol/README.md) identified a symptom clause in English. There is also a substantive difference **within the French trial record** about how symptoms count.

## Read both languages and both fields

| Record | Wording | What it could mean |
|---|---|---|
| [US secondary outcomes](https://clinicaltrials.gov/study/NCT02066285), [Spain](https://www.clinicaltrialsregister.eu/ctr-search/trial/2013-005456-15/ES), [Italy](https://www.clinicaltrialsregister.eu/ctr-search/trial/2013-005456-15/IT) and [France](https://www.clinicaltrialsregister.eu/ctr-search/trial/2013-005456-15/FR), E.5.2 and E.5.2.1 in English | “CR, PR or SD during 6 months or more, presenting clinical improvement of symptoms” | Reads as requiring symptom relief alongside tumor control. The comma supplies no explicit rule for combining the two. The US field gives a 48-week time frame for evaluation. |
| Spain and Italy, additional Spanish text in both fields | “durante 6 meses o más, presentando mejora clínica de síntomas” | Similar wording. The Italian entry displays this passage in Spanish. |
| France, French text in E.5.2 | Lists response or stability, improvement in symptoms and clinical benefit | The list does not specify how to combine them. |
| France, French text in E.5.2.1, timing of assessment | “durant au moins 6 mois, **ou** ayant présenté une améioration clinique de leurs symptomes” (spelling as posted) | At least six months **or** clinical improvement in symptoms. This explicitly allows an alternative. The same field includes the English text above. |

For example, a person whose scans showed stable disease for seven months but whose symptoms stayed unchanged could count under the French alternative and the conference shorthand. They would fail a rule requiring both. Conversely, symptom improvement alone could count under the French alternative. These are illustrative readings. The public wording cannot establish which rule trial staff used, whether criteria differed at sites or how initially symptom-free participants were handled.

## Was the symptom clause added later?

The [WHO copy for Spain](https://trialsearch.who.int/Trial2.aspx?TrialID=EUCTR2013-005456-15-ES) says it was last refreshed **12 May 2014**. Both secondary outcome fields contain the English symptom clause. This label predates the first enrollment reported in the [2019 paper](https://europepmc.org/article/MED/31331701) by 43 days. That supports an early role for symptoms. A refresh label cannot authenticate an immutable protocol version or date the French alternative.

The [French](https://trialsearch.who.int/Trial2.aspx?TrialID=EUCTR2013-005456-15-FR) and [Italian](https://trialsearch.who.int/Trial2.aspx?TrialID=EUCTR2013-005456-15-IT) WHO copies show September and October 2024 refreshes with the same English clause. The [US copy](https://trialsearch.who.int/Trial2.aspx?TrialID=NCT02066285) refreshed 3 April 2023 lists the outcome and time frame without its definition. These are copies of registry entries for the same trial, including other diagnoses. We cannot demonstrate an amendment or infer missing symptom measurement from an abbreviated abstract.

## Why six-month counts do not compare treatments

- **Pazopanib.** The 2019 abstract describes RECIST progression within six months before entry. The [appendix, printed pp. 1–2](https://ars.els-cdn.com/content/image/1-s2.0-S1470204519303195-mmc1.pdf#page=2) explicitly requires it for people with previous treatment, excludes prior antiangiogenic drugs and permits resectable metastases. In the absence of progression it recommends at least six months of treatment for that last group. This does not establish that anyone underwent surgery or guarantee six months of observation. France E.3 gives performance status below 2, while Spain, Italy, the appendix and paper give 0–2. We lack site-specific enrollment by status. Of 26 starters, 23 met modified analysis criteria and 22 were evaluable for the primary outcome, tumor response. The registry specifies the treatment start for overall survival but provides no comparable origin for progression-free survival in E.5.2. A scan schedule, handling of surgery and individual censoring rules remain unverified here.
- **Sunitinib plus nivolumab.** The [EMC abstract](https://doi.org/10.1200/JCO.2025.43.16_suppl.11513) describes progressing disease. Six of 23 evaluable participants had prior antiangiogenic therapy, a history the earlier trial excluded. [Protocol version 8, pp. 30–31, 62, 65–66](https://euclinicaltrials.eu/ctis-public-api/documents/2024-514776-40-00/081464dc-a989-47db-8751-8540302b10c4/download) specifies performance status 0–1, an exception for recent metastatic diagnoses when unsuitable for anthracyclines, and progression or death from enrollment. Scans every eight weeks put the third scheduled assessment at day 168, before six calendar months. If treatment stops without progression and no further assessment occurs, the last tumor assessment is used for censoring. These rules cannot establish actual dates or pretreatment lung growth.

## Verification

[Plan](plan.txt) · [Sources, dates and hashes](sources.json). On 16 December 2026 we checked the trial identifiers, all three European country records and four WHO copies against the available abstracts and supplements. US version history and the complete corrected article remain unresolved. AI translation and evidence checks await human review. Seek the dated GEIS-32 protocol and actual EMC symptom assessment table, including baseline symptoms, missing assessments, denominator and overlap with six-month scan control. Until then, report the 65% as a conference clinical benefit figure with unclear symptom handling.

Run `python -B check.py` for date and identifier checks. Append the directory of snapshots named by source key to verify hashes and original passages using lxml and PyMuPDF. Add `--fields-only` for fresh downloads with dynamic page changes. The latter checks passages only and does not authenticate the saved versions.
