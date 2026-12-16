---
id: DOC-EMC-RECURRENCE-EXPOSURE-20261216
title: Which patients received pazopanib alone, and how many fit the survival graphs?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Distinguish treatment groups, diagnoses and apparent risk sets in the chondrosarcoma series cited by the pazopanib review.
scope: Jones 2017, the linked Katz case, Lee 2019 and selected passages in later reports.
audience: [maintainers, external reviewers]
---

# Which patients received pazopanib alone?

**Seven of ten patients received pazopanib alone. One more received it with sirolimus. Both figures in the ten-person paper are difficult to reconcile with ten patients.** This matters because a review reports results for eight in a monotherapy table and subsequent articles quote a survival estimate for a different eight. Neither group provides an EMC response rate.

## What the single EMC case establishes

[Jones and colleagues](https://doi.org/10.1007/s12032-017-1030-2) searched records from 2010–2016 at three sarcoma centers. Eight patients were treated in Seattle, one at the Royal Marsden, and one at Hadassah. The paper describes expert pathology review, progression before treatment, baseline imaging, and RECIST 1.1 assessment. Scans usually occurred every six to eight weeks, with other schedules permitted. It reports no molecular confirmation or serial growth measurements for the EMC case.

Tables 1 and 2 identify two rare diagnoses with ambiguous abbreviations in rows 6 and 7. One was extraskeletal myxoid chondrosarcoma (EMC), the other extraskeletal mesenchymal chondrosarcoma. **Both had lung involvement, received pazopanib alone and had stable disease overall.** Both entries list fatigue. Time to progression is given as more than 26 months in one row and eight months in the other. Retain the shared lower bound of eight months as tabulated. Do not assign either specific duration to EMC or infer shrinkage of lung metastases. The later review's abbreviation key cannot establish the original row mapping by itself. The [earlier symptom check](../../2026-12-16-emc-followup/symptoms/README.md) concerned the same patients.

## Two groups of eight can give the same fractions

| Population from the two patient tables | Stable disease | Progressive disease | Includes EMC? |
|---|---:|---:|---|
| All ten | 8 | 2 | Yes |
| Conventional and clear cell only | 6 | 2 | No |
| Pazopanib with or without sirolimus | 6 | 2 | Yes |
| Pazopanib alone | 5 | 2 | Yes |

The two sets of eight exchange cases 4 and 5 on ramucirumab for cases 6 and 7 on pazopanib. Both sets include case 10. The footnotes explicitly identify [Katz et al.](https://doi.org/10.1186/s12885-016-2618-1) as shorter follow-up. That paper's only chondrosarcoma case, number 9, received combination treatment without prior pazopanib alone. Link the cases despite a difference in metastatic site labels. Count neither as a second EMC observation.

- [Lee et al.](https://doi.org/10.1038/s41392-019-0049-6), Table 1, Jones column, reference 75, lists five conventional tumors among eight recipients. This matches all pazopanib-containing regimens. Under that definition 6/8 (75%) stable and 2/8 (25%) progressive are correct. **For monotherapy, use 5/7 (71.4%) stable and 2/7 (28.6%) progressive.** Objective responses remain zero. The time entries support a crude 75% free from progression at 12 weeks across the eight, subject to death and timing information.
- [Picozzi et al.](https://doi.org/10.1186/s12967-026-07775-1), Tables 1, 3 and 4, reference 22, gives seven patients, a 3/4 male/female split, and 71.4% disease control. Those agree with the monotherapy rows. Its median age of 52 differs from the 53 at diagnosis in those rows. The age origin is uncertain. Its Table 5 severity assignments lack support in the cited toxicity data. The supplements describe methods.
- The **22.6-month median progression-free survival (PFS)** in Jones is restricted in the Results and Discussion to conventional and clear cell diagnoses. [Schoedel et al.](https://doi.org/10.1016/j.jbo.2021.100370), reference 10, call it a mean after describing ten patients. The 4.7 months compared with it came from a different study. [Li et al.](https://doi.org/10.1007/s40487-024-00317-z), reference 33, and [another review](https://doi.org/10.1016/j.ctrv.2026.103197), reference 179, preserve the restriction. These are uses of the same estimate. None supplies an independent measurement.

## A second problem inside the original report

On [page 4 of the publisher PDF](https://link.springer.com/content/pdf/10.1007/s12032-017-1030-2.pdf), both captions specify ten patients. Figure 1 is labeled PFS in the caption but time on treatment within the plot. Stopping treatment can precede progression. Figure 2 is overall survival. The Methods describe Kaplan–Meier estimation. No weighting, repeated courses or alternative analysis units are specified. Table 2 has one treatment entry per patient, including the combination as one regimen.

For ten equally weighted patients, survival after one event cannot exceed 9/10. After two separate drops it cannot exceed 8/10. Censoring before those drops lowers the possible levels. Tied events cannot raise them. **The vector paths give approximately 90.84% and 81.77% in both graphs.** After two drops the gap is 1.77 percentage points, larger than a half stroke width in either graph (about 0.83 points). The tick centers at 0%, 50% and 100% are equally spaced. No rounding of printed patient percentages is involved.

| Graph | Falls | Short marks on curve | Last level | Largest discrepancy with an eleven-unit reconstruction |
|---|---:|---:|---:|---:|
| Figure 1 | 9 | 2 | About 0% | 0.077 percentage points or less |
| Figure 2 | 3 | 8 | About 70.1% | 0.068 percentage points or less |

The reconstruction is conditional. Start with eleven units, remove one at each fall or short mark, and multiply survival at each fall by the fraction left of the preceding risk set. Treat each short mark as censoring with no drop. This fits both paths. Figure 2 also has three falls compatible with the three reported deaths and an unreached median. These checks **do not establish an eleventh person**, a specific inclusion error or the corrected curves. The early bound does not depend on interpreting any censor marks. Repeated observations, weighting, a different analysis file or a plotting problem remain possible. There is no risk table or event ledger. The figures cannot validate the eight-person subgroup median. Never convert the digitized coordinates to individual treatment records.

The original paper's first clinical narrative describes patient 2 as male with roughly two years of stabilization on ramucirumab. The tables label patient 2 female with progression on pazopanib at two months. The 23-month ramucirumab entry does not resolve the identity. Case 8's surgery field says none despite two described resections. Neither is the rare myxoid case. The safety paragraph also describes stopping pazopanib for anemia alongside a statement of no discontinuation for toxicity. A temporary hold remains possible. [Zając et al.](https://doi.org/10.3390/cancers13102390), reference 183, repeat the latter statement without the stop.

## Verification boundaries

See [plan](plan.txt), [tests](checks.csv), [populations](populations.csv), [curve coordinates](curves.csv), [citation leads](citations.csv) and [receipts](sources.json). On 16 December 2026 the publisher and PMC PDFs for Jones, Lee and Katz matched byte for byte. No associated correction appeared in the targeted PubMed links or Crossref update checks for these three. A related-title PubMed search recovered all three, and PMC lists no separate study supplement for Jones or Lee. A bounded search of older reports did not establish a separate eleven-patient source. Europe PMC citation calls timed out. Two additional Crossref update calls were rate limited. A missed correction remains possible.

OpenAlex returned 51 citing works for Jones and 114 for Lee. The 30 and 55 PMC links supplied 27 and 49 records with direct XML citation passages respectively. Linked regions use one-based table-wrapper numbers and paragraph order after removing tables. PMC version 1 retrieval can miss newer versions. Numeric citation ranges and citations without machine links can escape detection. Selected comparisons cover the passages behind the ledger. Others remain pending, including two failed PMC routes. An [EMC case report](https://doi.org/10.3892/mco.2024.2734) citing Lee on drug approval illustrates why links alone are insufficient. Treat these as discovery leads and check dates, eligibility, duplication and versions before synthesis.

Run `python -B check.py` for arithmetic and consistency. Add a path to the receipt-keyed archive to verify hashes, table joins, citation locations and extraction from the publisher PDF with PyMuPDF. The keys and path indices refer to these exact files. AI checks require human verification. Keep these results in the broader review. Do not advance a standalone treatment comparison. Reopen the survival interpretation with a public analysis file, risk table, explanation of observation units or corrected figure. An explicit case key, independent molecular confirmation and site-specific measurements would permit reassessment of the single EMC observation.
