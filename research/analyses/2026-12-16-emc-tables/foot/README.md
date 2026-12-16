---
id: DOC-EMC-TABLES-FOOT-20261216
title: Radiotherapy and survival in a foot sarcoma series
level: —
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Check treatment, outcome and grading statements about two mixed cohorts containing EMC.
scope: Targeted checks of ranks 74 and 69 from the frozen table screen.
audience: [maintainers, external reviewers]
---

# Which treatment and outcome can a reader attribute to EMC?

**Case 13 had a planned wide excision with limb preservation and was alive with disease at 12 months.** Table 1 in [Nishimura et al.](https://doi.org/10.1186/1477-7819-9-160) (rank 74, DOI 10.1186/1477-7819-9-160) records radiotherapy and no chemotherapy. Flag the radiation exposure as unverified. Four patients have radiotherapy in the table, yet the Results report two. There is no public basis here to choose which entries, if any, to change.

The table legend expands ESMCS as extraskeletal myxoid chondrosarcoma (EMC). Case 8 carries a broader soft tissue chondrosarcoma label and died of another cause. Conflating these cases would change both the treatment and the outcome attributed to EMC. The diagnoses were institutional pathology assignments. The paper supplies no case-level molecular confirmation.

## What reconciles in the 14 patients?

All 14 rows were checked. In the publisher HTML and PDF and the PubMed Central (PMC) XML and PDF, cases 1, 4, 12 and 13 have positive radiation flags. Results paragraph 3 gives no timing or subgroup restriction. Removing the sole patient who also had chemotherapy leaves three, as does restricting to operated patients. Both exclusions remove the same case, number 4. The five chemotherapy entries and one combined treatment agree with the text.

Nine people were in the planned group, yet only eight have operations recorded. Results paragraph 1 describes nine excisions. The next paragraph acknowledges a death before wide resection, consistent with case 4. Seven wide or additional wide excisions, six amputations and one person without an operation account for all participants. The reported distribution of synovial sarcoma agrees with the table. Clear cell sarcoma and rhabdomyosarcoma each have two entries against one each in the Results. See [the checks](checks.csv) for counts, locations, competing readings and limits, including the size imbalance. These are mixed-cohort issues.

The reported mean interval from surgery to death of 13.8 months cannot have a range of 11 to 38 with at most five deaths. Even at five deaths, four values of 11 and one of 38 average 16.4 months. Allowing endpoints rounded to the nearest month lowers that bound to 15.9. A plausible source of 13.8 is the average **follow-up** for the five fatal cases (6, 7, 11, 7 and 38 months). This starts at consultation, includes the unoperated patient and has a different minimum. Withhold the surgery interval.

## Which survival curve is which?

The captions on page 3 reverse the endpoints. The vertical axes and the Results paragraph that cites the figures agree. The approximate levels at 60 months distinguish the two outcomes.

| Figure | Caption | Vertical axis | Planned, unplanned at 60 months | Results |
|---|---|---|---|---|
| 1, left | Overall | Event-free | about 63%, 40% | 63.5%, 40.0% |
| 2, right | Event-free | Overall | about 66%, 60% | 65.6%, 60.0% |

The paper calls its endpoint overall survival but defines death from sarcoma as the event. For a sensitivity check, use the listed follow-up months as the analysis times. The paper starts survival at treatment and follow-up at consultation, so exact times remain unknown. Count cases 1, 2, 4 and 9 as deaths and censor case 8. With a death and censoring both at month 7, include both in that month's risk set. The pooled Kaplan–Meier estimate is (13/14) × (12/13) × (10/11) × (6/7) = 66.79%. The planned and unplanned estimates are 65.625% and 60%. All three match the Results after rounding. Counting every death gives 61.22%, 58.33% and 60% respectively, changing the numerical ordering of the groups under the same timing assumption. This comparison establishes no treatment effect.

The Discussion pairs 66.8% with 4/14, the count of sarcoma deaths, and 65.6% with 7/9, the count without a recorded sarcoma death in the planned group. The fractions alone cannot recover censored survival. Among the last five cases, a five-year estimate of 100% is possible with no deaths and only three observed for five years. Case 13 has just 12 months of follow-up. Event-free survival requires dates of recurrence or metastasis. The reported aggregate events, final status and parenthetical counts do not give these dates or establish an EMC event.

**Plot method.** Read the vertical labels of both publisher and PMC embedded graphics after rotation and compare the positions of captions and images on page 3. For the PMC PDF, the left panel spans x = 184–1488 for 0–200 months and y = 949–37 for probabilities 0–1, in pixels from the top left of the embedded image. The right panel spans x ≈ 162–1559 and y = 981–29. At x = 575 and 581 respectively, the centers of the dark and light strokes are near y = 371 and 584, then 356.5 and 410.5. The light strokes lie over grid lines. The script uses stroke width to distinguish them from thinner grid lines and allows one percentage point for plot resolution. This is a check of endpoint identity only.

## A separate pediatric grading check

[Khoury et al.](https://doi.org/10.1002/cncr.24929) (rank 69, DOI 10.1002/cncr.24929) report one EMC among 130 distinct patients. Tables 1 and 5 place this case in the group graded 3 by the Pediatric Oncology Group (POG) and 2 by the French FNCLCC system. The 44 discordant patients reconcile across Tables 5 and 6 and the Figure 3 caption. The two grading systems can legitimately differ. No individual survival outcome follows from the group estimate.

| Grades 1, 2, 3 | Table 4a | Table 4b localized | Results metastatic | Sum of the two strata |
|---|---|---|---|---|
| POG | 4, 38, 90 | 3, 34, 65 | 1, 4, 23 | 4, 38, 88 |
| FNCLCC | 12, 75, 45 | 9, 58, 35 | 3, 16, 9 | 12, 74, 44 |

Each Table 4a margin totals **132**. Tables 1 and 6 total 130 each. Table 6 independently implies 88 POG and 44 FNCLCC high grades if its groups cover all 130. The Results repeat 90 and 45, which would require 45 discrepant patients if no FNCLCC grade 3 received a lower POG grade, as stated. Missing outcomes for three people are mentioned in Methods, but omitting observations cannot explain an excess over the entire study population. Preserve the alternative counts pending an authoritative cross-tabulation. Replacing event-free survival estimates would require the underlying outcomes and analysis sets.

Table 2 assigns myxoid chondrosarcoma to POG grade 1. Whether this historical category governed the explicitly extraskeletal case remains open. The myxoid liposarcoma row in Table 5 also merits review against the grade 1 list. For cases graded by mitotic count, exactly five mitoses per ten high-power fields at low necrosis separate the printed rules. Table 2 assigns grade 3, whereas the Methods allow grade 2. The [original grading abstract](https://pubmed.ncbi.nlm.nih.gov/8539226/) supports the grade 3 threshold but does not resolve the historical labels. There is no evidence here to reassign the EMC grade.

## Coverage and reproduction

These AI checks were selected after seeing the tables. [The plan](plan.txt) records that timing. Both articles were evaluated for the stated comparisons only. The underlying table XML and the corresponding PMC pages were available. Rank 74 also has the publisher text, table and PDF. For rank 69 the archived author manuscript is the basis for the checks. The publisher routes returned 403 and the attempted PDF routes produced no usable article. Comparison with the version of record remains pending. Neither XML included a supplementary file resolving these questions.

On 16 December 2026, neither PubMed XML record linked a correction. Crossref's updates filter returned zero records for each DOI, and neither OpenAlex record was marked retracted. A title check of 25 and 52 OpenAlex citing records respectively found no obvious correction notice. Direct PubMed web and Europe PMC attempts were inconclusive. These checks cannot establish the absence of corrections. The older grading paper was evaluated at abstract level only. Publicly available underlying trial reports, case overlap, full citation contexts, other versions and later corrections remain to be assessed before any wider conclusion. A public treatment clarification, event dates and grading records could resolve the outstanding questions. No report-wide clearance, prevalence estimate or clinical recommendation follows.

Run `python -B check.py` from this directory to reproduce the arithmetic using [derived measurements](measurements.json). Foot lists use Table 1 case numbers, except the ordered months and aggregate summaries. Grade totals alternate POG and FNCLCC by grade. The [source ledger](sources.json) records the URLs, dates, failed routes and SHA-256 hashes. With the exact archived files named by ledger keys in a writable sibling cache, `python -B check.py ../raw` also verifies hashes, extracts XML counts, compares the two PDFs and measures plot strokes using Poppler's `pdftotext` and `pdfimages`. Source snapshots stay outside the repository. Live API responses may change. Axis titles, captions, prose and eligibility judgments were reviewed separately.
