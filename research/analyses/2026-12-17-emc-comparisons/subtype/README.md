---
id: DOC-EMC-COMPARISONS-SUBTYPE-20261217
title: How many patients still inform the surgical margin curve?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Check prognosis and treatment denominators, test plotted survival contrasts and examine three soft tissue reports and two diagnostic comparisons.
scope: Five complete public reports and the accessible portions of a 31-case prognostic series. Human review pending.
audience: [external reviewers, maintainers]
---

# What the margin curve supports

**At ten years at most one patient with an affected surgical margin can still be under observation for local recurrence** in [Giner et al., Figure 4B](https://link.springer.com/article/10.1007/s00428-022-03453-x/figures/4). All 13 events among 14 in that group fit the steps through about 108 months. The affected-margin line then stays at about 7% recurrence-free. The free-margin line is still near **72%** at ten years and drops to about **58%** near month 180. The two final percentages have no specified time in [Table 2](https://link.springer.com/article/10.1007/s00428-022-03453-x/tables/2).

The curves support an association between involved margins and earlier local recurrence. A patient asking for a ten-year forecast should not be given 58% and 7% as risks of recurrence. The [earlier audit](../../2026-12-13-emc-trials/margins/README.md) traces that reading in two overlapping reviews. The time and risk-set check here extends the same comparison. It adds no new recurrence series.

## Testing all three graphs

We used the two group sizes and event totals in Table 2, the steps, ticks and labels of Figure 4, and the means and medians in [Table 1](https://link.springer.com/article/10.1007/s00428-022-03453-x/tables/1). The following are **possible reconstructions**. A plotted tick can hide several observations. Each graph has its own ordering. No person can be linked across panels from these data.

| Panel and outcome | Events and denominators in blue then red | Last levels from a compatible ordering | Calculated log-rank p | Printed p |
|---|---|---|---|---|
| A, local recurrence by p53 | Negative 14/23, positive 4/4 | 31.65%, 0% | 0.000332 | <0.001 |
| B, local recurrence by surgical margin | Free 4/12, affected 13/14 | 57.75%, 7.14% | 0.00413 | 0.004 |
| C, death from EMC by Ki67 | At most 5% staining 2/15, above 5% staining 6/12 | 81.25%, 44% | 0.03033 | 0.030 |

[Grouped steps](steps.csv) are one witness to compatibility. Month labels approximate the x positions. Positive counts in blue or red indicate events. Censors remove observations after events at the same time. Sizes of drops constrain tied event counts via the fraction still observed. For instance in B the free group has 12 initially, then one event, one censor, an event and censor at about 36, and an event at 48. Six remain by 120 after another censor near 72. The product (11/12) × (9/10) × (7/8) is 72.19%. A later censor and event give 57.75%. The schedules for A and B can agree on all aggregated observations except one recurrence near month 8 where the smaller margin sample omits one event. There is no evidence identifying who lacked margin information.

To check geometry, we used the [original raster](https://media.springernature.com/full/springer-static/image/art%3A10.1007%2Fs00428-022-03453-x/MediaObjects/428_2022_3453_Fig4_HTML.png). Approximate month zero and pixels per month are (112, 3.39), (1190, 3.185) and (663, 2.91) for A, B and C. Vertical scales appear in the script. The raw check tests color at the modeled level and at the middle of every drop within five pixels. It also reads B directly at columns 1568–1576 near month 120. These checks constrain steps but cannot distinguish every coincident tick. The ordinary log-rank calculation uses the hypergeometric variance at each event time including ties and a one-degree-of-freedom chi-square tail. We sought agreement with printed values. Matching them tests internal consistency. The underlying follow-up records remain unverified.

- **What does 48 months mean?** In A the 27 observed event or censor times have mean 77.22 and median 48 months, matching Table 1. Only 12 recurrences occur by 48 in this ordering. Pooled Kaplan–Meier survival first reaches or falls below half near 60 months. Avoid labeling the descriptive 48 as the Kaplan–Meier median without the full methods.
- **What does 147 months mean?** Table 1 labels this follow-up. C reproduces the observed median 147 and range 1–276. Pooled disease-specific survival remains above half. The candidate mean is 138.33 months against 137 printed. Exact censor times and coincident observations are unknown. There is no unique reconstruction or basis here for a correction to 137.
- **What does the abstract establish?** [The abstract](https://pubmed.ncbi.nlm.nih.gov/36376703/) links a combination of features to poor prognosis. The displayed comparisons are separate. Atypical tumors have fewer local events (4/9 versus 14/18) and disease deaths (1/9 versus 7/18), with more metastases proportionally (7/9 versus 11/18). None of those three p values is below .05. Of 24 comparisons, seven are nominally below .05. Only the two p53 recurrence and metastasis results are below .05/24. This is an exploratory sensitivity check. We cannot establish which tests were planned or whether a combined analysis supported the broader statement.

## Proposed corrections and limits

| Source and location | What to retain or clarify | Why it matters |
|---|---|---|
| Giner Table 1, PS radiotherapy | The label says 27. The counts say 20 no and 11 yes. Both percentages fit 31. Other outcome rows use 27. | Withhold the treated fraction until counts and eligible population are reconciled. No effect of radiation follows. |
| [Haloui, Discussion, refs 6 and 9](https://pmc.ncbi.nlm.nih.gov/articles/PMC10362653/) | The cited [Goh abstract](https://pubmed.ncbi.nlm.nih.gov/11737310/) gives S100 positivity of 50% against 20% quoted. The 82–90% five-year survival range combines plausible bounds. [Drilon](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/) gives 82% and [Meis-Kindblom](https://pubmed.ncbi.nlm.nih.gov/10366145/) gives 90%. | Marker denominators and thresholds need confirmation. Attribute survival by series. The patient's lung nodules were suspicious on X-ray. No measured lung response is shown. |
| [Nahal, Case Report, Figures 1–3 and Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC10519304/) | A fracture and tumor can coexist. Separate the intraoperative carcinoma impression from final EMC supported by NR4A3 testing. The two-year MRI is local. Chest CT is explicit at two months. | [Ref 12](https://pmc.ncbi.nlm.nih.gov/articles/PMC3371325/) concerns tissue diagnosis and lacks MRI discussion. [Ref 13](https://pubmed.ncbi.nlm.nih.gov/19411454/) is a registry study. The surveillance schedule needs an applicable guideline citation. |
| [Gunasekaran, Introduction, Case and Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC12863220/) | [Ref 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC7563993/) gives fewer than one new case per million people per year. Drilon's 80% lung figure concerns first metastatic sites. Two masses at old surgical sites do not prove surgical spread. | Preserve incidence units and the metastatic denominator. One patient had two tumors. The route and cause of spread remain unclear. |
| Gunasekaran, Introduction versus Discussion and Conclusions | Chromosome 22 changes from q12.2 to q11. [Ref 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC5011171/) also contains both. Current [NCBI Gene locations](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=8013,2130&retmode=json) are EWSR1 at 22q12.2 and NR4A3 at 9q31.1. | Older 9q22 mapping also helps interpret Nahal's 9q22.33. Preserve what was reported alongside current annotations. No inference of test failure. |
| [Pulmonary myxoid sarcoma, Discussion refs 11–12](https://pmc.ncbi.nlm.nih.gov/articles/PMC12012416/) and [forearm sarcoma, Discussion item 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC11185342/) | These tumors enter as EMC diagnostic comparisons only. EWSR1 alone is insufficient. [Yoshida](https://pubmed.ncbi.nlm.nih.gov/29327709/) reports 28/31 positive for INSM1 with a specified cutoff. Giner reports 38.7%. | Neither series supplies universal diagnostic rules. Stacchiotti supports NR4A3 but we could not trace the adjacent 90% claim there. |

## Scope, review and replay

[Claim comparisons](checks.csv) · [Coverage](coverage.csv) · [Category checks](categories.csv) · [All endpoint strata](endpoints.csv) · [Citing passages](passages.csv) · [Receipts](sources.json)

The five case papers have report-wide AI review within the EMC protocol. The last two have no original EMC patients. External textbooks, thresholds, unique patient counts behind historical reviews and uncited material remain uncertain. Review of illustrations checks correspondence to text and captions. Histology, radiology and molecular calls were not independently rediagnosed. No independent human verification or formal public correction was identified here. This audit offers no treatment recommendations. PubMed links and Crossref update checks are bounded by indexing. Citation tracking uses Europe PMC plus the indicated additional Giner records. Missing text cannot be scored as non-repetition.

Giner remains partial despite both tables, Figures 1–4 and [both supplemental slides](https://static-content.springer.com/esm/art%3A10.1007%2Fs00428-022-03453-x/MediaObjects/428_2022_3453_MOESM1_ESM.pptx). The [Madrid record](https://hdl.handle.net/20.500.12530/111483) still links a PDF about [GLI1](https://pmc.ncbi.nlm.nih.gov/articles/PMC7225037/), already documented in the earlier audit. OpenAIRE metadata for the three other targeted cohorts supplied no usable new full methods here. Public tables cannot establish shared patients between cohorts.

Run `python -B check.py` in this directory. With original downloads named by receipt key, `python -B check.py /path/to/raw` also checks file hashes, XML structures, references, tables, figures, supplement, gene coordinates against [GRCh38 cytobands](https://hgdownload.soe.ucsc.edu/goldenPath/hg38/database/cytoBand.txt.gz), and selected passages. This requires lxml, Pillow and pdftotext. A successful HTTP response for the interactive Gene pages returned a challenge. The gene checks use the separate NCBI summary data.

**Next verification.** A human reviewer should compare Table 1's radiotherapy row with the full analysis set and read Figure 4B against the original margin definitions, counts at risk and time origin. Obtain the Goh full marker table before turning an abstract-level conflict into a new numerical recommendation.
