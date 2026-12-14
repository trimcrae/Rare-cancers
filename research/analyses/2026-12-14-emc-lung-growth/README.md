---
id: DOC-EMC-LUNG-GROWTH-TRIAL-PRECISION
title: What can dated lung measurements and the earlier IMMUNOSARC trial tell us?
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Distinguish changes in lung tumors, duration of disease control, and the precision of a trial estimate.
scope: Targeted follow-up of public EMC reports and the phase II soft-tissue group in IMMUNOSARC I.
audience: [external reviewers, maintainers]
---

# What can dated lung measurements and the earlier IMMUNOSARC trial tell us?

**Shelve a standalone treatment-effect paper. Keep two findings for the clinical evidence review.** The original trial chart contains information on all four people with extraskeletal myxoid chondrosarcoma (EMC). We also found a reason to question how precisely the study estimated outcomes for the full group of 49. These conclusions apply to different groups.

## What changed for EMC

In [IMMUNOSARC I, Figure 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/), all four dark blue bars pass the six-month mark. Each extends beyond 11 months without an earlier recorded progression or death. One person had a partial response. The other three were still without progression at their last plotted assessment. A bar ending there leaves the later course unknown.

The [previous extraction](../2026-12-13-emc-audit/treatment/README.md) correctly identified one partial response among four enrolled. Now the [full chart check](mixed/README.md) also locates all four in the progression-free survival (PFS) analysis. The number evaluable for formal tumor response within EMC is still uncertain. The study reports 52 treated, 49 in the phase II efficacy analysis, and 46 evaluable for formal response across diagnoses. Tumors at different sites could behave differently. No lung-specific effect can be calculated from these bars.

The combination was sunitinib plus nivolumab. Four observations from one arm cannot establish how often the treatment will help, whether it caused the delay or how it compares to another drug. Recent progression was an entry requirement. That does not measure the prior growth of the same lung tumors.

