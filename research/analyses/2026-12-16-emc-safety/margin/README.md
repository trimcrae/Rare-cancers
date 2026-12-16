---
id: DOC-EMC-SAFETY-MARGIN-20261216
title: Did later papers repeat disputed lung nodule findings?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Check whether later publications used four disputed findings from a sarcoma lung surgery series.
scope: Forward citations identified for PMID 32340113 on 16 December 2026.
audience: [external reviewers, maintainers]
---

# Did later papers repeat the disputed findings?

**The one citation we could read in context concerns nodule size.** It does not repeat the disputed figures for ill-defined margins (52.4%) or malignant nodules per patient (3.2), the round-nodule count, or the accuracy estimates from the receiver operating characteristic (ROC) analyses. The [source study](https://pmc.ncbi.nlm.nih.gov/articles/PMC7230600/) included five people with extraskeletal myxoid chondrosarcoma among 71 surgical patients. Its nodule summaries combine diagnoses.

- **[Tsai et al., 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12199588/)** cite the study once, as reference 23 in the first sentence of Discussion paragraph four. They cite six papers together for an association between size and malignancy. The subsequent 6 mm comparison comes from their own breast cancer cohort. Their separate discussion of shape and margins does not attribute those results to the sarcoma study.
- **[Tetta et al., 2021](https://pubmed.ncbi.nlm.nih.gov/33639455/)** report recurrence and mortality after sarcoma lung surgery. Their [Crossref record](https://api.crossref.org/works/10.1016/j.suronc.2021.101532) includes the source as reference 31. The abstract discusses lesion size in relation to recurrence. We could not verify the in-text passage, so reuse is unknown.

## Coverage and verification

[PubMed](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pubmed&id=32340113&linkname=pubmed_pubmed_citedin&retmode=json) and [Europe PMC](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=CITES:32340113_MED&format=json) returned Tsai. NIH iCite, OpenCitations and Semantic Scholar identified both papers. [OpenAlex](https://api.openalex.org/works/W3017558743) counted four citations. Its list request returned HTTP 429, leaving that larger count unresolved. This search cannot exclude reuse elsewhere.

[Passage decisions](passages.csv) · [Source URLs and hashes](sources.json)

Run `python3 check.py` to validate the ledger or add the path to a folder holding the original responses saved by source key. The latter checks the search records, identifies the citation in the XML, prints the relevant sentence and verifies the second reference. Interpretation of the surrounding text was manual.
