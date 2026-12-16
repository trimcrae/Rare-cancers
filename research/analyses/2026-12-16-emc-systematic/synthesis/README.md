---
id: DOC-EMC-ERRORS-THERAPY-20261216
title: Which parts of an EMC treatment table can a reader use?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Separate incorrect classification, unsupported treatment labels and accurate numbers in a review.
scope: EMC statements on p. 213 of Szkandera and their sources, with the adjacent bone cohort as a control.
audience: [external reviewers, maintainers]
---

# Which parts of the treatment table can a reader use?

**Separate two diseases before interpreting the table.** The [2026 review, p. 213](https://link.springer.com/content/pdf/10.1007/s12254-026-01116-0.pdf) puts extraskeletal myxoid chondrosarcoma (EMC) under major bone sarcoma subtypes. [UK bone guidance](https://pmc.ncbi.nlm.nih.gov/articles/PMC11723950/) classifies EMC as a soft tissue sarcoma. The [updated ESMO bone guidance, PDF pp. 3 and 13](https://scholarlypublications.universiteitleiden.nl/download/1887/3274142/1?col=81522199330002711#page=3) distinguishes it from mesenchymal chondrosarcoma. A broad use of “mesenchymal tumour” does not make them the same diagnosis. The paper could have intended a convenient grouping. Its caption still needs qualification.

## A practical repair

In [Table 1](https://link.springer.com/article/10.1007/s12254-026-01116-0/tables/1), place EMC separately and remove the unsupported first-line designation pending a source. Explain that Ewing-type chemotherapy appears in [reference 28, Table 2](https://ddd.uab.cat/pub/artpub/2018/286851/286851.pdf#page=11) for **mesenchymal chondrosarcoma around surgery**. The paragraph above the table names that disease too. No individual reference accompanies the cell. Its intended derivation remains uncertain. Keep sunitinib plus nivolumab with **advanced EMC** as a regimen under study. These two table problems may share one origin.

The [earlier analysis](../../2026-12-16-emc-sequence/guidance/README.md) found examples of Ewing-like drug use in EMC, including [Michigan, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC5400622/). An example cannot establish a standard. The [Italian cohort](https://pmc.ncbi.nlm.nih.gov/articles/PMC3879193/) includes ten people given an anthracycline with ifosfamide. Two shared drugs alone cannot establish a complete Ewing regimen.

**New comparison against guidance specifically naming EMC**

| Source | What readers can check |
|---|---|
| [Spanish GEIS 2025, §3.4.4 and Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC12523295/#cancers-17-03158-t001) | The advanced disease row identifies NR4A3 rearrangements, lists pazopanib first and anthracycline-based chemotherapy second. |
| [SELNET 2021, PDF p. 5](https://scholarlypublications.universiteitleiden.nl/download/1887/3276578/1?col=81522199330002711#page=5) | Consider pazopanib upfront if available or second line if unavailable first. Its [2023 correction](https://scholarlypublications.universiteitleiden.nl/download/1887/3736497/1?col=81522199720002711#page=2) concerns an affiliation. |
| [ESMO soft tissue guidance, PDF p. 10](https://scholarlypublications.universiteitleiden.nl/download/1887/3274148/1?col=81522199330002711#page=10) and [original trial, Interpretation](https://pubmed.ncbi.nlm.nih.gov/31331701/) | The guidance mentions use from first line. The single-arm trial authors suggest consideration after failure of first-line anthracycline chemotherapy. Neither proves the best sequence. |

The review's “no standard regimen” for relapse could mean lack of a single accepted regimen. The sources show options. They cannot settle universal practice. These observations address reporting accuracy and provide no individual treatment recommendation.

## Check each adjacent result

[Reference 30, ASCO 11513](https://doi.org/10.1200/JCO.2025.43.16_suppl.11513) reports 24 accrued, 23 evaluable and 22 with listed response categories. The 9% objective response is compatible with two partial responses among 22 or 23. The reported median progression-free survival of 13.2 months (95% interval 5.7–20.7) and one-year survival of 90% (77–100) match. This verifies transcription only.

Two partial responses plus 18 stable cases account for 91% of 22. The same numerator yields 87% of 23 or 83% of 24. The [abstract text](https://api.crossref.org/works/10.1200/JCO.2025.43.16_suppl.11513) does not define the review's “clinical benefit.” Keep [duration and symptom relief](../../2026-12-16-emc-followup/overlap/README.md) unknown. The [single-group design](https://clinicaltrials.gov/study/NCT03277924) leaves the extra effect of adding nivolumab unresolved. [Sunitinib alone](https://pubmed.ncbi.nlm.nih.gov/24703573/) produced six partial responses in ten selected cases. This makes attribution important. Cross-study differences cannot estimate incremental efficacy.

The neighboring [bone cohort, reference 29](https://pmc.ncbi.nlm.nih.gov/articles/PMC11694334/) shares the trial identifier. Its two responses among 38, 3.8-month median progression-free survival and 11.9-month median overall survival match the review. Its 14 chondrosarcomas among 40 entrants were ten conventional and four dedifferentiated. The full enrollment breakdown leaves no EMC. Treat this as a comparison outside the EMC results. Distinguish cohorts by histology and dates despite variation in the trial name.

## Coverage and next check

This selected example builds on the earlier table and benefit checks. On 16 December we evaluated the review's EMC text, table, linked sources and guidance above, including contrary evidence. A PubMed sunitinib search yielded five records and an OpenAlex search yielded 129 leads. Seven titles explicitly naming guidelines were identified in this latter query. We inspected six for EMC guidance including both UK soft tissue versions. The 2016 NCCN article returned 403. The [GEIS supporting review](https://pubmed.ncbi.nlm.nih.gov/34340159/) was available in abstract only on checked routes. Other leads await eligibility and full clinical assessment. Crossref listed no updates for the review, references 28–30 or GEIS in these queries. Unlinked changes remain possible.

[Plan](plan.txt) · [Search and source receipts](sources.json) · [Checks](checks.csv). Run `python -B check.py` for denominator sensitivity and `python -B check.py path/to/raw` for public snapshots named by source key with lxml and PyMuPDF. AI review only. Have a human compare the caption and both treatment columns to the guidelines. A dedicated source for the first-line designation or an updated table could change the assessment. Keep the GEIS evidence grading and the ESMO radiation claim (references 25–26) pending separate audit.
