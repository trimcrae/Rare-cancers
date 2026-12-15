---
id: DOC-EMC-RETRIEVAL-FORMATS-20261215
title: Would downloading the article PDF recover all five EMC trial results?
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Separate the role of chart reading from the role of online-only material.
scope: All five previously identified positive groups in the fixed retrieval study.
audience: [external reviewers, maintainers]
---

# Three answers in text, a fourth in a figure, a fifth online

We took the [five previously verified trials](../../2026-12-13-emc-validation/outcomes.csv) with an assignable best overall response for at least one participant with EMC. We checked the standalone Europe PMC PDF against the corresponding PubMed Central (PMC) article, including its inline figures and tables. A pointer to an appendix does not contain the result. A single-visit tumor measurement does not establish an overall response.

| Trial | Evidence printed in the main PDF | What the online article adds |
|---|---|---|
| [Trabectedin](https://pmc.ncbi.nlm.nih.gov/articles/PMC4946242/) | [Table 2, p. 4](https://europepmc.org/articles/PMC4946242?pdf=render#page=4) links EMCS to two stable results. | Same categories. The reported changes in target lesions are −1% and −27%. |
| [Cabozantinib](https://pmc.ncbi.nlm.nih.gov/articles/PMC8776602/) | [Results, pp. 5–6](https://europepmc.org/articles/PMC8776602?pdf=render#page=5) names one confirmed partial response. | Same result in the manuscript text. The chest images cannot give an overall response rate for lung metastases. |
| [Sunitinib and nivolumab](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/) | [Phase II results, pp. 3–4](https://europepmc.org/articles/PMC7674086?pdf=render#page=4) name a partial response in one case. | Same category. [Different trial stages](../interim/README.md) explain why the correct source matters. |
| [First-line anlotinib](https://pmc.ncbi.nlm.nih.gov/articles/PMC11443219/) | [Table 1 and Figure 3, pp. 3 and 5](https://europepmc.org/articles/PMC11443219?pdf=render#page=5) require reading the image to assign stable disease. | [The separately stored image](https://pmc-oa-opendata.s3.amazonaws.com/PMC11443219.1/ccr-23-3983_f3.jpg) confirms the bar and key. No additional patient. |
| [Sorafenib](https://pmc.ncbi.nlm.nih.gov/articles/PMC2716936/) | [Table 1 and Results, pp. 3–4](https://europepmc.org/articles/PMC2716936?pdf=render#page=3) give two chondrosarcomas. Appendix Table A3 is marked online only. | [Table A3](https://pmc.ncbi.nlm.nih.gov/articles/PMC2716936/#TA3) adds one stable EMC case and one stable conventional case. Both met the selection criterion of at least six months on study. [External review comparison](../michigan/README.md). |

For anlotinib the fifth duration bar reads SD, with no visible progression dot or death cross on that row. The 40 duration bar colors agree with Table 1. The ten groups in Figure 3A legend order down the left column then down the right contain 1, 3, 4, **1 EMC**, 3, 1, 10, 8, 8 and 1. This corroborates the earlier reading despite the broad chondrosarcoma exclusion in the eligibility text. The lack of a symbol cannot establish what happened after treatment stopped or how long the patient remained without progression.

**Implication for the methods paper.** Record which version was read, whether the decisive fact was in text, an image or an online appendix, and whether it changed the response assignment. Keep the PDF text result (three) separate from the PDF with visual inspection (four). All five are available once the online article is included. The results are nested conditional counts among previously found positives. They cannot estimate how many studies are missed overall or how often a drug works. This comparison followed discovery of the Maki discrepancy. An independent reader would need to apply fixed rules to a fresh set including negatives.

[Plan](plan.txt) · [Matrix](recovery.csv) · [Source receipts](sources.json). The PDF links identify the actual files inspected, which need not be identical to all publisher or earlier versions. PMC used archived article HTML or XML plus the figure. Offline `python -B check.py` checks the matrix. Add `../raw` with the original files to verify SHA-256 hashes, matching passages, the online-only pointer, the absence of “myxoid” in the extracted Maki PDF and all 40 Li colors. Human interpretation of categories, page layout and the bar labels remains pending.
