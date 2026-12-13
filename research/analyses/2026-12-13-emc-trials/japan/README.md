---
id: DOC-EMC-JAPAN-SURVIVAL-CLARIFICATION
title: What the Japanese EMC survival curves show
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Check the survival wording against the paper’s own figures and prepare a private question.
scope: Aggregate evidence from the Japanese registry, with citation and correction checks.
audience: [external reviewers, collaborators, maintainers]
---

# What the Japanese EMC survival curves show

**Use 38 and 41 months only for follow-up.** Both groups were still well above 50% disease-specific survival at five years. The metastatic group’s curve eventually falls below half, but the drop may represent just one death among two people still under observation. That makes the apparent crossing a poor basis for patient counseling.

The [private clarification draft](clarification.md) is unsent. The [journal’s corresponding author section](https://link.springer.com/article/10.1186/s13018-025-06245-6) and the [PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC12398172.1/PMC12398172.1.pdf) on page 1 identify **Dr. Shinji Tsukamoto**, Nara Medical University, **sh104@naramed-u.ac.jp**. This is the published address. Deliverability is untested. The draft seeks aggregate clarification only.

## What can be checked directly

[Masunaga et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC12398172/) define disease-specific survival from diagnosis until death from EMC or last follow-up. Results on page 3 and pages 6–7 use the same medians and interquartile ranges for survival and follow-up. Table 1 on page 5 labels these values as follow-up.

| Group at diagnosis | People | EMC deaths | Median follow-up, months (middle half) | Five-year disease-specific survival (95% CI) |
|---|---:|---:|---:|---:|
| All | 171 | 19 | 38 (23–71) | 88.6% (81.1–93.3) |
| No distant spread | 142 | 10 | 38 (25.8–71) | 91.3% (83.0–95.8) |
| Distant spread | 29 | 9 | 41 (14.5–79) | 75.8% (54.7–89.1) |

A Kaplan–Meier survival estimate can only stay level or fall. The reported five-year values rule out earlier medians for the same endpoint and population, even allowing for rounding. This check needs no figure reconstruction. If the 41 months referred to either chemotherapy subgroup, both five-year estimates also exceed half (72.7% and 78.6%).

**Alternative explanations.** A median of raw observation times, including people still alive at last contact, could explain why both sets of numbers coincide. The article does not establish how follow-up was summarized. A median restricted to people who died of EMC is a different statistic. Page 3 gives 33 months among the 19 deaths overall. In the metastatic group the fifth of nine deaths would determine the middle time. Five distinct drops are visible by about month 24 in Figure 1, making 41 months implausible for that interpretation too.

**Other counts.** The two chemotherapy rows in the draft each fail to add across initial metastatic status. A person might appear in several treatment rows but can belong to only one initial stage column. The narrative also describes 16 receiving advanced therapy in the metastatic group. It does not establish which cells should change. The [supplemental logistic table](https://pmc-oa-opendata.s3.amazonaws.com/PMC12398172.1/13018_2025_6245_MOESM1_ESM.docx) concerns the surgical subgroup and cannot resolve these totals.

## How much depends on the last step?

This part is conditional on ordinary unweighted Kaplan–Meier curves with common time origins and exhaustive groups. Figures 1 and 3 show the same patients with distant spread, pooled and split by chemotherapy. The curves lack risk tables. The split by chemotherapy provides an arithmetic cross-check only. Assume no hidden drops between visible steps. The paper reports nine disease deaths in the metastatic group, five with and four without advanced-stage chemotherapy. Six visible steps through month 60 leave at most three deaths for the two later steps and any unplotted time.

1. **When.** Figure 1 on page 5 drops from about 63% to 32% near 11.5 years. Figure 3 on page 10 shows a corresponding drop without chemotherapy. Both stay within months 136–140 if the step centers move by six pixels and the axis endpoints by three pixels in the embedded PDF images. These ranges quantify reading precision only.
2. **How many.** A step with *d* deaths among *n* at risk multiplies survival by 1 − *d/n*. Near month 99 only the chemotherapy curve drops. Five separate drops account for all five reported deaths in that subgroup, so this step is one death. The combined curve moves from 75.8% to about 63% and the treated curve from 72.7% to about 48%. The compatible denominators for that one death are six and three, respectively. At most three untreated patients remain.
3. **Why it matters.** Near month 138 the untreated curve halves. One death among two or two tied deaths among four could produce this drop in isolation. The earlier constraint leaves only one among two. The combined curve halves too. The conclusion holds for plateau height errors up to 12 pixels on fixed axes, anchoring the first step after five years to the printed estimates. At 20 pixels the local checks also permit four untreated people at risk. The shaded interval spans 50% after the late fall. Do not present 11.5 years as a corrected prognosis.
4. **What is unresolved.** The untreated panel has three visible drops for four reported deaths. Another death could occur after the displayed 15 years, or a graph could hide closely spaced events. Missing transitions, misaligned groups or different event coding could defeat the risk-set calculation. The data availability statement restricts access to the underlying records. Author confirmation is necessary.

### An additional bound for the whole cohort

The overall curve is not drawn. At each death time the pooled survival multiplier is a weighted average of the two subgroup multipliers, with weights given by how many people remain at risk. This average is at least their product because both lie between zero and one. Multiplying these inequalities from month 60 to just before the late fall gives a lower bound on pooled survival.

Using conservative lower plateau readings of 609/775.5 and 476.5/775.5 for the two groups, the bound is 0.8855 × (609/775.5 ÷ 0.9135) × (476.5/775.5 ÷ 0.7585), or about **61.7%**. This allows 12 pixels of height error and rounds the five-year inputs against the bound. This is a bound on the plotted estimator under the stated assumptions, without accounting for sampling uncertainty. It cannot establish whether the pooled curve later reached 50%. The independently reported five-year results suffice for the private question.

## Has the wording traveled?

A fresh check of PubMed, Crossref updates and Europe PMC found no linked correction. OpenAlex and Semantic Scholar still identify one citing review, [Nagy et al.](https://pubmed.ncbi.nlm.nih.gov/41930936/), confirmed by Crossref reference 156. Neither number appears in its abstract. The text around that citation remains inaccessible, so **zero or one** of the identified direct citations could repeat the claim. There is no bound for work outside those indexes.

A supplementary Europe PMC screen found 16 title records from August 30, 2025 through December 13, 2026, including the target paper and preprints. None of their abstracts used the phrases “38 months” or “41 months.” Seven additional PMC articles were readable. The [2025 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12504171/) uses 41 months for individual case histories. No repeat was verified. The [earlier citation check](../../2026-12-13-emc-audit/followup/README.md) covers other text matches. This is a limited search. A private question is justified. The available evidence does not support a standalone publication about propagation or a replacement survival estimate.

## Verification

Run `python check.py` for the offline arithmetic, [step readings](steps.csv) and [fraction sensitivity](fractions.csv). Run `python check.py --download-pdf` or supply `--pdf PATH` to check the digitization independently with Poppler’s `pdfimages` and Pillow. The code verifies image colors near manually selected step and plateau centers. It cannot discover hidden events. The two public PDF copies were byte-identical. The [receipt log](sources.json) records the searches, access limits, public URLs and SHA-256 digests. Use `--archive DIR` to verify a saved response set named by receipt key. Live indexes can change.
