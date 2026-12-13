---
id: DOC-EMC-PROGNOSIS-20261213
title: What size, grade and fusion partner can tell us about EMC outcomes
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Audit the interpretation and arithmetic of reported prognostic associations.
scope: Published EMC cohorts and aggregate data, without individual risk estimates.
audience: [external reviewers, collaborators]
---

# Which features help explain differences in outcomes?

**Tumor size has the most consistent support.** Larger tumors more often spread in several studies. The evidence for grade depends on the endpoint and model. No comparison here shows that knowing the fusion partner improves prediction beyond size and initial spread. A useful next test would compare a baseline model with and without partner in the same patients, then check predictions in another center. Collect actual size in centimeters, the grading system, stage, referral history, event dates and follow-up.

## Two clocks and three outcomes

[Masunaga et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC12398172/) retained 171 of 223 Japanese registry patients after excluding missing size or grade and follow-up under six months. Tables 2–4 cover **134 operated patients without distant spread at diagnosis**, including 57 low-grade and 77 high-grade tumors.

| Outcome and start | Events | Size per cm, hazard ratio (95% CI) | High vs low grade |
|---|---:|---|---|
| Local return from surgery | 16 | Only unadjusted 1.05 (0.94–1.15) | Unadjusted 1.13 (0.40–3.17) |
| Distant spread from diagnosis | 39 | Adjusted 1.10 (1.04–1.17) | Adjusted 2.55 (1.18–5.52) |
| Death from EMC from diagnosis | 9 | Adjusted 1.18 (1.06–1.33) | Unadjusted 2.60 (0.54–12.63) |

The distant model includes size, grade and surgical margin. Grade rose from 1.81 (0.92–3.58) before adjustment. Assuming the same effect per centimeter, the modeled hazard ratio over 5 cm is 1.61 (1.22–2.19). This compares instantaneous rates among people still at risk. It supplies neither an absolute probability nor a size cutoff. Surgical margins become known after diagnosis. The model for death adjusts size for site, with very few deaths and a zero estimate for the upper limb. Stepwise selection adds uncertainty. The separate logistic analysis in Table S1 includes later spread and cannot serve as a prediction at diagnosis.

### Checks that change how to cite this report

