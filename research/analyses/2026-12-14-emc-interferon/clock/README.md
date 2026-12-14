---
id: DOC-EMC-CITED-INTERVALS
title: The sources behind 5.5 years and 17.8 months after metastasis
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Trace metastatic survival estimates through cited papers before using them as historical comparisons.
scope: A targeted extension of the fixed 60-paper PMC citation check and linked sources.
audience: [maintainers, external reviewers]
---

# Can the range from 1.7 to 5.5 years guide comparisons?

**Both ends of this published range need verification.** They describe survival after metastasis in studies of extraskeletal myxoid chondrosarcoma (EMC). Neither endpoint can be assigned to a group whose only metastases were in the lungs. They are unsuitable benchmarks for deciding whether a treatment extended an individual's life.

## Where 5.5 years came from

[Mitchell et al., PDF p. 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC3177793.1/PMC3177793.1.pdf) explicitly cite Drilon (reference 2) for 1.7 years and Meis-Kindblom (reference 3) for 5.5 years, describing **medians** from detection of metastasis. The nearby statement about a person living up to 14 years after spread to the lung cites Saleh (reference 8). These are three different claims.

[Farhane et al., PDF p. 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC4587080.1/PMC4587080.1.pdf) give **66 months on average** after onset of metastases. This is numerically equal to 5.5 years. There is no citation attached to that sentence. The preceding sentence about recurrence cites Meis-Kindblom (20), and the following sentence cites Meis-Kindblom and McGrory (20 and 21). References 7 and 20 have the same PMID and DOI. The wording does not prove the authors calculated an arithmetic mean or obtained their number from Meis-Kindblom.

The [1999 abstract](https://pubmed.ncbi.nlm.nih.gov/10366145/) gives 35 people with metastases among 76 assessed. It lacks the 5.5-year figure, statistical definition and relevant denominator. Mitchell supplies a specific lead about a separate endpoint. It does not resolve the [starting date for the 5-, 10- and 15-year survival percentages](../../2026-12-14-emc-series/meis/README.md). The [recovered McGrory report](../../2026-12-14-emc-series/han/README.md) gives a mean of 45 months. [Fice et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC8891938/) mention 66 months for time to local recurrence in Paioli, an unrelated endpoint.

## Why the shorter comparison also needs care

[Drilon, Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/) give 1.7 years in Clinical Features and 17.8 months among 28 people with follow-up in Follow-up and OS. See the [separate assessment](../drilon/README.md). A 2025 review reuses the latter number in a clinically consequential way.

- [Remiszewski et al., PDF p. 4](https://pmc-oa-opendata.s3.amazonaws.com/PMC12504171.1/PMC12504171.1.pdf) give approximately 17.8 months after detection of metastasis and cite the 2019 pazopanib trial by Stacchiotti (XML CR111). The [trial abstract](https://pubmed.ncbi.nlm.nih.gov/31331701/) mentions one death before the primary response analysis and separately reports no deaths alongside grade 4 adverse events. The [earlier trial check](../../2026-12-13-emc-pazopanib-stability/paper/README.md) explains the unresolved distinction. In the [trial appendix](https://ars.els-cdn.com/content/image/1-s2.0-S1470204519303195-mmc1.pdf) the number appears in a gene table on PDF page 21. Neither source supplies that metastatic survival estimate. The trial paper may discuss external literature. Its complete text and the content of the [correction](https://pubmed.ncbi.nlm.nih.gov/31579002/) still need checking.
- The same [2025 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12504171/) describes 17.8 months as expected survival in both the Qiu and Takagawa passages on PDF pp. 11 and 12. See [the clinical comparison](../radiation/README.md). The [2014 Qiu abstract and references](https://doi.org/10.1017/S1460396914000284) describe a ten-year metastatic history and cite Drilon as reference 3. The publisher PDF link returned the abstract page. It is unclear which source supplied the comparison in the review. A series median does not predict an individual's untreated course.

## Search scope and reproduction

The [plan](plan.txt) extends the [earlier citation check](../../2026-12-14-emc-series/citations/README.md) using the same 50 XML and ten HTML texts, now looking for 5.5, five and a half, variants and 66 in paragraphs, tables and captions. We checked the contexts of all 21 matching papers. Many concerned percentages, reference numbers or measurements. Only Mitchell and Farhane used these numbers for survival after metastasis. An exploratory check for 1.7 and 17.8 followed by years or months flagged three papers. Counts in the [screen](screen.csv) describe matching elements, which can overlap. Different wording, images, supplements, unavailable texts and unindexed works can change coverage.

Run `python -B check.py` offline or add a folder containing responses named by [receipt key](sources.json) with lxml and PyMuPDF. The latter compares the saved search to the archived texts and checks PDF passages and citation links. PAZsup reuses the [earlier appendix by hash](../../2026-12-13-emc-trials/matched/sources.json) after a 403 on fresh retrieval. AI-assisted checks await independent human review. Before any correction, seek the original Meis-Kindblom post-metastasis estimator and patient count, and check the 2019 main text for a Drilon reference.
