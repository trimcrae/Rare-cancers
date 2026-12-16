---
id: DOC-EMC-CLINICAL-BENEFIT-20261216
title: How many patients felt better on pazopanib?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Determine what published clinical benefit rates can tell patients about relief of symptoms and duration of disease control.
scope: GEIS-32, separate GEIS-52 reports, trial registrations and primary case histories involving lung metastases.
audience: [external reviewers, maintainers]
---

# How many patients felt better on pazopanib?

**We could not recover a reliable count.** The early pazopanib study in extraskeletal myxoid chondrosarcoma (EMC) reported 65% “clinical benefit.” The public records differ on whether relief of symptoms was necessary, sufficient or even part of the calculation. A later 91% disease control figure can be explained using scans alone. Neither number tells someone with lung metastases their chance of breathing more easily.

## Three percentages a reader could confuse

| Report | What was counted | What remains unknown |
|---|---|---|
| [Pazopanib, 2017 preliminary report](early/README.md) | 65% clinical benefit. The conference definition lists complete or partial response or stable disease with a six-month qualifier. Thirteen of 20 would fit exactly. | The denominator for this outcome, duration rule for responses, symptom measurement and treatment of missing observations. |
| [Pazopanib, later review of the same trial](overlap/README.md) | 91% disease control. Four partial responses plus 16 stable cases among 22 assessed would give 20/22. | The review lists a sample of 26. Its response and control rates fit the 22 with scan categories. The denominator is inferred. |
| [Sunitinib plus nivolumab, review of a different trial](overlap/README.md) | 91% clinical benefit. Two partial responses plus 18 stable cases among 22 classified would also give 20/22. | No corresponding patient-level symptom results or minimum duration were verified. The [six-month estimate of 77%](../2026-12-16-emc-scope/README.md) is a different measure. |

Do not interpret the change from 65% to 91% as an improvement with longer treatment. The reports differ in definitions and analysis populations. The two 91% figures cannot rank drugs. Possible overlap remains unresolved, and the combination study did not compare its regimen with pazopanib.

## Why one word matters

The [French registry entry, E.5.2.1](https://www.clinicaltrialsregister.eu/ctr-search/trial/2013-005456-15/FR) explicitly uses **ou** (“or”) between prolonged tumor control and symptom improvement. The English passage on the same page and the [US record](https://clinicaltrials.gov/study/NCT02066285) describe patients with sustained control who also show symptom improvement, without an explicit logical operator. The [WHO copy for Spain](https://trialsearch.who.int/Trial2.aspx?TrialID=EUCTR2013-005456-15-ES) carries that English wording and a May 2014 refresh label before first enrollment. The [country comparison](criteria/README.md) extends a [previous finding about the English clause](../2026-12-13-emc-pazopanib-stability/protocol/README.md). This may be a translation difference or shorthand. It cannot establish a change in what investigators did.

**Illustration only.** Suppose 13 of 20 counted as benefiting and everyone had a yes or no assessment of symptom improvement. Hold those numbers fixed. The [calculation](compare.py) tries every combination of imaging control and symptom relief, allowing at most 18 people to qualify on imaging given the interim response categories.

| Hypothetical rule | How many of the 20 could have experienced symptom relief? |
|---|---|
| Both prolonged tumor control and relief required | 13 to 20. Others could have relief alone. |
| Either prolonged control or relief sufficient | 0 to 13. All 13 could qualify on scans alone. |
| Count by scans alone | 0 to 20. Symptoms do not affect the result. |

These are logical bounds under stated assumptions. The trial gives no such cross-tabulation in the sources verified here. People without symptoms at entry also need to be distinguished from people whose symptoms improved.

## What the scans do show

The [original pazopanib supplement, Figure 1A](https://ars.els-cdn.com/content/image/1-s2.0-S1470204519303195-mmc1.pdf#page=6) groups people by their best overall response. Of 16 classified as stable, 14 or 15 were still followed without progression or death at six months from trial inclusion. One event is too close to six months to date reliably. All four partial responders remained under observation without an event through month ten.

That leaves **18 or 19 of 22 at six months**, fewer than the 20 who ever had a partial response or stable disease. At least one person classified as stable had an event before six months. This is a within-trial check. It neither measures how long a response lasted from its first scan nor identifies which tumors shrank. The [curve reading](graph/README.md) also distinguishes week 24 from six calendar months. Requiring both six-month control and symptom improvement would cap the number qualifying at 19 of 22. The French “or” interpretation need not have that ceiling.

## What happened to people with lung disease?

- [Reports with stable lung findings](symptoms/README.md) include someone without chest symptoms before treatment and a potentially overlapping report describing adverse effects. In a separate [extensive lung disease case](benefit/README.md), lack of significant respiratory symptoms coexisted with extensive disease and dose-limiting diarrhea.
- [A Portuguese report](symptoms/README.md) adds pazopanib and sirolimus after discovery of lung metastases. It does not give a paired symptom assessment, confirm the drugs were taken together or measure a lung response. The reported eight months after discharge cannot be used as treatment duration.
- [One apparently positive symptom account](benefit/README.md) explicitly concerns conventional chondrosarcoma. The mention of EMC comes from a different study in its discussion. Exclude that observation from EMC.

## Research decision and handoff

**Shelve a standalone treatment comparison or symptom-benefit paper.** No reliable symptom numerator or control group emerged. Do not allege an endpoint switch or tell patients that nobody felt better. Retain this as a worked example of why trial retrieval needs the exact language, disease, denominator, assessment window and organ measured. Keep the existing clinical corrections and retrieval manuscripts unchanged. The [companion trial reports](challenge/README.md) do not establish the EMC scoring rule. The [additional combination trial interview](meeting/README.md) does not supply a verified survival table. Use previous exposure and progression on a prior drug as separate fields.

**Next useful source.** Seek the GEIS-32 protocol or clinical report specifically defining clinical benefit and the corrected 2019 Results table. Check for a symptom scale, number symptomatic at baseline, reassessment dates, missing forms and overlap between improvement and six-month scan control. Reopen on a new source or accessible supplement. For the separate GEIS-52 question the missing EMC presentation or published survival table remains decisive. Avoid repeating the same meeting sites and registry searches without a change.

## Coverage and verification

Starting from 436aca9db2 on 16 December 2026 and the [prior handoff](../2026-12-16-emc-scope/README.md). The [first question and amendment](plan.txt) record a change in focus after locating the [previous threshold analysis](../2026-12-16-emc-sequence/pazosequence/README.md). Seven parallel AI roles covered integration and literature screening, the chart, earlier reporting, eligibility, overlapping cohorts, conference sources and independent challenge. One worker then sought additional symptom histories and another challenged the combined findings. Same inherited model and effort, usage unavailable. No independent human review.

The [article screen](benefit/README.md) covered 246 candidates, four with very little usable text. It is a targeted search. Unindexed accounts, the [restricted corrected article](../2026-12-13-emc-pazopanib-stability/paper/README.md), conference files and unpublished clinical tables limit coverage. Missing results in these sources do not establish that investigators failed to collect them.

Run `python -B replay.py` for calculations and the saved inventory. For original-source checks, append a directory containing `<section>/raw` for each of the eight sections. See each sources.json for file keys, links and hashes. This checks selected passages, searches, graphs and arithmetic. Snapshots are excluded. We used Python 3.12 with lxml, PyMuPDF, Pillow, NumPy and Poppler. Human source review, especially of the French wording and scan dates, remains necessary before publication.
