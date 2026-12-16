---
id: DOC-EMC-TABLES-STAINS-20261216
title: Can both survival groupings come from the same 133 patients?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Distinguish a reproducible EMC row from inconsistent group sizes in a prognostic study.
scope: Kim et al. 2025 Tables I to III, Figure 3 and endpoint definitions.
audience: [external reviewers, maintainers]
---

# Can both survival groupings come from the same 133 patients?

**No single pair of yes/no results per patient can explain all the printed groups.** The [study by Kim et al.](https://doi.org/10.3892/ol.2025.15298) measured two tissue markers. In Figure 3, adding the positive groups for each marker gives 59 + 57 = 116 positive readings. Counting them from the combined groups gives two each for 47 patients and one each for 23 patients, or 117. Each row of panels has this problem. The denominators all reach 133. A missing patient alone does not explain this.

| Where to check | SAMHD1 positive | p-ATM positive | Both positive | Exactly one | Neither |
|---|---:|---:|---:|---:|---:|
| Table I, page 3, 19 histologies | 59 | 58 | Unknown | Unknown | Unknown |
| Table II, page 3, four cells | 60 | 57 | 47 | 23 | 63 |
| Table III, page 6, all cases | 59 | 57 | 42 | 32 | 59 |
| Figure 3, page 8, survival and progression panels | 59 | 57 | 47 | 23 | 63 |

Figure 3 uses the individual totals from Table III and the combined totals from Table II. The paper describes one pair of cutoffs at 10 and 9 per high-power field. Different coding versions or decisions about boundary cases could change the counts. None was documented for these comparisons. Without the underlying assignments and outcome data, the survival curves and hazard ratios cannot be repaired. OS here counts sarcoma deaths and censors deaths from other causes.

## What holds up

The **one case labeled EMC** in Table I is SAMHD1 negative and p-ATM positive. The disease-specific row and all 18 others reproduce both printed percentages and both Fisher tests using the Table I margins. For EMC the two-sided probabilities are 1 and 58/133 = 0.4361. This case supports no conclusion about patient prognosis.

Testing every possible positive total from 0 to 133 with the subtype row held fixed, only 59 and 58 reproduce all 19 tests for their respective markers. Forcing 60 for SAMHD1 leaves 6/19 matching P values. Forcing 57 for p-ATM leaves 11/19. The check uses the probability-ordered two-sided Fisher test comparing a subtype with all others, rounding to three places and respecting the printed inequality. This identifies internally consistent margins for Table I only.

## Why a simple numerical fix is risky

We checked all 23 data rows of Table III. Within each row the two positive counts should total twice the double positives plus the single positives. Only two fail. Summing across each of ten complete breakdowns gives 57 p-ATM positives except for lymph node status (54) and histologic grade (55).

- With the other columns held fixed, the lymph node negative row would require 51 p-ATM positives instead of 48. Against 6 of 13 with positive nodes the two-sided Fisher test changes from the printed 0.769 to 1.000.
- Grades 2 and 3 would analogously require 52 instead of 50. Against 5 of 31 at grade 1, both candidate values give 0.001 after rounding using the uncorrected Pearson test.

These are conditional implications. They do not identify the patients or the wrong cells. The changes do not establish that a clinical conclusion reversed. Correlations based on the continuous staining scores are a separate question.

## Verification and limits

The [publisher](https://www.spandidos-publications.com/10.3892/ol.2025.15298) and [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12512546/) PDFs produce identical layout text via pdftotext. The XML agrees at the disputed entries. Two separate AI readings of [Figure 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC12512546.1/ol-30-06-15298-g02.jpg) and Tables II and III agreed. Confirmation by a human reader is pending. No supplement was linked in the XML. The study points to data by request. The [PubMed record](https://pubmed.ncbi.nlm.nih.gov/41078716/), a successful three-word title search, Crossref relations and updates showed no linked public correction. A quoted title search missed even the original, and Europe PMC timed out. Those routes contribute no negative evidence.

See [plan](plan.txt), [source receipts](sources.json) and [checks](checks.csv). Run `python -B check.py` for numerical tests, or pass the directory of receipt-keyed original files to verify hashes, extract [histology counts](histology.csv) and [subgroup counts](groups.csv) again and compare both PDFs. Row numbers include header rows in the XML. Reopen if a versioned case table, model assignments or correction becomes public. Before synthesis check disease confirmation, possible overlap at the study site, individual staining thresholds, censoring, and the complete regression tables. These mixed-cohort conflicts do not demonstrate that the EMC row is incorrect.