**Keep the later EMC group separate.** A [cohort check](membership/README.md) found different recruitment windows, actual nivolumab exposure in the earlier efficacy group and a later exclusion for previous PD-1 antibody treatment. The evidence supports separate recruitment without proving identities. The original signal motivated the later group. Avoid pooling them or treating the choice to study this subgroup as independent. The [2025 abstract](https://doi.org/10.1200/JCO.2025.43.16_suppl.11513) reports 77% and a count of 16/23 at six months. This analysis does not resolve those endpoints.

## What changed for the paper

Across the **49 people with several kinds of sarcoma**, the chart yields a six-month PFS estimate of 48.3%, matching the printed 48%. The reported 95% confidence interval is 41–55%. Standard calculations on the chart give roughly 34–62%. Even without reading bars, the sample is too small for the printed width under five common methods.

[Derivation, uncertainty and checks](precision/README.md) cover the complete set of 55 numerical fixed-time survival intervals in Table 3. None fits the conventional linear 95% calculation under the stated subgroup sizes, usual assumptions and nearest-percent rounding. These comparisons reuse people and measurements. They indicate a possible systematic reporting or calculation issue, with no determination of its cause. They do not invalidate the measured follow-up. **Use the printed point estimate with a qualification. Do not substitute a reconstructed confidence interval or carry this issue over to the later trial.**

Two related checks matter for extracting treatment evidence.

- [Nakamura et al., 2011](east/README.md). An online Japanese summary lists 13 outcomes for 11 people. Table 1 lists one person in the category “no evidence of disease” while the summary lists three. Four had lung metastases, and three of those four were alive at last follow-up. One had no evidence of disease and two were living with disease. Being alive does not mean lung tumors cleared. The remaining pages are needed to assess a separate survival question and identify the source of the discrepancy.
- [A bound on the earlier chemotherapy benchmark](landmark/README.md). Drilon's eight courses with at least six months of stable disease cannot account for the entire six-month risk set under standard assumptions. Three later steps in the published curve and the rounded percentages require at least nine observations at risk. This is sensitive to rounding and to the interpretation of the graph. It reinforces the [previous distinction](../2026-12-13-emc-response/endpoint/README.md) between counts of courses and estimated time without progression.

## Did a drug change the prior pace of lung growth?

No report verified here supplies two comparable dated measurements before or at systemic treatment start and another afterward for the same lung tumors with no intervening confounding treatment. Several reports now tell us more about timing. The different sources overlap and should not be added as patients.

| Evidence | New information and its limits |
|---|---|
| [Japanese trabectedin trial](japan/README.md) | One person's selected lung tumors shrank from a summed diameter of 38.4 mm to about 28 mm. The graph shows a small rise, possibly measurement noise, and then about 44 mm before the final administration symbol. A separate crossover study with pretreatment measurements had no EMC. The [caption discrepancy](japan/caption.md) involves a different cancer. |
| [Nine clinical histories](series/README.md) | In the Wilbur report a timeline places regression in January 2017 after tamoxifen and pelvic radiation both began in November 2016. The separate four-month illustration need not show the first change. The exact dates, lesion measurements and attribution remain uncertain. |
| [Longer course in a 2024 case](rescue/README.md) | Some nodules grew and their number increased from nine to 15. Later scans alternated between stability and growth. A later percentage lacks a clear comparison scan and target list. Counts and diameter changes measure different things. |
| [Japanese treatment and airway reports](east/README.md) | A molecularly supported case links lung metastases to three successive therapies but supplies no separate lung sizes. Another likely single case across reports shows why location matters. A right-sided shadow measured 3.5 cm and later about 4 cm over roughly five years. An airway was nearly blocked. Breathing tests improved after it was reopened, before radiation. These are local outcomes. |
| [Observation and lung doubling time](natural/README.md) | In one report, illustrated follow-up spans 94 months from presentation, 57 months from the first nodule and 47 months from multiple nodules. Using eight years for untreated multiple lung nodules would overstate observation. Other studies measured serial lung growth but used broader diagnoses and included overlapping participants. |
| [Mixed-study screen](mixed/README.md) | Growth terminology was rechecked in 944 available full reports from the existing search frame. A ratio of times on successive treatments does not measure a change in the dimensions of the same lung lesions. |

## Decision and handoff

The first priority for human review is the interval calculation in the 2020 trial. Verify the labels on pp. 3, 7 and 8 and the statistical methods in the supplement. The resolving evidence is an analysis output identifying the sample, standard errors, interval scale and confidence level. The second priority is the full Japanese report on pp. 513–516 to distinguish the original analysis from the online summary. These are clarification candidates. No journal action is implied.

For a new public-data run, follow the [Mie University studies](natural/README.md) into their earlier reports, data supplements and conference versions. Look for a diagnosis key establishing the myxoid subtype for the cases with paired preintervention CT measurements. Require a same-lesion link, treatment dates and a post-treatment measurement for a treatment comparison. If no key is available, leave those tumors unclassified and move on. Avoid repeating the same full-text queries. The [previous pazopanib timing question](../2026-12-13-emc-pazopanib-stability/README.md) still needs dated scans.

## Reproduce the work

Run `python -B replay.py` for offline checks and `python -B replay.py --pdf PATH --scipy` for two independent readings of the [original trial PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC7674086.1/PMC7674086.1.pdf) and a separate survival implementation. Tested with Python 3.12, PyMuPDF 1.26.6, NumPy 2.3.5, SciPy 1.17.0 and Poppler. Linked notes describe source-specific checks. Read the figure legends and participant definitions visually. Source files are identified by public URLs and hashes. Some checks reused locally cached originals. Publisher restrictions and changing server responses can limit fresh downloads.

The [initial questions](plan.txt) and [interval check](precision/plan.txt) were exploratory. Work started on 14 December 2026 from 236cbf32e4. One lead used six parallel Codex agents within seven available slots, covering observation, case histories, East Asian sources, additional regional sources, the Japanese trial and mixed studies. Follow-up checks covered the risk-set argument, enrollment overlap and statistical alternatives. Source work and independent readings ran approximately 01:56–02:09 UTC, followed by final integration. The workers used inherited settings. Usage and remaining capacity were unavailable.

The source records in each section cover evaluated observations, reused checks, unsuitable measurements and access limits. Search hits outside the inspected reports and some supplements remain pending. This is a targeted review with incomplete coverage. AI checks on shared sources do not replace independent human review. No individual patient records, additional interventions or new clinical cohort are claimed.
