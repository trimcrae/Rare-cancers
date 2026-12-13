---
id: DOC-EMC-PFS-BENCHMARK-2013
title: Six-month PFS and the published 2013 anthracycline series
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Check agreement of reported outcomes before using a historical benchmark.
scope: Public reanalysis of aggregate figure and printed observations, without inference of treatment effect.
audience: [external reviewers, maintainers]
---

# The same median can conceal different six-month estimates

**Status on 13 December 2026. Unresolved.** [Stacchiotti et al. (2013)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3879193/) reported 11 patients with advanced, NR4A3-rearranged extraskeletal myxoid chondrosarcoma (EMC) treated with anthracycline-based chemotherapy. While checking whether lung-only disease could be linked to response, I compared the patient table with the published graph. Both support an eight-month median under plausible readings. The difference at six months is large enough to matter for a historical benchmark.

## A check that requires no model fitting

[Table 2, page 3](https://doi.org/10.1186/2045-3329-3-16) gives progression-free survival (PFS) in months. The footnote and Results identify three patients censored at complete surgical resection. Their follow-up toward this endpoint stops without recording progression at surgery. The printed times are 5, 5 and 7 months. I verified these in both the publisher PDF and [Europe PMC XML](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3879193/fullTextXML).

Holding the printed times fixed, the only two records ending in month five are both censored. A standard Kaplan–Meier curve therefore **cannot fall at month five**. [Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC3879193/#F2) shows a large drop there.

| Reading | Six months | Median | Counts remaining after months 2, 4, 6, 8, 10 |
|---|---:|---:|---|
| Published Results | 50% | 8 months | Figure prints 10, 7, 5, 1, 0 |
| Figure at month six, measured directly | About 52% | About 8 months | Same figure |
| Table times with every unstarred row treated as an event | 7/11 = 63.6% | 8 months | 10, 7, 5, 1, 0 |
| Closest mathematical fit to figure at fixed times, free status assignment | 40/77 = 51.9% | 8 months | 10, 7, 5, 1, 0 |

The two calculations are sensitivity checks. Neither identifies the true patient histories. The published 50% may be a coarse summary of the graphed value.

The [replay](check_2013.py) enumerates all 2,048 event or censoring assignments with 11 entrants, no delayed entry, printed integer times and events before censoring at ties. All 256 retaining the starred censors give at least 63.6% at six months. Among all assignments, two reproduce every digitized plateau within 0.5 percentage points. Both imply censoring at months 4, 7 and 7. The same two pass at five percentage points. Neither respects the three starred marks. This provides a diagnostic pattern only. The repository's earlier risk-table-anchored approximation inferred just two censors despite passing the median check. The paper describes at least three.

## Could precision or denominator choice account for it?

- **Nearest month.** No exit can cross the six-month landmark with rounding error of at most half a month. The four earliest times are 2, 3, 4 and 4. These end no later than the two early surgical censors. Even counting all four as events gives 7/11. Hypothetically excluding the one response-unevaluable case at month two raises that minimum to 7/10. The paper describes PFS for the entire group.
- **Full month stress test.** With errors up to one month inclusive, if five remain immediately after month six, all six records originally ending by month five must still have exited and no others can exit by then. For the lowest six-month survival count all four unstarred early exits as events. Put the two earliest events before both surgical censors and the two later events after them. This ordering is most unfavorable because the last two events use the smallest possible risk sets. The lower bound is (9/11) × (5/7) = 45/77, or 58.4%. If the risk count instead refers to immediately before any month-six events, a seven-month event could move exactly to month six. The example in [the output](result.txt) reaches 36/77, or 46.8%, with four left afterward. This weakens the bound under that convention. It does not reproduce the entire curve.
- **Binary counts differ from survival estimates.** With printed times and all unstarred exits counted as events, five are observed beyond six months. The two early operations leave binary month-six status unknown under that endpoint. Hypothetical completions give 5, 6 or 7 of 11. A crude fraction with a different denominator cannot be assumed to be the plotted estimate.

The [2025 IMMUNOSARC II abstract](https://doi.org/10.1200/JCO.2025.43.16_suppl.11513) gives a 50% null without documenting its derivation. The [cohort protocol and source audit](../endpoint/README.md) provide clinical context and a two-stage rule. The background paragraph cites a different chemotherapy series. The [2026 review](https://doi.org/10.5603/ocp.108816) repeats the Italian six-month figure on page 2, citing the original as reference 11. The protocol does not attribute the trial’s 50% null to the Italian series. No reconstructed estimate should replace it. Before using this historical comparator, request clarification of PFS origin, unrounded event and censoring counts by interval, analytic population and estimator. The exact-title Europe PMC and Crossref DOI metadata checks did not surface a correction. No external contact was made.

## What the rows say about lung-only disease

- Four people had only lung listed at chemotherapy. Two had stable disease and two progressed. Among the seven initially localized cases, three had only lung listed at chemotherapy, two stable and one progressing. All four partial responses occurred in the six evaluable patients with other distributions. One additional patient was unevaluable. These are patient responses in a selected series. The table does not say which lesions responded, where tissue was sampled, or what was present at first distant relapse. No independent effect of site or treatment can be inferred.
- [Bishop et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7771031/) report lung involvement in 12 of 13 distant relapses, five resections and eight salvage systemic treatments. These totals do not establish first lung-only disease or exclude treatment overlap. [Fice et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC8891938/) report four disease-free years after metastasectomy in one patient who also had local recurrence. [Armington et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC12701755/) list one EMC in the metastasectomy group of 34 without linked outcomes.
- There is evidence of shrinking lung lesions elsewhere. [Morioka et al., Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4946242/) show a 27% decrease in summed diameters of pulmonary target lesions at four months in one EMC case on trabectedin. The 58% decrease in Figure 3 is a different diagnosis, mesenchymal chondrosarcoma. Neither observation tests anthracyclines.

This targeted check of named sources leaves the first metachronous lung-only question unanswered. No cohorts were pooled. Possible Italian patient overlap and unresolved timing prevent comparison. A credible study would require consecutive cases, extent at first recurrence, intervention timing, baseline growth, eligibility for local treatment and outcomes measured from detection. The present findings justify a clarification and a benchmark caveat. They do not support a standalone clinical-comparison paper.

## Replay

Run `python check_2013.py` in the repository with Python 3 and Pillow. It fetches the XML and uses the existing `research/modalities/km-figure-readings.json` and figure crop. Alternatively pass paths to a local XML file and that JSON as two arguments. Compare with [result.txt](result.txt). For the plateau comparison the script uses adjacent drops above five percentage points to identify each step. The separate image read samples blue line pixels in the middle of plateaus using the same axis anchors. Tolerance checks test sensitivity to reading errors.
