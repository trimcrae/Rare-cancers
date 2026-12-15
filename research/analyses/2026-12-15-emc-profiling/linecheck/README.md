---
id: DOC-EMC-CHIUSOLE-RISK-SETS-20261215
title: Who was compared with patients given chemotherapy?
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Bound first-line outcomes by lung history and test a reading of the survival comparison.
scope: Chiusole 2020 and related sources, with a synthetic comparison for the palliative chemotherapy row.
audience: [external reviewers, maintainers]
---

# Who was compared with patients given chemotherapy?

**The published survival statistic is too precise for a simple comparison of 20 treated and six untreated patients with metastases under conventional assumptions.** A larger comparison group can reproduce the row. The paper does not specify enough to identify the fitted population. The estimate should not be used to tell someone with metastatic EMC that treatment shortened survival.

## First-line outcomes

[Chiusole et al., Methods and Results, pp. 2–4](https://pmc-oa-opendata.s3.amazonaws.com/PMC7308468.1/PMC7308468.1.pdf) reviewed 59 people from Padova and Villejuif. The [2025 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12504171/) calls this a trial in the first-line paragraph. It was a retrospective review of a database maintained prospectively.

- Of 26 people with metastatic disease, 20 received chemotherapy for it. The first-line anthracycline group contained 11, four on doxorubicin alone and seven on combinations. Ten were evaluable. **One had partial response and five had stable disease**. Those six together give 60% disease control. Across first-line regimens the reported 50% is consistent with [nine of 18 evaluable](../../2026-12-13-emc-audit/coherence/README.md). Nine months was the reported median progression-free survival with first-line chemotherapy. No separate duration for the anthracycline subgroup was given.
- If the 11 belong to the same 26, only four of the 26 could lack lung involvement using the Results count of 22. Under Table 1's count of 23, at most three could lack it. Enumerating allocations gives the following ranges. Lung involvement may have been recorded before or after a treatment course.

| Among the 11 on first-line anthracyclines | Evaluable | Partial response | Stable | Controlled |
|---|---:|---:|---:|---:|
| Lung history if 22 of 26 | 6–10 | 0–1 | 1–5 | 2–6 |
| Lung history if 23 of 26 | 7–10 | 0–1 | 2–5 | 3–6 |
| Combination therapy regardless of site | 6–7 | 0–1 | 1–5 | 2–6 |

These are separate limits. We cannot assign the partial response to either drug regimen, establish that it occurred in anyone with lung disease, or infer change in a lung lesion. Molecular analysis confirmed EWSR1–NR4A3 in all 23 tested out of 59. The other 36 could accommodate every treated patient. The identical number 23 for lung involvement in Table 1 does not link the groups.

## Testing the survival comparison

[Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC7308468/#T4) gives a hazard ratio of 3.856 (95% interval 1.349–11.020, p=0.012) for palliative chemotherapy. The separate narrative gives medians of 72 and 81 months and p=0.009. The figure on metastatic sites does not show treatment assignments. The article describes several time origins. Without the populations, time origins and coding, the comparisons cannot safely be equated.

Assume unweighted univariate Cox models with fixed groups, one death at most per person, standard model-based 95% log-Wald intervals and Breslow or Efron handling of ties. Allow for rounding at every printed endpoint. Require the same underlying 20 deaths and site classification across analyses, and no delayed entry. Some people may be absent from an analysis. The test gives deliberately loose upper bounds.

1. **At most 17 deaths in metastatic patients.** Table 4's mixed-site comparison against no metastases has interval 1.779–24.970. Even widening by 0.0005 on each side gives a log coefficient variance at most 0.45424. Recode mixed as reference. The coefficient for no metastases changes sign with unchanged variance. Its diagonal information is a sum of weighted binary variances p(1−p), at most the sum of p, which equals the observed deaths in the no-metastasis group at the fitted score equation. The diagonal of the inverse information is at least the reciprocal of that diagonal information. Thus at least three of the 20 deaths were in people without metastases.
2. **Too little information with six untreated.** Work backward over the deaths. When r deaths remain including the current one, at least k = max(0, r − 6) treated people still have to be at risk. There are at most six untreated. The treated share of the weighted risk set is at least p = 3.8555k / (3.8555k + 6). Efron's fractional removal within a tied set reduces the effective treated count by at most one per preceding substep. Breslow removes none within a tie. The maximum information contribution is q(1−q), with q = max(0.5, p). Summing through 17 deaths gives at most **3.40313**. The printed chemotherapy interval requires at least **3.48178**, from (2 × 1.959964 / log(11.0205 / 1.3485))².
3. **What could change this result?** One additional untreated person or one additional metastatic death makes this bound inconclusive. Including people without metastatic disease in the comparator is another possible explanation. [Synthetic risk sets](synthetic.csv) starting with 20 versus 39 reproduce the printed hazard ratio, both limits and Cox p-value. They were constructed to test feasibility only. They are unrelated to individual records, do not reproduce the separate p=0.009, and make no claim about actual follow-up or the other rows. Time-dependent treatment, different event definitions, alternative variance estimators or different interval methods require a new check.

The analysis does not establish an error. **Next verify the numbers at risk and deaths by treatment, whether the untreated group included localized cases, the time origin, and whether the p-values used the same people.** Baseline severity and treatment selection also matter. Keep the prior clinical letter unchanged.

## Coverage and reproducibility

[Plan](plan.txt) · [Retrieval receipts and search strings](sources.json) · [Calculations](check.py). Run `python -B check.py` offline. Supply an archived source directory for hashes and checks of the key article rows. AI review included the printed PDF. Independent human verification is pending.

- Evaluated the full article and 2025 review, PubMed author and Europe PMC topic records, Crossref title/author records, HAL and Padova search results. The [previously inaccessible Padova landing page](https://www.research.unipd.it/handle/11577/3341725) yielded a PDF byte-identical to PMC. Its publication is the same 59-person series. The article points to the paper or supplements for data. PMC lists the article and four figures. No relevant linked correction or additional data file appeared in Crossref updates, Figshare, DataCite or BioStudies by DOI.
- Reused the prior [version search](../../2026-12-13-emc-trials/italy/coverage.md), [Figure 4 analysis](../../2026-12-14-emc-series/italy/README.md) and [TrObs overlap review](../../2026-12-13-emc-audit/overlap/README.md). The [fusion testing paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC7175964/) has 14 EMC table rows across different assay comparisons and three workbooks of fusion results. They do not supply linked chemotherapy outcomes. Do not count rows as distinct patients.
- The [LSM14A case](https://doi.org/10.1002/gcc.23090) abstract describes slow metastatic progression. The HAL and Wiley copies remained inaccessible. No study link verified. This targeted check does not resolve the other missing texts in the older reviews.
