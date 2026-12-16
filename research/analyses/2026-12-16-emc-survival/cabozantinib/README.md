---
id: DOC-EMC-SURVIVAL-CABOZANTINIB-20261216
title: What the cabozantinib trial can tell us about response
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Reconcile denominator, survival, exposure and uncertainty across the primary report, supplement and trial registration.
scope: NCT01755195 with separate interpretation for the one reported EMC responder.
audience: [external reviewers, maintainers]
---

# One confirmed EMC response

[The trial](https://doi.org/10.1158/1078-0432.CCR-21-2480) enrolled three patients diagnosed with EMC. One had a confirmed overall partial response after ten cycles. The chest images show improvement, but no separate lung response was scored in the available report. Two years of prior observation give no quantitative growth rate. The patient was still on study after 99 cycles. The time on study includes treatment before the response. The paper does not assign the longest response duration to this patient.

**Read Table 2 together with Figure 1A.** The [independent bar reading](independent.txt) and [54 positions](bars.csv) resolve a gap of six people. Six had no scan. Include them in the overall analysis without claiming they had radiographic progression. There were six responses among 54 treated participants. A person among the 55 enrolled did not start treatment and their diagnosis is unavailable. We cannot establish the treated EMC denominator. This analysis extends the [earlier registry work](../../2026-12-16-emc-context/core/README.md) on the same trial.

## What the six-month curves allow

The study compared 19 people previously exposed to treatment targeting VEGF with 35 who had no such exposure. These mixed groups were not randomized. At six months the estimated proportions alive without progression were 71.3% and 39.9%. Averaging with initial group sizes would yield 50.9%, but the overall analysis gives 49.3%. Follow-up ended early for some patients. The weights at each step of a survival curve depend on who remains under observation then.

**All three percentages can hold simultaneously.** Figure S1A supplies independent subgroup shapes. Use the top image in Supplement S1 at 1450 × 1397 pixels, with columns 226.5 and 1361.5 spanning 0–20 months and rows 158.5 and 1174.5 spanning 100%–0%. The six-month column is about 567. The red and black lines give four and thirteen downward steps through this point. See the arrays and order in [check.py](check.py). Panel B uses a separate key.

1. Enumerate integer counts at risk and events consistent with each visible level and a nonincreasing risk set after removing events. Allow losses before the first event and between steps. A drop can contain several events.
2. Interleave the groups by horizontal position. Treat the shared column 332 as tied, with no intervening censor. At a jump, the other group can have any feasible count down to its next risk set. After the final red step allow as few as seven still observed, using the red drop near column 622 from about 71% to 61%. This constraint is a modeling choice. Require both printed subgroup percentages rounded to one decimal place.
3. Evaluate the pooled Kaplan–Meier estimate and log-scale 95% limits with Greenwood variance. Keep paths reproducing the three printed pooled values of 49.3%, 36.2% and 67.3%. At vertical tolerances of 1.8, 2 and 2.5 pixels, respectively 2, 9 and 18 pairs of subgroup histories pass, allowing 10, 46 and 135 pooled paths. These are sensitivity checks on the same plot, with the reported results used as constraints. They are neither separate observations nor a unique recovery of the analysis.
4. As a check outside those constraints, divide the difference in subgroup estimates by the square root of the sum of their Greenwood variances. Across those paths the one-sided normal upper tail is 0.02127–0.02146, reproducing the printed 0.021 after rounding. The reported whole-curve comparison of 0.13 concerns a different hypothesis. The full log-rank test and exact censor times remain unverified.

A compatibility example gives prior risk counts 17, 16, 11 and 9 with one event each. The other group has 33, 31, 30, 28, 27, 26, 24, 22, 20, 16, 15, 14 and 13 at risk with 2, 1, 1, 1, 1, 1, 1, 2, 3, 1, 1, 1 and 2 events. No result identifies which steps correspond to EMC.

## What was planned and what was reported

The [registry](https://clinicaltrials.gov/study/NCT01755195?tab=results) links the March 2021 and July 2023 protocols. Both come after the October 2020 data cutoff. Section 13.5 in both versions supports retaining unknown outcomes in the response denominator. Section 11.1 describes who can be evaluated radiographically. Their roles differ.

Section 13.1 describes a joint interim stop at 25 if there are at most three responses **and** at most twelve six-month successes. Otherwise, at 50, eleven responses **or** 27 six-month successes qualify. Under independent binary outcomes across patients and endpoints, with null rates 10% and 45%, enumerate the two first-stage binomials. Count all early stops as negative and sum the probabilities of missing both final thresholds among continuing paths, using two further 25-person binomials. The stated early probability of about 0.53 holds. The probability of a negative trial is 0.88320, below the stated minimum of 0.89. Applying separate stopping rules to individual endpoints and multiplying gives 0.88896, rounding to 0.89. This alternative calculation is illustrative. The original implementation and any dependence remain unknown. Both power examples check out at the specified targets when the other rate stays at its null.

This small design discrepancy is conditional. Published rates in 54 participants fall below the two percentage thresholds. The registry and report do not provide stage-specific binary outcomes or individual handling of censoring to audit the original decision rule. There is no basis here to reverse the trial conclusion.

## Other checks and a reversal

- The article and registry assign different confidence levels to the same VEGF-A change and limits at cycle two. Both protocols §13.4, both article versions and Figure 3 favor 95%. The registry says 97.5%. Verify the original calculation before asserting coverage. No EMC inference follows.
- Table 3 gives nine grade 3 hypertension events and four grade 3 neutrophil decreases by patient. These correspond to 16.7% and 7.4%. The abstract reverses the percentages. The Results also pair nine with 11.1%, which is inconsistent on a base of 54. These are earlier safety concerns, counted once across versions.
- **Withdraw the apparent blood-count unit discrepancy.** Poppler text extraction shows mL in the journal and drops the equality strokes in both protocols. Render PDF page 2 at the eligibility paragraph and page 18 of both protocols at the absolute neutrophil row. The printed symbols agree with journal XML and registry. A machine-only transcription could introduce a factor of 1,000.

Use [source receipts](sources.json) for both manuscripts, all three supplementary PDFs, figures, protocols and registry. The DOI landing route failed here. The public [full report](https://pmc.ncbi.nlm.nih.gov/articles/PMC8776602/) and supplement were available through PMC. Crossref returned no update through the recorded query. Run both Python scripts here with no arguments for arithmetic or append the raw directory for source checks. A human should verify the legends, the count of 11 leiomyosarcomas by origin, the timing of plots and the trial decision rule before reuse.
