---
id: DOC-EMC-TWO-NINETIES-20261216
title: Could the two reports of 91% include some of the same people?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Distinguish published outcome categories and test the effect of possible repeated enrollment.
scope: GEIS-32 pazopanib and GEIS-52 sunitinib plus nivolumab expansion in EMC.
audience: [external reviewers, maintainers]
---

# Two 91% figures, two different sets of observations

**Both percentages fit 20 of 22 after including stable disease.** They concern different trials and give different breakdowns. Neither number tells us how many lung tumors shrank or how many people remained free of progression for six months.

| Reported in a review | Primary evidence | How the number can arise |
|---|---|---|
| [Disease control rate (DCR) 91%, Table 4, Stacchiotti 2019 row](https://pmc.ncbi.nlm.nih.gov/articles/PMC12955024/#Tab4) | [Pazopanib trial](https://pubmed.ncbi.nlm.nih.gov/31331701/), [appendix Figure 1A, printed p. 5](https://ars.els-cdn.com/content/image/1-s2.0-S1470204519303195-mmc1.pdf#page=6) | Four partial responses plus 16 stable cases. Two refractory. The review lists sample size 26. The trial had 26 starters, 23 eligible for the modified analysis and 22 evaluable for response. No whole number out of 26 rounds to 91%. |
| [Clinical benefit rate (CBR) 91%, Szkandera p. 213, reference 30](https://link.springer.com/content/pdf/10.1007/s12254-026-01116-0.pdf) | [Sunitinib plus nivolumab, ASCO 2025 abstract 11513, Results](https://doi.org/10.1200/JCO.2025.43.16_suppl.11513) | Two partial responses plus 18 stable cases. Two progressions. The 22 classifications are reported alongside 24 accrued and 23 evaluable for the main outcome. |

This arithmetic reproduces the percentages without imposing a minimum duration of stable disease. It cannot confirm how either review calculated its figure. Each review reuses a trial. Neither adds another cohort.

## Could those 22-person groups overlap?

The later abstract mentions pazopanib in the **background** as an earlier trial conducted by the groups. Results report prior antiangiogenic therapy for six of 23, without naming the drugs. Pazopanib is one such drug. Every starter of the earlier trial received it. Accrual closed in January 2017, before the expansion opened in May 2020. [Earlier site checks](../../2026-12-16-emc-sequence/pazosequence/README.md) document five exact institution names shared between the earlier recruitment table and the later study's registry. The expansion reports nine recruiting centers across Spain, Italy and the UK. The [13 registry locations](https://clinicaltrials.gov/study/NCT03277924) span multiple diagnoses. None of these matches identifies an individual.

Assume accurate treatment histories and one entry per person within each trial. Among the two groups of 23, **zero to six** could overlap. There is no evidence that any particular prior exposure was pazopanib from GEIS-32.

- If all 22 later classifications belong to the 23 evaluable participants, the 44 classifications represent between 38 and 44 people. The 40 partial response or stable disease entries represent between 34 and 40 people.
- If that nesting is unconfirmed, allow a seventh match involving the remaining enrollee. The lower bounds fall to 37 and 33 respectively. At most two people could have partial responses in both trials, because the later group has only two such responses.

These are possible counts under the stated assumptions. Never divide the bounds to estimate a pooled rate. The [original mixed cohort](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/) also contains four EMC cases. Its [supplement, p. 9](https://pmc-oa-opendata.s3.amazonaws.com/PMC7674086.1/jitc-2020-001561supp001.pdf#page=9) gives 11 prior antiangiogenic exposures across 52 without linking those cases to GEIS-32. Exclude this cohort from the expansion counts.

## Remaining lead from the previous search

The one unavailable item in the [116-candidate screen](../../2026-12-16-emc-sequence/pazosequence/screen.csv) was accessible through [Kelly et al., PMC HTML, Table 1 and footnote b](https://pmc.ncbi.nlm.nih.gov/articles/PMC6990941/). This separate trial lists EMC among seven diagnoses in seven “Other” cases and nine prior pazopanib exposures among all 20. The table cannot assign a drug history to the EMC case. The article text gives neither GEIS study identifier. See the [earlier outcome and expansion check](../../2026-12-13-emc-validation/supplements/README.md). Additional supplements and nonindexed records could still matter.

[Plan](plan.txt) · [Public sources and hashes](sources.json). Run `python -B check.py` to enumerate possible shared classifications. Supply the snapshot directory for text and hash checks using Poppler and lxml. AI checks await human review. Reopen on a linked prior-trial history or a disposition table relating the 22 classification records to the 23 evaluable participants.
