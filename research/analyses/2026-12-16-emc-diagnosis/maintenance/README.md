---
id: DOC-EMC-DIAGNOSIS-MAINTENANCE-20261216
title: Which patients had progressed before starting anlotinib?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Separate initial chemotherapy response from outcomes on maintenance, then test the patient group used by a linked meta-analysis.
scope: One labeled EMC in ALTER-S006, mixed sarcoma trial and selected downstream claims.
audience: [external reviewers, maintainers]
---

# Which patients had progressed before starting anlotinib?

**The one EMC participant entered maintenance with disease already under control.** The [Xu trial](https://doi.org/10.1016/j.eclinm.2023.102240) reported 9 partial responses and 40 stable cases after chemotherapy. During anlotinib maintenance, the seven patients with less common diagnoses had one partial response and six stable cases. The EMC participant could be any of those seven. The two phases have different baselines. Neither the response category in each phase nor lung involvement can be assigned to this person.

This extends [rank 7](../../2026-12-16-emc-recurrence/screen/decisions.csv) and the [prior trial work](../../2026-12-13-emc-trials/matched/README.md). The [registration](https://clinicaltrials.gov/study/NCT03890068) and [protocol](https://pmc-oa-opendata.s3.amazonaws.com/PMC10520347.1/mmc2.pdf#page=5) exclude chondrosarcoma broadly. Their wording need not cover soft tissue EMC. Retain one explicitly reported case without deciding whether the enrollment complied. Separate the [Li first-line trial, Figure 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC11443219/#fig3), which distinguishes its two other diagnoses and shows stable disease in one EMC. That observation is already in the [earlier extraction](../../2026-12-13-emc-lung-outcomes/growth/observations.csv).

## How a maintenance cohort entered an estimate labeled chemotherapy failure

[Matar et al., Figure 4, PDF p. 9](https://pmc-oa-opendata.s3.amazonaws.com/PMC13400519.1/PMC13400519.1.pdf#page=9) gives a pooled median progression-free survival (PFS) of **6.96 months after chemotherapy failure**. PFS measures time until progression or death. Two of the three displayed rows selected people whose disease had responded or remained stable. The authors recognize that difference in the Discussion, including references 17 and 19.

| Row in Figure 4 | Primary evidence before starting anlotinib | What the median describes |
|---|---|---|
| Liu 2020, 7.30 | [21 maintenance patients](https://pubmed.ncbi.nlm.nih.gov/32974853/) with 5 partial responses and 16 stable after chemotherapy | 7.3 months from maintenance start. The separate 13.6 starts with chemotherapy. |
| Xu 2023, 9.10 | [49 maintenance patients](https://pmc.ncbi.nlm.nih.gov/articles/PMC10520347/#tbl1) with 9 partial responses and 40 stable | 9.1 months from maintenance start. The [appendix](https://pmc-oa-opendata.s3.amazonaws.com/PMC10520347.1/mmc1.pdf) acknowledges selection in the 14.0 months from chemotherapy. |
| Zheng 2024, 5.50 | [Progression or recurrence required](https://pmc.ncbi.nlm.nih.gov/articles/PMC10830764/). 49 on anlotinib, 45 on comparator | 24.0 weeks on the anlotinib arm, approximately 5.5 months. |

**Suggested correction.** Figure 4 pools maintenance after disease control with treatment following progression or recurrence. Only the Zheng row directly describes the latter setting. No EMC-specific estimate follows. Even excluding the ambiguous Liu label, the Xu row alone rules out a homogeneous failure population.

**Why link Liu this way?** Table 1 uses reference 16 twice. [Ref 16](https://pmc.ncbi.nlm.nih.gov/articles/PMC7729354/) concerns 47 alveolar soft part sarcoma cases and a 23.6-month anlotinib median, also plotted separately in Figures 2 and 3. Ref 17 matches the 21-person row, 7.3 months, the Discussion and online year. The figure does not give identifiers, so this linkage remains inferred. The two maintenance reports could share patients with other reports. No unique patient count is inferred.

**Does the arithmetic fail?** We could reproduce it. Using the three plotted 95% intervals, estimate each log standard error by dividing the log ratio of limits by 3.92. Restricted maximum likelihood on log medians gives 6.96 months (5.11–9.47), between-study variance 0.0402 and heterogeneity about 54%. The two maintenance rows receive about 59% of the weight in this reconstruction. An alternative using log variances 1/21 and 1/49 for Liu and Zheng and the original interval for Xu gives the same rounded summary. The primary Xu interval 5.7–12.5 becomes 6.15–13.48 when recentered multiplicatively on 9.1. Withdraw any inference of a transcription error from that difference alone. The original fitting choices and row weights are unknown. This check validates a possible calculation only.

## Which studies were randomized?

[Table 1, pp. 5–7](https://pmc-oa-opendata.s3.amazonaws.com/PMC13400519.1/PMC13400519.1.pdf#page=5) sums correctly to 1,230 across 21 rows. Four of five rows labeled randomized trials are single-group interventions. The 297 below is a sum of reported study sizes.

| Report | Published size | Registry design |
|---|---:|---|
| [Xu](https://pubmed.ncbi.nlm.nih.gov/37767191/) | 49 | [One group](https://clinicaltrials.gov/study/NCT03890068) |
| [Li](https://pubmed.ncbi.nlm.nih.gov/38483309/) | 40 | [One group](https://clinicaltrials.gov/study/NCT03792542), target 44 |
| [Tang](https://pubmed.ncbi.nlm.nih.gov/35692789/) | 42 | [One group](https://clinicaltrials.gov/study/NCT03527888), actual 40 in registry, unexplained |
| [Chi](https://pubmed.ncbi.nlm.nih.gov/29895706/) | 166 | [One group](https://clinicaltrials.gov/study/NCT01878448) |
| [Wang 2025](https://pubmed.ncbi.nlm.nih.gov/39918552/) | 88 | [Randomized](https://clinicaltrials.gov/study/NCT03951571) 44 per arm after complete resection |

The 88-person row matches ref 27. Its printed ref 29 is [Wang 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7038775/), the 32-person retrospective study paired with an unrelated [review protocol](https://pubmed.ncbi.nlm.nih.gov/32819423/) on the next page. The review reports only one assessment with the randomized-trial bias tool and 20 with the NIH tool. That split supports the corrected design count. The labels alone cannot establish which assessments were performed. Eligibility of single-arm trials under the printed inclusion criteria needs clarification.

These are mixed-sarcoma downstream issues. They affect interpretation of evidence strength and the treatment setting. They supply no direct evidence of a numerical error specific to EMC.

## Inside the primary trial

* **Which response belongs to which subtype?** In [Figure 3C, p. 9](https://pmc-oa-opendata.s3.amazonaws.com/PMC10520347.1/PMC10520347.1.pdf#page=9) the only complete response marker appears on a fibrosarcoma-colored bar. Panel A's deepest bar, panel B, the Results and Table 2 support synovial sarcoma. The two colors have different group sizes, so simply swapping their labels would spoil the group counts. All eight objective response markers together and the median 11.9 months to best response check out. The seven burgundy bars each end with a progression marker. If those colors are correct, control was followed by progression in the EMC case. Do not attach an individual time. Colored length represents drug exposure, with post-treatment scans possible under protocol note 18.
* **Toxicity.** [Table 3 p. 10](https://pmc-oa-opendata.s3.amazonaws.com/PMC10520347.1/PMC10520347.1.pdf#page=10) reconciles all 29 rows. Three percentages described on pp. 5–6 as grade 1–2 instead match all grades. For hand-foot reaction, high triglycerides and hypertension, use 51%, 39%, 29% for grade 1–2 and 57%, 41%, 39% for any grade. The severe hypertension rate of 10% is correct.
* **One-year survival.** [Figure 2B p. 7](https://pmc-oa-opendata.s3.amazonaws.com/PMC10520347.1/PMC10520347.1.pdf#page=7) shows 44 at risk with five censored by month five, then 36 at risk with 12 censored by month ten. Assuming cumulative censors, full entry at baseline and ordinary Kaplan–Meier, the first death leaves survival at most 43/44. The 98.0% in Table 2 could reflect whole-percent rounding with an added decimal or a crude 48/49. No replacement value is established.

The [claim table](checks.csv) keeps linked repetitions under the same root. A separate [2025 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12698413/) calls Xu second line. Preserve that this was sequential maintenance without required progression. In its Table 2 all six visible B–H sums are 11 versus totals of 13. An omitted A column worth two points can explain all six. Withhold an arithmetic allegation. The zero in H merits checking against Xu's prospective sample-size justification.

## Replay and limits

Run `python check.py` for the arithmetic. Add a single path to the raw directory for SHA-256, XML, registry, PDF and figure checks. Retrieve successful [source records](sources.json) under their item keys. Mutable records may change. In the 1,776 by 1,528 embedded Figure 3 image, use row centers 754.8 + 14.27 × zero-based index. [Bar positions](bars.csv) are approximate, with zero at x=38 and 27.65 pixels per month. The two color legends give the same row assignments. L, M, S, F, U and O denote liposarcoma, leiomyosarcoma, synovial, fibrosarcoma, unclassified and other. Marker interpretations include visual AI review. No human verification has occurred.

[Europe PMC](cites.csv) supplied 35 links, 23 with archived texts, including ref 35 within the range 33–36 in PMC13003748. PubMed cited-in and Semantic Scholar supplied 24 and 36 links with [three additional reports](other-cites.csv). The [December 9 pulmonary cohort](https://doi.org/10.3390/cancers18243946) preserves the 9.1-month clock in ref 21. Its Table 3 names nine diagnoses covering 43 cases without a named EMC. OpenAlex lists 40 but its citing-record request was rate limited. No complete forward search is claimed. Crossref update queries and PubMed links for Xu, Matar and the 2025 review showed no linked correction. The current registry has no posted results. Historical snapshots were unavailable.

**Next verification.** Have a second reader compare Matar Figure 4 with refs 16, 17, 19 and 28, then check Figure 3C against both legends before any case-level interpretation. Reopen the subtype analysis upon a public keyed figure or corrected case table. Xu's data-sharing statement cites RDDA2023373178 with permission required. A DataCite search did not retrieve a public record. No individual source data were obtained.
