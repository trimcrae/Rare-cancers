---
id: DOC-EMC-CCAT-CITATIONS
title: Does the C-CAT treatment marker appear in later work?
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Screen direct citations for reuse of the disputed disease-control marker.
scope: Four citation indexes and available articles, accepted manuscripts and abstracts.
audience: [external reviewers, maintainers]
---

# Did another paper repeat the 26% marker?

**No repetition was found in seven inspectable texts. Seven other citation contexts remain unresolved.** This targeted check followed the [Table 4 comparison](../controls/README.md) in [Mochizuki et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC10859616/). It cannot assess unindexed articles, clinician use or the effect of a correction on patients.

We merged [Europe PMC](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/38115234/citations?format=json&pageSize=50) (12 records including the source itself), PubMed cited-by links (5), [Semantic Scholar](https://api.semanticscholar.org/graph/v1/paper/DOI:10.1111/cas.16050/citations?fields=title,externalIds&limit=100) (12) and [OpenCitations](https://api.opencitations.net/index/v2/citations/doi:10.1111/cas.16050) (7) by PMID and normalized DOI. After removing the source, [14 distinct citations](screen.csv) remained. Thirteen Crossref reference lists contain the source DOI. For the remaining record the [full article](https://pmc.ncbi.nlm.nih.gov/articles/PMC13239301/) verifies reference 15 despite a Crossref rate limit. Crossref reports 15 citations in aggregate. OpenAlex throttled the citing list. The difference remains unresolved.

- Four [melanoma](https://pmc.ncbi.nlm.nih.gov/articles/PMC11635135/), [thyroid](https://pmc.ncbi.nlm.nih.gov/articles/PMC11886988/), [hypopharyngeal](https://pmc.ncbi.nlm.nih.gov/articles/PMC13239301/) and [thyroid](https://pmc.ncbi.nlm.nih.gov/articles/PMC13765454/) articles discuss bias from requiring survival until testing. A [thyroid cancer paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC11997643/) mentions eribulin generally. A [pleomorphic sarcoma paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC13848052/) uses the survival method and a gene amplification frequency.
- The [Ghent repository](https://biblio.ugent.be/publication/01KWEAQ3V36EXJ7WYDB59YM52P) provided the accepted [sarcoma scoping review](https://doi.org/10.1136/jcp-2026-210793) and two open supporting files. Reference 66 concerns mutations and survival. The journal routes were rate limited. The published version may differ.
- No screened abstract among the other seven mentioned the three drug names or “extraskeletal”. Their full passages could still cite the recommendations. Reopen if their texts or additional citing records become available.

Run `python -B check.py` to check identifiers and coverage. Pass a cache of [source responses](sources.json) to verify hashes, reference links, citation index membership and targeted term checks using Poppler's pdftotext. The context classifications are AI readings, pending human review.
