---
id: DOC-EMC-SYSTEMATIC-SAFEGUARD-20261216
title: Clinical statements missed by title and abstract screening
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Challenge every matching proposed PubMed exclusion and locate clinical statements inside other types of papers.
scope: First reassessment of 94 proposals and targeted body checks of the 17 with linked PMC articles.
audience: [maintainers, external reviewers]
---

# Keep the other 94 papers in the queue

A study of another cancer can still tell readers where EMC spreads. A laboratory paper can offer a judgment about treatment in people. The [original screening](../screening/decisions.csv) would miss some of these claims if two matching votes ended the search. **No paper here has a final exclusion.** The [review log](triage.csv) preserves the votes and distinguishes title and abstract evidence from specific passages located in the article.

| Next step | Count | Basis |
|---|---:|---|
| consider_secondary | 9 | Specific statements about people with EMC or how to recognize it. Review the clinical assertions in context. |
| resolve_label | 1 | Inconsistent level of detail in a bone tumor diagnosis. Determine whether the cited registry population is relevant. |
| verify_proposal | 7 | Available passages suggest other diseases, molecular overlap or incidental mentions. Verify before disposition. |
| retrieve | 77 | No linked PMC article in these PubMed rows. Seek full reports through other inventory routes. |

## What changes

- The [zaltoprofen paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC10054153/) at rank 77 studies cells and mice. In the first paragraph of the Introduction it also questions the effectiveness of chemotherapy and radiation and gives postoperative risks. Its reference 1, [Paioli](https://pubmed.ncbi.nlm.nih.gov/32572850/), describes surgery with or without radiotherapy for localized disease and uncertainty in advanced disease. Reference 2, [Kawaguchi](https://pubmed.ncbi.nlm.nih.gov/12599237/), reports 14% recurrence after wide excision in its abstract. Clarify population, timing and local versus distant events before comparing percentages.
- Separate curative treatment from shrinkage or local control. Before the laboratory paper, a [retrospective chemotherapy series](https://pubmed.ncbi.nlm.nih.gov/24345066/) reported four partial responses among ten evaluable patients and a [localized series](https://pubmed.ncbi.nlm.nih.gov/31436747/) associated combined therapy with better local control. A [later registry](https://pubmed.ncbi.nlm.nih.gov/40885991/) found no association between perioperative radiation and local recurrence. These abstract checks warrant review of the broad wording. Selection and differences in endpoints limit interpretation. None establish a survival benefit, prove curative efficacy or justify using the experimental drug in patients.
- The [pulmonary sarcoma case](https://pmc.ncbi.nlm.nih.gov/articles/PMC11223313/) at rank 45 discusses EMC lung spread, age and fusion prevalence. The patient's follow-up belongs to primary pulmonary myxoid sarcoma. At ranks 156, 173, 179, 190, 238, 340 and 396 check the listed passages on presentation, diagnostic distinctions and sites.
- The [pelvic case](https://pmc.ncbi.nlm.nih.gov/articles/PMC9356657/) at rank 89 describes a central grade 2 chondrosarcoma in the abstract and low-grade myxoid disease at biopsy. Sampling, terminology or sequential assessments may explain this. Its Discussion invokes 687 myxoid cases in [Amer et al.](https://doi.org/10.1002/jor.24463). Resolve the registry's coding, site filters and survival definition and any definitive pathology before applying that comparison to EMC. Keep the case pending.

For the remaining reports start with the diagnostic comparisons at ranks 199, 292 and 323, historical terms at 361 and 551, the malignancy claim at 461 and the ultrastructure claim at 521. Check also the human background in laboratory and veterinary reports. Rank 418 has only a bovine title and indexing here. At rank 162 the conventional chondrosarcoma trial expressly excludes EMC in its eligibility criteria. Its outcomes cannot be assigned to EMC from this abstract.

## Verification and limits

An AI reviewer who also performed two original batch readings revisited all 94 titles, 93 available abstracts and selected PubMed indexing. This was an unblinded challenge. The AI searched for disease, mimic and molecular terms and read relevant passages in ten PMC XML bodies and seven PMC HTML articles, verifying PMID and file hashes. The log records section locators. Specific clinical and diagnostic statements merit review even in experimental reports. A mention in a list of mimics alone is weak evidence. Record purely experimental results separately. This convenience subset cannot estimate the frequency of missed claims or errors.

Only PubMed-linked comments and corrections were screened here. See the [notice review](../notices/README.md) for rank 517. Comments linked to ranks 568 and 573 are leads, with PMIDs [9445142](https://pubmed.ncbi.nlm.nih.gov/9445142/) and [9060608](https://pubmed.ncbi.nlm.nih.gov/9060608/). Other versions, supplements, full claims, date boundaries, human review and final eligibility remain pending. No new patient or confirmed error is inferred.

Run `python -B check.py` here against the frozen screening and search files. Add the path to the safeguard raw directory as an argument to verify hashes, identifiers, PubMed links and selected passage anchors with lxml. [Source manifest](sources.json) paths beginning with ../ refer to sibling sections of the archive, other paths to files in the safeguard raw directory. Failed parallel routes show PMCID, URL, UTC time and status. These automated checks cannot adjudicate eligibility.
