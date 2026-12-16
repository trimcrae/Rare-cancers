---
id: DOC-EMC-TABLES-CARBON-PLAN
title: Two dose numbers for one pelvic EMC plan
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Check a carbon ion prescription against the other plans and the published supplement.
scope: Patient 2 in Pestana et al., table screen rank 32, and controls for interpreting that row.
audience: [maintainers, external reviewers]
---

# Can the EMC dose be recovered?

**Keep the dose unresolved.** [Pestana et al.](https://doi.org/10.1016/j.ijpt.2024.100636) studied imaging for pelvic particle therapy. Table 1 assigns a carbon ion plan to one patient with extraskeletal myxoid chondrosarcoma (EMC). It gives 3 Gy per fraction, 20 fractions and a total of 66 Gy (RBE). Multiplying the first two numbers gives 60. [Supplementary Figure S2](https://ars.els-cdn.com/content/image/1-s2.0-S2331518024007029-mmc1.docx) shows the plan for this patient on a percentage scale referenced to **60.00 Gy (RBE)**. That makes a total of 60 plausible. A display reference can differ from a prescription.

This is a conditional discrepancy in a published plan. We cannot determine the prescribed or delivered total, judge the care, or infer any treatment outcome. The authors describe recalculating the clinical plan used for treatment on deformed CT images (Methods, page 3). They report no individual course summary that would verify completion or total dose. The diagnosis is the table label. The report supplies no molecular verification for this patient.

## What the numbers allow

The [publisher PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC11663967.1/PMC11663967.1.pdf) on page 2 and the PMC XML table `tbl0005` agree. The supplement from the publisher matches the PMC copy byte for byte. These are versions of the same evidence.

- Relative biological effectiveness (RBE) appears on totals, while the table gives the individual fractions in Gy. All four other rows multiply exactly on the displayed numbers. Patients 1 and 4 also received carbon ion plans, each listing 3 times 22 for a total of 66. The two proton rows give 1.8 times 28 and 2 times 27 for totals of 50.40 and 54.
- If the EMC numbers use one scale and the per-fraction value is exact, 20 fractions fall 6 short of the printed total. Holding 66 fixed would instead require 22 fractions of 3 or 20 of 3.3. A rounded fraction value, additional dose component, or conversion from physical to weighted dose could change the calculation. The last explanation needs a numerical factor of 1.10 for this row. The article documents none of these explanations for this patient.
- Figure S2 is explicitly the second patient's plan. The upper right legend supplies a reference for the displayed distribution. It does not show the number of fractions. A dated public clarification of the dose basis, number of fractions and planned components could settle the prescription. Delivery would require separate evidence.

## A gap in the supplementary results

The Results on pages 3–4 direct readers to the supplement for the other patients' dose–volume histograms and clinical goal comparisons. The patient numbers in the published captions leave a gap.

| Material | Patients identifiable from the report |
|---|---|
| Planning images, Figures S1–S5 | 1, 2, 3, 4, 5 |
| Main Table 2 and Figure 4 | 1. The Results connect the figure to the table, whose caption names patient 1. |
| Histograms, Figures S6–S9 | 1, 3, 4, 5 |
| Goal comparisons, Tables S1–S4 | 1, 3, 4, 5 |

All four data rows of main Table 2 match Table S1. Figure 4 and Figure S6 also look alike, including the organ curves and legend. A caption error remains possible. As published, **Table S2 refers to patient 3**, and no goal table or histogram is labeled for patient 2. Appendix A does include image registration measures for patient 2. Those measures cannot recover the missing dose comparisons. The two coverage checks concern a single gap. Without corrected labels or the missing material, the EMC case cannot be checked against the reported maxima across five patients.

## Versions, related reports and limits

This AI check followed an exploratory screen. [The plan](plan.txt) records what was known before opening the PDF and supplement. The target was the specific plan and its reporting. A similar dose in another person cannot establish the dose for this case.

On 16 December 2026 we found one archived PMC version (PMC11663967.1) and no linked correction in the PubMed XML, Crossref updates query, or title checks in PubMed and Europe PMC. We screened the first 20 Crossref title results. The publisher article page was inaccessible by this route. A notice on an unchecked site or a later version remains possible.

We searched disease and molecular terms, Heidelberg, pelvic imaging, author names, particle therapy and the registration algorithm in the sources recorded in [sources.json](sources.json). That file preserves the queries, failed routes and source hashes. Two related meeting items, 10.1016/j.ijpt.2024.100242 and 10.1016/j.ijpt.2024.100243, remain unresolved. The publisher routes failed, Semantic Scholar lacked the abstract text, and OpenAlex attached the same unrelated FLASH dosimetry passage to both. We cannot authenticate overlap. Broad searches also returned conference collections. Their individual abstracts remain incompletely checked.

PubMed, Europe PMC and OpenAlex returned the same five forward links. In the cited passages, four articles use the work for methods or context. In the fifth, [reference 33](https://pmc.ncbi.nlm.nih.gov/articles/PMC12754733/#B33) has the meeting DOI ending in 100242 alongside the identifiers of the article ending in 100636. The passage concerns MRI guidance. None of these passages repeats the EMC dose. The source ledger gives the precise references. This check does not establish complete citation coverage.

**Decision.** Preserve the uncertainty and the missing comparisons in the wider review. Shelve a standalone paper on this finding. A public correction or an authenticated report of the same plan could reopen it. Broader evidence coverage, the remaining claims in this paper and human adjudication are pending. This targeted check gives no estimate of error frequency.

## Reproduction

Run `python -B check.py` here to recalculate all five [plan rows](plan_rows.csv) and check the caption mapping. [checks.csv](checks.csv) separates numerical checks from interpretation. With the dated files stored by name in an adjacent `raw` directory, run `python -B check.py ../raw` with Poppler's `pdftotext` installed. It verifies the recorded hashes, extracts the dose rows from XML and PDF, compares both DOCX files and checks the captions, table contents and selected metadata. The original files and search snapshots remain outside the repository. Live responses may change.

The scale was read visually from the original Figure S2 after unreliable optical character recognition. To verify it, inspect the top right of `word/media/image2.png` in `mmc1.docx`. The script checks its link to the caption and its hash. The scale transcription, visual comparison of plots and interpretation of the citing passages require a reader.
