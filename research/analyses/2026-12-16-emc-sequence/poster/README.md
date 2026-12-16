---
id: DOC-EMC-EXPANSION-REPORTING-20261216
title: What later reports say about the EMC expansion
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Trace clinical claims and the reported treatment schedule to the original study.
scope: ASCO abstract 11513 from 2025, the related conference coverage and two citing reviews.
audience: [external reviewers, maintainers]
---

# What does 91% clinical benefit mean here?

**The percentage fits 20 of 22 reported scan outcomes, counting stable disease regardless of its duration.** The original 24-person expansion of IMMUNOSARC studied sunitinib with nivolumab in extraskeletal myxoid chondrosarcoma (EMC). The available abstract does not define a 91% endpoint, identify which organs responded or report how long shrinkage lasted. All these accounts concern the same study.

## Two additional reviews that cite the trial

[OpenAlex](https://api.openalex.org/works?filter=cites:W4410800335) listed three citing records on 16 December. The [previous search](../../2026-12-15-emc-criteria/expansion/README.md) identified the German meeting review whose full text was restricted. For the other two, the following passages and references were checked against both the [primary abstract](https://doi.org/10.1200/JCO.2025.43.16_suppl.11513) and the numbers in its [publisher-supplied text](https://api.crossref.org/works/10.1200/JCO.2025.43.16_suppl.11513).

- [Szkandera, printed p. 213 and reference 30 on p. 215](https://link.springer.com/content/pdf/10.1007/s12254-026-01116-0.pdf) gives a response rate of 9% and clinical benefit rate of 91%. The abstract lists two partial responses, 18 stable results and two progressions. Two of 22 and 20 of 22 reproduce both percentages after rounding. The latter falls to 87.0% or 83.3% if the same numerator is divided by the 23 evaluable or 24 enrolled. These are denominator illustrations. The review author’s calculation is unknown. No minimum duration for stable disease was supplied with the 91% figure. It cannot stand in for a six-month rate, tumor shrinkage or evidence that treatment improved outcomes. The [first-line treatment row](../guidance/README.md) in Table 1 is a separate issue.
- [Dey et al., p. 8 and reference 61 on p. 13](https://journals.viamedica.pl/oncology_in_clinical_practice/article/download/114539/91845#page=8) repeats the 77% figure alongside 16 of 23 patients free of progression at six months. This is a concrete example of both numbers appearing in a later publication with no explanation of their relationship. The fraction is 69.6%. A time-to-event estimate could differ from that fraction. [An earlier example](../../2026-12-13-emc-response/endpoint/boundary.md) demonstrates how. The review also interprets the prior antiangiogenic comparison as support for upfront use. The abstract itself makes a similar suggestion. With six of 23 exposed, at least four of the remaining 17 must have received earlier therapy because only 13 of 24 were treatment-naïve. These numbers do not compare first versus later treatment directly. No separate analysis of the two partial responses by prior treatment appears in these sources.

Neither review independently verifies the individual results. The cited abstract supplies no direct comparison against sunitinib alone. No linked update appeared in the Crossref checks for the two articles. These incidental findings identify reporting questions. They do not establish a mistake in the study's analysis.

## A treatment schedule worth checking

A [4 June 2025 conference report](https://oncodaily.com/oncolibrary/immunosarc-ii-study-asco-2025), under Study Design and Patients, adds the words **“of each cycle”** to the description of the first 14 days of sunitinib. That implies repeated use of the higher starting dose. The [abstract](https://api.crossref.org/works/10.1200/JCO.2025.43.16_suppl.11513) and [separate conference coverage](https://www.hmpgloballearningnetwork.com/site/onc/news/sunitinib-plus-nivolumab-patients-advanced-extraskeletal-myxoid-chondrosarcoma) describe an initial period followed by a lower dose. The [trial registration, Stage 2 cohorts 1–6](https://clinicaltrials.gov/study/NCT03277924) expressly distinguishes induction from maintenance.

[Version 8, section 5.1.2 on p. 35 and cohort 2 on p. 64](https://euclinicaltrials.eu/ctis-public-api/documents/2024-514776-40-00/081464dc-a989-47db-8751-8540302b10c4/download), [version 11 synopsis, PDF pp. 9–10](https://euclinicaltrials.eu/ctis-public-api/documents/2024-514776-40-00/af39e2b1-541d-43b6-89c1-055ea3532980/download) and [version 12, PDF pp. 26–27](https://euclinicaltrials.eu/ctis-public-api/documents/2024-514776-40-00/5d6465dd-b2e6-4a5e-a375-19a0763a4f68/download) describe one induction period followed by continuous maintenance from day 15. Version 8 restricts the escalation exception on p. 35 to a different cohort. Version 12 postdates the abstract. Versions in force at every center, actual dose modifications and individual exposure are unknown. This is a discrepancy in coverage of a trial, not a prescribing recommendation. Have an independent human check the schedule and the current news item before considering any inquiry.

## Where to look next

The [conference record](https://www.asco.org/abstracts-presentations/248822/abstract) surfaced in a title search, but its content was inaccessible. The meeting pages for the abstract, slides and poster returned identical application shells. This does not show which materials exist. A [report quoting the co-investigator](https://oncodaily.com/blog/javier-martin-broto-307068) puts Nadia Hindi in the rapid oral session without naming her abstract number. A [meeting interview](https://www.vjoncology.com/video/sd05r4_1qh0-immunosarc-ii-sunitinib-nivolumab-in-extraskeletal-myxoid-chondrosarcoma/) has an explicitly AI-generated transcript repeating 77%. The recording was unavailable for verification. Do not treat that transcript as a scientific clarification.

**Prioritize the official rapid oral session program and slide deck for record 248822**, confirming the year, presentation type, speaker and abstract number. Look for the risk table at six months and separate outcomes for untreated people. We did not recover the presentation or a lung measurement. Keep the original letter and five-trial retrieval count unchanged. The new reviews illustrate why readers need to distinguish the reported rates and their denominators.

[Plan](plan.txt) · [Public sources and hashes](sources.json). Spanish and Italian institutional routes included Madrid, Barcelona, Zaragoza, the Spanish study group, the Italian Sarcoma Group and university repositories. Some returned access errors or no usable text. DataCite, OpenAIRE, BioStudies, Zenodo and author searches were discovery checks. The 45 BioStudies titles returned by the registration number contained no identifiable expansion presentation. The trial-number and IMMUNOSARC Zenodo hits concern clear cell sarcoma. Broad secondary search results, institutional deposits and supplementary documents remain incompletely reviewed. Some abstract and protocol snapshots were reused from earlier checks. Run `python -B check.py` offline or add the raw directory to check hashes, selected source passages and the citation search. Version 12 image pages were checked visually by AI. Independent human adjudication is pending.
