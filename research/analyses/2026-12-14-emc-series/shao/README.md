---
id: DOC-EMC-SHAO-PRIMARY
title: What the original 40-case preview and conference archives add
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Bound the adolescent observation and check for a conference precursor.
scope: Original preview, public metadata and six USCAP pathology supplements
audience: [external reviewers, maintainers]
---

# The youngest patient was 16. Their site and course remain unknown.

[Shao et al.](https://doi.org/10.1016/j.anndiagpath.2016.04.004) reported one adolescent among 40 patients with extraskeletal myxoid chondrosarcoma (EMC). The [archived publisher preview](https://web.archive.org/web/20240217012925id_/https://www.sciencedirect.com/science/article/abs/pii/S1092913416300235) matches the [archive digest](https://web.archive.org/cdx/search/cdx?url=www.sciencedirect.com/science/article/abs/pii/S1092913416300235&output=json). Its Methods, Clinical findings and Discussion snippets give three affiliated hospitals' surgical pathology and consultation files from 2006–14, follow-up when available, presentation ages 16–72 (median 49), and all but one adult. Together these identify the minimum age as the adolescent's recorded presentation age. A pediatric MeSH heading filter alone would miss the [PubMed record](https://pubmed.ncbi.nlm.nih.gov/27402218/) despite the abstract's explicit age group.

The preview gives 24 lower limb or girdle tumors (16 thigh, three each groin and buttock, one each knee and foot), eight upper limb or girdle, four trunk and two head and neck. If each patient has one mutually exclusive site, the abstract's remaining sacrococcygeal and perineal sites must each have one case. **All six groups can still accommodate the adolescent.** Anatomical overlap or different coding would weaken even the one-each inference. The preview points to a table without displaying the rows. Neither 12/14 EWSR1 rearrangements nor the five- and seven-year overall survival estimates (71% and 60%) establish the adolescent's molecular result or course. EWSR1 alone cannot establish an NR4A3 fusion. There is no extractable individual lung or treatment endpoint here.

[Crossref](https://api.crossref.org/works/10.1016/j.anndiagpath.2016.04.004) lists 58 references including [Han et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3029822/) at 22. That sacrococcygeal chemotherapy case presented at 15. Different ages argue against direct duplication, but referral timing or age recording could differ. A citation establishes neither inclusion nor independence. The nearby references include historical diagnostic labels and [a mesenchymal chondrosarcoma](https://pubmed.ncbi.nlm.nih.gov/25838713/). Do not count this citation cluster as additional pediatric EMC patients.

## Search boundaries

The live publisher route returned 403. OpenAlex, OpenAIRE and Semantic Scholar did not yield a usable full report or patient table. DataCite and Figshare linked-output searches were empty. A PubMed author and title/abstract check (Shao R, Lao IW or Fan Q with myxoid chondrosarcoma or NR4A3) returned the target and an animal study. Crossref proceedings and author/title checks found no matching precursor. These were targeted probes. A missing table in a preview says nothing about what the complete paper contains.

Screened six Modern Pathology bone and soft tissue supplements using text extraction, EMC/ESMC, myxoid chondrosarcoma, NR4A3 and author fragments. No matching Chinese 40-case precursor emerged. Other EMC mentions below are screen results, with no pooling or implied distinctness.

- [2012 abstract 33](https://www.nature.com/articles/modpathol201210.pdf#page=4) gives the lung observations below.
- [2013 abstracts 41, 50 and 75](https://www.nature.com/articles/modpathol20132.pdf) include diagnostic comparisons (12 and three EMC) and Stockman's 18 adults aged 29–79 with 17 followed. Seven of nine with broadly defined INI1 loss had metastases. Disease deaths were three of nine versus one of eight with retention. These small descriptive groups cannot establish prognosis for a child.
- [2014 abstract 30](https://www.nature.com/articles/modpathol20146.pdf) reports Agaram's 26 cases, likely overlapping the [full report](https://pmc.ncbi.nlm.nih.gov/articles/PMC4015728/).
- [2015 abstracts 89 and 100](https://www.nature.com/articles/modpathol20158.pdf) include one diagnostic comparator and an angiosarcoma series with Fudan author matches, respectively.
- [2016 abstracts 57 and 59](https://www.nature.com/articles/modpathol20162.pdf) include one TAF15-NR4A3 case and ten EMC comparators.
- [2017 abstract 61](https://www.nature.com/articles/modpathol2016243.pdf) reports PD-L1 staining in one of two EMC. This is a tissue observation.

## A separate lung follow-up discrepancy in bone primaries

Demicco's 2012 abstract 33, Table 1 reports four bone primaries among 128 EMC. These are outside the target soft tissue cohort.

| Age and sex | Site | Outcome in 2012 |
|---|---|---|
| 38 M | Ilium/sacrum | No evidence of disease at 5 months |
| 44 M | Manubrium | Lung metastases at 26 months |
| 54 F | Iliac | No evidence of disease at 36 months |
| 74 M | Anterior third rib | Local recurrence at 36 months, lung metastases, disease death at 61 months |

The prose assigns disease-free status after removal of pulmonary nodules to the surviving metastatic patient, by elimination the 26-month case. This was the EWSR1-positive, NR4A3-negative case on separate break-apart tests. The rib tumor showed the reverse pattern and both iliac tumors were positive for both. Separate tests do not prove the fusion partners.

The [2013 journal abstract](https://pubmed.ncbi.nlm.nih.gov/23588370/) shares six authors, the same four anatomical presentations plus a humerus case, and the 36/61-month sequence. It pairs lung metastases at 26 and 74 months with **alive with disease** at 44 and 74 months respectively. Two others were disease-free at five and 24 months. This likely expands the earlier series. Do not add the cohorts or metastatic counts. The earlier 36-month disease-free follow-up exceeds both later disease-free times, so exact linkage remains uncertain.

If the 26-month case and time origin match, 18 months separate the lung and last status landmarks. That difference cannot establish time without disease, when or where disease recurred, or the effect of surgery. Later follow-up, revised classification or different cases could explain the change.

**Next step.** Obtain the full Shao table and any row-linked follow-up through a public deposit. Separately check the 2013 bone series table for manubrial site, molecular status, surgery date, residual disease and follow-up origin before linking outcomes. No manuscript or patient-count change from this AI screen pending human verification.

## Replay

Run `python -B check.py` for the allocation constraints and conditional interval. For captured-source checks, use `python -B check.py DIRECTORY` with lxml and Poppler's pdftotext. Save raw response bytes under the keys in [sources.json](sources.json) for entries with SHA-256 digests. Live results can change. The checks verify captured hashes, archive identity and selected text anchors. They cannot validate patient linkage. No full reports are redistributed.
