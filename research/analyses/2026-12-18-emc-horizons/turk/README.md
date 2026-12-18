---
id: DOC-EMC-TRBR29-20261218
title: What do the arm and thigh cases establish?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Check two cases against their figures and the evidence they cite.
scope: One new full AI audit and one recheck. Independent human verification pending.
audience: [external reviewers, maintainers]
---

# What do the arm and thigh cases establish?

[Esen and colleagues](https://www.ejbms.net/download/extraskeletal-myxoid-chondrosarcoma-9224.pdf) describe total excision of a 15 cm right arm tumor after growth during the last year of a six to seven year history. The clinical course and excision resolve both uncertain title votes. No postoperative outcome is given. On p. 76 the authors direct readers to panel İ for hemorrhage. **Use panel B on p. 75 for the arrow marking hemorrhage.** The legend assigns İ to S100. Even if blood is also visible in that field, the marked example is in B. This affects the figure reference alone.

The authors report finding no study of mitoses and prognosis. [Oliveira, Table 4 and Fig. 6D](https://doi.org/10.1038/modpathol.3880161) already tested this in 2000. Removing baseline spread changes the apparent strength of the association, as [figures-05](../../2026-12-16-emc-diagnosis/figures/checks.csv) shows. Their statement concerns what they found. Three mitoses per ten fields cannot establish this patient's risk.

[Carnio and colleagues](https://sistemas.uft.edu.br/periodicos/index.php/patologia/article/download/15028/21227) report a left femoral fracture followed by fixation, biopsy and hemipelvectomy. The primary site and fracture mechanism remain uncertain. Retain [routebr-22–34](../../2026-12-17-emc-treatment/reuse/checks.csv) and the earlier three flags. The new checks concern prognosis and possible fracture precedent. [Brown](https://pubmed.ncbi.nlm.nih.gov/35144048/) reports worse survival with spread on univariate analysis. The adjusted model did not identify a significant independent association.

## Reference reconciliation

Numbers below are PubMed IDs unless otherwise identified. Compared with the progress inventory by title and identifier. The [systematic search](../../2026-12-16-emc-systematic/search/sources.json) supplied PubMed XML abstracts. Full cited articles were not available for every claim. Check the [individual tests](checks.csv) before reusing any estimate.

- Esen refs 1–11 in order match 1451062, 13042781, 15998372, 1253108, 20694088, 11981607, 7773957, 1782363, 12599237, 4261659 and 10366145. Refs 13–15 match 24713246, [25177237, p. 240](https://doi.org/10.2478/raon-2014-0005) and DOI 10.1097/00022744-199706000-00001. Ref 12 is a separate [fifth edition](https://books.google.com/books?vid=ISBN9780323046282), listed as 2008 with a 2007 release in Open Library. Check its EMC passage independently of the tracked fourth edition.
- Carnio ref 1 is the [2002 WHO volume](https://publications.iarc.who.int/Book-And-Report-Series/Who-Classification-Of-Tumours/Pathology-And-Genetics-Of-Tumours-Of-Soft-Tissue-And-Bone-2002), distinct from the later editions. Ref 2 matches 10366145 by title and 18951519 by printed identifiers. Refs 3–6 match 13042781, 4261659, 32612944 and 35144048. Refs 7–10 match OpenAlex W3044581859, 28249774, the 2020 WHO volume with tracked EMC chapter and DOI 10.1590/s0100-39842006000600015. No unmatched journal title. The two book leads need passage checks.

Run `python check.py` offline or `python check.py ../raw` with the files in [sources.json](sources.json). Reopen on new versions, corrections, linked patient details or additional pathology evidence.
