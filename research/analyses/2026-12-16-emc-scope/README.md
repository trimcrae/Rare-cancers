---
id: DOC-EMC-GEIS-SCOPE-20261216
title: What did the six-month EMC result measure?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Decide whether a discrepancy in a conference abstract warrants an error claim and whether enrollment data resolve it.
scope: GEIS-52, its original and expansion cohorts, public information for participants and registry dates.
audience: [external reviewers, maintainers]
---

# What did the six-month EMC result measure?

**Keep both figures and seek the calculation behind them.** A sunitinib plus nivolumab trial reported 16 of 23 people with extraskeletal myxoid chondrosarcoma (EMC) free of progression at six months. That is 69.6%. The investigators also reported 77%. A full paper from another group in the same trial shows how accounting for incomplete follow-up can produce a higher percentage than simple division. This makes a reporting error less certain. It does not confirm how the EMC investigators calculated their estimate.

## What patients can take from the report

The [EMC conference abstract](paired/README.md) describes 24 people who joined, 23 evaluable for the main outcome and 22 with a reported tumor response category. The 22 comprised two partial responses, 18 with stable disease and two with progression. The six-month percentage describes the chance of being alive without recorded progression under the study's analysis. **It cannot tell a patient the chance that a lung metastasis will shrink.** No new lung-specific endpoint, comparable pretreatment growth measurements or controlled treatment comparison emerged here.

## What changed

| Check | Evidence and decision |
|---|---|
| [A graph from the same trial](paired/README.md) | The clear cell sarcoma paper gives 11 people and 50.1%. Its graph shows 23 at the start and 11 at six months. One early end to follow-up can explain the difference. The plotted curve supports that explanation. These patients had a different cancer. |
| [Could the EMC confidence interval rule this out?](limits/README.md) | Two synthetic examples reproduce the reported 77%, 16 still observed and a median of 13.2 months with limits of 5.7 and 20.7. They show that the results can coexist under a plausible method. The method, actual early events and reason for incomplete assessments remain unknown. If everyone had complete six-month tumor status under one definition, this explanation would fail. |
| [Which participants did the US record count?](master/README.md) | The [original study](initial/README.md), [other expansion groups](arms/README.md), EMC and [two chemotherapy groups](chemo/README.md) yield 222 reported entries against 197 in the registry. The populations and dates cannot be aligned. No estimate of missing people follows. |
| [When did follow-up end?](uk/README.md) | The UK listing does not resolve July 2024 accrual. Two other cohorts report people still on treatment in 2025. The [revised protocol](sponsor/README.md) estimates completion in June 2026. Do not use the US June 2024 date as the EMC cutoff. |
| [Did prior treatment or growth determine eligibility?](master/README.md#patient-information-differs-on-prior-therapy) | Italian patient information conflicts with the written permission for prior antiangiogenic drugs. The [shared criteria](arms/README.md) also allow exceptions to recent progression. We cannot determine which rules applied to individual patients. Avoid concluding that the combination works better as first treatment or that everyone had documented growth before starting. |

## Research decision and handoff

Keep this out of the [separate 2013 chemotherapy question](../2026-12-13-emc-response/README.md). Leave the clinical corrections and evidence-retrieval manuscripts unchanged. Deprioritize a correction based on 16/23 versus 77% alone. Shelve an efficacy or treatment-order paper based on these reports. Public evidence coverage remains incomplete. Specific gaps include the complete EMC report and survival table, intergroup enrollment reconciliation, site-specific prior treatment, three conference presentations and independent human verification.

**Next discriminating evidence.** Prioritize a GEIS-52 final report, EMC conference figure or posted results table with 23 starting observations, six-month status and dates. Check for everyone who started, including how the planned 22 relate to the observed groups. Record the time origin, last evaluable scans, progressions, deaths, censorings, assessment windows and number still observed. If the figure shows 16 at risk under the [prior assumptions](../2026-12-16-emc-context/landmark/README.md), test for five events and two censorings. Do not assume that split. A dated sponsor flow by group could separately reconcile 197. Reopen the UK search only for a new source or record revision. The prior [cabozantinib safety check](../2026-12-16-emc-context/core/README.md) still needs human source comparison.

## Verification

From c5d22c8e01 on 16 December 2026 and the [previous handoff](../2026-12-16-emc-context/README.md). [Original plan](plan.txt) and [exploratory extension](paired/plan.txt). Seven AI roles covered integration and international records, UK evidence, sponsor documents, original trial, disease expansions, chemotherapy arms and the statistical challenge. Two workers separately challenged the enrollment arithmetic and graph interpretation. The same inherited model and effort were used, with usage unavailable. These checks do not constitute independent human review.

Run `python -B replay.py` in this directory for the eight checks. For source comparisons, append a cache directory containing each section's `<section>/raw` files named by the keys documented in its sources.json. Local source copies are excluded. Source checks include selected text, hashes, pixel measurements, OCR and numerical cross-checks. Visual labels and translated passages still need review. We used Python 3.12 with SciPy, PyMuPDF, lxml, Pillow, Poppler and English Tesseract. Section notes identify inaccessible and secondary evidence.
