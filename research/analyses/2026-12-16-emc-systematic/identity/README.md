---
id: DOC-EMC-SYSTEMATIC-IDENTITY-20261216
title: Three identifier collisions in the EMC literature inventory
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Prevent a metastatic EMC report being merged into a thyroid case and two older reports being counted twice.
scope: All 14 occurrences in the three assigned groups, using clinical and bibliographic evidence.
audience: [external reviewers, maintainers]
---

# Keep four reports across the three groups

**A historical link joins two different clinical reports.** Following that link uncritically could discard a case of EMC involving the lung and pleural fluid. The other two groups each represent a single report, with different evidence for the match.

| Report to retain | Identifier action | What to screen |
|---|---|---|
| [Domanski et al. 2003](https://pubmed.ncbi.nlm.nih.gov/14708728/) | Keep PMID 14708728 with [10.1080/01913120390239999](https://doi.org/10.1080/01913120390239999). Preserve 10.1080/716100782 as an alias. | One thigh EMC with lymph node metastasis and reported TAF15/NR4A3 fusion. |
| [Rao et al. 1996](https://pubmed.ncbi.nlm.nih.gov/10330205/) | Group PMID 10330205 with [10.1016/S1084-8592(96)70025-5](https://doi.org/10.1016/s1084-8592%2896%2970025-5). Preserve 10.1054/MODI00100099 as unresolved. | Three myxoid chondrosarcomas. The authors designate only one as extraskeletal. Preserve the two skeletal comparators separately. |
| [Inuganti, January 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC7827372/) | PMID 33500692, PMC7827372, [10.25259/Cytojournal_69_2019](https://doi.org/10.25259/Cytojournal_69_2019), article 1. | Propose exclusion for another disease. The quiz answer identifies metastatic melanotic medullary thyroid carcinoma. |
| [Dubal et al., November 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8645513/) | PMC8645513, [10.25259/Cytojournal_61_2020](https://doi.org/10.25259/Cytojournal_61_2020), article 29. Leave PMID blank. | Retain this EMC case and its clinical discussion. The Explanation section links a prior thigh tumor to pleural fluid findings and a lung mass biopsy consistent with metastatic EMC. |

Dubal's initial answer describes a possible diagnosis. The later cell block and biopsy provide the stronger evidence. A quiz question about chromosome rearrangements supplies no patient-specific fusion result. The reported earlier chemotherapy and radiation followed treatment of the thigh primary. These observations establish neither a lung response nor the timing of metastatic growth.

## Why the historical join fails

1. The [September 12 Europe PMC download](../../../literature/emc-census-2026-09-12/sources/expanded-006.json.gz) already assigned PMC8645513 to the Inuganti title, author, DOI and PMID. Both its PMCID and full-text list pointed there. The [historical inventory](../historical.csv) preserved this association. Keep that raw row for traceability.
2. On December 16, [NCBI's PMID conversion](https://pmc.ncbi.nlm.nih.gov/tools/idconv/api/v1/articles/?ids=33500692&format=json) and the [current Europe PMC entry](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A33500692%20AND%20SRC%3AMED&format=json) gave PMC7827372. The PMCID conversion works in reverse. [PMC8645513](https://pmc.ncbi.nlm.nih.gov/tools/idconv/api/v1/articles/?ids=PMC8645513&format=json) instead resolves to Dubal's DOI with no PMID returned. Exact PubMed title and article-identifier searches for Dubal yielded no record in this run.
3. One field remains misleading. [PubMed XML](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=33500692&retmode=xml), Europe PMC and the PMC summary list 29 for Inuganti's page. In contrast, the full article XML gives electronic location 1. The suggested citations in the [Inuganti PDF, p. 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC7827372.1/PMC7827372.1.pdf#page=3) and [Dubal PDF, p. 4](https://pmc-oa-opendata.s3.amazonaws.com/PMC8645513.1/PMC8645513.1.pdf#page=4) specify articles 1 and 29 respectively, as do both Crossref records. Distinct authors, titles, dates and diagnoses rule out alternate versions of a single report. What caused the historical association is unknown.

Apply the exception to the exact observed tuple of PMID, PMCID and DOI **before** grouping. Reject an unresolved contradictory pair for review. The live change in index linkage is not evidence that a published clinical statement was corrected.

## Why the two older pairs can be grouped

- For Domanski, the DOI registry [handle record](https://doi.org/api/handles/10.1080/716100782) contains an explicit `HS_ALIAS` to the longer DOI. Both Crossref queries returned the same metadata. The matching journal, four surnames, year, volume 27, issue 5 and pages 363–368 corroborate the match.
- For Rao, the [old handle](https://doi.org/api/handles/10.1054/modi00100099) returned code 100. DOI resolution and Crossref lookup returned 404 for both case variants tested. PubMed and [Crossref](https://api.crossref.org/works/10.1016/s1084-8592%2896%2970025-5) even list different publisher identifiers, S1084859296000070 and S1084859296700255. But the normalized title, seven surnames in order, journal ISSN 1084-8592, year, volume 1, issue 2 and pages 99–107 match. [OpenAlex](https://openalex.org/W2021021127) pairs that PMID with the resolving DOI. This strongly supports one bibliographic report. It cannot establish formal DOI equivalence or identical text.

**Coverage.** [Plan](plan.txt) and [sources](sources.json) cover this targeted challenge to the inventory through 15 December 2026. Evaluated both CytoJournal reports, all three PubMed records, DOI metadata and search occurrences. Reused checked September and December archives. The two older full texts were unavailable through tested routes, with access denial or failed retrieval and no open copies listed in the OpenAlex records. The PMC article links, PubMed correction fields and Crossref update fields checked yielded no linked notice. No assertion of an exhaustive correction search or of independence between patients across reports. Reopen on distinct versions, publisher identifier reconciliation or a later PMID mapping. Full-text adjudication and human verification remain pending.

**Replay.** [Groups](groups.csv) use lower-case DOIs. [Occurrences](occurrences.csv) preserve raw identifiers from the historical table, [search](../search/records.csv) and [supplement](../supplement/candidates.csv). Run `python -B check.py` here for routing and comparison with the three inventories when present. Run `python -B check.py ../raw` for archive verification with Poppler pdftotext. Save evaluated source bytes under the manifest filenames outside Git. The September file is already in the repository and uses an uncompressed hash. Metadata and error-page hashes can change on retrieval. This packet supplies grouping decisions only. Do not count these index issues as errors in clinical papers.
