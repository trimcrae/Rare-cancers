---
id: DOC-EMC-FORWARD-CITATIONS
title: Did later papers repeat three disputed EMC details?
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Check whether later citations repeated specific dose units, a time interval or a survival estimate.
scope: Targeted AI-assisted review of public citing texts available on 14 December 2026.
audience: [maintainers, external reviewers]
---

# Did later papers repeat three disputed EMC details?

**No repeat was verified in ten distinct full texts and one abstract.** This finding covers only the citing texts identified and accessible here. It cannot establish how widely any claim circulated.

- For the [2025 EMC review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12504171/), the questions concern the [cisplatin unit change](../cohorts/README.md) and [13 years from diagnosis to metastasis](../citations/README.md). All six identified citing papers had accessible article text.
- For the [Ankara series](https://pmc.ncbi.nlm.nih.gov/articles/PMC10387953/), the question is whether anyone repeated the reported [51.8% five-year overall survival](../timing/README.md). Five full texts and one abstract were available. [Septiani et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC13598529/) appear in both sets. Their general discussion of late spread and surgery gives neither the specific interval nor the survival estimate.

## Similar wording in different contexts

[The mesenchymal chondrosarcoma review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12650801/) distinguishes extraskeletal myxoid chondrosarcoma (EMC) at reference 22. The **13 years** in the head and neck series at reference 26 runs from resection to local recurrence. Its cisplatin discussions concern mesenchymal disease. In [Wąż et al.](https://doi.org/10.5603/ocp.108816), the three 100 mg matches concern dacarbazine, cyclophosphamide and docetaxel. None identifies Honda's cisplatin dose.

The other three review citations concern gene fusions or classification ([reference 9](https://pmc.ncbi.nlm.nih.gov/articles/PMC13206013/), [reference 17](https://pmc.ncbi.nlm.nih.gov/articles/PMC13119339/) and [Remiszewski 2025a](https://doi.org/10.1007/s13353-025-01036-5)). The other Ankara full texts cite it around [recurrence](https://pmc.ncbi.nlm.nih.gov/articles/PMC12750061/), [systemic treatment](https://pmc.ncbi.nlm.nih.gov/articles/PMC12376927/), [surgery](https://pmc.ncbi.nlm.nih.gov/articles/PMC11666071/) and [differential diagnosis](https://pmc.ncbi.nlm.nih.gov/articles/PMC10292088/). The [imaging study](https://doi.org/10.1007/s00256-024-04800-6) lists Ankara as reference 13. Its abstract reports disease status at last follow-up. The PDF request returned HTML, leaving the citation context unresolved.

## Coverage and checks

Semantic Scholar identified six papers per source. PubMed returned four and six, OpenCitations two and four. Europe PMC returned four for the review and timed out for Ankara. These lists added no distinct papers. OpenAlex counts were nine and seven. The review list request was rate limited and neither OpenAlex count was reconciled to a complete list. Do not infer exact missing totals by subtraction. Reopen with further records or the imaging paper's full text.

[Receipts](sources.json) record queries, identifiers, failures, hashes and term matches. Run `python check.py` to check saved results or `python check.py --cache DIRECTORY` with Poppler and original files named by receipt ID to verify hashes and rerun extraction. The screen covers XML abstracts and bodies, two PDF text layers and the accessible HTML abstract. Paraphrases, figures, supplements and extraction gaps can escape detection. The contextual judgments require human review. This screen alone does not support a paper on propagation.
