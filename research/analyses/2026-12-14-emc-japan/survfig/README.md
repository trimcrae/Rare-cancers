---
id: DOC-EMC-ULUCAKOY-OS-FIGURES
title: The two published survival curves give the same ten-month offset
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Determine which time scale the reported survival estimates use and which subgroup entries remain inconsistent.
scope: Figures 3 and 4 and Tables 1–3 of one 13-person EMC surgical series.
audience: [external reviewers, maintainers]
---

# The two published survival curves give the same ten-month offset

**The plotted events support the published overall estimates, but every plotted time is about ten months later than its counterpart in Table 1.** This holds for deaths and for the points at which follow-up ended without a recorded death. The figures do not establish which time origin is appropriate for prognosis.

See [Ulucaköy and colleagues, original article](https://pmc.ncbi.nlm.nih.gov/articles/PMC10387953/), [printed report](https://pmc-oa-opendata.s3.amazonaws.com/PMC10387953.1/PMC10387953.1.pdf), p. 1184 for statistical methods, p. 1185 for Table 1 and both curves, p. 1186 for Table 2 and p. 1187 for Table 3. The PDF confirms the visible table and plot labels. The curves divide the same 13 people in two ways. They provide two visual checks of a single cohort.

## Reading both figures

The comparison uses sorted marks within each event type. It requires no assignment of a patient's identity to a pixel.

| Months | Seven deaths | Six follow-up endings without a death |
|---|---|---|
| Table 1 | 14, 27, 32, 42, 46, 51, 74 | 19, 37, 39, 42, 47, 86 |
| [Figure 3 by size](https://pmc-oa-opendata.s3.amazonaws.com/PMC10387953.1/turkjmedsci-52-4-1183f3.jpg) | 24, 37, 42, 52, 56, 61, 84 | 29, 47, 49, 52, 57, 96 |
| [Figure 4 by chemotherapy](https://pmc-oa-opendata.s3.amazonaws.com/PMC10387953.1/turkjmedsci-52-4-1183f4.jpg) | 24, 37, 42, 52, 56, 61, 84 | 29, 47, 49, 52, 57, 96 |

Using zero-based pixel coordinates from the left edge, interpolate linearly between ticks 0 and 100. Figure 3 uses x = 117 and 660, Figure 4 uses 116 and 644. The first and last drops appear at x = 247 and 573 in Figure 3 and x = 243 and 559 in Figure 4. The [script](check.py) includes all x values. The marker near month 52 in Figure 3 coincides with a step. Figure 4 separates these two marks onto different curves. Neither pixel locations nor inferred ties have the precision of original outcome dates.

The measured times are within 0.19 months of the stated integers on this calibration. Moving each tick and each mark independently by up to one pixel gives offsets of 9.54–10.51 months in Figure 3 and 9.44–10.54 months in Figure 4, rounded to two decimals. Those are sensitivity ranges only. This discrepancy is larger than small image-reading errors. Different analysis dates or time origins and a transcription problem remain possibilities. No basis for assigning the extra ten months to any clinical phase was identified.

## What the plotted times reproduce

Under ordinary unweighted Kaplan–Meier analysis, all starting together, count deaths before censoring at a shared time. The plotted sequence gives mean follow-up 52.77 months, sample SD 19.89, median 52 and range 24–96, agreeing with Table 2. Three-year survival is 12/13 or 92.3%, five-year survival is 2592/5005 or 51.8%, and the survival curve crosses 50% at month 61.

| Group | Median in months | At three years | At five years |
|---|---:|---:|---:|
| Size below 11 cm | 84 | 100% | 80% |
| Size at least 11 cm | 42 | 83.3% | 20.8% |
| Chemotherapy recorded | 52 | 80% | 20% |
| No chemotherapy recorded | 84 | 100% | 85.7% |

These four rows agree with Table 3. **Check the month 52 tie.** If the follow-up ending displayed at month 52 actually preceded the death by a fraction of a month, the five-year estimates would instead be 50.35% overall and 75% in the smaller tumor group. Figure 3 actually steps to 80% in that group, supporting event-first handling or a later withdrawal. The code varies the ordering only as a sensitivity check.

Ordinary two-sided log-rank tests give 0.0142 by size and 0.0238 by chemotherapy. The comparisons are unchanged by adding a constant to every time, so the P values cannot distinguish the two scales. The exposure groups were clinically selected. The survival difference does not establish a treatment effect.

## Remaining subgroup problems

Two contradictions follow directly from the ordinary definition of median survival as the first time the survival curve reaches or falls below one half.

* **Male group.** A median of 56 months cannot precede 56.3% survival at month 60. Also, both sex-specific rates together permit at most four deaths by then. Survival is no greater than the proportion without a recorded death by the given date, since earlier censoring only reduces the risk sets. Five women at 75% require at least four without a death and eight men at 56.3% require at least five, even allowing rounding. Five deaths appear by month 60 in both figures. Enumerating all 1,287 possible splits of the marks into five and eight confirms that none gives both rates. No sex labels need to be inferred.
* **No recurrence recorded.** A median of 61 months cannot follow 43.8% survival at month 60. Using Table 1 recurrence assignments and the ten-month shift gives 65.625% at month 60 and 43.75% just after the month 61 death. The numerical match at a later time does not identify the source of the discrepancy.

Two further rows resemble means. This comparison assumes the Table 1 group indicators carry over to the plot times. **The radiotherapy and no-lung-metastasis groups never fall to 50%** in that reconstruction. The area under each group's survival curve to its last observation at month 96 gives these results.

| Group | Printed median (95% interval) | Reconstructed restricted mean (normal 95% interval), months |
|---|---|---|
| Radiotherapy | 75 (52.9–97.9) | 75.40 (52.90–97.90) |
| No lung metastasis | 86 (68.5–103.7) | 86.17 (68.57–103.76) |

For the mean, sum rectangular areas under the survival steps. For the variance, at each death time multiply the squared remaining area from that time to month 96 by d/[n(n−d)], with d deaths among n at risk, and sum. The last contribution is zero if the risk set is exhausted by deaths. The interval uses 1.96 standard errors either side without clipping. The near matches are compatible with a change in summary measure. They are insufficient to establish the authors' method or replace the printed cells.

Run `python check.py` offline to inspect the aggregate checks. With Pillow, `python check.py --fetch` verifies the [versioned inputs](sources.json), selected text, group indicators and pixel support near the manually selected marks. The script checks each death step along its manually read vertical span. For each censor marker it checks the vertical stroke within four pixels of the plotted center. The pixel checks do not automate curve interpretation. This exploratory AI reading needs independent human verification. Check the original survival output for event definitions, time zero, exact follow-up, the 60-month subgroup estimates and whether means replaced unavailable medians before using these estimates comparatively.
