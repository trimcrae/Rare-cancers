---
id: DOC-EMC-IMMUNOSARC-CITATION-FOLLOWUP
title: Where the nivolumab citations lead
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Check whether citing papers or datasets establish additional scan results and test a pediatric lead.
scope: IMMUNOSARC I citation search and a related Polish study of 42 children across diagnoses.
audience: [external reviewers, maintainers]
---

# Where the nivolumab citations lead

**No independent confirmation of two Choi responses emerged.** A review that lists nivolumab for extraskeletal myxoid chondrosarcoma (EMC) points to several different settings. Following one reference to a larger pediatric series exposed a progression after two cycles in a patient labeled only as having extraskeletal chondrosarcoma. The subtype and the patient's presence in the earlier series remain uncertain. Do not count this as a confirmed EMC progression.

## Read the whole treatment row

[Table 1, PDF p. 6](https://pmc-oa-opendata.s3.amazonaws.com/PMC9853527.1/PMC9853527.1.pdf#page=6) lists nivolumab in the EMC row and cites three studies. The table catalogs antibodies. Other drugs in the regimen matter.

- Reference 38 is [Alliance A091401](../../2026-12-13-emc-trials/extension/README.md), with one person with EMC randomized to each arm. The [appendix](../../2026-12-13-emc-validation/supplements/README.md) does not establish either person's individual outcome.
- Reference 73 is [IMMUNOSARC I](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/). All four EMC bars represent combination treatment with sunitinib. Do not attribute the partial response to nivolumab alone.
- Reference 102 is the [2020 Polish pilot](https://doi.org/10.21873/anticanres.14738). The accessible [abstract](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&retmode=xml&id=33288608) mentions one soft tissue sarcoma among ten children. Journal full text was inaccessible and the university record is bibliographic only. The [2024 nationwide report](https://www.mdpi.com/2072-6694/16/5/968) calls that study its pilot in Methods, reference 6. Tables 4 and 7 report progression in the single extraskeletal chondrosarcoma. Table 4 row 9 prints “Extrasceletal” and two cycles of nivolumab. Neither table establishes myxoid histology. The 2024 study also has another soft tissue sarcoma, a rhabdomyosarcoma. The earlier and later cases cannot be matched by count. Seek the 2020 treatment table before assigning a subtype.

The same review's pembrolizumab entry led back to [Starzer, supplement p. 9](https://pmc-oa-opendata.s3.amazonaws.com/PMC7993298.1/jitc-2020-001458supp001.pdf#page=9). Center 1 row 7 identifies EMC, lung and soft tissue metastases, progressive disease on pembrolizumab and three months of progression-free survival. The preceding 25.8 months is labeled previous relapse-free survival. Neither the site of progression nor pretreatment growth can be inferred. Row 5 says only myxoid chondrosarcoma. The [earlier 35-row evaluation](../../../autonomy/fresh-discovery-2026-10-04-round3/immune/RESULTS.md) flags possible overlap with Vienna reports. No new patient is added.

## Why the pediatric summary needs checking

All 42 treatment rows match between [PMC XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC10931151.1/PMC10931151.1.xml) and the publisher HTML for the fields analyzed. The [publisher lists a minor correction](https://www.mdpi.com/2072-6694/16/5/968/notes) on 4 November 2024. The [earlier PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC10931151.1/PMC10931151.1.pdf#page=6) and [revised PDF](https://www.mdpi.com/2072-6694/16/5/968/pdf#page=6) retain the following reporting problems. These are pooled pediatric findings, independent of the four adult EMC cases.

| At end of follow-up | Children | Anti-PD-1 cycles from Tables 1–4, median (range) | Doses reported on p. 6 |
|---|---:|---:|---:|
| Complete remission | 15 | 26 (7–51) | 26 (7–51) |
| Stable disease | 4 | 15 (1–20) | 15 (1–20) |
| Progressive disease | 23 | **3 (1–27)** | **7 (3–21)** |

Count each patient's first listed drug, nivolumab or pembrolizumab. Eight progressive cases list fewer than three cycles, including the chondrosarcoma, and one lists 27. Confirm whether cycles and doses used different definitions or data cuts before proposing a replacement. The abstract and Results print **37.7%** complete remission. Both the rows and Table 7 support 15/42, which is **35.7%**.

The four summary rows describe good functional status as ECOG >2 and poor as ≤2. Their counts fit the opposite direction with a different boundary. Using the Results and Tables 5–6 split, scores 0–1 occur in 9/9 and 9/11 in Tables 1–2. Scores 2–4 occur in 5/8 and 9/14 in Tables 3–4. The printed inequalities yield 0, 0, 4 and 11 respectively. This discrepancy alone does not invalidate the survival models.

Table 7 has 24/42 aged at least 14, precluding a median of 13.6 for the same ages. The middle ages in Tables 1–4 are 14.8 and 15.4, giving 15.1. Sex counts are 29 male and 13 female versus 28 and 14 reported. Clarify time origin and transcription with the underlying data. No linked formal update appeared in the PubMed or Crossref checks. Prioritize independent human verification of the trial-specific evidence before this incidental mixed-diagnosis issue.

## How far the search went

[Plan](plan.txt) · [Sources](sources.json) · [Screen](screen.csv). We reused 157 Europe PMC citations and searched Semantic Scholar citations to the 2020 trial, 2019 abstract, 2024 correlative report and 2020 EMC review. We followed PubMed Central links and added Europe PMC and BioStudies searches for IMMUNOSARC or NCT03277924. Among 227 distinct articles (224 XML, three PDF), 87 had broad cues for both diagnosis and treatment or trial author. Four contained Choi and a broad diagnosis cue in the same paragraph, caption, table row or PDF page. Two were [the original report](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/) and [the review](https://pmc.ncbi.nlm.nih.gov/articles/PMC7563993/) behind the question. The others concern [dasatinib](https://pmc.ncbi.nlm.nih.gov/articles/PMC10417069/) and [bone biology](https://pmc.ncbi.nlm.nih.gov/articles/PMC9862566/). The latter illustrates why a word hit needs context. The [previous assessment](../../2026-12-15-emc-linkage/interim/README.md) stands.

DataCite links to the trial DOI gave eight supplementary records with version duplicates for a different immune classification study. Zenodo gave a separate clear cell sarcoma cohort. BioStudies hits were article records. GEO dropped search phrases, so its zero count is uninformative. The search did not resolve the EMC subtype response by Choi criteria. Non-PMC reports, images, supplements, uncited material and terminology outside the screen could change this. Retain the presentation as the key missing source. No change to the fixed retrieval set.

Run `python -B check.py` for the stored screen counts and sorted cycle lists. With a local raw directory as argument it also checks hashes, repeats the text screen, parses the 42 rows twice and checks key passages with lxml, PyMuPDF and pdftotext. Some XML copies were cached. AI checks only. Independent human review pending.
