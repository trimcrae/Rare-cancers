---
id: DOC-EMC-SYSTEMATIC-LABORATORY-HIGUCHI
title: What was measured in the Higuchi zaltoprofen study?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Reconcile the printed measurements, disease label and clinical background of a laboratory report.
scope: One laboratory calibration with its earlier public version and selected primary comparators.
audience: [external reviewers, maintainers]
---

# What was measured in the Higuchi study?

**Figure 7 reports how much tissue was stained. The Results attach the same statistical comparison to how many tumor cells stained positive.** These quantities can move differently. This is a specific wording correction a reader can make from the [published article](https://pmc.ncbi.nlm.nih.gov/articles/PMC10054153/#s0003-s2003). No new calculation of cell counts, drug effects or patient benefit follows.

**Suggested wording** — In this mouse study, the percentage of the tumor region positive for TUNEL staining was higher in the treated group. The paper reports p = 0.024 for the comparison. The authors separately reported a lower percentage of Ki-67-positive cells.

## Evidence and challenges

- [Methods, Animal experiments](https://pmc.ncbi.nlm.nih.gov/articles/PMC10054153/#s0002-s2008), [Figure 7c and 7f](https://pmc.ncbi.nlm.nih.gov/articles/PMC10054153/#f0007) and the [actual axes](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/94f8/10054153/52e0ae63f8bb/KCCY_A_2166195_F0007_C.jpg) agree on area for TUNEL and cells for Ki-67. Results after Figure 6 and the closing Discussion use cells for TUNEL. Count this once. The wording could be shorthand for the images. The explicit p-value attached to the cell comparison still needs a matching measurement. A larger positive area could reflect larger positive regions with the same number of cells. A separate tumor-cell analysis linked to that p-value would warrant reassessment.
- [Preprint v1](https://doi.org/10.21203/rs.3.rs-469815/v1), [PDF pp. 6–7 and 15](https://assets-eu.researchsquare.com/files/rs-469815/v1/covered.pdf#page=7), reports the same p-value, with an area caption in its Figure 6c. Its Results interpret necrosis. The journal Results interpret apoptosis, a different form of cell death. Both processes could occur. [Grasl-Kraupp et al., abstract](https://pubmed.ncbi.nlm.nih.gov/7737654/) found positive staining in multiple forms of cell death in a different tissue. This limits specificity and cannot diagnose these tumors. Figure 6 in the journal shows selected tissue sections with scars. It supplies no cell-level classification tied to the test.
- **Unresolved control amount.** Journal Methods give 30 mL/kg for the vehicle. Journal Figures 6a and 7a,d give 30 mg/kg. The preprint on p. 4 gives 10 mL/kg. Volume of solution and mass of an ingredient could legitimately coexist. Even the ordinary mass-per-volume interpretation of the printed 0.2% would give a twofold numerical mismatch with the final legend. The percentage convention and intended quantity need confirmation. Count the repeated legends as one conditional issue. No replacement quantity is justified.

## Which cancer is represented?

The [cell section](https://pmc.ncbi.nlm.nih.gov/articles/PMC10054153/#s0002-s2002), mouse Methods and mouse Results all name H-EMC-SS. This resolves the unanswered mouse-model question in [the earlier project review, section 5](../../../manuscripts/repurposing/pparg-direction-emc.md). The mouse work carries the same identity uncertainty as the cell work. [Figure 5b](https://pmc.ncbi.nlm.nih.gov/articles/PMC10054153/#f0005) shows six tumor images per group, consistent with the stated group sizes. Pictures alone cannot establish individual animal identities.

[Cellosaurus CVCL_1238](https://www.cellosaurus.org/CVCL_1238) retains an EMC designation and lists RIKEN RCB0508. Its caution leads to [Gartrell et al., Figure 2A legend](https://pmc.ncbi.nlm.nih.gov/articles/PMC8571037/#F2), reporting no detected EWSR1 translocation in a sample from a different bank, ECACC. The [Paioli series](https://link.springer.com/article/10.1245/s10434-020-08737-7) includes confirmed EMC with other NR4A3 partners. Neither a definitive alternative diagnosis nor molecular confirmation of Higuchi's material follows. The missing evidence is a public characterization tied to the exact study material. Reference 3, [Higuchi 2018, cell lines](https://pmc.ncbi.nlm.nih.gov/articles/PMC5943440/), reports OUMS27 and SW1353. The 2023 Introduction uses a broad chondrosarcoma label for that work. There is no demonstrated mixing of those samples into this study.

## Other checks, including results that hold up

- Figures 1–4 show marker patterns and comparisons in cells. Figure 1c significance marks follow the reported sequence. Figure 3a has three distinct column labels on visual inspection despite an ambiguous automated reading. Figures 2c and 3b show residual differences after partial reduction of the marker under study. The Discussion acknowledges alternative explanations. These figures cannot establish exclusive causation or the mechanism in mice.
- Figure 5a marks one comparison at day 42, consistent with p = 0.032. The earlier post-baseline means have the same ordering. The Results claim significance at every time point. One endpoint mark or a global test cannot validate each one. The paper does not supply the separate test results. Figure 8 shows within-group weight changes. Its two significance marks match p = 0.005 and 0.014 in order. Neither this nor absence of observed deaths establishes safety in people.
- **The identical blood urea nitrogen means do not require p = 1.** Means of 24.085 and 24.115, both displayed as 24.1, with displayed standard errors of 1.7 give a two-sided p rounding to 0.99. These are hypothetical values. All four [Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC10054153/#s0003-s2003) p-values fit the rounding check. For six per group, use a two-sample Student test with ten degrees of freedom, dividing the absolute mean difference by the square root of the sum of squared standard errors. Vary each printed input by half a final digit. The study lists several tests without assigning each one to a row. This tests compatibility only. Missing measurement units, reference limits and individual values preclude checking individual abnormalities.

## Clinical background requires narrower wording

[Introduction, first paragraph](https://pmc.ncbi.nlm.nih.gov/articles/PMC10054153/#s0001) may mean definitive treatment of localized disease. Its blanket wording could also be read as denying any activity of chemotherapy or radiotherapy. Cited reference 1, Paioli, describes surgery with or without radiotherapy and uncertainty in advanced disease. [Bishop et al., Results and local control curve](https://pmc.ncbi.nlm.nih.gov/articles/PMC7771031/) report 10-year local control estimates of 63% after surgery alone and 100% with combined treatment, in retrospective groups of eight and 33. [Stacchiotti et al., Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC3879193/) report four partial responses among ten evaluable patients of eleven treated for metastatic disease. These comparisons do not establish cure, a causal radiation effect or a lung response rate.

Paioli's abstract reports 35 of 67 with any relapse, nine local only and 26 distant including five with simultaneous local relapse. The combined 52% cannot be assigned to each component. [Kawaguchi, reference 2, abstract](https://pubmed.ncbi.nlm.nih.gov/12599237/) reports 14% recurrence after wide excision. These observations do not exclude higher time-specific or subgroup estimates. Retrieve both full reports to test the claimed upper bounds after radical resection before assigning a correction.

## Verification and limits

This is one selected laboratory paper, separate from clinical outcomes. [Plan](plan.txt), [checks](checks.csv) and [source receipts](sources.json) record the review. AI read the public PMC article and eight original figure files. The linked data statement points within the article. No raw measurements or separate supplement were identified there. PubMed linked notices and Crossref update and relation fields gave no correction for the journal record in the checked snapshots. The publisher page, journal PDF and RIKEN page were unavailable through the attempted routes. The public preprint and journal paper describe the same work. Treat as one study. Publication-wide negative findings, error frequency and image authentication are outside this check.

Run `python -B check.py` here for the numerical checks, or `python -B check.py ../raw` with the external archive, lxml and pdftotext for file hashes, source anchors and versions. The script does not independently read images. Next, have a human reviewer compare the two Figure 7 axes and Results against the journal proof and seek any public amendment or additional statistical table before using the discrepancy in a manuscript.
