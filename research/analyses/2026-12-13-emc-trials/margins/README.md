---
id: DOC-EMC-MARGINS-AUDIT-20261213
title: What do the two surgical-margin percentages measure?
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Check a repeated local recurrence comparison against the original graph, table, supplement and citing literature.
scope: The 58% and 7% attributed to Giner et al. in two reviews of extraskeletal myxoid chondrosarcoma.
audience: [maintainers, external reviewers]
---

# What do the two surgical-margin percentages measure?

**The evidence supports one private clarification covering both reviews.** [Wąż et al., p. 5](https://journals.viamedica.pl/oncology_in_clinical_practice/article/download/108816/86091#page=5) and [Remiszewski et al., p. 10](https://doi.org/10.1007/s00432-025-06316-5) describe local recurrence in 58% with involved margins versus 7% with free margins. A free margin means the tissue edge examined after surgery was clear of tumor. The direction of the message survives. The quoted percentages should be set aside as estimates of recurrence risk until clarified.

[Private draft](clarification.md) · [Contact options and timing](route.md) · [Earlier comparison](../../2026-12-13-emc-audit/citations/README.md)

## The original graph agrees with the original table

[Giner Table 1](https://link.springer.com/article/10.1007/s00428-022-03453-x/tables/1) lists margin information for 26 of 31 cases. [Table 2](https://link.springer.com/article/10.1007/s00428-022-03453-x/tables/2) labels the percentages **local recurrence-free survival**. [Figure 4B](https://link.springer.com/article/10.1007/s00428-022-03453-x/figures/4) shows the labeled curves. Both sources give p = .004.

| Margin | Cases | Events | Table 2, remaining free of recurrence | Last flat section in Figure 4B |
|---|---:|---:|---:|---:|
| Free | 12 | 4 | 58% | About 58% |
| Affected | 14 | 13 | 7% | About 7–8% |

The figure and table describe the same cases. The graph supports the labels and the approximate values. The table gives no time point for the percentages. The tails extend well beyond ten years and the graph lacks counts at risk. Avoid assigning a year to these numbers or using them as individual forecasts.

**Could a different follow-up time explain 7% recurrence with free margins?** In an ordinary unweighted Kaplan–Meier analysis of the 12 free-margin cases, estimated recurrence risk starts at zero. At the first recurrence it rises by at least 1/12, or 8.33%. If anyone had already left observation, the rise would be larger. The estimate cannot subsequently decline. At no time can one minus this curve round to 7%. The event counts also give different crude proportions. A different population, estimator, outcome definition or separate analysis would need its own source.

The two reviews share several authors, including the corresponding author. Their agreement supplies no additional cohort. The documents do not establish how the wording arose. A sufficient clarification could simply say that affected margins were associated with worse local recurrence-free survival, without converting the figures to risks.

## What else was checked

- **Original report.** The [publisher](https://link.springer.com/article/10.1007/s00428-022-03453-x) returned a subscription preview for the main text. The public tables, figures and linked supplement were accessible. Figures 1–3 concern pathology. Both slides in the sole supplement describe immunohistochemistry. No separate margin analysis surfaced there. The original full text is still a material gap.
- **Repository check.** OpenAIRE led to [a matching Madrid catalog record](https://hdl.handle.net/20.500.12530/111483). Its linked PDF identifies itself as [Xu et al. on GLI1](https://pmc.ncbi.nlm.nih.gov/articles/PMC7225037/), an unrelated paper. Three further Spanish institutional records yielded bibliographic or abstract information. OpenAlex and Semantic Scholar supplied no open full-text link for Giner. DataCite and BioStudies DOI searches yielded no matching deposit.
- **Follow-up literature.** Across OpenAlex, Europe PMC, PubMed, OpenCitations and Semantic Scholar, [13 distinct citing papers](citations.csv) surfaced. Two repeat the comparison. I found no repeat in six other searchable full texts. For five, the full body was unavailable. Abstracts, reference lists and any available excerpts cannot exclude a repeat. The Japanese registry study [cites Giner for the direction](https://pmc.ncbi.nlm.nih.gov/articles/PMC12398172/) and studies surgical margins in another series. It cannot resolve these labels.
- **Other wording and corrections.** Europe PMC searches pairing the disease name with “58 versus 7” or with both “involved margins” and “free margins” returned Remiszewski alone. They miss the known Wąż example. Broader keyword screens were incomplete, including blocked and timed-out full-text requests. Crossref returned no linked updates for the three articles. I found no relevant correction on the journal pages or in PubMed and Europe PMC records. This does not exclude unindexed corrections or alternative analyses.

## Recheck

[Source receipts](sources.json) preserve requests, timestamps, hashes for retrieved bytes and access failures, including reuse of verified sources from the earlier audit. Key names in the citation table refer to this file. The Madrid PDF was excluded after checking its title page. No article text or figures are bundled.

Run `python check.py` for the arithmetic and citation counts. Run `python check.py --online` with Pillow to verify the live table and graph, or pass a local directory of responses named by receipt key to verify all saved hashes, citation memberships and Crossref counts as well. The figure check samples each colored line at x = 1790 in the 2031 × 1353 publisher image, with the 1 and 0 axis labels near pixel rows 99 and 545. The tolerance is one percentage point. No patient-level observations were reconstructed. The article and citation readings still require human review before sending.
