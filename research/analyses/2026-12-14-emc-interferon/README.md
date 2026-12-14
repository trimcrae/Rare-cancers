---
id: DOC-EMC-INTERFERON-RT
title: Can we verify lung shrinkage in the interferon and radiation reports?
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Separate the site and timing of tumor changes from treatment duration, repeated citations and overall response.
scope: Historical interferon reports, a repeated radiation account, related prognosis claims and follow-up searches for lung outcomes on pazopanib.
audience: [external reviewers, maintainers]
---

# Which treatments actually shrank a lung tumor?

**A widely available review tells the same lung radiation story twice, citing different papers. One of those papers treated three sites outside the lungs.** This is the clearest finding for the clinical corrections paper. The original question concerned a different treatment, interferon. We recovered two imaging dates relative to interferon treatment but no paired measurements of lung shrinkage.

## First priority for human review

Search for “adductor magnus” in [Remiszewski et al., 2025, PDF pp. 11–12](https://link.springer.com/content/pdf/10.1007/s00432-025-06316-5.pdf). Compare the repeated account with [Takagawa et al., 2022, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC9044308/#T1).

- Page 11 attributes a partial lung response to **Qiu 2014**. Page 12 attributes it to **Takagawa 2022**. Comparing the opening account and the next case, 506 of 508 words and numbers match in sequence. Only the first author's surname and the year change. The publisher's web page, PDF and archived XML agree.
- In Takagawa the primary was at the ankle. Lung metastases increased from one to several before the reported radiation. The three treated sites were a groin lymph node, the breast and the area behind the knee. All three had local control. The subsequent lung outcome is unknown. The review later describes these sites correctly.
- [Qiu's abstract](https://doi.org/10.1017/S1460396914000284) supports ten years of metastatic disease and ten courses of radiation. It gives no lung-specific result. The original pages remain unavailable. For now, retain **one secondary account awaiting confirmation**. Do not count two pulmonary responses or conclude there was no response.

[Matched passages and supplement](radiation/README.md) · [Qiu archive and citation trail](qiu/README.md) · [Survival comparison used in both passages](clock/README.md)

## Following the interferon report

The [previous handoff](../2026-12-14-emc-series/README.md) identified [Rubinger et al., 1995](https://pubmed.ncbi.nlm.nih.gov/7606973/). The [archived journal preview](https://web.archive.org/web/20240418214208id_/https://www.sciencedirect.com/science/article/abs/pii/S0012369216386305) adds information unavailable in the indexed abstract.

| Time | Evidence | Limit |
|---|---|---|
| October 1988 and June 1991 | Two nodules under 5 mm in the lower left lung. Bilateral findings described 32 months later. | Different imaging methods and no matched diameters. The first nodules are not proven metastases. |
| Start of interferon alfa-2b | First chest film in Figure 2. | The preview does not connect this date to the earlier scans. |
| Month 16 | Treatment ended, consistent with both the abstract and caption. | Treatment duration cannot establish how long a response lasted. |
| Month 28 | Second film, 12 months after stopping. | Later papers describe a partial response and subsequent stability. The original caption alone establishes the timing. |

[Original case and access limits](chest/README.md) · [Later citations and a probable change from metastatic to primary lung classification](citing/README.md) · [Companion search and a separate MRI study](companions/README.md)

**The treatment evidence is mixed and incomplete.** Drilon's own series lists progression during one course of unspecified interferon. Patel reports one patient receiving beta-interferon, without a linked outcome in the available abstract. Keep drug formulations, individual cases and treatment courses separate. The [broader check of interferon and mixed trials](interferon/README.md) supplies no defensible lung response rate. The registry evidence separates eligibility from demonstrated inclusion.

## Other evidence that affects interpretation

| Question | Finding and consequence |
|---|---|
| Could a patient described as in remission have unchanged lung nodules? | Yes. [Two reports from Doha](origin/README.md) describe stable lungs and reduced metabolic activity at the primary tumor on pazopanib. They probably overlap. Neither gives a dated duration of lung control. A separate hip case shows a growing dominant lung mass alongside smaller unchanged nodules. |
| Could alternate search terms recover useful clinical details? | Of [385 distinct PMC matches](origin/terms.csv), 172 fell outside the expanded disease-name search. A [supplement and public author reply](phrase/README.md) describe initial stability, growth and a collapsed lung in a patient with 23 lung deposits. The myxoid subtype is unverified. A [further 161 records](separate/README.md) included plural, abbreviated and table labels. No additional measured pulmonary response emerged in that set. |
| Can 17.8 months be used as the expected survival after spread? | [Drilon et al.](drilon/README.md) report 17.8 months in 28 people and 1.7 years elsewhere. Rounding cannot explain the difference. Different populations could. The site percentages fit 30 with metastases among 87, while the main cohort counts total 86. No replacement median or denominator is justified. [Later reuse](clock/README.md) leaves the estimate's provenance unclear. |
| Did every patient in Saleh's historical series develop lung metastases? | [The original account](saleh/README.md) says nine of ten. A later report says all ten. The 70-month mean after spread cited by McGrory remains unverified in the original data. [The Houston cohorts](overlap/README.md) could share patients and should not be added. |

## Decision and next step

Prioritize the radiation comparison alongside the [previous mean versus median finding](../2026-12-14-emc-series/han/README.md) in the same 2025 review. Verify them together against the source pages before considering one clarification. The later review cannot supply independent replication of its own repeated story. No inference about why it happened, the prevalence of errors or the effectiveness of a treatment follows. The [five verified trial groups](../2026-12-13-emc-validation/README.md) and [six-month letter](../2026-12-13-emc-response/note/letter.md) are unchanged. This is a research checkpoint. No human verification or manuscript promotion has occurred.

**Next public-data question.** Can an earlier Nagoya report, institutional case series or published histology key resolve the subtype of patient 8 in [Aiba et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC8284672/)? Check the course length, new lung lesions and timing of cavity formation against the supplement and public peer review. Seek a published case link before joining records. If unresolved, pursue the full MRI tables in [Ashburner et al.](https://pubmed.ncbi.nlm.nih.gov/41074947/) for a link between pretreatment features and subsequent lung spread. Reopen the original Rubinger and Qiu searches on new public full-text or figure leads.

## Reproduction

Run `python -B replay.py` with Python 3.12. Thirteen sections and a separate publication-update check run offline. Each section links its sources, checks and access limits. Optional verification against raw downloads requires the recorded files and dependencies, including the earlier trial archive for the large interferon screen. The [PubMed log](pubmed.json) covers linked indexed records. No raw full reports are redistributed.

[Initial question and stopping rule](plan.txt), 14 December 2026 at approximately 20:03 UTC on a18aa20d8c. The coordinator and six workers used all seven slots to check journal archives, citations, potential companions, interferon exposure, Saleh and institutional overlap. Later checks were prompted by unresolved site and survival claims. The radiation comparison, Doha case assessment and Drilon denominator check each received a separate AI reading. Settings were inherited and usage was unavailable. Source retrieval and integration took approximately 16 minutes. The searches were exploratory and cannot establish complete coverage of the literature.
