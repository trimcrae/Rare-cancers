---
id: DOC-EMC-CCAT-DCR
title: Which drug does the 26 percent figure describe?
kind: memo
date: 2026-12-14
last_verified: 2026-12-14
status: live
audience: [external reviewers, maintainers]
scope: Response and disease control in Mochizuki et al. Tables 1 through 4.
purpose: Determine whether the summary matches the numerical tables in the C-CAT paper.
---

# Which drug does the 26% figure describe?

**Table 4 marks trabectedin for the pooled “Other sarcoma” group. The counts in Tables 1–3 put the 26% figure under eribulin.** A reader relying on the summary could take away a different drug name. [Mochizuki et al., Cancer Science 2024](https://doi.org/10.1111/cas.16050) combine many rare diagnoses here. These figures cannot tell us which drug worked for an individual with extraskeletal myxoid chondrosarcoma (EMC), whether lung tumors shrank, or how the drugs compare head to head.

The study counts the best overall response on first use of each drug. Disease control means a complete or partial response, or stable disease with at least 180 days of drug administration. The denominator is the corresponding group in that drug’s table.

| Drug | Complete + partial + long stable | Disease control | [Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC10859616/#cas16050-tbl-0004) marker |
|---|---:|---:|---|
| Trabectedin | 0 + 1 + 0 | 1/19 (5%) | 26% |
| Eribulin | 1 + 8 + 3 | 12/47 (26%) | blank |
| Pazopanib | 3 + 4 + 7 | 14/48 (29%) | 29% |

Counting every stable case would give trabectedin 6/19 (32%). Of 12 displayed disease-control markers in the histology section, 11 match their corresponding tables. Moving the 26% marker one column right would reconcile all 12. That is a candidate explanation requiring confirmation.

The legend mentions disease control ≥25% or a significantly high odds ratio. Three further cells with ≥25% remain blank after that move. They concern 1/3 with alveolar soft part sarcoma and 1/2 with rhabdomyosarcoma on trabectedin, and 1/4 with rhabdomyosarcoma on pazopanib. A minimum group size of five or six would reproduce the resulting pattern exactly. This is an inferred possibility, with no such rule in the legend. The check covers histology markers only.

## Two other reproducible differences

1. **Pazopanib, Table 3.** The non-liposarcoma row gives 182 patients, but the five outcomes sum to 181. The ordinary stable disease cell says 74. Three calculations give 75 if the printed partitions apply. Subtract the other outcomes from 182, subtract 14 liposarcoma cases from 89 ordinary stable cases, or combine 58 non-L-sarcoma and 17 leiomyosarcoma cases. Changing only that cell would leave response and disease-control percentages unchanged.
2. **Eribulin, Table 2 and Results.** The L-sarcoma group (liposarcoma or leiomyosarcoma) has 9/123 objective responses and the rest have 17/122. Complete plus partial responses therefore round to 7% and 14%. Both table and prose give 8% and 13%. The printed counts yield a two-sided Fisher exact P of .101 and an odds ratio of .49, consistent with the paper’s .1 and .5. Holding the group sizes and 26 responses fixed, the printed percentages uniquely require 10 and 16 responses (P = .221, odds ratio .59). This supports rechecking the percentages first.

Across [57 rows](counts.csv), all disease-control percentages and 55 objective response percentages reproduce using the printed denominators and rounding whole percentages up at ties. All three histology breakdowns and the L/non-L and translocation/non-translocation splits sum to their totals by outcome. The discrepancies do not require changing the pooled response counts.

## Source and correction status

The [published PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC10859616.1/PMC10859616.1.pdf) on pages 581–583 and 585 agrees on the disputed cells with [PMC HTML](https://pmc.ncbi.nlm.nih.gov/articles/PMC10859616/) and [XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC10859616.1/PMC10859616.1.xml). The rendered page 585 also places 26% under trabectedin. These are formats of the same work. Direct Wiley HTML returned HTTP 403. On 14 December 2026 [Crossmark](https://crossmark.crossref.org/dialog/?doi=10.1111/cas.16050) showed current status, [Crossref](https://api.crossref.org/works?filter=updates:10.1111/cas.16050) returned zero indexed updates and [PubMed](https://pubmed.ncbi.nlm.nih.gov/38115234/) showed no correction link. A targeted PubMed title search returned the article alone. These checks can miss unlinked notices.

**Next step.** Have a human independently compare the four pages and current journal copy, then decide whether to seek clarification on marker placement, any minimum sample size and the two numerical differences. Keep these observations separate from EMC-specific outcome counts. AI-assisted checks only.

[Plan](plan.txt) · [Source receipts and queries](sources.json). Run `python -B check.py` offline. For original-file checks append the cache directory with the successful responses named by receipt key. This option uses lxml and Poppler’s pdftotext. The numeric extract joins Tables 1–3 to Table 4 histology markers and normalizes labels. Source © 2023 Mochizuki et al., [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/).
