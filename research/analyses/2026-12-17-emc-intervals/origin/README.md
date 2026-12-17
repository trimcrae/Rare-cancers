---
id: DOC-EMC-INTERVALS-ORIGIN-20261217
title: How much can rounding explain in reported local recurrence?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Test which subgroup changes fit the printed risk table and how assumptions affect the answer.
scope: Reanalysis of published aggregate numbers. Methods and patient records remain unavailable.
audience: [external reviewers, maintainers]
---

# How much can rounding explain in reported local recurrence?

Only **two more local events** appear between five and ten years in the [Italian cohort, Figure 2C](https://link.springer.com/article/10.1245/s10434-020-08737-7/figures/2). That makes an unusually strong check on the [subgroup table](https://link.springer.com/article/10.1245/s10434-020-08737-7/tables/2). It also makes a large change in the estimate for 13 women easy to overinterpret. At ten years just **three people across the entire cohort** were still at risk.

## Test and attempted refutation

The [figure](https://media.springernature.com/full/springer-static/image/art%3A10.1245%2Fs10434-020-08737-7/MediaObjects/10434_2020_8737_Fig2_HTML.png) shows 6, 7, 8 and 8 cumulative events at 60, 80, 100 and 120 months. An independent AI reading agreed with the [transcription](../../2026-12-17-emc-local/paioli/risk.csv). Assume the same start, simple unweighted Kaplan–Meier estimates without delayed entry, consistent censoring and endpoint definitions, complete sex groups, and the same treatment of events at each boundary. These conditions remain unconfirmed.

- One local event among 13 women would put the estimate at or below 12/13. Thus 100% at five years requires zero earlier events. Men go from 82% to 82%. With at most 18 still at risk even one additional male event would lower that estimate by over four percentage points. Both events would have to be among women.
- With one event at each of two decreasing risk counts r and s, remaining survival is (r−1)(s−1)/(rs). Ties can be expanded into consecutive factors. [Exact enumeration](check.py) includes zero, one and two events. There is no value rounding conventionally to the published 55%. The nearest values on either side are 53.333…% and 55.555…%. The latter misses the rounding boundary by just 1/18 of a percentage point.
- **The stronger allegation fails.** Dropping the decimals permits 55%. A counterexample proposed by a separate AI reader and checked here uses total risk counts of 65, 63, 49, 42, 32, 25, 14 and 9 just before the eight events. Corresponding female counts are 13, 12, 10, 9, 9, 7, 6 and 3. That gives 86.175% and 71.128% overall, 82.072% for men at both times, and 100% and 55.556% for women. Every displayed risk, event and censor total through month 120 permits this sequence. Allowing a third event across a different boundary also admits nearest rounding for the female value alone.
- This constructed example addresses the six point labels only. It cannot recover exact step dates, actual data, confidence intervals or all strata jointly. The [other rows](landmarks.csv) constrain how the same two events could be distributed. Among 55 patients with recorded tumor size both size groups have unchanged local estimates. Both events would therefore have to be outside those rows. One event in each younger age group can account for both declines. The printed age ≤50 interval of 76–93% still excludes the ten-year estimate of 50% under any routine rounding. See [the earlier check](../../2026-12-17-emc-local/paioli/README.md). Do not derive a treatment effect or prognosis from these constraints.

The [2014 abstract](https://web.archive.org/web/20220322162826/https://ascopubs.org/doi/abs/10.1200/jco.2014.32.15_suppl.10589) and the [later report](https://pubmed.ncbi.nlm.nih.gov/32572850/) count 35 relapses with different definitions of the reported subgroups. The later series does not settle the [47-month survival wording](../../2026-12-17-emc-reconciliation/resection/README.md). We found no public correction in the inspected records. The later paper remains partial. Next seek the full methods and sex-specific event and censor counts around 60 months, the rounding convention, missing sizes and the original interval output. Human source verification remains pending.

See [claim comparisons](checks.csv), [receipts](sources.json) and [plan](plan.txt). Run `python -B check.py` here, optionally passing the raw receipt folder for hashes and HTML checks.
