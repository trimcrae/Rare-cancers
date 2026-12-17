---
id: DOC-EMC-TREATMENT-PADUA-20261217
title: How many people had disease control after second-line treatment?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Reconcile response denominators, survival figures, surgical and prognostic claims in a two-center EMC cohort.
scope: Chiusole et al. 2020, its displays, references and linked public records.
audience: [external reviewers, maintainers]
---

# How many people had disease control after second-line treatment?

**The paper describes five cases of stable disease among 14 people starting second-line therapy. Its pooled figure of 46.1% cannot be reconstructed from the reported treatment groups.** One patient's assessment remains unclear. A single corrected rate would require the response records. This is a reporting discrepancy, with no basis here to recommend or withhold a drug.

[Chiusole et al.](https://doi.org/10.3389/fonc.2020.00828) reviewed 59 people with extraskeletal myxoid chondrosarcoma (EMC) treated at Padova and Villejuif from 1980 through 2018. The database was maintained prospectively. This analysis was retrospective. The [public report](https://pmc.ncbi.nlm.nih.gov/articles/PMC7308468/) gives a November 2019 outcome cutoff. The following comparisons cover the article as published. Independent human verification is pending.

## Two lines of treatment

Compare [Treatment Description, p. 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC7308468.1/PMC7308468.1.pdf#page=3) with [Table 3, p. 4](https://pmc-oa-opendata.s3.amazonaws.com/PMC7308468.1/PMC7308468.1.pdf#page=4). Methods limits RECIST assessment to measurable metastatic disease. Disease control can include tumors that stayed stable. The report gives no required duration of stability, organ-specific response, serial pretreatment sizes or treatment-specific toxicity counts.

| Treatment | Started | Components reported | Reconciliation |
|---|---:|---|---|
| First anthracycline | 11 | One partial response and five stable among ten evaluable | 6/10 = 60% control, 1/10 partial response |
| First oral cyclophosphamide | 4 | One stable | 1/4 = 25% |
| First other | 5 | Two stable, two progressed | 2/4 = 50% if four evaluable |
| Second anthracycline | 3 | Three progressed | 0/3 |
| Second trabectedin | 3 | Two stable, third outcome unspecified | 2/3 fits truncated 66% |
| Second other | 7 | Two stable, remainder progressed | 2/7 fits truncated 28.5% |
| Second pazopanib | 1 | One stable | 1/1 |

The first-line 50% works as **nine of 18** on the reconstructed assessable denominator. The abstract's wording could be read as ten of 20. The second-line denominator is harder. Five controls give 35.7% of 14 starters or 38.5% of 13 if the third trabectedin outcome is unavailable. Even six of 14 would give 42.9%. No fraction with denominator up to 14 rounds conventionally to 46.1%. Only 6/13 truncates there. Counting the one unexplained case as controlled would also require a separate exclusion and contradict the displayed regimen breakdown. The prose, table and abstract share one unresolved aggregate.

A separate claim concerns **eight treatment breaks**. A mean of 22.8 months is feasible with the reported 2–41 range. Two were still under observation. The article supplies no comparable group, harm count during breaks or selection rule to establish safety. Similarly, the palliative chemotherapy association with shorter survival could reflect more severe illness among those treated. Table 4 gives a hazard ratio of 3.856 for any such therapy versus none. Its 95% interval spans 1.349 to 11.020. Neither a drug-specific causal effect nor equivalence follows.

## Lung disease and survival

Table 1 lists lung involvement in 23 of 26 and other sites in 14. The same page gives 22 and 12 in the text. Both give four with bone disease. People can have multiple sites, but this alone cannot explain different counts for the lung. The assessment date and definition of other sites may differ.

[Figure 4, p. 5](https://pmc-oa-opendata.s3.amazonaws.com/PMC7308468.1/PMC7308468.1.pdf#page=5) separates **lung only, lung plus other sites, and extrapulmonary only**. Its lung curve is near 70% survival at ten years. This tells us neither how many lung nodules a patient had nor how those nodules responded. The abstract and conclusion use “solitary” where the figure and discussion support location alone. The global comparison gives P = .137. The significant mixed and other rows of Table 4 compare each with **no metastases**. The table is expressly univariate. The claimed independently favorable result in adjusted analysis lacks displayed adjusted estimates and a documented model.

### What can be recovered from the image?

These are sensitivity tests of a published plot. They do not recover the participants' event times. Starting from survival 1, for each step multiply by (at risk − deaths) / at risk. Permit censoring between steps and search all integer risk sets allowing one tied jump per visible drop.

| Figure 4 group | Approximate years of drops | Approximate survival after drops | First risk set under stated assumptions |
|---|---|---|---:|
| Lung | 1, 2 | .80, .70 | 10 |
| Mixed | 2, 4, 6, 11, 15 | .833, .648, .370, .247, 0 | 12 |
| Other | 1, 3, 7, 8 | .75, .50, .25, 0 | 4 |

With at most 26 in total and a tolerance of one percentage point, only that first-risk-set triple fits. This favors **22** with lung involvement under those assumptions. A possible censor mark at the origin would require extra people, a different fit or another interpretation of the mark. Allowing 1.5 points admits 10, 11 and four as well. Hidden steps and differing analysis sets are further alternatives. Keep both printed counts visible. A plateau at .50 from years three to seven in the other group allows a midpoint near the reported 62 months.

**A possible discrepancy in the global P value did not survive testing.** An illustrative fit has two then one lung deaths and seven censors across years 6, 12, 14 and 20. Mixed has two, two, three, one and one deaths with single censors at 2, 6 and 13. Other has four single deaths. Using at least one censor at each of those marked years and deaths before tied censors gives 20 allocations. Treating the displayed years as exact yields ordinary three-group log-rank P values of .042–.104. Varying the order within years 1, 2 and 6 while preserving each group's annual survival gives 3,780 scenarios, including values rounding to .137. The visible curves alone cannot refute that test. The scenarios are hypothetical and the range carries no probability interpretation.

Figure 3 also merits a check. The first central-site plateau is near .929. One death among 14 fits, and the early sequence admits 14, 13, 10 and eight at risk losing one, three, one and two respectively. A 13-person start from Table 1's nonlimb total yields at most .923 after one death. The first-step difference exceeds half a percentage point but falls inside a one-point tolerance. Verify grouping and four sites said to be unavailable despite 59 assignments. Figures 1–2 broadly support the reported margin trend and sex comparison. The survival origins in Methods include diagnosis, first metastases and chemotherapy start. Missing risk tables, four unavailable records and unclear analysis membership limit exact checks.

## Linked evidence and scope

- Preserve [the five surgical checks](../../2026-12-17-emc-local/record/checks.csv) record-10 through 14, including four metastases among 26 R0 resections, about 15.4% against 15.2% in Table 2. Two local recurrences are a different endpoint. Keep [courses-19](../../2026-12-16-emc-combination/courses/checks.csv), [death-34](../../2026-12-16-emc-survival/death/checks.csv) and [downstream-02](../../2026-12-16-emc-systematic/downstream/checks.csv) separate from the new comparisons.
- The [pazopanib trial abstract](https://pubmed.ncbi.nlm.nih.gov/31331701/) records **26 starters, 23 meeting modified analysis criteria, 22 evaluable for response**. Chiusole calls 23 enrolled and 22 eligible. The four objective responses among 22 agree. [Supplementary Figure 1A](../../2026-12-13-emc-pazopanib-stability/README.md) also supports 16 stable cases (73% of 22). The [earlier appendix check](../../2026-12-13-emc-pazopanib-stability/overall/README.md) supports about 19 months for median progression-free survival. The exact [correction](https://pubmed.ncbi.nlm.nih.gov/31579002/) wording remains unresolved. The report of one death before analysis is a separate question from treatment safety.
- The 1980–2018 span overlaps the Italian treatment series and the 2014–17 French, Italian and Spanish trial period. Shared referral networks, drug names or affiliations cannot identify repeated patients. Do not add people across these series. Other same-author brain metastasis reports returned by the PubMed search gave no clear link to these cases. The 2016 conference lead is retained for comparison if text becomes available.
- [References 1–24](references.csv) give the evidence level for each comparison. The [ref 11 notice](https://pubmed.ncbi.nlm.nih.gov/34216030/) and [ref 16 panel correction](https://pmc.ncbi.nlm.nih.gov/articles/PMC6683855/) concern separate publications. [Forward use](../reuse/README.md) is a separate pass.
- Journal HTML and PDF, PMC XML and [object inventory](https://pmc-oa-opendata.s3.amazonaws.com/?list-type=2&prefix=PMC7308468.1/), Europe PMC, [PubMed](https://pubmed.ncbi.nlm.nih.gov/32612944/) linked records and Crossref update and bibliographic queries yielded no separate supplement or linked correction to Chiusole. The availability declaration alone supplies no individual response roster. Search limits and failed routes remain in [source receipts](sources.json).

## Replay and next check

[Coverage](coverage.csv) and [claim comparisons](checks.csv) include agreements and unresolved results. Run `python -B check.py` here for arithmetic, [table transcription](tables.csv), log-Wald rounding checks on all eight Table 4 estimates and curve sensitivity. Add the local receipt-keyed download directory as the sole argument for SHA-256, XML, PDF, trial abstract and selected image checks with lxml, pdftotext, NumPy and Pillow. Colored plateau estimates use a local color-weighted line center between ticks outside the legend. Other-only steps and censor marks were read visually. No human read is implied.

An independent reviewer should recount p. 3 and Table 3 before seeing our reconstruction, then compare Figure 4's grouping and Table 4's comparator. Any newly public line-specific response roster, site-specific numbers at risk, correction or adjusted model should trigger rechecking.
