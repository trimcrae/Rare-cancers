---
id: DOC-EMC-OUTCOMES-RTCASES-20261217
title: A repeated chemotherapy unit change and two different tumor types in an EMC review
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Test radiation histories, diagnosis, recurrence and remaining claims against the reports cited.
scope: A secondary review, a diagnostic differential and a partially available clinical case.
audience: [external reviewers, maintainers]
---

# Rechecking a treatment history from the original case

The [2025 review, Radiotherapy paragraphs 4 and 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC12504171/#Sec7) describes the same pelvic tumor twice. [Both columns of the journal PDF on page 12](https://doi.org/10.1007/s00432-025-06316-5) give cisplatin in milligrams **per square meter**. [Honda, Treatment paragraph 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC9890794/#s4) gives the amounts **per person**. The difference survives checking the print layout. It cannot be explained by XML losing a superscript.

| Review claim | What the source supports | Clinical limit |
| --- | --- | --- |
| 120 then 100 mg/m² | 120 mg/body/course then 100 mg/body | No body surface area for conversion. Do not use these case descriptions to set a dose. |
| Dose reduced after two courses | Grade 4 low platelets after two courses, dose reduction described after three | Figure 5 marks administrations without individual amounts. Which amount was given on the third occasion remains open. |
| Proton radiation 30.8 Gy in eleven fractions | The source explicitly says Gy equivalent | Preserve the radiation unit qualifier. |
| Complete response, under 1% volume after seven years | [Outcome and follow-up](https://pmc.ncbi.nlm.nih.gov/articles/PMC9890794/#s5) uses seven years from treatment start, with a trace on MRI. Figures 6 and 7 label images six years after diagnosis. | Substantial shrinkage is supported. Earlier images could illustrate later observations. Keep volume, author assessment and formal response criteria separate. |

Count each changed claim once across the duplicate paragraphs. The earlier [reviewfig-59 and 60](../../2026-12-17-emc-sunitinib/reviewfig/checks.csv) attribution problem is distinct. [Qiu's abstract](https://doi.org/10.1017/s1460396914000284) supports a ten-year history with repeated surgery and ten radiation courses. The more detailed schedule in the review can be grouped in multiple ways. There is insufficient evidence to correct a course count or verify individual lung, leg or spinal results. [Takagawa](https://pmc.ncbi.nlm.nih.gov/articles/PMC9044308/) describes a different case, as the same review later recognizes. Do not count two instances of the prolonged history.

## Why the disease name and the endpoint matter

* [Anatomy, first paragraph](https://pmc.ncbi.nlm.nih.gov/articles/PMC12504171/#Sec2) lists the inside of the cheek as an EMC site citing Gupta. [Gupta, Case Report](https://pmc.ncbi.nlm.nih.gov/articles/PMC4379258/#Sec2) diagnoses extraskeletal **mesenchymal** chondrosarcoma. The specimen had areas of myxoid degeneration. The [Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC4379258/#Sec3) explicitly distinguishes the myxoid cancer. Keep that differential diagnosis, remove this patient from any EMC count and leave other possible buccal cases open. A superficially similar forearm discrepancy is unresolved because [Handa's abstract and title](https://pubmed.ncbi.nlm.nih.gov/20014564/) give different disease labels.
* [Local treatment, paragraph 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC12504171/#Sec6) links size above 10 cm, high grade and Ki-67 above 20% to recurrence. In the cited [41-patient mixed thigh sarcoma study, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC10746889/#T2), the local recurrence column gives p values of .845, .960 and .658 in that order. The survival column gives .039, .017 and .007. Preserve the reported survival associations in this mixed series. Evidence for associations with local recurrence is lacking in those rows. These tests cannot establish that recurrence risks are identical.
* [Metastatic treatment, last paragraph](https://pmc.ncbi.nlm.nih.gov/articles/PMC12504171/#Sec8) calls the Chiusole study a trial. [The investigators describe retrospective analysis](https://pubmed.ncbi.nlm.nih.gov/32612944/) of data in a prospectively maintained database. Treatment selection could affect outcomes. The paper's printed 50% first-line control across all regimens and 60% in the anthracycline subgroup address different denominators.

## Coverage and next checks

The [claim ledger](checks.csv) extends the [earlier comparison](../../2026-12-17-emc-panels/review/README.md) with the same section and [citation numbering](../../2026-12-17-emc-panels/review/references.csv). [Coverage](coverage.csv) documents all sections considered, including prior detailed checks of the graphics and trial table. [Marker comparisons](markers.csv) preserve all 108 signs and distinguish case exceptions, different assay thresholds and missing cell-specific evidence. [Qiu's seven references](qiu.csv) are metadata only. Cambridge article and document routes returned the abstract. The full schedule, pages 493–497 and any additional assets remain a priority. The full Gupta report, including nine panels and its substantive EMC differential, was examined. Its textbook source remains unavailable. The mixed-sarcoma recurrence check concerns transfer across columns in the review. It supplies no EMC-specific patient estimate.

[Passages](passages.csv) record 19 source–citer pairs from Semantic Scholar and OpenCitations. Four accessible papers citing the review have no literal match in their article bodies to the selected 120 mg, buccal or adductor magnus strings. The check misses paraphrases. See the [broader prior list](../../2026-12-17-emc-panels/review/forward.csv) for additional leads. Retrieve [Shao](https://pubmed.ncbi.nlm.nih.gov/27402218/) to see how it used Gupta before inferring where the mix-up originated. The two mixed oral series and review leads require subtype verification. Crossref updates queries for the review, Gupta and Qiu returned zero. No public correction or transmission route can be established from that alone.

Run `python -B check.py` here. Pass the source cache directory as the optional argument for [receipt](sources.json) hashes, source text, table, citation and PDF comparisons using lxml and Poppler. Unsuccessful requests are access records only. All readings are AI-assisted. Independent human review is pending. Prioritize a clinician's check of the original dose units and timing, and a pathologist's check of the Gupta differential and later attribution. No treatment recommendation or prevalence estimate follows.
