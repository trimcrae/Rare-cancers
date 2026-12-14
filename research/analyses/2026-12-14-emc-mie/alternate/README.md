---
id: DOC-EMC-MIE-ALTERNATIVE-SURVIVAL
title: Does grouping follow-up explain the reported five-year survival?
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Challenge the 82.1 percent feasibility check using two alternative survival estimators.
scope: The Mie series of 11 people with extraskeletal myxoid chondrosarcoma and synthetic calculations.
audience: [maintainers, external reviewers]
---

# Does grouping follow-up explain the reported five-year survival?

**A conventional grouped life table still cannot produce 82.1% at an interval boundary for 11 or fewer people.** Interpolation can change that conclusion. The estimator used in the article remains unknown.

## Which patients does the summary describe?

The [Japanese publication overview](https://doi.org/10.15106/J00764.2011288556) opens with 11 patients, six men and five women. It lists six wide resections, four marginal resections and one person treated with radiation alone. It gives “5年累積生存率は82.1%” (five-year cumulative survival was 82.1%) in the same sentence as the final status counts. The next sentence explicitly excludes one patient presenting with lung metastasis from **disease-free** survival. The overview does not assign that exclusion to cumulative survival, identify its estimator, or attribute the 82.1% to an earlier study.

[Printed page 513](https://webview.isho.jp/cover/first?img=J00764.2011288556.png) identifies 11 treated cases, describes evaluating their survival, shows 11 rows and credits an earlier meeting. The [Japan Link Center record](https://api.japanlinkcenter.org/v2/dois/10.15106/J00764.2011288556) and [National Diet Library entry](https://ndlsearch.ndl.go.jp/books/R000000004-I11125713) do not supply an alternative study size. The summary's status counts adding to 13 is insufficient evidence for an analysis of 13. The remaining pages were unavailable to verify the references or survival methods.

## Alternative estimators

Assume one baseline cohort of up to 11 unweighted people, one terminal event per person at most and no late entry. Use all possible event and withdrawal patterns, allowing any event dates and ties. Round only the final percentage to one decimal place.

| Method | Distinct possible values | Nearest below 82.1% | Nearest above |
|---|---:|---:|---:|
| Actuarial life table, completed intervals | 7,480 | 81.8182% | 83.3333% |
| Exponential of the negative Nelson–Aalen cumulative hazard | 7,188 | 81.8731% | 82.6208% |

The [life table](https://search.r-project.org/CRAN/refmans/KMsurv/html/lifetab.html) counts withdrawals as contributing half an interval. For an interval beginning with `r` people, `d` deaths and `w` withdrawals, the [implementation](https://raw.githubusercontent.com/cran/KMsurv/master/R/lifetab.R) multiplies survival by `1 − d/(r − w/2)`. With one death overall, the effective denominator is an integer or half integer. The closest denominators are 5.5 and 6. With at least two deaths, survival cannot exceed 9/11, since withdrawals can only reduce the denominators compared with retaining everyone until death. With zero deaths it is 100%.

For the [Nelson–Aalen alternative](https://stat.ethz.ch/R-manual/R-devel/library/survival/html/survfit.formula.html) (stype 2, ctype 1), sum `d/r` at each event time and exponentiate the negative total. The nearest hazard sums on the two sides are 2/10 and 1/11 + 1/10. The script uses exact fractions until exponentiation.

### Why the restriction to interval boundaries matters

As a synthetic counterexample, start 11 people in three successive two-year intervals. Two withdraw in years 0–2 and none die. Nine enter years 2–4, with one death and zero withdrawals. Survival at four years is 8/9. Eight enter years 4–6, one dies and three withdraw. Survival at six years is (8/9) × (11/13). Linear interpolation halfway between those estimates at five years gives 32/39 or 82.0513%, which rounds to 82.1%. The example deliberately uses hypothetical dates that differ from the table. It shows the limitation of the arithmetic test. There is no evidence that this procedure was used in the Mie study.

Run `python alternatives.py` in this directory. Optional arguments are folders of cached files named by [source ID](sources.json). This is an exploratory AI check. Verify pages 514–516 for estimator, population, time points, interpolation and printed value before deciding whether there is an error in the paper, in the summary or neither.
