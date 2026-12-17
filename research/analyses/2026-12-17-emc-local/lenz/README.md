---
id: DOC-EMC-LOCAL-LENZ-20261217
title: How much of the diagnostic evidence depends on which cells and tumors were counted?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Check within-paper counts, diagnostic definitions and how the sources are used.
scope: EMC claims in a mixed head and neck review, the Lenz abstract and selected results from Aigner.
audience: [external reviewers, maintainers]
---

# Two discrepancies in a historical series and a difference in how staining was counted

**The historical paper supports two tumors showing type II collagen. It disagrees with itself over which was the second one.** The same page also gives competing counts for tumors without S-100 staining. The discrepancies matter if combining markers by tumor. Neither resolves whether an individual patient has extraskeletal myxoid chondrosarcoma (EMC).

## Recheck the original page

Use [Aigner et al., p 216, Table 2 and the text just below it](https://www.nature.com/articles/3800036.pdf#page=3) alongside [the abstract](https://pubmed.ncbi.nlm.nih.gov/14657948/). The methods on p 215 describe samples from 14 patients. One specimen has two regions. Its dash row introduces those regions.

| Question | Printed results | Reading the table | What survives |
| --- | --- | --- | --- |
| Which specimens showed type II collagen? | The left column names 5 and 12. | The Col II column is 3 in the cartilage region of 5, 2 in row 11 and zero in row 12. | Both give 2/14. Leave the second identity unresolved. Swapping it would change the pairing with S-100. |
| How many showed no S-100 signal? | The right column gives 5/14. | The S-100 column has four zeros in rows 4, 9, 10 and 12. Nine others have focal or very rare signal. The divided specimen has both focal and strong signal in different regions. | Show 4/14 by the table and 5/14 by the prose. The underlying records are needed to choose. |
| Could a cutoff explain the second difference? | Focal staining is described as below 5%. | The legend allows focal below 25% and very few cells below 2%. Treating all three very rare entries as zero would give seven zeros. | A narrower definition is possible. These categories alone cannot supply a diagnostic rate at a new threshold. |

These were **exploratory** checks triggered by the lineage question below. Text extraction and visual inspection of the published PDF agreed on the rows. The paper also reports one specimen with overt cartilage and no collagen X across all 14. Table 2, Fig 2 caption and the abstract preserve that distinction. The article's broader interpretation that typical EMC lacks a cartilage cell phenotype remains plausible. This is a partial report audit. Full figure, methods, bibliography and supplement checks remain open.

## What the head and neck review can support

[Jo and Demicco, Table 1 and Tumors of Uncertain Differentiation](https://pmc.ncbi.nlm.nih.gov/articles/PMC9018918/) describe typical EMC. The [publisher record](https://doi.org/10.1007/s12105-022-01425-w) and the PMC article identify the work as an overview. It supplies neither an original EMC cohort nor a population screening study. The one dedicated paragraph and one table row were checked, as were all other sections, tables, eight images and captions for applicability. The figures illustrate other diagnoses. Associated Data lists no supplement. No other EMC quantitative result surfaced.

* The common fusion in Table 1 and reference 98 is supported. [Panagopoulos et al.](https://pubmed.ncbi.nlm.nih.gov/12378528/) describe 15 of 18 with the common partner and three with an alternative. Check the older names against [EWSR1](https://rest.genenames.org/fetch/symbol/EWSR1), [TAF15](https://rest.genenames.org/fetch/symbol/TAF15) and [NR4A3](https://rest.genenames.org/fetch/symbol/NR4A3). Using a single fusion as mandatory would miss the other three.
* The absolute statement about absence of cartilage deserves qualification. Aigner supplies external evidence here. Jo does not cite it. A historical exception without independently confirmed modern classification cannot establish an exception in molecularly confirmed EMC. A [2017 report](https://pubmed.ncbi.nlm.nih.gov/28383167/) shares the generalization. A [2024 paper](https://pubmed.ncbi.nlm.nih.gov/38447752/) describes some immunostaining as a feature of differentiation. Marker expression and overt cartilage are different observations.
* [Agaram et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC4015728/) and a [salivary mimic](https://pubmed.ncbi.nlm.nih.gov/22957285/) support diagnostic overlap. [A 40-case series](https://pubmed.ncbi.nlm.nih.gov/27402218/) and a [head and neck report](https://pubmed.ncbi.nlm.nih.gov/28638563/) support qualitative rarity. [Stacchiotti et al.](https://pubmed.ncbi.nlm.nih.gov/32967265/) discuss trabecular patterns. No site-specific performance estimate follows.
* The S-100 estimate of 20% lacks a clear local citation. [Reference 99, Yoshida et al.](https://www.nature.com/articles/modpathol2017189.pdf) reports 15/29 (52%) in Results. Other series vary. Leave the basis of 20% open. The review's warning about limited INSM1 specificity survives. Eleven of 187 comparison tumors were positive, including one of 20 soft tissue myoepithelial tumors.
* The review's 80% for INSM1 and reference 99's 28/31 (90%) are already one [previously recorded mismatch, marker-37](../../2026-12-17-emc-eribulin/marker/checks.csv). The [review](https://pubmed.ncbi.nlm.nih.gov/35312984/) appeared online in March 2022 and [Lenz](https://pubmed.ncbi.nlm.nih.gov/36563884/) in December 2022. The latter's 81% therefore cannot explain the stated reference as a published source at that time.

## Distinct rules behind the Lenz percentages

The [Lenz abstract](https://doi.org/10.1016/j.humpath.2022.12.005) allows weak staining if at least 5% of cells stain. Thirteen of 16 stained tumors qualify. Only five of 16 can round to the stated 31% for moderate or strong expression in more than a quarter of cells. The totals of the separately rounded extent and intensity percentages check out. The 17th tumor was untested. Alternative fusion partners were identified in three tumors. The published margins alone permit all three to be positive or all three negative. Detailed tables and the supplemental record could not be obtained from the publisher, indexing or institutional routes in [sources.json](sources.json). Keep the report partial.

A [later veterinary paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC12865729/) cites Lenz twice in the scoring paragraph. The first comparison describes similar extent bins. Under those bins and a single intensity per tumor, five of six extensive cases could be moderate or strong and three other moderate or strong cases could be less extensive. This is conditional. The second comparison calls the rules the same, despite using **more than** 5% and moderate or strong staining. Lenz's primary rule allows any intensity at **at least** 5%. Yoshida uses at least 5% and moderate or stronger staining. Check the full Lenz methods for additional analyses. The veterinary comparison is an attribution issue outside human clinical outcomes.

## Follow the links and repeat the checks

[Passages](passages.csv) preserves 83 index candidates across the two reports, including versions and two title leads with uncertain date. The PubMed, OpenCitations and Semantic Scholar snapshots returned respectively 7, 10 and 9 for Lenz and 28, 51 and 58 for Jo. Index frequencies overlap. One Semantic Scholar record mixes article and author response identifiers. Among 27 directly linked reports, 37 paragraph or row blocks were checked. Three further numeric ranges were examined. No repetition of the Jo 80% was identified there. Other text, unlinked citations, inaccessible reports and supplements remain possible.

An [EMC review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12504171/) attaches Lenz to a broader statement about diagnosis. It places Agaram and [Goh](https://pubmed.ncbi.nlm.nih.gov/11737310/) beside the INSM1 claim. No matching term was found in Agaram's article or Goh's abstract. Verify Goh's full article before judging the attribution. Table 1 separately cites Yoshida and gives approximately 90%. The [23 PubMed links to Aigner](aigner-links.csv) are discovery records only. Check them for reuse of the specific disputed results.

Run `python -B check.py` here for [ledger](checks.csv), [coverage](coverage.csv) and arithmetic checks. Pass the source directory as the sole argument to check hashes, article content, PDF rows, reference anchors and linked blocks using lxml and pdftotext. Receipts include failed and irrelevant returns. Zero results in the three Crossref updates queries do not rule out corrections. The 15 December cutoff is unchanged. Newer or undated index leads require separate date verification. AI review only. Human review pending. Next obtain the original Lenz tables and complete the Aigner exhibit review before any synthesis.
