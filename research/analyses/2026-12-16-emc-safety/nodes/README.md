---
id: DOC-EMC-SAFETY-NODES-20261216
title: Which tumors were actually tested in the Gunma node study?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Resolve the control denominator and separate tissue findings from clinical risk.
scope: Safety roster 401, a linked 242-patient series and citing passages.
audience: [external reviewers, maintainers]
---

# Which tumors were actually tested in the Gunma node study?

[Yanagawa et al., 2012](https://pmc.ncbi.nlm.nih.gov/articles/PMC3306458/) report **two distinct people with EMC**. Their tissue results answer different questions. The only control with both markers present had EMC with spread to the lung. The tissue scored in that person was the original tumor. **The paper gives no lung metastasis staining result.**

| Published case | Evidence for EMC | Original tumor | Metastasis |
|---|---|---|---|
| Table 1, row 2 | One abbreviated diagnosis in the node table matches the full diagnosis in Results and the unique case description in Figure 1e–f | VEGF-C and VEGF-D negative | Node negative for C, positive for D |
| Table 2, row 11 | One abbreviated diagnosis in the control table matches the full diagnosis in Results | Both positive | Lung spread diagnosed by imaging. Stains unknown |

The [row extraction](tissue.csv) preserves the manuscript labels. Blank cells mean unavailable. These are the reported diagnoses without molecular confirmation in this article. The node series required surgery at both sites. The authors describe residual nodal structures in five of seven cases without identifying those five. The figure legend and panel labels fit the paired description for case 2. Image inspection cannot verify the authors' threshold of 10% of tumor cells independently.

## Where the 2012 accounts disagree

* The first Discussion paragraph says one of seven controls expressed VEGF-D. Methods, Table 2 and Results support **one of six** control primaries, 16.7% instead of 14.3%. The four lung cases, one spine case and one subcutaneous case account for all six.
* The Results diagnosis list describes five controls. Adding the leiomyosarcoma in Table 2 row 9 accounts for the sixth. A swap of the EMC diagnosis is unsupported. The same section points to Table 2 for the nodal staining counts, which are in Table 1.
* Methods gives three men and four women in the node group. Table 1 reverses these totals. The ages, primary sites and control sex totals reconcile. Neither direction of the nodal discrepancy can be settled without the records.

For the same type of tissue, four of seven original tumors in the node group and one of six control tumors were positive for VEGF-D. Seven of seven nodal deposits were positive, with three changes from negative primaries. The binary table cannot verify how much stronger the staining became in already positive pairs. Selection on spread, unmatched diagnoses and the lack of control metastasis scores limit the comparison. Nothing here establishes whether a marker predicts spread in EMC.

## A second report with eight EMC cases

Following the PubMed citation led to [Yanagawa et al., 2014](https://pmc.ncbi.nlm.nih.gov/articles/PMC4602787/), PMID 25501082. **Table 1 lists eight EMC cases separately from 19 chondrosarcomas and one extraskeletal mesenchymal chondrosarcoma.** The 0/19 nodal count in Table 2 belongs to that separate 19-person group. The individual diagnosis models required more than 15 cases. There is no EMC-specific count for lung or node spread.

Table 1 is an image in the XML. Its caption alone omits EMC. The article PDF p3 and table image both show the eight. This record needs separate screening as a citation-derived addition to the dated inventory. Gunma, three authors and calendar years overlap with the 2012 series, which covered 2000–10. Patient overlap with the 2003–12 series remains unknown. Keep the counts separate.

The [check ledger](checks.csv) records additional mixed-cohort findings.

* **48 exclusions** reconcile 290 reviewed with 242 analyzed. Discussion p3 gives 58. All 21 Table 1 counts sum to 242. Actual exclusions still require the screening log.
* Methods p2 prints “3 or 3” regions. Figure 1 and Results support two or three. Two patients lack location data. The 240 others plus 76 extra locations for double involvement and eight extra for triple involvement give the reported 324 location entries. The totals are internally possible.
* The 29 node cases include 12 before treatment. The article gives no complete event times for reproducing the risk models. Table 2's unadjusted bone involvement row pairs 0.40 (95% interval 0.15–1.04) with p = 0.60. A two-sided Wald diagnostic gives 0.064, or about 0.055–0.073 allowing independent half-unit rounding in the last printed decimal of the ratio and limits. The standard error is the difference of the log limits divided by twice the 97.5th normal percentile. Methods specifies univariate log-rank tests. **Leave p unresolved** until the test output is available.

[Emori et al., Introduction refs 7–8](https://pmc.ncbi.nlm.nih.gov/articles/PMC6930751/) give a 1.75–12% range in soft tissue sarcoma. The lower end matches [28/1,597](https://pubmed.ncbi.nlm.nih.gov/18594854/). The upper end matches the 2014 mixed **bone and soft tissue** cohort, 29/242. The earlier authors offer PET imaging as one possible explanation among several. No comparison isolates the effect of PET. Neither end estimates EMC risk.

## Verification and next step

AI only. [Plan](plan.txt), [source receipts and original links](sources.json), [citation comparisons and leads](citations.csv). The citation file combines two PubMed cited-by sets with additional OpenCitations DOIs. Eleven of 13 PubMed links had passages inspected. The inspected passages did not repeat the disputed 2012 control count. Coverage is incomplete. Crossref update searches for the original and linked set returned no notices. The 2012 text is an NIH author manuscript. Publisher access failed and the PMC PDF request returned HTML. Check the [version of record](https://doi.org/10.1016/j.yexcr.2012.01.024) against both tables, the specimen paragraph and the opening of Discussion before alleging a published error.

Run `python -B check.py` here, optionally followed by the archive directory using receipt filenames for hash, table, text and image checks with PyMuPDF, lxml and Pillow. For independent human verification, compare the two 2014 table images and pp1 and 3, especially the separate EMC row, the exclusion count and the time origin. Next screen [the 2025 node series](https://pubmed.ncbi.nlm.nih.gov/39702893/) for image-only diagnoses and for reuse of the 12% estimate.
