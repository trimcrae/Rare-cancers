---
id: DOC-EMC-MIE-MIXED-LUNG
title: Which results in three mixed sarcoma reports are robust?
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Check lesion counts, prior treatment comparisons and model summaries.
scope: Exploratory consistency checks within three studies, with no new patient data.
audience: [external reviewers, maintainers]
---

# Which results in three mixed sarcoma reports are robust?

These studies include several sarcoma types. No specific estimate here can be assigned to extraskeletal myxoid chondrosarcoma (EMC). They illustrate why a seemingly relevant number may be a poor benchmark. Use the [source versions](sources.json), [inputs](estimates.csv) and [code](replay.py) together.

## Do larger lung tumors more often progress at the treated site?

The [2026 study, Methods and Results, pp. 641–645](https://pmc.ncbi.nlm.nih.gov/articles/PMC13017976/) tracked tumor growth at the edge of the area treated with radiofrequency ablation (RFA). The definition requires imaging at least six months later. The analyzed group had scans for **more than** six months. There is no common final assessment date. The 11% headline concerns **30 of 266 followed tumors**. A person may have had several tumors treated, several treatment sessions, new tumors elsewhere or all three.

**For the tumors assessed, the size pattern survives a narrow count check.** The Results compare 10 of 28 tumors at least 2 cm across with 20 of 235 below 2 cm. The two groups cover 263 tumors but account for all 30 progressions. The Discussion switches to patients and uses greater than 2 cm. The text cannot establish whether lesions exactly 2 cm account for any difference. Even the stated 8% in the smaller group depends on rounding or the denominator, since 20/235 is 8.51%.

If both groups are disjoint subsets of the same 266 and all events were counted correctly, the other three tumors had no recorded local progression. Every allocation of those three gives the following results.

| Added to larger / smaller | Larger tumors | Smaller tumors | Ratio of observed proportions |
|---|---:|---:|---:|
| 0 / 3 | 10/28 | 20/238 | 4.25 |
| 1 / 2 | 10/29 | 20/237 | 4.09 |
| 2 / 1 | 10/30 | 20/236 | 3.93 |
| 3 / 0 | 10/31 | 20/235 | 3.79 |

The paper gives P = 0.0002 for the size split. With the printed counts, the ordinary Pearson, continuity-corrected Pearson and two-sided Fisher calculations give approximately 0.000019, 0.000073 and 0.000271. None rounds to the printed value at four decimal places. Different hypothetical allocations can produce that rounded value with different tests. For example, 20/238 in the small group works with Fisher's test, while 20/236 works with the continuity correction. Do not infer the missing counts or testing method. These are arithmetic diagnostics only. None of those simple tests accounts for multiple lesions in a person.

**For all treated tumors, the direction is uncertain.** The same Results paragraph gives both 324 treated tumors and 342 as the pool for follow-up. Only 342 yields the printed 78% when 266 is divided by the stated total. Neither figure can be certified by that match. Under each candidate total, treat the short or unavailable follow-up as completely unknown.

| Candidate total | Outcomes beyond the 266 | Fraction with progression if none to all of those progressed |
|---:|---:|---:|
| 324 | 58 | 9.3%–27.2% |
| 342 | 76 | 8.8%–31.0% |

The same uncertainty can even erase the size difference. Across all four allocations above, **52** is the smallest additional number of tumors with unknown outcomes that could remove or reverse it. For a fixed split of unknown tumors by size, the smallest difference occurs if all added large tumors remain controlled and all added small tumors progress. The code tries each split using exact fractions. With 58 unknown, for example, start with 10/31 and 20/235, then add 26 large non-events and 32 small events. This gives 10/57 versus 52/267. These extremes are stress tests. They do not predict progression, assume equal opportunity for follow-up or estimate a fixed-time risk. Death may preclude later observation.

For an interpretable analysis we would need the tumor counts by size at baseline, person-level clustering, reasons for missing scans, follow-up duration and outcome definition at the boundary. There is no basis to attribute a survival advantage to the intervention from this comparison.

## How many patients had prior chemotherapy?

For the same 52 people, 18 had chemotherapy before their initial RFA according to Table 1 and the Results. Table 2 shows 16 of 27 in the complete group and 16 of 25 in the incomplete group, a total of 32. The remaining [five categorical comparisons](prior.csv) reconcile. [The full baseline check](rfa/README.md) also finds conflicting maxima for lung tumor count and size.

We tested all six Table 2 comparisons. Fisher's exact calculation (two-sided, sum probabilities no greater than the observed table given fixed margins) matches all six printed values to three decimals, treating 1 as 1.000. Pearson without correction matches none and with Yates correction matches three. The methods mention chi-square testing. In the chemotherapy row the Fisher calculation gives 0.781132, matching the printed 0.781. If the total really was 18 among the same 27 and 25 patients, none of the 19 possible splits reproduces 0.781 under any of those three tests. The closest is 0.775612 for 10 and 8 by Fisher's test. This helps locate the discrepancy. It cannot reveal which definition, analysis set or count the study intended.

## Are the reported hazard ratios compatible with their intervals?

A hazard ratio compares event rates at a given time among people still at risk. We extracted every non-reference ratio with a tabulated 95% interval from these three full reports, keeping different time origins separate.

| Study | Analysis | Ratios | Finding |
|---|---|---:|---|
| [2017, Tables 2–3](https://pmc.ncbi.nlm.nih.gov/articles/PMC5293497/) | Survival from initial lung treatment | 13 | The single-variable lung count result fits the table's P = 0.008. The [prose](double/README.md) reports P < 0.001. |
| [2021, Table 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC8590959/) | Complete treatment subset. The disease-specific endpoint starts at lung diagnosis. The statistical paragraph also mentions overall survival. | 2 | For size, the interval implies about 0.00463–0.00610 under a standard test, compared with 0.0006 printed. Both are below 0.05. |
| [2026, Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC13017976/) | Survival from initial RFA | 12 | The single-variable disease-free interval estimate of 0.7989 per month falls outside 0.9626–0.9955 even allowing for rounding. |

Only the last result has a point outside its own interval. Here **disease-free interval** means time from primary resection to lung metastasis diagnosis. It does not measure how long RFA controlled disease. Applying a constant log-linear coefficient for a 12-month contrast would turn that point into 0.068 and its stated limits into 0.633–0.947. This illustrates the scale of the inconsistency. Do not use those values for prediction. The adjusted 0.981 (0.9639–0.9984) is a different estimate and passes the interval check.

### Conditional statistical checks

We allowed half a unit at the last displayed digit on each side of every number, independently. Given limits L and U, an ordinary two-sided log-Wald interval has center √(L × U) on the ratio scale. The statistic for testing a ratio of one is z = Φ⁻¹(0.975) × (log L + log U) / (log U − log L). Apply the two-sided standard normal tail probability. In log coordinates the signed statistic is a ratio of linear functions with positive denominator, so extrema lie at corners of the rounding rectangle. Include zero if the signs straddle it. The center check uses the smallest and largest products. These are separate necessary conditions. Passing both does not prove the same underlying parameters generated all rounded fields.

For the 2026 row the center is near 0.979 and the implied P range is 0.01265–0.01319, compatible with 0.013. This does not identify a corrected coefficient. The other 26 centers are compatible with their reported point estimates. The 2021 size row alone fails the interval-to-P check. The 2017 single-variable count gives 0.00777–0.00846. A different test, interval construction or rounding convention could explain some discrepancies. Requesting source statistical output would be more informative than substituting any calculation. These comparisons are exploratory and share participants.
