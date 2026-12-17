---
id: DOC-EMC-TRANSFER-LEG-20261217
title: What can a leg radiation plan tell us about EMC?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Verify histology, reported radiation units and later claims and identify the fusion symbol in two linked reports.
scope: One planning paper and meeting record, selected clinical and molecular passages, downstream treatment claims and their supporting references.
audience: [external reviewers, maintainers]
---

# One plan comparison and a repeated gene spelling

**Use NR4A3 when looking up the fusion gene.** [Chow, 2018, p. 3 left](https://pmc-oa-opendata.s3.amazonaws.com/PMC6248264.1/PMC6248264.1.pdf#page=3) and [Terlizzi et al., 2020, p. 734 left](https://repositoriosaludmadrid.es/bitstreams/ae55a253-e4c7-4ee4-87a5-da3a1825de48/download#page=9) each print **NRA3** twice in the description of extraskeletal myxoid chondrosarcoma (EMC). Terlizzi cites Chow directly as reference 24. Both use the same sequence of partners. Link the instances under one spelling issue. Citation and matching text cannot establish how the spelling arose. This finding changes search terms. It gives no basis to change the 41 EMC diagnoses or the treatment estimates in the [earlier cohort check](../../2026-12-16-emc-landmarks/french/README.md).

- [Reference 12](https://pubmed.ncbi.nlm.nih.gov/8570200/) in Chow links EWS to CHN. [Reference 13](https://pubmed.ncbi.nlm.nih.gov/10537274/) links TAF2N to TEC. [Reference 14](https://pubmed.ncbi.nlm.nih.gov/15188455/) equates NOR1, CHN and TEC. [HGNC](https://rest.genenames.org/fetch/symbol/NR4A3) gives CHN and NOR1 as aliases of NR4A3, Gene 8013. [TAF2N](https://rest.genenames.org/fetch/symbol/TAF15) is a former symbol for TAF15. Keep the historical band wording identifiable. The reports use older assignments including 9q22, and Clark gives a broader range. A modern map alone cannot establish a transcription error in an earlier karyotype.
- **Keep TCF12.** Ref 14 itself reports [TFG](https://rest.genenames.org/fetch/symbol/TFG), a different gene from [TCF12](https://rest.genenames.org/fetch/symbol/TCF12). An apparent citation mismatch weakens on checking the [deposited bibliography](https://api.crossref.org/works/10.1002/gcc.20044). It includes [Sjögren et al., 2000](https://pubmed.ncbi.nlm.nih.gov/11156374/), which directly documents TCF12 and TEC. Cite that primary study for precision. PubMed labels a correction to an author name. The full wording in Hisaoka remains unchecked.
- Terlizzi also cites [two skeletal cases](https://pubmed.ncbi.nlm.nih.gov/9149016/) and [an imaging series](https://pmc.ncbi.nlm.nih.gov/articles/PMC6011095/). Neither the first abstract nor the second body supplies an explicit TCF12 match. The similar spelling already logged in [kit-46](../../2026-12-16-emc-landmarks/kit/checks.csv) appears beside different citations, including Hisaoka. Keep the connection uncertain. No additional independent error is inferred.
- Chow's [reference 11](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/) supports frequent recurrence. Of 73 treated with curative intent, 27 had local recurrence, 19 distant and 36 any recurrence. That implies ten with both if the two categories exhaust the reported union. These are crude counts. Do not add the first two as unique patients.

## The proposed radiation treatment was never delivered

The [earlier uncertain screen, rank 123](../../2026-12-16-emc-landmarks/screen/decisions.csv) led to [Chan et al., pp. 3–8](https://pmc-oa-opendata.s3.amazonaws.com/PMC5726022.1/PMC5726022.1.pdf). The authors used a single set of patient images to compare two plans. Page 7 explicitly says the patient never received intensity-modulated radiotherapy (IMRT). Delivery of the conventional plan remains unclear. The 50 cm span in Figure 1 describes the target. The report gives no pathology subtype or follow-up. [Reference 10](https://pubmed.ncbi.nlm.nih.gov/7493839/) concerns a different paraspinal mesenchymal tumor.

| Source | Read it this way | What remains unknown |
| --- | --- | --- |
| Results pp. 5–6 and [Figures 3–4](https://pmc-oa-opendata.s3.amazonaws.com/PMC5726022.1/PMC5726022.1.pdf#page=4) | The left legend of Figure 4 reads cGy. The normalization label and prose use percentages. A level of 100 represents 59.4 Gy and 112 represents 66.528 Gy, close to the 66.6 Gy boost target. Literally 100 cGy would be 1 Gy. | The system may have scaled its display internally. Clarify the legend for readers. There is no evidence of a delivered dose error. |
| Figure 5, p. 7 | The maximum planned bone dose fell from 120% to 108% of the prescription. The reported dose to half the bone was 17 Gy. | Methods use half the cortex and 45 Gy. The graph labels bone. Raw contours and the separate maximum constraint are unavailable. |
| Discussion and conclusion p. 7 | IMRT reduced high-dose exposure outside the boost while exposing more normal tissue at lower levels. Planning time reportedly fell, setup time was expected to rise. | No paired timing data, fracture counts, responses or survival comparison. |

**Graph check.** Extract the 850 × 705 pixel image on PDF page 5. With zero-based coordinates, x = 101 to 821 spans 0–140% dose and y = 610 to 107 spans 0–100% volume. Near half volume, the solid bone curve gives about 16.2–17.8 Gy using rows 356–361, dark pixels in columns 220–279 and two-pixel perturbations of the horizontal anchors. At the nominal 112% column (677), the dotted target trace spans about 21.7–22.1% and the thick solid step about 1.4–5.4%. These are selected raster bounds, sensitive to line width and binning. They support the direction while leaving the strict less-than-5% threshold unresolved.

The [meeting record](https://doi.org/10.1109/iembs.2000.900715) matches the title and single-case comparison. The Chicago 2000 footnote is on journal p. 3. The index year 2002 matches Crossref creation. Five versus six credited authors and missing full proceedings pages warrant separate version records. The journal PDF and PubMed agree on Schupak, while [PMC XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC5726022.1/PMC5726022.1.xml) has Schupakm. The subtype remains pending across clinical and nonclinical streams.

## What later authors actually used

[Terlizzi, p. 734 right](https://repositoriosaludmadrid.es/bitstreams/ae55a253-e4c7-4ee4-87a5-da3a1825de48/download#page=9) cites Chan as ref 33 for dose distribution and speculates about benefit. [Ghaith et al., Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC12812003/) group Chan as ref 39 with four other references beside a survival comparison. Chan supplies no survival data. [Ref 24](https://pmc.ncbi.nlm.nih.gov/articles/PMC6815626/) groups IMRT with two other modalities at bone sites. Keep the citing study's own analysis separate. [Brazilian guidance, p. 478](https://www.scielo.br/pdf/ramb/v63n6/0104-4230-ramb-63-06-0477.pdf#page=2) addresses dosimetry. An [annotated bibliography](https://link.springer.com/article/10.1007/s11864-003-0046-3) discusses an opportunity to reduce fracture risk.

A second lead is [Filannino et al.](https://doi.org/10.4172/clinical-practice.1000433), linked by different indexes to different Chan versions. The two index abstracts agree on temporary stabilization with trabectedin followed by radiation. The [earlier PDF extraction](../../2026-12-13-emc-clinical-search/series/README.md) separates stable lung nodules from growing mediastinal nodes. No paired lung diameters or isolated drug effect follow.

- [Remiszewski et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC12504171/) cite this case three times. The metastatic disease section applies 50–90% to lung spread among patients. The indexed abstract applies it to distant spread overall. The systemic therapy section reports over 12 months of stable disease. The abstract describes temporary stability and follow-up after additional radiation. The radiotherapy section describes survival beyond 41 months. The abstract documents a person alive at 41 months from metastasis, 28 months from treatment initiation. Verify the full discussion, dates and endpoints before proposing any correction.
- [Chiusole et al., Discussion ref 24](https://pmc.ncbi.nlm.nih.gov/articles/PMC7308468/) use stronger language about synergy than the case abstract. A single treatment sequence cannot separate either therapy's effect from an interaction. [Timon ref 15](../../2026-12-16-emc-combination/localrt/README.md) and the [Ellis link](https://pubmed.ncbi.nlm.nih.gov/36944557/) stay separate. The latter passage was unavailable.

## Limits and replay

[Checks](checks.csv) and [coverage](coverage.csv) are partial. Chow's explicit EMC prognosis supports inclusion despite [rank 152's split screen](../../2026-12-16-emc-safety/screen/decisions.csv). Remaining conventional disease sections and linked full sources await review. Terlizzi adds one passage to the existing unfinished audit. The links were explored after the [initial plan](plan.txt). This is AI work pending human review.

[Passages](passages.csv) distinguish cited content from graph links. For Chan the snapshots contain 23 journal links in OpenAlex, 13 in OpenCitations and 12 in Semantic Scholar, with overlap. The alternate fracture DOIs map to [one PMID](https://pubmed.ncbi.nlm.nih.gov/15687153/). Chapter versions remain linked leads. Crossref update queries for both Chan records, Chow, Terlizzi and Filannino returned no indexed updates. Coverage is incomplete. Failed retrievals, challenge pages and empty responses provide no negative evidence.

Run `python -B check.py` for counts and arithmetic, or append the archived source directory to verify [hashes and source passages](sources.json) with pdftotext, PyMuPDF and Pillow. Next obtain the [Filannino PDF](https://zenodo.org/records/14456060) again and trace the denominator for 50–90% to its source. Seek the full conference pages for subtype, then review the original dose legend and paired gene passages independently.
