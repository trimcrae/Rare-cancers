---
id: DOC-EMC-TABLES-20261216
title: What the EMC tables change for readers
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Separate verifiable corrections from open questions in clinical, diagnostic and laboratory reports.
scope: The 159 table-only reports from the initial systematic search and a targeted set of primary and linked claims.
audience: [external reviewers, maintainers]
---

# What the EMC tables change for readers

A radiation planning table lists a total that does not follow from the dose and number of treatments. Two survival graphs have each other's captions. A later review prints a response percentage whose value and interval match a duration in months. **In each case a reader can avoid a specific mistake, even when the intended value remains uncertain.**

This is a second checkpoint in the [systematic review of reporting errors in extraskeletal myxoid chondrosarcoma (EMC)](../2026-12-16-emc-systematic/README.md). The [evidence table](evidence.csv) gives the original claim, precise location, test, result, suggested reading and source. Related checks share root keys. Start with [independent verification questions](priorities.csv) to review the originals before seeing the AI interpretation.

## What to use and what to withhold

| Source and issue | Best-supported reading | Why the limit matters |
|---|---|---|
| [Radiation plan, patient 2](carbon/README.md) | The EMC row shows 3 Gy × 20 fractions and 66 Gy (RBE). Under a common dose convention the product is 60. Supplementary Figure S2 uses a reference of 60.00 Gy (RBE). | A reference scale cannot prove the prescription. Two other sets of supplementary panels label patients 1, 3, 4 and 5. Keep the delivered dose unknown. There is no evidence here of a treatment mistake. |
| [Foot surgery, case 13](foot/README.md) | Read Figure 1 as event-free survival and Figure 2 as survival counting sarcoma deaths. The axes and Results agree. Censoring the unrelated death reproduces the five-year 66.8% estimate under the study rule. | That estimate is for a mixed series. The EMC patient was alive with disease at 12 months. The table marks four people for radiation, including case 13, while the text reports two. Which entries are correct remains unknown. |
| [Prognostic tissue study](stains/README.md) | The one EMC row and all 38 histology tests check out. In Figure 3, marker totals imply 116 positive readings but combined groups imply 117. | All groups account for 133 cases. Do not repair the survival groups or infer an EMC prognosis from the stained sample. |
| [Diagnostic classifier](classifier/README.md) | Five of six EMC specimens matched. The paper's measure labeled specificity uses correct positive calls divided by all positive calls. This is positive predictive value, here 5/5 under its definition. | It cannot show how often a negative case is correctly ruled out elsewhere. The overall 390 versus 399 discrepancy still needs the journal version and supporting material. |
| [SAMBA-102 trial series](samba/README.md) | Read 79 soft tissue and 27 bone sarcoma patients, 106 total, including three EMC. The abstract's 56 and 21 correspond to counts of disease types in a cited classification. | No individual drug response can be assigned to these three. In the classification paper itself, the published PDF resolves the apparent reversal of the incidence threshold in the archived manuscript. |
| [Historical gene names](genes/README.md) | Distinguish the chromosome 9 receptor now called NR4A3 from CHN1 on chromosome 2. The shared historic term CHN is ambiguous. The actual probe in a coexpression analysis measures CHN1. | Changing the gene label on the correlation would misrepresent the experimental data. It concerns noncancerous tissue. |

## How far did a treatment reporting problem travel?

[The original trial and subsequent papers](response/README.md) support **one partial response among four enrolled people with EMC** receiving sunitinib plus nivolumab. The four cases are already in the [earlier curve study](../2026-12-14-emc-lung-growth/README.md). The review adds tests of what other articles reported. Do not count new patients, assume each was evaluable by every method or call this a lung-specific response.

- **13% and 21% both have support.** Phase II recorded 6 responses among 46 evaluable patients. Combining evaluable soft tissue sarcomas across two phases gives 12/58. The populations differ.
- **Do not use the 11.7% entered in a review table.** The primary trial gives 11.7 months (10.9–12.4) as median time without progression among responders. The review's forest plot uses 6/50. Its choice of 50 remains unexplained.
- **The pooled estimates require method labels.** [Independent calculations](pool/README.md) reproduce 30% (15–51%) and 33% (17–49%) using the same eight plotted rows and different statistical methods. The mixed model matches the first estimate and all eight intervals from leaving out one trial at a time. Substituting 46 for 50 alone changes the mixed-model estimate by about a quarter of a percentage point. There is no basis for saying the suspect table entry caused the pooled discrepancy. Neither summary measures EMC benefit.

## Coverage and decisions

The [plan](plan.txt) continues the [protocol with both amendments](../2026-12-16-emc-systematic/protocol.md). The [table screen](screen/README.md) covers all 159 reports with the explicit disease term only in a table zone. The two AI readings agreed on role, count and unit for 143. All 16 differences have a source recheck. Keep 68 candidate clinical reports and 21 primary materials or analyses for further review. Other provisional routes comprise 19 secondary, 49 contextual, one excluded by the source and one uncertain. These routes do not establish eligibility, enrollment or unique patient counts.

We chose original analyses and comparisons based on clinical relevance and specific leads after screening. The [report crosswalk](reports.csv) covers 21 of these 159 reports plus six related reports. One came from tracing outside the inventory. The [116 checks](evidence.csv) include 46 agreements, 28 conflicts as printed, 27 conditional results and 15 unresolved findings. These are overlapping checks, often of a mixed cohort or an archived version. **They do not count independent errors and cannot estimate their frequency.** The earlier 232 checks are preserved. All work here is AI-assisted and awaits independent human review. These are proposed interpretations. No official correction is asserted.

The work supports continuing one broad review. Do not submit on these results alone. Next compare [the postoperative recurrence reports](next.csv), including papers whose numbers appear sound. The [handoff](handoff.txt) describes outstanding source coverage, downstream tracing, human verification and the next tests.

## Reproduce

Run from this directory with Python 3.11 or later, NumPy and SciPy. Use `python -B replay.py` for offline consistency tests including two independent implementations of the response analysis. With a full checkout this also verifies exact selection against the prior inventory. The standalone archive retains the frozen inputs for this checkpoint. For raw replay run `python -B replay.py /path/to/cache` with each section's receipt-keyed files under its own `section/raw/` directory. Archive checks require Poppler tools. See the individual memos and source manifests for acquisition, versions and exceptions. Original files are retained outside Git. Hashes verify an archive, and do not guarantee a later download will be identical.

Run `python -B workbook.py review.xlsx` with XlsxWriter for a sortable workbook. A full checkout includes both checkpoints and their blank verification prompts. The standalone packet includes the current checks only. Counts in the workbook describe work performed. Keep completed personal review notes private.
