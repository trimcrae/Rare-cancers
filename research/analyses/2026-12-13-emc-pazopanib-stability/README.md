---
id: DOC-EMC-PAZOPANIB-STABILITY
title: What did stable disease mean in the EMC pazopanib trial?
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Recover a comparison within stable disease from the published trial tables and test what it can support.
scope: Exploratory reconstruction of aggregate response and progression-free follow-up in GEIS-32.
audience: [external reviewers, maintainers]
---

# What did stable disease mean in the EMC pazopanib trial?

**Shelve the standalone paper. Keep the finding for the clinical evidence review.** In this trial of pazopanib for advanced extraskeletal myxoid chondrosarcoma (EMC), 16 people were classified as having stable disease. Two charts together imply that eight of them had some measured tumor shrinkage. At the 20-month mark, **six of those eight** were still being followed without recorded progression or death. Among the eight without recorded shrinkage, **one** was.

This is a calculation from published group totals. It requires the two charts to follow the same 22 people in the same way. We cannot tell when the tumors first shrank. Someone whose disease stayed under control longer could simply have had more scans and more chances to show a decrease. These data cannot tell a person whether to stay on treatment after a scan. They do not separate lung tumors from other sites.

## The comparison the two charts allow

The [2019 trial abstract](https://pubmed.ncbi.nlm.nih.gov/31331701/) counts 26 people who started treatment, 23 who met the modified analysis criteria, and 22 evaluable for response. On printed page 5 of the [original appendix](https://ars.els-cdn.com/content/image/1-s2.0-S1470204519303195-mmc1.pdf), Figure 1A sorts 22 by the formal scan response category (RECIST). Figure 1B sorts 22 by whether the investigators recorded tumor shrinkage. Both show time from trial inclusion to progression or death, called progression-free survival (PFS).

| Within the stable category | At entry | Month 10 | Month 20 | Month 30 | Month 40 |
|---|---:|---:|---:|---:|---:|
| Shrinkage recorded | 8 | 8 | 6 | 1 | 1 |
| No shrinkage recorded | 8 | 5 | 1 | 1 | 0 |
| Published stable total | 16 | 13 | 7 | 2 | 1 |

Each cell counts people still under observation without a PFS event at the printed time. The groups are assigned retrospectively. The entry column does not imply shrinkage at entry. When observation ends without an event, the study calls that censoring. **No stable case was censored through month 20.** The corresponding numbers of events were two and seven. Four stable cases were censored in the next interval. The month 30 and 40 counts therefore cannot be read as estimates of the chance of remaining progression-free.

### How to check the subtraction

1. All four partial responses left the risk table by censoring before the month 30 marker. In B, **every** censoring through that marker is in the shrinkage group. Thus those four belong there if the records and censoring match.
2. Both cases called refractory in A had events by the month 10 marker. Nobody in B's shrinkage group left by then. Both refractory cases must be in the group without shrinkage.
3. Remove the partial response row from the shrinkage row at each time. Remove the refractory row from the no-shrinkage row. At month 20 the counts are 7 − 1 and 1 − 0. This extends the [earlier count of decreases beyond formal response](../2026-12-13-emc-audit/treatment/README.md).

[All five printed rows](figure-ab.csv) encode numbers at risk and the parenthesized censor counts in the preceding interval. For each interval, departures minus censorings give events. The calculation allocates each type of departure and those still present at the last marker across the two classifications, using every feasible whole-number split. There is **one** solution for the [aggregate counts](stable.csv). Nothing identifies individual histories. If membership, the endpoint, the clock or the censor rules differ, the joint table need not follow.

[Removing information](alternatives.csv) tests how much the later columns matter. Stopping at month 20 leaves two solutions, 6/8 versus 1/8 or 7/9 versus 0/7. Ignoring the censor counts leaves four allocations using all columns and eight using only the first three. The direction holds in each. The [independent figure check](figure/README.md) also compares the artwork and the overlapping ten-tumor subset in Figure 2C and Table 3. Neither published P value for A or B tests the new comparison.

## Could an early scan have told us this?

Thirteen of the 16 stable cases remained under observation at month 10. Eight were eventually labeled with shrinkage and six of these eight remained at month 20. Five were labeled without shrinkage and one of the five remained. Suppose the label means a decrease at any point and everyone still under observation had comparable earlier scans. Two very different histories fit the same published totals.

| Hypothetical situation at month 10 | Still followed without progression at month 20 among those already showing shrinkage | Among everyone else still followed at month 10 |
|---|---:|---:|
| Four decreases already seen, including both later events in that group | 2 of 4 | 5 of 9 |
| Four decreases already seen, including neither later event in that group | 4 of 4 | 3 of 9 |

If *k* of the eight decreases were known by month 10, between max(0, *k* − 2) and min(*k*, 6) of those *k* were still at risk at month 20. [Every feasible count](timing.csv) is included. For one to four early decreases, the comparison can go either way. For five to eight, the early group always has a higher fraction. With zero, there is no comparison. Five is an arithmetic bound on a count in this dataset. It has no clinical threshold meaning.

Months 10 and 20 were chosen after reading the tables. They are the two follow-up columns before any stable case was censored. Even full timing information for the 13 would leave selection by the eventual response category. A first-scan analysis must use only information available on that date. Measurement variation, baseline growth rate and using the same scans to define shrinkage and progression could all matter. Everyone received pazopanib. No comparison with an untreated group, effect on symptoms, survival benefit or treatment recommendation follows.

## Could a genetic subtype explain the split?

The [trial investigators' review](https://pmc.ncbi.nlm.nih.gov/articles/PMC7563993/) mentions three tumors with the TAF15 fusion partner and no formal responses among them. If A and B are contained in the 23-person molecular panel C, at most three such cases could be among the 16. [Removing any zero to three cases](deletions.csv) leaves the observed difference in the same direction. Even the most unfavorable removal gives 3/5 versus 1/8. This checks whether a few cases can account for the whole difference. Other biological differences and chance remain plausible.

There is a second, conditional consistency check. Through month 30 the pooled A/B and C tables differ only by one more early event in C. If nested with identical follow-up, the sole event between months 20 and 30 falls in the stable, shrinkage and TAF15 categories. This is compatible with no formal TAF15 response. The [prior molecular analysis](../2026-12-12-emc-lung/trial/geis-review.md) covers only ten tumors, including two TAF15 cases. It cannot settle the full cohort. Keep this conditional calculation separate. Panel C shows a censor mark after month 30 where its table prints zero for that interval. A and B agree and neither depends on C.

## What changes in the evidence review?

- **The published one- and two-year estimates are numerically plausible.** In [the earlier citation audit](../2026-12-13-emc-audit/citations/claims.csv), W06 was unresolved. [Reconstructing pooled PFS](overall/README.md) from the 23-person panel yields 73.91% at 12 months and 39.75% at 24 months, which round to the quoted 74% and 40%. Both 22-person panels yield 77.27% and 41.56%. The curves support a median near 19 months. Count this as partial corroboration. The correct analysis set, confidence interval, corrected text and W07 overall survival percentages still need verification. Do not allege an error in those percentages.
- **The change from one response to four is real in the reports. Its explanation remains open.** The [2017 abstract](https://doi.org/10.1200/JCO.2017.35.15_suppl.11062) counted 1/20, the later report 4/22. Even if the original 24 entrants were among the final 26, the assessable sets can change. [One counterexample](falsify/challenge.md) keeps all 19 shared assessments unchanged. If all 20 stayed, at least one response classification must have changed. No delayed response is established. The [registration check](protocol/README.md) also finds different planned denominators, 21 and 24, both requiring at least three responses. The [timing search](delay/README.md) and [article and correction search](paper/README.md) cannot establish an amended rule, first-stage result or reversal of the formal verdict.
- **Keep the groups separate when extracting evidence.** Record a measured decrease, a formal response, a site-specific outcome and the time of assessment separately. The [prior literature check](prior/prior.md) found discussion of response and PFS but no explicit within-stable split in the material inspected. The full corrected report and some citing texts remain unavailable or unevaluated. Priority is unknown.

## Next step and stopping rule

Reopen if the corrected report, a new public dataset or a trial table specifies the timing and definition of shrinkage. The smallest useful table would show how many of the 13 had already shown a decrease by month 10, how many lacked adequate scans and how many in each group remained at month 20. This would resolve the timing example only. For a clinically useful study, classify everyone at a prespecified common scan using information to that date, account for earlier deaths and progression, report missing scans and measure subsequent outcomes. Separate changes in lung lesions from changes elsewhere and record pretreatment growth. Seek independent confirmation before testing clinical use.

Until those inputs appear, leave this analysis as an extraction example. The next public-data search should prioritize dated scans before and after treatment in the [lung outcome series](../2026-12-13-emc-lung-outcomes/README.md). Count only comparable serial measurements with a treatment start and identifiable site. Exclude incomparable scans with reasons. Avoid another unrestricted search for the same trial narrative.

## Reproduction and review

From this directory run `python -B replay.py` for the offline enumeration, alternatives, timing, removals, independent transcription, pooled PFS arithmetic, overlap and design checks. Run `python -B replay.py --pdf PATH_TO_SUPPLEMENT` to check the [source digest](sources.json), extract the printed numbers and test plotted heights, axis positions and event order. Tested with Python 3.12, Poppler pdftotext, PyMuPDF 1.26.6 and NumPy 2.3.5. Only source inspection needs the last three. `python reconstruct.py --write` regenerates the four derived CSVs. Inspect axes, labels and subset alignment visually as well.

[Analysis choices](plan.txt) were exploratory. A lead and six parallel Codex agents worked from ae7509563f on 13 December 2026. The separate checks covered design, timing, overlap, source access, prior literature and a fresh figure reading without the lead's counts. Initial source and figure work ran from approximately 22:56 to 23:04 UTC, followed by integration and cross-checks. Default inherited settings were used. Usage and remaining capacity were unavailable. These are AI checks on shared public evidence. No independent human review or additional patient cohort is represented.
