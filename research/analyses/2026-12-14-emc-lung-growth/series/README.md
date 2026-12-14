---
id: DOC-EMC-LUNG-SCAN-PAIRS
title: Changes in lung nodules before and after treatment
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Check the timing and comparability of published scan findings.
scope: Nine case histories in eight reports and directly linked evidence.
audience: [maintainers, external reviewers]
---

# When did the lung nodules start to shrink?

**One report dates improvement earlier than the scan in its caption and identifies another treatment given in the same month as the drug.** It shows why a reader needs the timeline inside the image. None of these [nine histories](cases.csv) provides enough numbers to compare how fast the same lung lesions were growing without a drug and how fast they changed on a drug.

## A timeline hidden inside Figure 1

[Wilbur and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC9489176/) describe extraskeletal myxoid chondrosarcoma (EMC) with a PGR–NR4A3 fusion. Their [original Figure 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC9489176.1/po-6-e2200039-g002.jpg) adds information to the text.

| Source | What the authors report |
|---|---|
| Panel A, October 2016, and Case Presentation | New lung nodules on both sides, up to 7 mm, and a pelvic recurrence. |
| Panel A, November 2016 | Tamoxifen started. Pelvic radiation also appears in this month. |
| Panel A, January 2017 | Multiple lung nodules were receding. |
| Panels E and F, caption | Before tamoxifen and four months after starting it. The example nodule became smaller and no new lung nodules were reported. |
| Panel A, November 2017 and May 2021 | No evidence of disease at both points. |

If the calendar labels are accurate, the reported January improvement was **32 to 91 days after starting tamoxifen**, allowing any day in either month. This bounds the time between two reported events. It cannot date the first biological change. The four-month illustration may be from a different visit. Do not assign the January label to that picture or assume the timeline is erroneous.

The report gives no earlier measurements of the same nodules, no follow-up diameter and no formal lung response assessment. The 7 mm maximum also falls below the usual 10 mm size threshold for a non-nodal CT target under [RECIST 1.1](https://doi.org/10.1016/j.ejca.2008.10.026). The timeline names pelvic irradiation, with no lung field specified. Earlier surgery, pregnancy-related changes, the tumor's unusual biology and the lack of a comparison group leave the drug's individual contribution uncertain.

**Keep the reported diagnosis.** A [later report](https://pubmed.ncbi.nlm.nih.gov/40072944/) also describes a PGR exon 2 to NR4A3 exon 2 fusion in a different diagnosis, gynecologic leiomyosarcoma. The latter tumor stained for desmin, while Wilbur's case was negative. [Other examples](https://pubmed.ncbi.nlm.nih.gov/38508521/) support caution about using the gene names alone to identify EMC. No independent pathology review was performed.

## What the other dates and sizes mean

- [Carroll, Case description and Image 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC12660641/). CT showed no distant metastases in November 2017. Trabectedin started in February 2018. New suspicious lung nodules under 1 cm were reported in May and were stable in August while pelvic disease grew. Their appearance cannot be dated precisely across the treatment start. Lung nodules enlarged by August 2019, decreased by January 2020 after pelvic surgery in October 2019 and had disappeared on imaging by May 2020. The paired illustration compares August 2019 with November 2024. It cannot determine the speed or cause of regression. The resected tumor had an NR4A3 rearrangement.
- [Paoluzzi, Figures 1–2](https://pmc.ncbi.nlm.nih.gov/articles/PMC6280406/). Lung disease had progressed after other treatments. The two chest images are at pazopanib initiation and four years later. Neither marks a matched target with paired diameters. The reported changes after radiation in Figures 3–4 concern the pelvis and groin. The tumor had an EWSR1–NR4A3 fusion.
- [Omote, Case presentation and Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC9831112/). The authors describe lung control after starting pazopanib in July 2020 and pelvic enlargement before irradiation in April 2021. Neither the pelvic size nor subsequent changes in pleural fluid or chest nodes measure a lung nodule. An EWSR1–NR4A3 fusion was confirmed.
- [Murshed, Figure 1 and text after Figure 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC9263521/). The images show two views of lung involvement. Follow-up PET on pazopanib was described as stable in the lungs. The metabolic change was elsewhere. EWSR1 was rearranged, with no specific gene fusion detected.
- [Gupta, Case report and Figures 1–3](https://pmc.ncbi.nlm.nih.gov/articles/PMC5351361/). Progression on investigational agents and slower growth on vorinostat are narrative observations. Three views of lung disease and a stated scan frequency do not establish three dated observations.
- [Filannino, pp. 954–956](https://zenodo.org/api/records/14456060/files/fulltext.pdf/content). A gap in surveillance separates earlier small lesions from systemic treatment. In March 2018 stable bilateral lung nodules measured up to 2 cm while chest nodes enlarged. The measured lesion shrinking in Figure 3 after irradiation and trabectedin was gluteal.
- [Wąż, cases A and B, pp. 3–4](https://journals.viamedica.pl/oncology_in_clinical_practice/article/download/108816/86091). In A the reported maximum rose from at most 6 mm in February 2024 to 9 mm by June, an increase of **at least 3 mm in the maximum** taking the printed values literally. The number also increased. A new nodule could have become largest. This difference alone cannot quantify growth of a tracked lesion. The November 2023 resection size is a pathology measurement. Therapy was planned and later outcomes were unknown. In B the treatment summaries describe progression then temporary stability across sites, with no separate lung change.

## Scope and reproduction

**Shelve a standalone growth comparison from these reports.** Reopen with two dated pretreatment measurements of the same lung burden, a documented treatment start and comparable on-treatment measurements. Require the intervening treatment history. A case timeline can show the order of events even without the measurements needed to calculate a rate.

The 14 December check covered the eight named full reports from two earlier audits, reusing verified cached copies. It included all nine histories, regardless of outcome, with no attempt to identify patients or pool cases. Direct visual checks covered Wilbur Figure 1, Carroll Image 3, Paoluzzi Figures 1–2, Murshed Figure 1 and Gupta Figures 1–3. Other image checks used captions. No sizes were estimated from pixels.

[Search and source receipts](sources.json) include the image files, digests, citation queries and access gaps. HTTP status 0 records no response. PubMed searches used EMC terminology with tamoxifen and PGR with NR4A3. Crossref, Europe PMC and OpenAlex added title and citation searches. The five indexed citing records identified via OpenAlex included four also found via Europe PMC. None supplied a second measurement series for Wilbur's case in the material inspected. Two wider Europe PMC searches timed out. Other linked checks included the following.

- [Kinoshita's abstract](https://pubmed.ncbi.nlm.nih.gov/26434451/) describes regression after biopsy without drug treatment. Carroll cites this earlier history. Full text remained inaccessible. A [separate imaging series](https://pmc.ncbi.nlm.nih.gov/articles/PMC6011095/) cites it in discussion and adds no matched pulmonary measurements for this history.
- [This Figshare file](https://doi.org/10.6084/m9.figshare.30316384.v1) is a one-page CARE reporting checklist for [a different case](https://pmc.ncbi.nlm.nih.gov/articles/PMC12659415/) involving abdominal lesions. It provides no lung scan series.

Discovery results overlap and remaining citing texts and supplements have not all been assessed. These searches cannot establish completeness or frequency. Run `python check.py` for coverage and arithmetic. With ImageMagick and Tesseract installed, `python check.py --fetch` also verifies the Wilbur article and figure hashes, caption text and the presence of date and treatment labels by optical character recognition. Label placement and clinical interpretation require visual review.
