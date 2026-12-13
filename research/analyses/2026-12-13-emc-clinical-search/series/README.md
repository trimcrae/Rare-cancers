---
id: DOC-EMC-HISTORICAL-LUNG-FOLLOWUP
title: When lung nodules and chest lymph nodes change differently
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Trace possible lung measurements and repeated patient histories through three older treatment reports and their citations.
scope: Sunitinib, interferon, chemotherapy and selected reports that cite them.
audience: [external reviewers, maintainers]
---

# When lung nodules and chest lymph nodes change differently

**In one published case, lung nodules were stable while lymph nodes between the lungs grew and breathing worsened.** A scan summary that simply calls this chest disease stable would miss an important change. This case adds a distinct anatomical example to the [two reports of pelvic growth](../../2026-12-13-emc-lung-outcomes/search/README.md).

## Recovered trial and scan history

[Filannino and colleagues, 2018, pp. 954–956](https://zenodo.org/records/14456060) describe one person with extraskeletal myxoid chondrosarcoma (EMC). The [original PDF, printed page 955](https://zenodo.org/api/records/14456060/files/fulltext.pdf/content#page=3) describes the lung and lymph node findings separately.

- In 2012 the authors described small bilateral lesions suspicious for metastases that remained stable across several scans. Individual lesions cannot be tracked from 2012 to 2018.
- Pazopanib on an unnamed trial began in February 2015. After seven months the authors described progression at all sites. Further progression followed doxorubicin. There is no lesion key for either course.
- Trabectedin began in March 2016. Radiotherapy to several lesions followed. In February 2017, an irradiated gluteal mass had shrunk, while the authors described combined mediastinal and pulmonary disease as unchanged. A new neck lesion appeared in August.
- In March 2018 they described stable bilateral lung nodules, the largest measuring 2 cm, alongside slight growth of mediastinal lymph node disease and worsening shortness of breath requiring oxygen. Radiation to the mediastinum followed, with reported improvement in breathing.

The 2 cm is one maximum, with no paired lung diameters. The case offers no basis for calculating lung shrinkage or assigning a formal response category. The sequence cannot separate effects of trabectedin, radiation or natural history. No molecular confirmation was reported. Avoid counting the patient again as an independent pazopanib cohort or interpreting treatment duration as progression-free survival.

The recovered PDF matches the [September file hash](../../../literature/emc-census-2026-09-12/filannino2018-retrieval.json) exactly. The [earlier reading ledger](../../../literature/emc-census-2026-09-12/reading-ledger.json) had already flagged the repeated local treatments and mediastinal progression. The added information here is the explicit contrast between nodules and nodes on the same scan. Title and authors were checked because a printed DOI alone can misidentify this report.

## A lung-specific report outside English-language searches

[Yoshino and colleagues, 2002, printed p. 282](https://www.jstage.jst.go.jp/article/skincancer1986/17/3/17_3_279/_pdf#page=4) describe shrinkage on cisplatin and doxorubicin in reference 5, immediately before a separate interferon reference. The Japanese title of the 1987 report by 山本正洋 and colleagues describes a marked chemotherapy response of lung metastases in a case of EMC. The [CiNii identifier](https://cir.nii.ac.jp/crid/1573105975743576576) and [National Diet Library record](https://ndlsearch.ndl.go.jp/books/R100000136-I1573105975743576576) describe the same item, 東北整災紀要, volume 31, p. 182. The latter is a print record linked to CiNii.

**Keep this as a retrieval lead.** The title specifies the site. The later article supplies the drug names. We could not inspect the original report for diagnosis, measurements, dates, other treatments or response criteria. The Japanese term for a marked effect does not establish a formal partial response. Do not count the citation as a measured observation.

## Earlier gaps and other checks

- [2014 sunitinib report](https://pubmed.ncbi.nlm.nih.gov/24703573/). The [Milan repository](https://air.unimi.it/handle/2434/484366) identifies its publisher PDF as restricted. Reuse the [earlier two-case review and overlap caution](../../2026-12-13-emc-lung-outcomes/history/README.md). The two initial patients cannot safely be added to ten.
- [1995 interferon case](https://pubmed.ncbi.nlm.nih.gov/7606973/) and [2001 McGrory series](https://pubmed.ncbi.nlm.nih.gov/11153986/). Neither full text was recovered. The [Drilon discussion before Table 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/) calls the former a partial response and describes two systemic responses in the latter. It gives no lung target measurements. Earlier findings stand.
- [Wąż and colleagues, cases A and B](https://journals.viamedica.pl/oncology_in_clinical_practice/article/download/108816/86091). In A, pulmonary nodule maxima increased from at most 6 mm in February 2024 to 9 mm by June before planned chemotherapy. These are different scans with changing nodule counts and no lesion key. Cardiac risk altered the plan and subsequent outcomes are unknown. In B, progression following first-line treatment and temporary stability during second-line treatment lack separate lung measurements.

[Source and access records](sources.json) retain dates, links, hashes and failures. We rechecked the three index papers via Crossref, OpenAlex, Semantic Scholar and public publisher or institutional routes. We searched OpenAlex citing works for disease and treatment context, followed the Japanese reference into CiNii, J-STAGE and the National Diet Library, and matched the Filannino report through Zenodo. Direct Japanese title lookup on J-STAGE returned an error. A broader disease title query succeeded. The citation search was exploratory, with unresolved full texts and no claim that every citing paper was reviewed. Publication of a lung effectiveness analysis remains unsupported.
