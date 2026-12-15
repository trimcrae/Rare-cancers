---
id: DOC-EMC-DRUG-TABLE-LINKS
title: When can case numbers link diagnosis and treatment?
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Test a table search prompted by a treatment history in a genomic profiling report.
scope: All 944 accessible main articles in the initial trial screen and its supplementary search.
audience: [external reviewers, maintainers]
---

# When can case numbers link diagnosis and treatment?

**Six articles had a matching number in another table with treatment language. Only four supported an EMC treatment link after checking the meaning of each number.** Those four include one previously unextracted treatment history, the very case that prompted this search. This retrospective screen does not independently demonstrate improved retrieval. None of the newly assessed links supplies a new lung measurement.

The [original screen](../../2026-12-13-emc-trials/survey/README.md) had two distinct sets. The 659 reports in the fixed trial search and the additional 286 results of a supplementary search should stay separate. One supplementary record had no available article. We verified hashes against the [original file list](../../2026-12-13-emc-trials/survey/frame.csv) and parsed all 944 available copies.

| Article count | Trial search | Supplementary |
|---|---:|---:|
| Full text checked | 659 | 285 |
| Articles with machine-readable table rows | 545 | 237 |
| At least one row with a disease term or NR4A3 | 18 | 111 |
| A numbered row with a term and a treatment word somewhere in that table or a matching table | 1 | 11 |
| Same table | 1 | 9 |
| Matching number in another treatment table | 1 | 5 |
| Another table, expanded terms and key formats | 1 | 6 |

## The six original matches

| Source and key | Decision |
|---|---|
| [Morioka, Tables 1–2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4946242/), subjects 1 and 2 | Both had stable disease on trabectedin. [Subject 2's lung scans](../../2026-12-14-emc-lung-growth/japan/README.md) show shrinkage within the stable category. This known example is the only match in the fixed trial set. |
| [Jones, Tables 1–2](https://pmc.ncbi.nlm.nih.gov/articles/PMC5574947/), 6 and 7 | Only row 7 is flagged initially. [Reading both](../../2026-12-13-emc-lung-outcomes/search/README.md) resolves the clinical question despite ambiguous subtype abbreviations. One myxoid and one mesenchymal case are described. Both had lung involvement, received pazopanib and had stable disease overall. Keep time to progression and additional sites unassigned. |
| [Pazopanib followed by combination therapy](https://pmc.ncbi.nlm.nih.gov/articles/PMC5687737/), Tables 1, 3 and 4, patient 2 | EWSR1–NR4A3. Stable best response during 19 months of monotherapy and progressive disease with the addition of temozolomide, given for two months. Table 3's four-month heading does not date this person's scan. No site-specific result. |
| [Lopes-Brás, Tables 2, 4, 5 and 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC9693140/), 29 | [Four treatment courses](../regcases/README.md) ending in progression. The list of possible drugs in Table 5 differs from actual treatment in Table 6. The [previous exclusion](../../2026-12-13-emc-trials/survey/extra.csv) from a trial review remains appropriate. |
| [Uterine tumor series](https://pmc.ncbi.nlm.nih.gov/articles/PMC6520111/), Tables 2 and 3 | The numbers link cases, but these are uterine epithelioid leiomyosarcomas with NR4A3 and PGR findings. A gene match alone cannot establish EMC. |
| [Citation analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC11327078/), Tables 4 and 5 | Numeric ranks. Even within one row of Table 5, the disease term is at rank 12 in the right column, alongside a different rank 2 at left. |

## The six other flags and one extra link

- [Clinical Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC10855420/) pairs case 1 with sunitinib and nivolumab. Adding NR4A2 finds an extra match across tables in this same report. [Cases 1 and 3 conflict with the appendix](../keys/README.md). Keep the authors’ diagnosis distinct from NR4A3 confirmation.
- [Case 2 and Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC9830299/) give lung and other involvement, a narrative response to pazopanib and eight trabectedin cycles. No measured lung change was assigned. [Earlier review](../../2026-12-14-emc-lung-growth/mixed/README.md).
- [Table 2, row 10](https://pmc.ncbi.nlm.nih.gov/articles/PMC6881752/) reports progression by RECIST 1.1 with nanosomal docetaxel lipid suspension plus cyclophosphamide, a [known observation](../../2026-12-13-emc-audit/treatment/README.md).
- [Surgical margins, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC13832740/), [trial listing, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC9032664/) and [ranked citation, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC10051026/) provide no qualifying systemic treatment outcome in the flagged row.

## What the screen can miss

The [code](check.py) reads XML or HTML rows in document order. It flags extra-skeletal myxoid variants, EMC, EMCS or NR4A3 in any cell and tests the first cell for a one-to-three-digit number, allowing a patient or case prefix. Treatment terms can appear anywhere in that table or in a different table containing the same first-column key. Same-table and cross-table counts overlap. The wider check adds ESMC, ESMCS, NR4A2 and trailing stars. Numeric ordering in the file can differ from publication order. Cell spans, other identifiers, supplements, images, missing headings and unlinked prose remain limitations. Unflagged cases were not exhaustively adjudicated. No grouping across publications is implied.

[Plan](plan.txt) · [Inputs and digests](sources.json) · [Counts per report](tables.csv) · [AI review of the 12 flags](review.csv). Run `python -B check.py` for offline totals or pass a directory with the original files named as in the inputs to re-extract the rows with lxml. The screen checks the retrieval rule. Interpretation still requires reading the source. For the next iteration, use a separate set of reports and verify agreement of headers, patient labels, diagnoses and treatment timing before accepting any matches.
