---
id: DOC-EMC-COMPLETION-SCOPE-20261217
title: What did the tumor measurement show?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Resolve the earlier rank 279 and distinguish changes in measured size, immune endpoints and survival.
scope: Four mixed-study checks. The histologies remain outside confirmed EMC treatment findings.
audience: [external reviewers, maintainers]
---

# What did the tumor measurement show?

[Claims](checks.csv) · [What was examined](coverage.csv) · [Public sources](sources.json)

In the [figitumumab trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC2941877/), [Figure 2](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d9c6/2941877/3cc143cfed6a/nihms-215906-f0002.jpg) shows about **7% shrinkage** for the one chondrosarcoma bar. The 5 below it denotes cycles. The [registry](https://clinicaltrials.gov/study/NCT00474760?tab=results) provides no myxoid breakdown. The authors describe two confirmed responses, both Ewing sarcoma. The evidence cannot establish a response in EMC or identify a lung lesion. At this resolution a two-pixel reading difference corresponds to about one percentage point.

For [rank 195](https://pmc.ncbi.nlm.nih.gov/articles/PMC4241354/) and [rank 226](https://pmc.ncbi.nlm.nih.gov/articles/PMC4735941/), the same uncommon spinal description recurs in likely overlapping reports. A description of myxoid and chondroid features does not establish EMC. The [registered outcome](https://clinicaltrials.gov/study/NCT00365872?tab=results) titled overall response rate describes immune activity. Do not add the series or apply the conflicting death counts to EMC. The [PREMISS protocol](https://pmc.ncbi.nlm.nih.gov/articles/PMC4647667/) explicitly excludes extraskeletal chondrosarcoma.

Run `python -B check.py` for arithmetic and add the receipt directory for source comparisons. Figure labels require visual inspection. The local receipt suffix F1 is download order. The image URL ends in f0002.jpg. Confirm patient histology, published versions and individual outcomes before any reclassification. No independent human verification.
