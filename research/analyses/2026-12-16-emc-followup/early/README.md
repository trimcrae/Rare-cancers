---
id: DOC-EMC-PAZ-EARLY-DENOMINATORS-20261216
title: What was known when pazopanib was cited for trial planning?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Separate the preliminary clinical benefit percentage from later survival estimates.
scope: GEIS-32 EMC conference report, follow-up and GEIS-52 design citation.
audience: [external reviewers, maintainers]
---

# The 2017 abstract cannot supply a six-month count

[GEIS-52 version 8, pp. 64 and 88](https://euclinicaltrials.eu/ctis-public-api/documents/2024-514776-40-00/081464dc-a989-47db-8751-8540302b10c4/download) cites the [2017 preliminary report, reference 39](https://doi.org/10.1200/JCO.2017.35.15_suppl.11062). The historical median of 13 months matches that account. The later survival curve crosses half near 19 months. These are separate analyses of one study. The protocol gives no formula converting either median to a six-month count.

The early report counts 24 entrants through November 2016, 20 evaluable for response, one early death and three too early to assess. There was one partial response, 17 stable cases and two progressions. The printed 75% beside 17 disagrees with 17/20 or 85%. Twelve remained on treatment and 12 stopped. Neither set of counts describes six-month status.

**Clinical benefit was reported as 65%.** If a simple fraction was rounded to a whole percentage, only 11/17, 13/20 or 15/23 work with up to 24 people. Of these, 20 is the stated response denominator. The calculation behind 65% is missing. The abstract combines response and prolonged stability. It omits the [registry's symptom criterion](../criteria/README.md). Even if 13/20 were correct, that would not establish how many improved symptomatically or were alive without progression at six months.

## How fragile was the early 18-month estimate?

The preliminary report gives **29% progression-free at 18 months**, with median follow-up of 13 months. The [later report](https://europepmc.org/article/MED/31331701) includes 26 starters through January 2017, 23 in the modified analysis and 22 evaluable for response. Median follow-up reached 27 months. In the [appendix, Figure 1](https://ars.els-cdn.com/content/image/1-s2.0-S1470204519303195-mmc1.pdf#page=6), the [previously checked curve steps](../../2026-12-13-emc-pazopanib-stability/overall/README.md) imply 12/22 or 54.5% in panels A and B and 12/23 or 52.2% in C at 18 months. Ten or eleven events precede the first censoring. Three censorings then occur before the next event near month 19. The numerator 12 is the level before censoring, not the number still followed at 18 months.

Assume ordinary Kaplan–Meier, a shared time origin, no late entry, the same early entrants retained in the later group and no earlier progression or death reversed. If 29% was rounded to a whole percentage, the following bounds apply.

| Assumed early population | Later population | Most early events through month 18 | Most still followed without an event at 18 months | Fewest censored by then |
|---|---|---:|---:|---:|
| 20 | 22 assessed | 10 | 4 | 6 |
| 21 | 23 in panel C | 11 | 4 | 6 |
| 24 | 26 starters, allow all three outside panel C an event | 14 | 5 | 5 |

The early analysis population is unknown. In the second scenario 21 allows the 20 assessed and one early death. With E events and R still followed, moving all censorings before the events minimizes the estimate at R/(R+E). Even five people left and 11 events would yield at least 31.25%. To round to 29%, at most four could remain, requiring at least six censorings out of 21. The script includes artificial orders matching this percentage alone. These bounds need not apply if the 29% was a raw fraction, if event timing changed, or if populations differed. They do not recover trial histories or explain why the estimate changed.

## Coverage and next step

[OpenAlex citations of the preliminary report](https://api.openalex.org/works?filter=cites:W2891929362&per_page=200) returned three records. The [meeting review, ref. 8](https://pmc.ncbi.nlm.nih.gov/articles/PMC5568712/) gives 5% response. A [separate lung case, ref. 11](https://pmc.ncbi.nlm.nih.gov/articles/PMC6280406/) repeats the early survival numbers. The [axitinib study](https://europepmc.org/article/MED/30528807) reports a different diagnosis. None supplied new GEIS-32 follow-up in the material reviewed. The targeted citation search supplements the [earlier search for interim reports](../../2026-12-13-emc-pazopanib-stability/protocol/README.md). Public coverage remains incomplete. Seek the original 2017 curve and risk table, denominator and clinical benefit criteria before carrying this result into a historical comparison.

[Plan](plan.txt) · [Source receipts](sources.json). Run `python -B check.py` for arithmetic and append a snapshot directory for hashes and selected text checks using Poppler. The linked curve analysis provides the figure checks. AI review awaits human verification.
