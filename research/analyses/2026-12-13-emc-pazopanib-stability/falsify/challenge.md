---
id: DOC-EMC-GEIS32-OVERLAP
title: Can the same patients keep their response categories?
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Bound overlap and test a counterexample without individual records.
scope: Public evidence on the EMC cohort of GEIS-32.
audience: [external reviewers, maintainers]
---

# Can the same patients keep their response categories?

**Shelve the standalone paper.** The two reports alone allow every person assessed twice to keep the same category. They cannot establish a delayed response or a formal reversal of the trial decision. Reopen with linked assessments at both cutoffs and the applicable dated analysis plan and stage decisions.

## What changed in GEIS-32

- The [2017 abstract](https://doi.org/10.1200/JCO.2017.35.15_suppl.11062) reports 24 entrants through November 2016, one early death, three too early to evaluate and 20 assessed. Counts were one partial response (PR), 17 stable and two progressing. The printed stable percentage is 75%, although 17/20 is 85%. Median follow-up was 13 months. The authors called the study formally negative against at least three responses in 21.
- The [2019 abstract](https://pubmed.ncbi.nlm.nih.gov/31331701/) reports 26 treated through January 2017, 23 eligible for the modified analysis, one death before the primary analysis and four objective responses among 22 evaluable. Median follow-up was 27 months. [Supplementary Figure 1](https://ars.els-cdn.com/content/image/1-s2.0-S1470204519303195-mmc1.pdf), printed page 5, gives four PRs, 16 stable and two refractory in panel A. The 12 with any shrinkage in B and the 23 classified by fusion in C answer different questions.

## Two counterexamples using only group counts

Assume the first 24 entrants are among the 26 and the early death is the same in both reports. At most 25 people can belong to either evaluable set, so at least 20 + 22 − 25 = 17 belong to both. At least two of the four later PRs must be among the 24 original entrants. At least one therefore lacked a reported PR in 2017, possibly because assessment was too early.

| Hypothetical overlap | Change among shared patients | Absent from later evaluable group | Added to later evaluable group |
|---|---|---|---|
| 19 | None | One stable | Three PRs |
| 20 | One stable becomes PR | None | Two PRs |

Both reproduce all category counts, treating progressing and refractory as the residual group. No individual histories were reconstructed. The first scenario only requires one early evaluable case to leave the analysis. Central confirmation is described in 2017, but individual eligibility across reports is unverified. If all 20 remained, at least one PR classification must have changed. Timing of shrinkage, scan review and confirmation still require separate evidence.

## Why the analysis set matters

Any 21 of the later 22 evaluable people include at least three of the four recorded PRs. Any 21 of the 23 eligible or 24 of the 26 treated could include as few as two. These are bounds on the four known responses, without imputing an outcome for anyone else.

The [US registry](https://clinicaltrials.gov/study/NCT02066285) describes a Simon design for EMC requiring at least one response in nine and at least three in 24. The four PRs could fall entirely outside any specified first nine on these margins alone. Under independent binary outcomes of equal probability, both criteria hold with probability 9.31% at a response probability of 5% and 90.28% at 25%. Applying the final count alone gives 11.59% and 96.02%. These are design properties. They supply no patient-level timing or actual trial decision.

The US outcome field lists 48 weeks and follow-up until progression. [European records](https://www.clinicaltrialsregister.eu/ctr-search/trial/2013-005456-15/ES) for Spain, Italy and France, sections E.2.1 and E.5.1–E.5.1.1, specify confirmed responses by RECIST 1.1 for EMC and assessment until progression. Neither median follow-up is a response time. Do not pool overlapping reports or use these counts alone to infer treatment benefit or advise waiting for response.

Run `python3 bounds.py` offline. On 13 December 2026 the two abstracts, supplement and registry fields above were evaluated from cached primary records. Only the EMC stratum can resolve the cross-report comparison. Other cohorts cannot link these participants. The [correction](https://doi.org/10.1016/S1470-2045(19)30589-3) was verified in metadata only. Full article, correction text and historical protocol reconciliation remain outside this arithmetic check.

A separate Europe PMC screen on the same date combined “extraskeletal myxoid” or NR4A3 with pazopanib and either “time to response”, “delayed response”, “delayed responses” or “3/21”. All 20 returned titles and abstracts were screened. [A secondary review, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC7732617/) reports 4/26 (15%) using all treated as denominator. This is the same trial and supplies no patient linkage. [A later review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12398172/) describes the responding fusion group without linking the two analyses. Full-text follow-up was incomplete due to timeouts. A separate registry-alias search with timing and design terms timed out. These limits preclude a completeness claim.
