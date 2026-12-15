---
id: DOC-EMC-FIRST-TRIAL-MEDIAN
title: A possible prior treatment history for the only EMC responder in the initial trial
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Challenge the proposed linkage using alternate figure files, survival conventions and possible allocations.
scope: First IMMUNOSARC soft tissue phase II group, Figure 3 and the previous antiangiogenic row of Table 3.
audience: [external reviewers, maintainers]
---

# Did the person whose tumors shrank have previous antiangiogenic treatment?

**The numbers support prior exposure if the figure and table use the same observations and a standard Kaplan–Meier median.** This is a conditional reconstruction. The article gives no direct statement identifying the person's treatment history. The earlier drug, prior response, treatment order, sites and duration of shrinkage are unknown.

## Three checks on the proposed link

1. **Find the right row.** [Martin-Broto et al., Table 3 on PDF p. 7](https://pmc-oa-opendata.s3.amazonaws.com/PMC7674086.1/PMC7674086.1.pdf#page=7) reports median time alive without progression of 15.5 months among people who had previously received an antiangiogenic drug. This is a baseline characteristic. Ignore the other 15.5 in the molecular analysis on p. 8, which includes both phases. Page 3 gives enrollment as the time origin. Figure 3 on p. 6 also reports central follow-up of 49 participants. [Supplement, pp. 7 and 9](https://pmc-oa-opendata.s3.amazonaws.com/PMC7674086.1/jitc-2020-001561supp001.pdf#page=7) identifies SPSS 26 and 11 previously exposed participants among 52.
2. **Find a possible event.** A Kaplan–Meier curve can drop only at an event. With the [first crossing rule](https://raw.githubusercontent.com/CamDavidsonPilon/lifelines/master/lifelines/utils/__init__.py) there must be an event near 15.5. In the [journal's chart](https://jitc.bmj.com/content/jitc/8/2/e001561/F3.large.jpg), count nine rows down. The end of the dark blue EMC bar is near 15.5. The star indicates response. The absence of an arrow is consistent with a progression event. The nearest alternatives end near 14.9 and 16.3. Even allowing all arrows to be candidate events leaves only that one bar. [The article](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/) names a single EMC partial response.
3. **Could a median fall between events?** [One common alternative](https://stat.ethz.ch/R-manual/R-devel/library/survival/html/quantile.survfit.html) uses the midpoint of a flat segment exactly at 50%. With at most 11 people, an ordinary unweighted Kaplan–Meier estimate rounding to the reported 73% at six months can only be 35/48 or 8/11. Neither can reach exactly 50% later. [Code](check.py) tests all 4,094 possible sequences of progression or censoring for 1 through 11 participants, allowing the six-month boundary anywhere. Tied events can be processed successively before same-time censorings. The result does not depend on the order of the plotted bars for this test.

## Can the published summaries disprove the link?

The [other analysis](../esmo/README.md) checks whether people can be divided into subgroups compatible with the medians and percentages. We also tested two deliberately chosen **synthetic assignments**. Both give medians rounding to 15.5 and 4.4 months, six-month estimates rounding to 73% and 41%, and a two-sided log-rank P value rounding to 0.27 as printed. One places just the EMC responder in the previously exposed group and the other places all four there. These are examples of ambiguity. Neither recovers patient records. We treated the top 22 bars as extending beyond six months and assumed distinct ordered times, using the PDF reading at tolerance 64. Alternate ties and pixel readings could change the results. We did not fit confidence limits or survival after progression.

**Check against a different endpoint.** Taking all six stars and counting from enrollment would give a first crossing near 15.5 months. Table 3 gives 11.7 for responders. Page 3 explicitly says response analyses used a landmark, which can change the starting time and who is included. We could not verify its timing. Do not match that row to the original time axis. Prior therapy was known at entry. A different time origin, subgroup, data cutoff, smoothing, nonstandard interpolation or error in the published summary or plot could still defeat the proposed exposure link.

## Reproduction

We measured the [journal image](https://jitc.bmj.com/content/jitc/8/2/e001561/F3.large.jpg), [PMC image](https://pmc-oa-opendata.s3.amazonaws.com/PMC7674086.1/jitc-2020-001561f03.jpg) and [PDF, p. 6](https://pmc-oa-opendata.s3.amazonaws.com/PMC7674086.1/PMC7674086.1.pdf#page=6). These are three renderings of one chart. The 0 and 25 month columns are 28 and 1272, 17 and 756, and 36 and 997 respectively. We checked all 49 bars, the legend, arrows and stars visually. Sampling the last blue pixel alone mistakenly includes the star. We required a horizontal run of at least five similar columns, tested three color tolerances and shifted each axis end and each bar end independently by up to three pixels. Only row nine can round to 15.5 in every reading. The ten distinct baseline medians in Table 3 each have at least one candidate event under these allowances. This is a compatibility test, not a simultaneous fit. The [measurements](measurements.csv) use image coordinates from the top left. Arrow and star labels are manual AI readings shared across files.

[Plan](plan.txt) · [Public sources and hashes](sources.json). No linked correction surfaced in the PubMed record or the Crossref update field checked. The journal figure was accessible. Its article and PDF endpoints were rate limited and IBM reference files inaccessible. Run `python -B check.py` offline and supply a raw directory for the original-source checks. The next decisive evidence would be a published count of earlier antiangiogenic exposure among the four EMC cases by best RECIST result, with confirmation of the analysis dates and median convention. Independent human review is still needed. Do not combine this observation with the [later cohort](../expansion/README.md) or infer that sequencing treatment in a particular way is beneficial.
