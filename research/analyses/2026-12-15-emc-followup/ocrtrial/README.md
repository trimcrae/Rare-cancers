---
id: DOC-EMC-OCR-TRIAL-OUTCOMES
title: Can the Michigan sirolimus trial tell us what happened to the two EMC participants?
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Test whether companion reports resolve the diagnosis behind a stable-disease result.
scope: NCT00743509, public companion reports, secondary summaries and possible overlap with Davis.
audience: [external reviewers, maintainers]
---

# A tempting match between two pairs of patients

**Keep both EMC outcomes unknown.** [Yang, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC3342254/#pone-0036525-t002) lists two people with EMC in the 49-person Michigan study of sirolimus and cyclophosphamide. [Van Maldegem, Table 2, reference 31](https://pmc.ncbi.nlm.nih.gov/articles/PMC4131227/) lists two people with chondrosarcoma in that trial and one with stable disease. But this review concerns bone cancer and explicitly excluded studies of extraskeletal myxoid chondrosarcoma. The row gives neither subtype nor duration. Reporting one stable EMC case from it would require an unverified link. Even a confirmed stable case would tell us little about shrinkage of lung metastases.

## Could the pairs be different?

Yes. The [2011 ASCO report](https://doi.org/10.1200/JCO.2011.29.15_suppl.10003), recovered through [OpenAlex](https://openalex.org/W2559802003), lists six bone sarcomas. Yang lists four osteosarcomas and four cases in a combined undifferentiated or other category. [One hypothetical allocation](feasibility.csv) places two of those four residual cases in the bone group and both EMC cases elsewhere. This matches every count in those two reports without needing the pairs to coincide.

The allocation only demonstrates possibility. [Xie, Table 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC5889565/) lists five patients under osteosarcoma for Schuetze 2012, one more than Yang. Five plus two would exceed six if all were distinct bone cases. The tables cannot establish consistent individual diagnoses. The trial reports also differ in summaries of prior therapy. ASCO gives two prior therapies and Yang gives a median of three prior chemotherapy lines, both ranging from one to six.

## What the trial actually established

* [ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT00743509?tab=results) reports 51 consented, 49 enrolled and 47 evaluable after tolerating and completing at least one 28-day cycle. Ten of 47 were alive without progression at six months. Yang's 12 stable after four cycles among 41 with paired blood specimens answer a different question. Zero, one or both EMC patients could fall in either favorable group.
* **The 21.3% result cleared the trial's rule for further study.** [Zhao, Taylor and Schuetze, section 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC4167619/) describe an initial threshold of three of 24 followed by nine of 47 overall. The 25% figure was the rate the design aimed to detect. Enumerating independent binary outcomes gives a 3.93% chance of passing at a true rate of 10% and 85.25% at 25%. These are design calculations. A single-arm study cannot establish benefit over observation. Table IX's second row has nine times reaching 180 days under a hypothetical enrollment schedule. It supplies no histology and cannot replace final follow-up.
* [Schuetze's 2012 abstract](https://pubmed.ncbi.nlm.nih.gov/22525224/) reports one partial response, ten progression-free for at least 24 weeks and two completing 12 cycles. ASCO uses six months and reports two treated for over 12 months. Twelve scheduled cycles span 336 days. Preserve these distinct time labels. [Figure 1A](https://ars.els-cdn.com/content/image/1-s2.0-S0959804912003061-gr1_lrg.jpg) shows [47 at risk initially, ten at 200 days, three at 400 and none at 800](risk.csv). The curve tracks progression or death across diagnoses. No tumor site is identified.
* [Davis's 55 months on rapamycin](../../2026-12-15-emc-profiling/mtor/README.md) extend beyond that curve's observation window. Time on drug cannot be substituted for progression-free survival. The November 2009 start fits enrollment, but the history lacks a study number and documentation of prior chemotherapy. Keep overlap unresolved.

## Decision and checks

No additional EMC response for the clinical paper. The retrieval study can use this as a candidate example of misleading matching by count, pending review. Next obtain the histology table and response text on pages 1347–1353 of [Schuetze 2012](https://doi.org/10.1016/j.ejca.2012.03.022). Look for separate bone and extraskeletal categories and the actual diagnosis of each prolonged stable case. The full article and historical registry versions remain unverified.

[Plan](plan.txt) and [retrieval records](sources.json) cover targeted author queries, Deep Blue including dissertations, PMC terminology searches and PubMed citations. Screening 22 author-query hits and 37 citing records for Schuetze and Yang led to selected full texts. Coverage is incomplete. Run `python -B check.py` offline or append a directory of retained public inputs for hashes and field checks with lxml. Tesseract 5.5 reproduced the figure risk counts independently of visual transcription. All checks were AI-assisted. Human review remains pending.
