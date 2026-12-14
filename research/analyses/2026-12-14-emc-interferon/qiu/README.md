---
id: DOC-EMC-QIU-ARCHIVE
title: Can the Qiu abstract confirm a lung response to radiation?
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Find the original basis for a later report of partial pulmonary response.
scope: Public versions and citations of the 2014 Rochester report plus an author and repository search.
audience: [external reviewers, maintainers]
---

# A decade of metastatic disease and ten courses of radiation

**The publicly accessible abstract does not identify an irradiated lung tumor.** [Qiu, Hare and Chen, 2014](https://doi.org/10.1017/S1460396914000284) describe one patient with a ten-year history of metastatic extraskeletal myxoid chondrosarcoma. They report repeated surgery and ten courses of radiation to locally recurrent or metastatic disease. Ten courses do not establish ten distinct targets. They also do not identify when lung spread began, which lesions were irradiated, or whether there was measured shrinkage in any lung lesion. The keywords include spinal cord radiation tolerance.

The [Cambridge page preserved in March 2020](https://web.archive.org/web/20200325014732/https://www.cambridge.org/core/journals/journal-of-radiotherapy-in-practice/article/case-report-of-longterm-survival-of-metastatic-extraskeletal-myxoid-chondrosarcoma-treated-with-surgery-and-hypofractionated-radiotherapy/C9265B3AB9E5A73C4FD8FABAB22B30D3) agrees with the current abstract. Both the live and archived PDF requests returned HTML with that abstract. These four responses are versions of one source. The article itself spans pp. 493–497. The rest of the text remains unverified.

[OpenCitations](https://api.opencitations.net/index/v2/citations/doi:10.1017/S1460396914000284) and Semantic Scholar each identify only the [2025 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12504171/#Par26) as citing this paper. Crossref and OpenAlex each give one citation. There is no independent confirmation from that trail. The abstract's silence cannot disprove the review's account. Keep any lung response attributed to Qiu at the level of a secondary report pending primary verification.

## Other public routes checked

- Three Internet Archive catalogue searches by journal, identifier or author and title found no matching items. OpenAlex and Semantic Scholar did not provide an open PDF. CORE and OpenAIRE requests failed. DataCite, Figshare and OSF searches by author and title or DOI provided no matching linked record.
- The authors list the University of Rochester Medical Center. UR Research returned three items for [chondrosarcoma](https://urresearch.rochester.edu/searchRepositoryItems.action?query=chondrosarcoma), one for [Haoming Qiu](https://urresearch.rochester.edu/searchRepositoryItems.action?query=Haoming+Qiu) and one for [extraskeletal](https://urresearch.rochester.edu/searchRepositoryItems.action?query=extraskeletal). The titles concern marrow, cartilage development, pancreatic or prostate cancer. The prostate result appears twice.
- PubMed searches using disease or gene terms and author or Rochester affiliation filters returned zero and two records. The two address acinic cell carcinoma and parathyroid hormone-related peptide in cartilage tumors. A Europe PMC query returned five unrelated records. Four Crossref requests including proceedings returned 15, 35, 100 and 87 candidate records before deduplication. Matching the phrase myxoid chondrosarcoma and any of the three surnames identified the target and [a different author, Karl T. K. Chen](https://doi.org/10.1002/dc.10271). Searches can miss a presentation without a DOI, a different title or institution, or a non-indexed paper.

**Next check.** Seek the full report or a deposited version, specifically any treatment table linking target, date, imaging result and other procedures. Check whether a partial response was a narrative judgment or a measured change, and whether the reported site was lung parenchyma, a node or the chest wall. No response count should be added from this search.

[Plan](plan.txt) · [Queries, source dates, hashes and errors](sources.json). Run `python -B check.py` offline for receipt checks. Add a directory containing the saved responses by key to verify hashes, article metadata, abstract agreement and search results with lxml. AI-assisted reading only. Human verification is pending.
