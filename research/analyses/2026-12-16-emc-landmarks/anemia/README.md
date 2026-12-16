---
id: DOC-EMC-LANDMARKS-ANEMIA-20261216
title: Which symptoms led to diagnosis and what did treatment change?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Check two case reports against their own observations and trace the lung case into a later symptom table.
scope: Two primary case reports and selected comparisons in a mixed pulmonary chondrosarcoma review.
audience: [external reviewers, maintainers]
---

# Which symptoms led to diagnosis and what did treatment change?

**Two changes matter for interpreting patient accounts.** A review lists cough and coughing up blood for someone whose report explicitly denies both at presentation. A separate French paper makes an absolute statement about chemotherapy resistance even though one of its own references describes responses. Neither case measures drug-induced shrinkage of lung metastases.

The two case reports were selected before checking their results. The downstream review and sensitivity analyses were added after following citations. The review cutoff remains 15 December 2026. These are public-source comparisons by AI, pending independent human review. No formal correction is claimed.

## First check the presenting symptoms

Compare [Zhou et al., Case presentation, p. 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC3487864.1/PMC3487864.1.pdf#page=1) with [Milacek et al., Table 2, p. 6, ref 41](https://pmc-oa-opendata.s3.amazonaws.com/PMC12722692.1/PMC12722692.1.pdf#page=6). The first states “without cough, sputum, and hemoptysis”. The second gives “Cough, Haemoptysis”. Age, sex, lobe, all three specimen dimensions, surgery and 32 months of follow-up match. The review describes symptoms leading to consultation on p. 4. Zhou describes severe anemia and emaciation on admission. Later respiratory symptoms would answer a different question and none are described. This is **one row with two reversed symptoms**.

Another source, [Balanzá et al., Table 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC5011171/), preserves severe anemia for Zhou. Its discussion lists several possible symptoms across reports. Neither this list nor similar grouped citations establish which symptom belonged to whom. Its separate year discrepancy is already logged under `downstream-11`.

### How much can that change the review?

The [review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12722692/) mixes histologies. Its Table 1 search flow gives 971 − 36 − 36 − 1 − 856 + 3 = 45 articles. Table 2 has 46 patient rows, including two for Kalhor. The median age of 52 and 25 men reproduce. Each symptom was counted once per row, ignoring case and word order. One row (Nasri) has no symptom data. The numbers describe the reports and cannot estimate how often an EMC patient has these symptoms.

| Reconstruction from Table 2 | Cough | Coughing up blood |
|---|---|---|
| As printed, all 46 rows | 21/46 (45.7%) | 11/46 (23.9%) |
| Change only Zhou's presentation | 20/46 (43.5%) | 10/46 (21.7%) |
| Same change, drop the row with missing symptoms | 20/45 (44.4%) | 10/45 (22.2%) |
| Alternative scope, omit the three explicitly EMC-titled reports from 46 | 20/43 (46.5%) | 9/43 (20.9%) |

The prose gives 45% and 24%. The remaining counts are 15 with dyspnea, 12 with chest pain and four with weight loss. Rounding or truncation varies. Cough still leads after the change. Absence of symptoms, absence of respiratory symptoms and incidental radiological discovery are distinct categories. The last cannot be reconstructed simply by counting the first two.

The last scenario addresses an ambiguity. Methods p. 3 excludes myxoid sarcoma. The histopathology section on p. 8 describes EWSR1–NR4A3 before placing that type outside scope. Yet the three sources in refs 41, 42 and 46 name pulmonary extraskeletal myxoid chondrosarcoma. The authors might have intended a narrower exclusion for the distinct entity called primary pulmonary myxoid sarcoma. Clarify eligibility before removing anything. The sensitivity calculation only uses explicit titles and leaves other uncertain histologies alone.

Two controls support the review's other rows on p. 7. [Balanzá's own case](https://pmc.ncbi.nlm.nih.gov/articles/PMC5011171/) had hemoptysis and a right lower lobe mass. [Endicott et al., pp. 18–19](https://www.sciedu.ca/journal/index.php/jst/article/download/7923/5020) reported acute dyspnea at initial presentation and no symptoms at later clinic assessment, with a left upper lobe mass. Both reported six months without evidence of recurrence. The table uses PET/CT size for the former and gross dimensions for the latter. Matching age and sex provide no basis to merge them.

## What changed before the lung operation?

[Zhou, pp. 1–4](https://link.springer.com/article/10.1186/1746-1596-7-112) reported a 41 × 33 mm lung mass in August and 55 × 48 mm in October. The longer diameter rose by 14 mm (34.1%) and the shorter by 15 mm (45.5%). The two scans precede surgery. A single published view and missing exact dates prevent reliable estimation of a rate. Old films were unavailable. The reported decade of nodule history does not establish a continuous growth trajectory.

* Hemoglobin was 54 g/L (5.4 g/dL). Iron divided by binding capacity gives roughly 3% saturation. The case reports iron and transfusion, slight improvement, then explicitly describes anemia as cured by transfusion before planning surgery. No anemia at discharge two weeks later is compatible with sustained improvement. The discussion attributes correction to removal. Serial hemoglobin values and a way to separate the effects are missing. The [mouse study, ref 18](https://pubmed.ncbi.nlm.nih.gov/18207304/) cannot establish the proposed cause here.
* The authors favored a primary lung EMC after examination, staging and pathology. Negative tests support apparently isolated disease. [Two previous patients](https://pubmed.ncbi.nlm.nih.gov/3731040/) presented with lung metastases two and ten years before finding the limb primaries. [An earlier uncertain pulmonary case](https://pubmed.ncbi.nlm.nih.gov/11328537/) also entertained EMC. Neither observation settles origin here.
* There is no reported fusion test. [Thway et al.](https://pubmed.ncbi.nlm.nih.gov/21997693/) documented a morphologic mimic. [A subsequent discussion, ref 13](https://doi.org/10.4172/2157-7099.1000220) proposed including the pulmonary case under that alternative. No retrieved source demonstrated genetic reclassification of this specimen. Keep the original diagnosis with uncertainty and report 32 months of postoperative observation separately.

## What the French report can support

Compare [Sasbou et al., pp. 1–5](https://pmc-oa-opendata.s3.amazonaws.com/PMC4495793.1/PMC4495793.1.pdf) and [publisher text](https://www.panafrican-med-journal.com/content/article/20/360/full/).

| Claim | Evidence and correction |
|---|---|
| Discussion p. 3 states “Cette tumeur ne répond pas à la chimiothérapie” | [Ref 3, McGrory abstract](https://pubmed.ncbi.nlm.nih.gov/11153986/), reports a partial and a complete response among six receiving chemotherapy for systemic disease. [Stacchiotti 2013, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC3879193/) independently records four partial responses among ten evaluable of eleven treated. These are separate series and response definitions. No survival reconstruction is involved. |
| Résumé presents surgery followed by chemotherapy as management | Negative staging, excision and six weeks of combination chemotherapy preceded the reported twelve months free of local recurrence or metastasis. There was no measured residual target. Responses in advanced disease cannot establish additional benefit after surgery. |
| T2 signal is low in the patient narrative | Figure 1 calls it high. The bright lesion and general discussion favor the caption. Check the original MRI sequence before changing T1 or T2. The approximately 146 mm overlay is compatible with the reported 14.6 cm dimension. |
| Middle third of the thigh in the résumé | The case and MRI text say upper third. This large mass could span both. Preserve left thigh as the reliably shared site. |
| Vimentin always expressed and CD99 often expressed | [Ref 1, Tables 1 and 3](https://www.nature.com/articles/3880161/tables/3) gives 16 of 18 vimentin positive including one focal, and zero MIC2 (CD99) positives. Neither negative cases nor untested tumors can be converted into a universal rule. The [full report, p. 900 and ref 30](https://www.nature.com/articles/3880161.pdf), flags 15 cases for a publication matching McGrory. Avoid combining the series. |

## Limits and replay

[Claim comparisons](checks.csv) · [Coverage](coverage.csv) · [Citation passages](passages.csv) · [Symptom extraction](symptoms.csv) · [Source receipts](sources.json)

We checked the published PDF, PMC version 1 XML, publisher pages and every deposited figure for both cases. No attached result supplements were identified. Zhou's separate virtual slide viewer failed over HTTP and HTTPS. A dated Wayback lookup and CDX search yielded no usable slide, and another lookup timed out. Keep that audit open. Sasbou's available report is covered, with unresolved source questions retained. The Milacek comparison is partial, including a check of its CARE supplement. The other sections, figures and recurrence calculations remain to be audited.

The [plan](plan.txt) covers two initial reports. The 31 cited sources and 31 forward leads are mapped separately. PubMed linked citations, OpenCitations and Semantic Scholar were merged by identifiers. Three title leads without PMID or DOI await reconciliation. Abstracts, snippets, inaccessible books and index links are labeled. The apparent citation from PMID 33500692 was withdrawn after checking all seven references in the PMC and PubMed versions. No linked correction surfaced for these three reports in PubMed or Crossref. No further citing record for the mixed review surfaced in these three citation services. This leaves onward spread of the symptom reversal unproven. For the French case, one grouped citation discusses age and sex and the other passage was unavailable. Neither link establishes repetition of the chemotherapy claim. The additional pre-Zhou PubMed query covered publication dates through 26 August 2012 only and cannot establish priority.

Run `python -B check.py` here for local checks. A zero symptom flag means no positive mention. The separate missing flag marks unavailable symptom data. For receipt, source and arithmetic replay use `python -B check.py /path/to/raw` with lxml and pdftotext. Store each successful receipt under its key. Live APIs and publisher responses can change. Hash replay verifies the exact snapshot. Image interpretation remains an AI reading.

**Next step.** Independently compare the presentation row and chemotherapy sentence against their original reports. Check Milacek's remaining eligibility and recurrence claims. Reopen Zhou's pathology if an archived slide or original molecular report becomes available.
