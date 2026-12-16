---
id: DOC-EMC-RECURRENCE-MARGINS-20261216
title: Which deaths and recurrences count in the surgical biomarker cohort?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Separate deaths from this cancer, overall survival and three local or regional event counts.
scope: Selected mixed-cohort claims in Michot et al., their supplements and one downstream paper.
audience: [maintainers, external reviewers]
---

# Which deaths and recurrences count in the surgical biomarker cohort?

**Of 219 patients, 86 died during follow-up. The study attributes 60 deaths to this cancer, 19 to other causes and leaves seven unknown.** Results 3.1, page 6, incorrectly describes all 86 as deaths from disease. The [primary article](https://doi.org/10.3390/cancers18111685), Table 1 page 8, and [supplement](https://www.mdpi.com/article/10.3390/cancers18111685/s1), Table S2 rows 70–76, distinguish vital status from cause. The 39.3% proportion is for all deaths. Known deaths from this cancer account for 27.4% of the cohort. Even assigning all seven unknowns to cancer gives 30.6%, assuming the assigned causes are correct. These are crude fractions over varying follow-up.

## What that changes

Michot et al. studied fully mature tertiary lymphoid structures (fmTLS), clusters of immune cells found in and around tumors. For marker-negative patients, 38 + 10 + 2 = 50 deaths. For positive patients, 22 + 9 + 5 = 36. Methods 2.5 defines overall survival from diagnosis to death from any cause. The prose discrepancy alone does not show that those survival curves used the wrong events.

The [Figure 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC13255587/) five-year panels A and B distinguish overall and cause-specific survival. The same numbers at risk can be appropriate if other-cause deaths are censored at death in B. Neither handling of unknown causes nor independent adjustment for the claimed five-year association can be reconstructed here. Table 2 reports a different, 15-year analysis with univariate P = 0.466 for fmTLS and no adjusted coefficient for that variable. A shorter and a longer time horizon can yield different results.

## Which patients and which events?

The retrospective study includes adults with primary limb or trunk-wall soft tissue sarcoma resected at Institut Bergonié in Bordeaux from January 1990 through December 2020. Expert pathology review was required. Patients with metastases at diagnosis or treatment before surgery were excluded. The median follow-up was 102.3 months. Tables 1 to 3 and S2 and S6 name extraskeletal myxoid chondrosarcoma (EMC) only in the definition of Other. Its 22 marker-negative and 17 marker-positive cases cover 15 possible diagnoses. No observation uniquely establishes an EMC count, molecular confirmation, margin or outcome. The finding concerns a mixed population and should stay out of direct EMC error counts.

| Measure | Source and count | Interpretation |
|---|---|---|
| At least one local recurrence | Table 1, S2 row 69. 22/96 positive and 10/123 negative | 32 people. The 22.9% versus 8.1% comparison and Pearson P = 0.0021 reproduce. These are unadjusted proportions. |
| Local relapse as first event | Table 1, S2 row 78. 16 positive and eight negative | 24 people. The remaining eight with local recurrence had another first-event classification. 24/219 rounds to 11.0% in S2. Truncation explains 10.9% in the text. |
| Locoregional progression | Results 3.1 and 3.5. 24 local-first plus nine isolated regional nodal events | The 33 events reconcile to the stated rule. Methods 2.5 could also be read to include a first local relapse after a distant event. Case histories and the handling of intercurrent distant progression remain unavailable. |

The clock starts at diagnosis. Death without progression was censored. Kaplan–Meier estimates under that rule cannot supply real-world cumulative incidence with deaths treated as competing events. The authors acknowledge this limitation.

## Two conditional probabilities and a density subgroup

**Prevalence by molecular class.** Results 3.4 gives 76.0% versus 60.2% for fmTLS presence by genomic complexity. Those are the fractions with complex tumors among marker-positive (73/96) and marker-negative (74/123) cases. Instead use **73/147 = 49.7%** positive among complex tumors and **23/72 = 31.9%** among simple tumors. The direction holds. The same two-by-two table gives P = 0.0131 in both orientations. Elsewhere, 166/183 confirmed among candidate samples is 90.7% versus the printed 90.1% in Results 3.2. The full cohort value 166/219 = 75.8% checks out.

**High density plus marker positivity.** Methods 2.3 and supplementary Figure S3 describe a score based on the average number of aggregates per slide. Both supplementary tables contain all 96 positives. S3 columns F and H give 21 + 26 at score 3+ and 22 + 12 at 2+, for 81 high and 15 low. S5 D15:D17 gives 47 + 35 high and 14 low, agreeing with 82/96 in Results 3.3. S3 refers to TLS, S5 to lymphoid aggregates. If confirmed structures were scored separately from candidate aggregates, that could explain the difference. The 166 versus 183 overall denominators alone cannot explain it within the 96 positives. A net difference of one need not mean only one case changed.

S5 row 27 also shows zero and 14 across the two groups yet 137 in total. The missing 123 are exactly the negative group, all logically outside the conjunction of high density and marker positivity. Zero might mark an inapplicable subgroup. It cannot be read as an additive count.

The adjusted 2.68 (95% interval 1.28–5.59, P = 0.009) in Table 3 is a **hazard ratio for locoregional progression** comparing the combined high-density positive group with others. Its log-scale interval is consistent with that test. Margin status was considered, but no margin coefficient appears in the final selected model. Ask which score entered the model and whether a model retaining margins supports the same interpretation. There is no defensible recalculation of that hazard ratio from these tables. The transcriptomic association in S9 checks out separately and does not establish treatment benefit.

## Coverage and verification

On 16 December 2026 the publisher HTML, [archived XML and PDF](https://pmc.ncbi.nlm.nih.gov/articles/PMC13255587/) agreed on the mortality and molecular-class wording. The publisher and archive supplied byte-identical supplementary ZIPs. [Version notes](https://www.mdpi.com/2072-6694/18/11/1685/notes), [PubMed](https://pubmed.ncbi.nlm.nih.gov/42279277/), a title or identifier search and Crossref updates showed no corresponding correction. The quoted title search issued a warning. Direct publisher PDF requests failed and Europe PMC timed out. These failures supply no negative evidence.

PubMed and OpenAlex yielded the same citing report. [Liu et al.](https://doi.org/10.3390/biomedicines14091935) cite the paper in the introduction with three other references for immune context only. A targeted PubMed screen for institutional and registry overlap returned this report plus studies of tissue staining, pathology methods, advanced disease therapy and radiation contouring. None of those abstracts resolves the individual case assignments. Possible overlap with French registry studies remains open. Do not add these patients to other series. No event-level dataset was available in the article's public package.

See [plan](plan.txt), [checks](checks.csv) and [source and search receipts](sources.json). Run `python -B check.py` for the selected numeric checks and pass the folder of receipt-keyed files for archive verification. The latter also reconciles all 60 Table 1 count rows to S2, 180 percentages within rounding and all 18 Pearson tests. The key question for human review is whether the same density measure was used in S3, S5 and the outcome model. Reopen with public definitions, assignments or a correction. Other regression coefficients and time-to-event fits still require independent review. AI checks only. This targeted analysis belongs in the broader review and cannot support clinical recommendations.
