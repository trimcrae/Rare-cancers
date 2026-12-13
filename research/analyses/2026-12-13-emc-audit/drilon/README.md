---
id: DOC-EMC-DRILON-COURSES
title: "What did the 2008 EMC chemotherapy benchmark count?"
level: L3
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: "Check the survival curve and distinguish treatment courses from patients."
scope: "Drilon 2008 chemotherapy outcomes and selected direct citations."
audience: [maintainers, external reviewers]
---

# What did the 2008 EMC chemotherapy benchmark count?

**The published survival landmarks check out. The graph is inconsistent with one equally weighted observation per patient.** A person who received several treatments could contribute several times. For a future study counting one outcome per patient, these data alone do not establish the expected six-month success rate.

[Drilon et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/) describe a retrospective series from two referral centers. Of 86 people with extraskeletal myxoid chondrosarcoma, 21 received 39 courses of chemotherapy. They had response information on 32 courses in those 21 people and progression times available for 29 of the 32. The authors also count 32 courses given for metastatic disease. The matching totals alone cannot establish that these were exactly the same 32 courses.

* **25%** is eight courses with observed stable disease lasting at least six months divided by 32 with response information. The prose uses “patients” in places. Tables 4 and 5 establish the units. All 18 [regimen rows](table4.csv), including grouped investigational agents, sum to 11 progressive, 13 shorter stable and eight longer stable courses.
* **40%** is estimated progression-free survival (PFS) at six months from chemotherapy initiation. The analysis censored follow-up for toxicity. The estimate uses the time observed before each person left follow-up. The paper does not explicitly give the starting number under Figure 3.

## Check against Figure 3

The question was whether the four percentages and median could be read from [the archived figure](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ece3/2779719/265ab9bedd6a/nihms139129f3.jpg), and whether a patient-level interpretation survived. The values below are approximate visual measurements.

| Months | Published PFS | Digitized horizontal level |
|---:|---:|---:|
| 3 | 69% | 68.6% |
| 4 | 65% | 64.5% |
| 6 | 40% | 44.4% immediately before the step, 40.3% after |
| 9 | 26% | 25.6% |

The six-month tick falls within a thick vertical line spanning approximately 5.96–6.07 months. The published 40% agrees with the lower level. The image cannot settle the exact event time. The median crossing is about 5.23 months (published 5.2). These checks do not validate the confidence interval or individual outcomes.

**A denominator check.** In ordinary unweighted Kaplan–Meier estimation with all *N* present at the start, each failure reduces survival by at least 1/*N*. Initially survival divided by the number at risk equals 1/*N*. A failure preserves that ratio for the next observation. Censoring increases it. Tied failures have the same total drop as sequential failures.

Between about 1.05 and 2.35 months, four visible steps lower the curve from 86.2% to 72.4%. For 21 initial observations they would lower it by at least 19.0 percentage points. Even allowing five pixels vertically in either direction at each level gives a maximum 15.5-point decline. The first two steps alone give the same conclusion. Delayed entry, weighting or a different estimator could invalidate this test.

A **synthetic arithmetic check** with 29 initial observations matches 16 sampled levels from month one onward to within one pixel. This checks plausibility only. The opening short segment near 98.3% does not fit an ordinary 29-course first step. We excluded this segment and the tightly merged initial drops from the level check. The example does not reproduce all censor marks, event times or the whole curve. Figure 3 lacks a risk table. We cannot distinguish 29 starters from a larger group with early censoring or determine how repeated courses were handled.

## How much could repeated or missing observations matter?

[Exact bounds](bounds.csv) allow every distribution of the 32 response-evaluable courses among 21 people with at least one course each. The eight longer stable courses could belong to **one to eight people** (4.8–38.1%). Between zero and eight could have achieved this on their first evaluable course. The 29 courses with progression times could include five to eight of the eight (17.2–27.6%). These are logical extremes for *observed stable disease*, with no assumptions about treatment order or patient-specific limits. They are neither PFS estimates nor confidence intervals. The seven other courses lack response classifications here. Their treatment settings may differ.

## How the benchmark traveled

[Stacchiotti 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3879193/) distinguishes 25% stable disease from the 40% time estimate in its Discussion, reference 11. [Wąż 2026](https://doi.org/10.5603/ocp.108816) accurately cites 21 patients and a 5.2-month median on p.2, reference 8. Neither provides the missing course assignments.

[GEIS-52](https://euclinicaltrials.eu/ctis-public-api/retrieve/2024-514776-40-00) describes Drilon’s 25% as a six-month PFS rate (version 8 p.64, reference 37 and version 12 PDF p.106, reference 71). A crude six-month count could be of interest for a binary trial endpoint. Its comparability still depends on follow-up rules and counting people consistently. No derivation of the trial’s 50% threshold from these data was established.

**Decision.** Retain this as a benchmark clarification. No basis emerged to challenge Drilon’s published landmark values. Before adopting either percentage as a patient-level benchmark, seek an aggregate first-course analysis with treatment setting, censoring rules and six-month numbers at risk. No treatment-effect comparison is justified.

## Replay

Run `python3 audit.py` in this directory for the [curve checks](curve.csv) and bounds. With Pillow installed, download the linked JPEG unmodified and run `python3 audit.py --image /path/to/f3.jpg` for the SHA-256 and pixel checks. The script verifies existing CSV files. Add `--write` to regenerate them.

[Input columns](scan.csv) use zero-based pixels from the top left. Probes sit inside horizontal segments away from jumps. The median dark row at gray level below 110 locates each line. Cutoffs 64, 128 and 172 change centers by at most one pixel. The script also checks landmark columns directly. E and C denote hypothetical failures and censorings since the preceding probe. The five-pixel stress test describes measurement tolerance.

[Source receipts](sources.json) cover the article, archived files, figure, metadata and direct citation checks. The unit question concerns this single cohort. Secondary reports are contextual checks on the same observations. PubMed and Crossref metadata showed no linked correction in the fields checked. The PMC file inventory provided no linked course records. Wiley full text returned HTTP 403 and an additional Europe PMC title search timed out. Coverage of later citations is incomplete. For CTIS document URLs, follow the temporary URL in the JSON response and hash the PDF. No individual data were inferred.
