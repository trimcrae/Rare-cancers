---
id: DOC-EMC-SYSTEMATIC-REGISTRY-20261216
title: Reading treatment counts and survival in the Japanese EMC registry
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Check one original report across populations, outcomes and treatment claims.
scope: Masunaga et al. registry study and selected comparisons with sources it cites.
audience: [maintainers, external reviewers]
---

# Reading treatment counts and survival in the Japanese EMC registry

**Readers can use 38 months overall and 41 months with distant spread as reported median follow-up. Neither answers how long it took for estimated survival from EMC to fall to half.** The same paper also describes a different study's 8.5 months of follow-up as time without progression. That study explicitly said the median time without progression had yet to be reached.

This is a targeted AI check of [Masunaga et al., 2025](https://doi.org/10.1186/s13018-025-06245-6), PMID 40885991. The [plan](plan.txt) notes known signals. New work includes treatment coverage, rounding, an interval check across all regression tables and comparisons against the cited drug studies. The [ledger](checks.csv) separates the registry's own results from what the authors said about other studies. Repeated mentions share an issue key where appropriate. This audit provides no estimate of the frequency of errors.

## Findings in the original data report

The registry included pathology diagnoses in Japan from 2002 through 2022. Individual confirmation by NR4A3 testing is unspecified. After exclusions including follow-up under six months, 171 of 223 remained. The stage split refers to distant spread at diagnosis. The group of 142 without distant spread included three with regional lymph node involvement. The 134 operated patients in that group contribute to all three regression tables. Across the 29 with distant spread, 27 had lung metastases. No tumor response by organ, pretreatment growth or toxicity outcome can be assigned from these summaries.

* **Survival.** [Results pp. 3 and 6–7 and Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC12398172/) give estimated five-year disease-specific survival of 88.6% overall and 75.8% with distant spread. A Kaplan–Meier curve cannot climb back above half. The same logic holds for the two advanced chemotherapy groups at 72.7% and 78.6%. Methods on p. 3 time the interval to disease death or last follow-up. A raw median of those observed intervals could explain both labels. We therefore classify the discrepancy as conditional on interpreting the number as a survival-curve median. This narrows our earlier interpretation. The 19 people who died of EMC had a separately reported median time to death of 33 months. The [earlier curve check](../../2026-12-13-emc-trials/japan/README.md) used the identical PDF and examined alternative populations and hidden events. Its late drop could reflect a single death. Do not assign a replacement median.
* **Chemotherapy.** The [publisher PDF](https://link.springer.com/content/pdf/10.1186/s13018-025-06245-6.pdf), p. 5, and the XML agree on two incompatible totals. The two stage columns add to 5 before surgery where the total reads 7, and to 31 in advanced disease where the total reads 30. Someone can receive multiple drugs but cannot belong to both initial stage groups. The narrative further describes one person treated after surgery alone and one both before and after, versus four listed after surgery without distant spread. The latter comparison requires matching treatment definitions. The 20 regimen entries among 16 recipients could reflect successive therapies.
* **Radiation.** Among 142 without distant spread, 107 are listed under no radiation. The three treatment rows cover at most 4 + 20 + 5 = 29 of the implied 35 recipients. Overlap can only widen this gap. Counting four additional nonsurgical cases described on p. 3 still leaves at least two. Unknown status or unlisted treatment types could account for the difference. The corresponding three rows in the other stage group total seven and fit 29 minus 22. Use the explicit perioperative counts for the surgical analysis.
* **Checks that held.** All remaining stage totals in the [50 count rows](table1.csv) add. Tumor subsites match main sites. Surgical and advanced treatment groups account for their reported events and deaths. Local recurrence occurred in 2 of 24 versus 14 of 110 by perioperative radiation. These groups differed in margins, with 10 of 24 versus 20 of 110 positive. The estimate was imprecise, with a hazard ratio of 0.50 and interval 0.11 to 2.25. The observed comparisons cannot establish that treatment benefit is small. Figure 2 was checked for endpoint and groups by its caption. Its step heights and log-rank results have not been reconstructed.

## How sensitive are the statistical flags?

The [earlier analysis](../../2026-12-13-emc-audit/prognosis/README.md) checked Fisher tests and selected effects. The script here checks all 43 [regression entries](estimates.csv) with a displayed estimate beyond a reference group, including repeated models and [Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC12398172.1/13018_2025_6245_MOESM1_ESM.docx). Four zeros lack intervals. For the other 39, every interval and p-value agrees on significance at 0.05. Table S1 includes spread that occurred during follow-up. It cannot provide a risk prediction based solely on information at diagnosis.

One entry fails a stricter **conditional** test. If an interval is symmetric on the log scale, its center is the geometric mean of the limits. Allowing half a last decimal of rounding on each side, the maximum center for Table 2 tumor size is √(0.945 × 1.155) ≈ 1.04474, below 1.045 required for 1.05. For the other 38, the ranges allow both the estimate and the two-sided normal p-value. The code checks every corner of the permitted region for the log estimate and interval width. An asymmetric interval or intermediate rounding could explain the exception. No threshold change follows. The method and full precision are unknown.

Table 1 gives sex percentages differing from Results by 0.1 point. Nine further percentages depart slightly from direct rounding. Intermediate rounding can produce such differences. Treat these as minor. Sidedness and rounding checks for the categorical tests appear in the ledger. Rank tests and model fits require individual data.

## Separately, what did the studies cited on pages 9–10 show?

* **Sunitinib.** [Reference 36, Results](https://pubmed.ncbi.nlm.nih.gov/24703573/) supports six partial responses among ten. Eight remained on treatment. Median follow-up was 8.5 months and median progression-free survival had not been reached. [Reference 37](https://pmc.ncbi.nlm.nih.gov/articles/PMC3534218/) concerns two potentially overlapping cases and cannot supply a median for ten. Further [figure analysis](../../2026-12-15-emc-followup/panels/README.md) cannot establish a later median for this series.
* **Trabectedin.** [Reference 24, Methods and Tables 1–2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4946242/) explicitly describes phase 2. The Discussion calls it phase III. The 12.5-month median combines two EMC and three mesenchymal chondrosarcoma cases. The two EMC patients both received trabectedin, with stable disease and progression-free times of 13.0 and 7.4 months. One exceeded a year. The controls all had the other diagnosis. The Background's 12 months on p. 2 should not become an EMC estimate. [Overlap with registry recipients](../../2026-12-13-emc-audit/overlap/README.md) remains unknown.
* [Reference 22](https://pmc.ncbi.nlm.nih.gov/articles/PMC3879193/) distinguishes 11 included from 10 evaluable. [Reference 23](https://pubmed.ncbi.nlm.nih.gov/31331701/) supports the counts for enrollment and response assessment. The latter abstract alone cannot verify every fusion and duration claim.

## Coverage and decision

The [source log](sources.json) records links, checksums and failures on December 16, 2026. The article, supplement and PubMed record match the December 13 hashes. The publisher HTML changed bytes but no correction notice was identified. PubMed had no linked comments or corrections and the Crossref updates query returned zero. The separate Crossref DOI lookup and Europe PMC correction query were unavailable on refresh. The [prior checks](../../2026-12-13-emc-audit/followup/README.md) cover additional routes. A missing linked notice cannot exclude an unlinked correction.

Run `python -B check.py` with Python 3.10+ for arithmetic, or `python -B check.py ../raw` with files named by receipt key for hash and table comparisons. Only derived numeric extracts are committed. Table 1 lines follow printed order, with columns for absent and present distant spread. Named study groups and narrative entries were read by AI. This is a check of aggregate statements, without independent human verification or access to the restricted patient data.

**Shelve a standalone paper on this registry.** Carry these checks into the wider review. Before promotion, independently verify the report and supplement, complete the remaining references and any newly available correction or citing full text, and obtain separate human adjudication. A public treatment codebook or reconciled cross-tabulation would settle whether unlisted categories explain the conditional gaps. Reopen the survival interpretation if a public clarification or risk table changes its endpoint or population.
