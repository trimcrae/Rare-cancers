---
id: DOC-EMC-LUNG-SERIES
title: What do 45 months and 70 percent mean for people with lung metastases?
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Recover lung histories, trace the start of survival follow-up and assess which claims warrant verification.
scope: Targeted primary studies of extraskeletal myxoid chondrosarcoma and later reports citing them.
audience: [external reviewers, maintainers]
---

# What do 45 months and 70% mean for people with lung metastases?

**Neither number gives a reliable forecast for someone whose extraskeletal myxoid chondrosarcoma (EMC) has just spread to the lungs.** The first is an average after metastasis in a small historical series without a breakdown by site. The second appears in two different settings. One is a broad series of EMC. The other is a small group with lung-only spread whose survival graph starts at an unspecified point.

## A consequential change in a later review

The [2001 journal text](https://web.archive.org/web/20231205072048/https://journals.lww.com/clinorthop/fulltext/2001/01000/extraskeletal_myxoid_chondrosarcoma.25.aspx) calls survival after metastasis **45 months on average** in its abstract, results and discussion. The [2025 review, p. 13](https://pmc.ncbi.nlm.nih.gov/articles/PMC12504171/) calls that figure a **median**. A median would tell readers when estimated survival reached half. An average cannot answer that question. Even the way the original authors handled unfinished follow-up in calculating the mean remains unclear.

The full report adds a second finding. Three of 16 people already had lung metastases when diagnosed. All three received chemotherapy and surgery on the primary tumor. At last contact one was in complete remission, one lived with metastases and one had died nine months after diagnosis. The account by stage implies four deaths among six chemotherapy recipients. The separate response paragraph implies five. Different dates or definitions could matter. No paired lung measurements show how much the drugs changed the tumors. The six-year complete response cannot be assigned securely to a lung case.

[Reconciliation of all 16 outcomes](han/README.md) · [How few people could support the ten-year event-free estimate for initially localized disease](rounded/README.md)

## Two different ten-year estimates

| Source | What 70% describes | What remains uncertain |
|---|---|---|
| [Meis-Kindblom et al., 117 cases](https://pubmed.ncbi.nlm.nih.gov/10366145/) | Reported with a broad EMC series. A coauthor's [doctoral summary](https://hdl.handle.net/2077/14127) gives the same figures. | The original methods and population entering the calculation remain unavailable. The [later citation check](citations/README.md) gives no basis to restart this clock at lung spread. |
| [Chiusole et al., Figure 4](https://pmc-oa-opendata.s3.amazonaws.com/PMC7308468.1/fonc-10-00828-g0004.jpg) | Lung-only survival stays near 70% after the second drop. The graph, all three reported monthly medians and the site comparison can coexist under a rounded-year display. | [Calculated examples](italy/README.md) fit with only three or four people still under observation at ten years. The actual count, time origin and site assignment rule are unknown. No evidence here identifies a benefit of surgery or chemotherapy. |

## What we could learn about individual lung histories

- **Disease in different organs can behave differently.** [Zou et al., Figure 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC11285543.1/fmmed-03-1152550-g002.jpg) shows lung surgery, then stable findings, slight lung progression and another assessment of stable lung disease while a new nodule appeared elsewhere. Three tumor samples came from one person. [Timeline and companion search](clinical/README.md). No serial diameters or matched drug exposure establish a growth rate or response.
- **One person can contribute several tumors.** [Sjögren et al., Tables 1 and 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC1868116/) give four lung histories with molecular support for EMC among nine people. One presented with lung metastases and was alive with disease at five years. [Case and specimen mapping](meis/README.md) separates nine people, ten tumors and twelve assay rows. Overlap with older cohorts remains possible.
- **The time of death can be checked against other parts of a paper.** [Fice et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC8891938/) describe two deaths within 17 months. [Both graphs, individual rows and survival estimates](check/README.md) favor 10.5 and about 26 months for these two people who presented with lung disease. The authors do not document positive molecular results for either. The underlying records remain unverified.
- **The age alone cannot connect two reports.** Following the [pediatric handoff](../2026-12-14-emc-pediatric/README.md), the [Shao preview and conference search](shao/README.md) pin the youngest recorded presentation at 16. The earlier case Shao cites presented at 15. Referral could complicate the dates. Neither a shared patient nor separate identities are established. The adolescent's site, diagnostic testing and follow-up remain unlinked. [Citing reports](follow/README.md) also illustrate how the sex ratio for all 40 patients can be mistaken for the ratio in a two-person subgroup.

## Editorial decision and handoff

Prioritize the **mean versus median** comparison for human verification in the evidence-retrieval paper. It is a direct example of a reader receiving a different answer when consulting a review. The conflicting chemotherapy account and the Fice chronology are additional clarification candidates. Preserve both versions pending confirmation. The citation numbering issues identified in the 2013 paper's Discussion do not change the data used for the [separate six-month letter](../2026-12-13-emc-response/note/letter.md). No manuscript, response rate or systematic search denominator changes from this targeted work. The studies were selected for specific leads. Their discrepancies cannot estimate how common errors are.

Next, pursue the original [Rubinger interferon case](https://pubmed.ncbi.nlm.nih.gov/7606973/) via issue archives and preserved journal pages. Check for measured pulmonary changes before and during treatment, other sites and intervening procedures. If unavailable, trace the [Saleh series](https://pubmed.ncbi.nlm.nih.gov/1451062/) cited by McGrory for the definition and population behind survival after metastasis. Revisit Shao for a patient table or linked public follow-up, and the 117-case paper for actual methods or curve legends.

## Reproduction and review

Run `python -B replay.py` with Python 3.12 in this directory for all nine offline checks. Each section records public sources, access limits and optional checks against downloaded bytes. [PubMed receipts](pubmed.json) identify linked records. No copies of source articles are included. These checks reproduce transcriptions and calculations. They cannot establish the accuracy of the underlying patient records.

[Starting question](plan.txt) on 14 December 2026 at approximately 16:59 UTC, from 07e523ebb8. One coordinator and six concurrent workers used seven slots to check the original preview, regional reports, citations, historical cases, the 117-case series and survival calculations. The conditional Figure 4 analysis had a separate AI replication. Model settings were inherited and usage was unavailable. Source retrieval and integration took about 15 minutes. These are exploratory AI-assisted findings awaiting independent human review.
