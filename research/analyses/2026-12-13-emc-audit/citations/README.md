---
id: DOC-EMC-CITATION-DENOMINATORS
title: Which numbers can be reused from a recent EMC treatment review?
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Trace treatment outcome numbers to their cited studies before reuse.
scope: Treatment-linked disease control and survival in Wąż et al., with related margin and trabectedin claims from two reviews.
audience: [maintainers, external reviewers]
---

# Which numbers can be reused from a recent EMC treatment review?

**The two surgical-margin percentages need clarification.** On page 5, [Wąż et al.](https://journals.viamedica.pl/oncology_in_clinical_practice/article/download/108816/86091) describe local recurrence in 58% with involved margins versus 7% with free margins. The cited [Giner Table 2](https://link.springer.com/article/10.1007/s00428-022-03453-x/tables/2) assigns those percentages to the opposite groups and measures remaining **free of local recurrence**.

| Surgical margin | Number | Events | Local recurrence-free survival |
|---|---:|---:|---:|
| Free | 12 | 4 | 58% |
| Affected | 14 | 13 | 7% |

The direction of the clinical message survives. Outcomes were worse when tumor reached the surgical margin. The percentages as quoted cannot support estimates of recurrence risk. The source table gives no time point for this column. Neither dividing events by patients nor subtracting these percentages from 100 supplies a verified risk at a specified year. Ask whether a separate analysis supports the wording. The full Giner article was unavailable, but the publisher provides the [group sizes](https://link.springer.com/article/10.1007/s00428-022-03453-x/tables/1) and comparison table directly.

[Remiszewski et al., 2025, p. 10](https://doi.org/10.1007/s00432-025-06316-5) report the same 58% versus 7% comparison and cite Giner. The reviews share several authors and the same underlying study. This is one discrepancy in two publications. The wording alone cannot establish how it arose.

Both reviews also attribute 41.6% recurrence to microscopic involvement of a surgical margin (R1). The [Gusho abstract](https://pubmed.ncbi.nlm.nih.gov/35962783/) gives 41.6% for relapse across the whole cohort. A separate R1 estimate in the full report remains possible. In contrast, the three margin-specific proportions that Remiszewski and colleagues attribute to [Drilon](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/) agree with the original counts.

Two useful counterexamples in Wąż are the weighted comparison of cancer-specific survival with radiation [55] and the Italian chemotherapy numbers [11]. Both reproduce the cited figures. The earlier concern about the Italian paper's own survival curve is a separate question.

## Why the trabectedin figures need their denominators

Wąż says the 12.5-month median time without progression came from a small study. [Morioka et al., Table 2](https://link.springer.com/article/10.1186/s12885-016-2511-y/tables/2) shows two EMC and three mesenchymal chondrosarcoma patients in the treatment group. All three supportive-care controls had mesenchymal chondrosarcoma. Both EMC cases had stable disease. The single partial response was in the other cancer. This denominator issue was already documented in the repository.

[Stacchiotti et al., 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7563993/) correctly describe prolonged stability in one EMC patient but call this phase II study phase III. [Remiszewski et al., 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12504171/) identify the mixed population and report that overall survival was “significantly shorter” with supportive care. The median difference is large. I found no subgroup test of overall survival in [Morioka](https://link.springer.com/article/10.1186/s12885-016-2511-y). The [parent trial](https://pubmed.ncbi.nlm.nih.gov/25795406/) reports a significant **progression-free** survival comparison across 73 people with multiple sarcomas.

An illustrative check of all eight overall survival observations treats both asterisks in that column as censored. Kaplan–Meier medians are 26.4 versus 6.4 months. The ordinary two-sided log-rank test gives p = .138. Eight of 56 possible unrestricted group assignments give at least as large a statistic. This exercise ignores allocation strata. Neither calculation demonstrates a treatment effect in EMC or rules one out. The wording could refer simply to the size of the observed difference.

## Scope and replay

[Claims](claims.csv) covers 15 groups of treatment-linked numerical outcomes on pp. 2 and 5 of the 2026 case series and review, including general sarcoma comparisons. It excludes the authors’ own cases, background prognosis without a treatment contrast, dosing and toxicity. Four additional checks concern the same Morioka study in two reviews. A follow-up on 13 December 2026 added three checks covering all numerical surgical-margin comparisons in the Remiszewski paragraph, after the matching wording was noticed. Of 22 claim groups, seven match, six need qualification, six remain unresolved and three are discordant. Two of the three discordant rows describe the same Giner discrepancy. These checks cannot estimate how common errors are.

A match means the cited numbers agree. A qualification preserves an important difference in scope. Discordance requires conflicting source information. Unresolved rows retain unavailable evidence. Full texts for [9], [13], [15] and [17] were unavailable through the checked publisher or open-access routes. The pazopanib correction record has no abstract. No manuscript-level completeness claim follows.

[Receipts](sources.json) identify the exact retrievals on 13 December 2026. Crossref returned no indexed updates for Giner and the 2020 and 2025 reviews. Update lookups for Wąż and Morioka were rate-limited. Check publisher records again before external use. Run `python check.py` for the numerical example and source links. Run `python check.py --tables` to check the two publisher tables online, including group labels and censor marks. To check raw hashes too, pass a directory containing the downloaded responses named by receipt key. Live page hashes can change. The comparisons are manual and require independent reading before publication.
