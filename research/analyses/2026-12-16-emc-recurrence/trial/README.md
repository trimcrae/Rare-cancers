---
id: DOC-EMC-RECURRENCE-TRIAL-20261216
title: Nine shrinking tumors and eight overall responses in the same Japanese trials
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Reconcile adverse event denominators, response criteria and histology before using two EMC observations.
scope: Two linked phase II trials of trabectedin in Japan, comparative and crossover.
audience: [external reviewers, maintainers]
---

# Why the response counts differ by one

**Nine participants had at least 30% shrinkage of measured target lesions. Eight had a partial response recorded in the earlier overall response table.** The difference falls in synovial sarcoma. There is no additional EMC response in either report.

[Endo et al.](https://doi.org/10.1002/cam4.2991), Methods §2, define a responder by a decrease of at least 30% in the sum of target diameters. Their abstract, Results and [Figure 2A](https://pmc-oa-opendata.s3.amazonaws.com/PMC7286446.1/CAM4-9-3656-g002.jpg) call nine people partial responders. [Takahashi et al.](https://doi.org/10.1634/theoncologist.2016-0064) report central RECIST 1.1 assessment, with a March 5, 2015 cutoff. The second supplementary PDF, linked by the [archive index](https://pmc-oa-opendata.s3.amazonaws.com/PMC5553952.1/supp_22_8_979_v2_index.html), gives the exact counts underlying rounded rates.

| Histology | People | At or beyond the shrinkage threshold in [Figure 4B](https://pmc-oa-opendata.s3.amazonaws.com/PMC5553952.1/onco12125-fig-0004.jpg) | Partial responses in [Table S2](https://pmc-oa-opendata.s3.amazonaws.com/PMC5553952.1/supp_the2016-0064_onco12125-sup-0002-suppinfo02.pdf) | Endo Figure 2A |
|---|---:|---:|---:|---:|
| Myxoid or round cell liposarcoma | 22 | 6 | 6 | 6 |
| Synovial sarcoma | 17 | 2 | 1 | 2 |
| Other translocation-related sarcomas | 27 | 1 | 1 | 1 mesenchymal chondrosarcoma |
| All | 66 | 9 | 8 | 9 |

This comparison holds even within the earlier paper's graph and table. The nine-bar reading uses colors and pitch, counting two adjacent blue bars separately. The nine positions persist from four pixels above to five below the threshold with a one-pixel horizontal perturbation. We did not infer the number of assessable patients from near-zero or missing bars. Table S4 independently accounts for eight by baseline lymphocyte group. Of 66, seven were unevaluable in S2, but the 12.1% response figure keeps them in the denominator. Using 8/59 would also round to 13.6%, the same percentage as 9/66. The explicit counts rule out that explanation for Endo's nine.

A measured decrease can coexist with disease outside the measured lesions. Differences in adjudication, timing or confirmation are also possible. No public patient mapping explains this particular gap. Keep 8/66 for the S2 overall response result and 9/66 for the later size-defined analysis. Do not count the latter as an independent trial, diagnose an error solely from the difference or turn the 123-day median among nine selected responders into an expected wait for any patient.

## Which cases were EMC?

[The pathology review](https://doi.org/10.1186/s13000-016-0486-2) retained both EMC diagnoses, one with a positive NR4A3 break-apart test and one negative. [Morioka Tables 1–2 and Figure 2](https://doi.org/10.1186/s12885-016-2511-y) assign stable disease to both. Target sums decreased at best by 1% and 27%. Only the latter has a specifically illustrated lung course. The mesenchymal responder had 22.2 months of progression-free follow-up, matching the mesenchymal row in Endo. A shared duration is supporting context, not a person identifier. The cases reuse the [previously linked population](../../2026-12-13-emc-audit/overlap/README.md). See also the [earlier lung trajectory reconstruction](../../2026-12-14-emc-lung-growth/japan/README.md). The supportive-care crossover phase contributed no additional EMC.

## Does safety include three extra people?

[The randomized study](https://pubmed.ncbi.nlm.nih.gov/25795406/) allocated 39 and 37. Takahashi's disposition text and Figure 1 give 39 initially treated and 31 enrolled after supportive care, including one who never received study drug. This supports **39 + 30 = 69 exposed**. Central review excluded two treated participants in the comparative cohort and one crossover from efficacy, yielding **37 + 29 = 66**. Thus the blanket statement about 66 receiving treatment in Endo Results underdescribes exposure. The 69 in Tables 2–3 is consistent with the earlier report. Do not throw out three safety observations. The [crossover report](https://pubmed.ncbi.nlm.nih.gov/26845175/) and Endo supplement concern a selected subset, with no EMC comparison for pretreatment growth.

Endo's safety periods are under three months, six to twelve and over twelve. They leave a gap. Even allowing complete overlap, the sum of the three period counts is an upper bound on the number of people covered by those columns for an event. For five of 36 adverse event terms the all-period total exceeds this bound. Fever has 19 overall versus 12 + 3 + 2 = 17, leaving **at least two** outside the displayed counts. Upper respiratory infection, increased bilirubin, decreased lymphocyte count and muscle pain each leave at least one. The same person may contribute to several terms. This does not date any event, establish incorrect overall totals or imply any EMC toxicity. Pneumonia reaches only 10% in the displayed windows despite a 15% selection description that names two other exceptions. The table title also allows notable events. Keep the selection rule uncertain.

## Verification limits

The [test ledger](checks.csv) and [plan](plan.txt) include compatible controls. The receipts in [sources.json](sources.json) cover source versions, both Takahashi supplements, the Endo figure series and supplement, original abstracts, PubMed links, registry and update routes. The Takahashi PMC HTML request returned a challenge. The first supplement alone would miss S2. No linked public correction was identified in the checks. The Japanese trial identifiers returned no entries in the ClinicalTrials.gov query, which cannot rule out national records. For citing passages see [follow-through](../links/README.md).

Run `python -B check.py` for the response and [safety bounds](events.csv). Append the local raw directory to hash-check inputs, inspect the image with Pillow, parse XML and test both PDFs with pdftotext. AI only. Seek the original response review forms, analysis plan and tables covering the omitted months before assigning the discrepancy or interpreting longer use. The declining numbers available for late safety assessments preclude an unconditional safety conclusion.