- **Survival wording.** In the [publisher PDF](https://doi.org/10.1186/s13018-025-06245-6) and full-text XML, Results gives the same median for disease-specific survival and follow-up twice. The values are 38 months overall and 41 months with distant spread at diagnosis. Table 1 reports survival at 60 months of 88.6% and 75.8% respectively. A survival curve cannot first fall to 50% before month 60 and then return above 50%. The authors may be reporting raw observation times including people still alive. Cite 38 and 41 as median follow-up only pending clarification. The data here cannot identify corrected survival medians.
- **Counts.** Table 1 gives 7 receiving preoperative chemotherapy but 5 + 0 across initial stage groups. For advanced-disease chemotherapy it gives 30 versus 15 + 16. Treatment categories may overlap, but the two initial stage groups partition the cohort within each row. Neither discrepancy identifies which count needs correction.
- **Testing.** The two Table 1 comparisons marked Fisher reproduce as one-sided tests, 0.363 for prior surgery and 0.945 for depth. Conventional two-sided values are 0.513 and 0.377. Sidedness is unclear. Grade versus spread at diagnosis gives Pearson p = 0.051 and two-sided Fisher p = 0.062. This baseline comparison asks a different question from the later spread model. The printed grade and size hazard ratios, intervals and p-values agree on which side of 0.05 each falls.

## Check the comparison before using a fusion result

[Huang et al.](https://pubmed.ncbi.nlm.nih.gov/36948401/) found 78% of TAF15 cases exceeded 10 cm. For death from EMC, only size above 10 cm and initial metastasis remained independently associated in their analysis. A separate [supplementary Figure S4E](https://ars.els-cdn.com/content/image/1-s2.0-S0893395223000662-mmc4.docx) shows metastasis-free survival in **three groups**, including three miscellaneous cases. Do not quote the displayed p = 0.003 as an EWSR1 versus TAF15 test.

A check conditional on reading each drop as one untied event rules out that interpretation for a standard two-sided asymptotic log-rank test. The TAF15 survival plateaus near 6/7, 5/7 and 10/21 imply 7, 6 and 3 at risk at its drops. Six EWSR1 drops occur before month 50, while at least two TAF15 cases remain at risk. At these nine events the TAF15 risk fraction is at least r/(34+r), using r = 7, 6, 3 and six 2s. Ignoring later contributions gives lower bounds on expected TAF15 events and variance. The risk table also bounds expected events from above. The [script](audit.py) checks both directions and gives **p ≥ 0.00525** under these assumptions. The exact p-value remains unknown. Hidden ties or misread steps could invalidate it. The authors' exact test and event records remain unverified.

Crude TAF15 minus EWSR1 differences in recorded distant events are −8.9 points in [Agaram Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC4015728/#T1), +8.0 in [Paioli Figure 2F](https://link.springer.com/article/10.1245/s10434-020-08737-7/figures/2), and +19.3 in Huang S4E. These ignore censoring. In Agaram mean follow-up was 21.7 versus 43.3 months. Paioli reports p = 0.09 for distant outcomes by partner. Referral mix, incomplete follow-up and overlap remain unresolved. No pooling.

## Contrary evidence and open questions

- [Bishop Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC7771031/) found five-year freedom from distant spread of 59% above 5 cm versus 100% at or below 5 cm after local therapy. Only local relapse retained statistical significance after adjustment. [Drilon Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/) used below 5 cm, with p = 0.11 for distant recurrence among 53 with size recorded out of 73. [Oliveira Table 4](https://www.nature.com/articles/3880161/tables/4) found unadjusted associations at ≥10 cm for metastasis-free and overall survival. These thresholds are different.
- Abstracts report adjusted adverse size and grade associations for overall survival in [Brown's 270 mixed-stage SEER cases](https://pubmed.ncbi.nlm.nih.gov/35144048/), adverse size but little support for grading in [117 historical cases](https://pubmed.ncbi.nlm.nih.gov/10366145/), and only directional evidence for grade in [44 cases](https://pubmed.ncbi.nlm.nih.gov/36825763/). [Gusho](https://pubmed.ncbi.nlm.nih.gov/35962783/) found no significant prognostic factors restricting to primary cases. Overlap with [other SEER reports](https://pubmed.ncbi.nlm.nih.gov/32856598/) is possible.
- [Ogura](https://pubmed.ncbi.nlm.nih.gov/22678528/) also flagged size >10 cm. [Kawaguchi](https://pubmed.ncbi.nlm.nih.gov/12599237/) used modified French grades 1 and 2. [Giner](https://pubmed.ncbi.nlm.nih.gov/36376703/) considered atypical histology and [Minami](https://pubmed.ncbi.nlm.nih.gov/32014950/) considered invasion beyond anatomical compartments. These features are not interchangeable with a high versus low registry grade. [Chiusole](https://www.frontiersin.org/journals/oncology/articles/10.3389/fonc.2020.00828/full) detected EWSR1–NR4A3 in all 23 tested cases, precluding a partner comparison.
- [Chaiboonchoe et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC13374579/) had five deaths in 12 selected cases. [Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC13374579.1/peerj-14-21497-s001.docx) gives size HR 0.99 (0.87–1.12) without explicit coefficient unit. Cellularity and EWSR1 break-apart testing cannot substitute for registry grade and identified partners. The Firth model for initial metastasis prints HR 5.28, 95% CI 1.71 to infinity and p = 0.179. These disagree if test and interval invert the same two-sided procedure. Check the method and convergence before interpreting. An error in the underlying analysis is unproven.

## Replay and limits

Run `python audit.py` offline with Python 3.11 or newer. The script checks [models](models.csv), [baseline tests](baseline.csv) and [partner counts](partners.csv) against manual transcriptions. Use `--write` to regenerate. Wald p-values use the width of printed log confidence intervals and are approximate. [Retrieval records](sources.json) include URLs, dates, hashes and overlapping Europe PMC screens. This targeted audit leaves full tables for several abstract-only series, patient overlap, grading harmonization and external validation open. It does not establish a clinical prediction rule.
