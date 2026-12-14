---
id: DOC-EMC-AIBA-FIRST-EVENTS
title: What timing can the Nagoya data support?
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Reconstruct the denominators and test if rounding alone can explain dates.
scope: Twenty patients with pulmonary metastases across sarcoma types, five with pneumothorax.
audience: [external reviewers, maintainers]
---

# Fifteen episodes of lung collapse in five people

[Aiba et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC8284672/) compare events near the lung surface (subpleural) with those from deeper lesions (central). These are locations assessed on baseline CT. **The 23 in row 8 counts lung deposits. The 18 and five are counts by location.** The study gives no paired tumor diameters for this person. [The diagnosis is unresolved](../jp/README.md).

## Three different units

- [S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8284672.1/pone.0254866.s001.docx) has 285 baseline lung lesions **in total** in 20 people, a mean of 14.25. Counts, population standard deviations and location combinations reproduce the Results. Seventeen people had lesions of both types. Thirteen have an extrapulmonary site listed. The Methods describe excluding 12 with extrapulmonary metastases from 32. Exclusion of those with only extrapulmonary disease or different assessment dates could explain this wording. Do not assume a lung-only cohort.
- The article gives 12/171 near the surface and 3/114 deeper. Treating those event counts as if each used a different baseline lesion reproduces Pearson P = 0.1043. But S1 footnote 1 explicitly describes two events in the **same** cavity, and Figure 3 describes a recurrence at the same place. A new lesion appearing on treatment also need not be a baseline lesion. Counts of episodes per baseline lesion do not reveal how many distinct lesions ruptured.
- The first events near the surface came at two weeks, three weeks and either eight months (Results) or nine months (S1). Deeper events first occurred at three and 20 months. The median across all five was three months either way. All ten additional events belong to the three people who restarted therapy. Two of them account for 11 of 12 near-surface events. Treatment restarts, time off drug and varying follow-up limit comparisons.

**How robust is “earlier”?** The near-surface first events have ranks 1, 2 and 4 out of five. Under hypothetical exchangeability of labels among these five cases, four of the ten ways to select three ranks have rank sums at least two away from the expected sum of nine, matching or exceeding the observed distance. The first two events were early but the groups overlap. This is a descriptive check conditional on having an event. It cannot estimate time-dependent risk in all treated patients.

## Can a one-week gap span two month labels?

The [public author reply](https://journals.plos.org/plosone/article/peerReview?id=10.1371/journal.pone.0254866) gives detection-to-rupture intervals in row order of 19 months, three months, one week, same day and one week. Row 2 already had a cavity, so its biological onset predates treatment. Row 4 allows no advance warning. For row 8, footnote 3 also gives a week from stopping treatment to collapse.

- Rounding elapsed time to the nearest month permits a cavity at month eight and collapse at month nine just seven days apart. If **both** one-week gaps are exact and all clocks start together, detection and cessation coincide. Those events cannot round to eight and nine respectively if the nine treatment months mean time to cessation.
- If one week is approximate, hypothetical detection on day 255, stopping on day 260 and collapse on day 264 give eight, nine and nine with a month of 365.25/12 days. This example shows why the small discrepancy alone is inconclusive.
- Across constant months of 28, 29, 30, 365.25/12 and 31 days, a cavity at six months and collapse at nine cannot be four to ten days apart on that same rounded clock. Different lesions, observation versus onset, different clock conventions or a revised date remain possible. The earlier preprint's six-month entry and the final footnote agree. The eight-month entry needs clarification. Do not infer a treatment duration with lung control, a drug cause or a reliable warning interval.

Run `python -B check.py` for the [counts](counts.csv), [event series](../jp/events.csv) and sensitivity checks. Supply a folder with s1, PMC8284672 and review matching [these hashes](sources.json) to check the source data with lxml. [Crossref metadata](supplement.json) also verifies the supplement belongs to the article. See also the [response tables](../consistency/README.md) and [citation follow-up](../citeaiba/README.md). Source readings are AI checks pending independent human review.
