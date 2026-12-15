---
id: DOC-EMC-FIRST-LINE-ITALIAN-COHORT
title: Which first-line responses survive the missing treatment labels?
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Distinguish response of the patient from change in the lungs and test the reported treatment attribution.
scope: Italian Rare Cancer Network series of 11 anthracycline recipients through June 2013.
audience: [external reviewers, maintainers]
---

# What can we say about first-line treatment?

**At least two patients had a partial response while receiving epirubicin plus ifosfamide as first-line treatment. At least one of them had lung metastases.** This follows from the reported counts in [Stacchiotti et al., pp. 2–4](https://link.springer.com/content/pdf/10.1186/2045-3329-3-16.pdf). It does not establish which patients they were or whether their lung tumors shrank. Every partial responder with lung involvement also had disease elsewhere. These are observations in a small selected group, unsuitable for comparing drugs or predicting an individual patient's outcome.

## Why the answer is bounded

The [2025 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12504171/) reports four partial responses in ten first-line patients. The [2013 Results](https://link.springer.com/article/10.1186/2045-3329-3-16) give **two different groups of ten** among 11 patients with genetically supported EMC. Ten received first-line treatment. Ten could be evaluated for response. One patient stopped early because of toxicity. The two groups might coincide. No row identifies treatment line. The lead author's [2020 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC7563993/) reiterates the four partial responses without establishing a first-line denominator.

There is a third group of ten. Methods and Results give ten treated with epirubicin plus ifosfamide and one with doxorubicin alone. At most two people could fall outside the first-line combination group, one previously treated and one on the single agent. They could be the same person. Removing even two of the four partial responders leaves two. The same argument leaves at least one of the three partial responders with lung involvement.

| Sites at chemotherapy | Overall partial responses / evaluable | Possible first-line fractions | Possible first-line combination fractions |
|---|---:|---|---|
| All | 4/10 | 3/9, 4/9, 4/10 | 2/8, 3/8, 3/9, 4/8, 4/9, 4/10 |
| Lung involved | 3/9 | 2/8, 3/8, 3/9 | 1/7, 2/7, 2/8, 3/7, 3/8, 3/9 |
| Lung alone listed | 0/4 | 0/3, 0/4 | 0/2, 0/3, 0/4 |

The rows overlap. The [full enumeration](bounds.csv) tests 11 × 11 assignments of the later line and single agent to the [published rows](sites.csv) using only marginal counts. The assignment sets carry no probabilities. The outcome is the best overall scan response under RECIST. A stable classification can include some shrinkage. Even the lung-only subgroup could progress elsewhere. We lack paired lung measurements and dated pretreatment lung growth. [Earlier site analysis](../../2026-12-13-emc-lung-outcomes/history/README.md).

## The same scan is attributed to two regimens

The **Response** paragraph on [PDF p. 4](https://link.springer.com/content/pdf/10.1186/2045-3329-3-16.pdf) attributes Figure 1 to doxorubicin alone. The [caption on p. 5](https://link.springer.com/article/10.1186/2045-3329-3-16/figures/1) twice identifies epirubicin plus ifosfamide. It describes a greater than 30% decrease after six cycles in an example with a thigh tumor and abdominal nodes. The earlier term “previously progressive” does not establish prior treatment. The scans do not identify the drug, and the caption has no patient number. Both the [archived article](https://pmc.ncbi.nlm.nih.gov/articles/PMC3879193/) and [university deposit](https://air.unimi.it/handle/2434/643374) preserve this conflict. The two PDF files differ in bytes but yielded identical text. A human reviewer should verify the pages before any correction request.

The same paragraph describes four combination and one single-agent “responses”. [Table 2](https://link.springer.com/article/10.1186/2045-3329-3-16/tables/2) gives four partial responses, three stable, three progressing and one unevaluable. The authors mention a minor response within stable disease. A broader use of “response” could account for five. The Discussion also describes three people undergoing complete resection after response. Their rows 1, 7 and 10 show two partial responses and one stable case.

As a sensitivity check, suppose the stable surgical case was the minor responder and the single agent went to one of those five broader responders. The six lung-involved combination fractions above all remain possible. Across all patients, 4/10 on the first-line combination would then be excluded. If the single-agent case was a partial responder, only 2/8, 3/8 and 3/9 would remain across all patients. These are hypothetical restrictions. None resolves which regimen is shown. Keep the published response categories unchanged.

## Search and next step

- **Evaluated.** We checked the current publisher pages, article XML, archive inventory and rendered PDF pp. 3–5. No linked correction in Crossref and no matching dataset from DataCite, Figshare or BioStudies surfaced. We screened 13 PubMed records also found in Europe PMC, 19 PubMed citing records and 18 author-and-title matches across six bounded Crossref searches. These groups overlap. The [receipts](sources.json) record dates, identifiers, queries, titles, access results and hashes.
- **Evaluated for linkage.** The [2012 sunitinib report](https://pmc.ncbi.nlm.nih.gov/articles/PMC3534218/) describes prior anthracycline treatment and surgery in a person who later developed lung metastases. It gives no explicit crosswalk to the 2013 rows. Similar histories cannot establish identity. The [molecular series](https://pmc.ncbi.nlm.nih.gov/articles/PMC6766969/), including its methods and eight-sheet human profiling supplement, [KIT report](https://pmc.ncbi.nlm.nih.gov/articles/PMC6073125/) and [trabectedin study](https://pmc.ncbi.nlm.nih.gov/articles/PMC9780071/) supply no verified row-to-line link for the older cohort. Avoid pooling.
- **Unavailable or incomplete.** We could access metadata for the [2014 localized series](https://doi.org/10.1200/jco.2014.32.15_suppl.10589) and [2016 sunitinib update](https://doi.org/10.1200/jco.2016.34.15_suppl.11059) but not their complete conference records. We reused the [earlier full-text access assessment](../../2026-12-13-emc-lung-outcomes/history/README.md) of the 2014 sunitinib paper. The [2020 surgery cohort](https://pubmed.ncbi.nlm.nih.gov/32572850/) was abstract-level. Europe PMC citations timed out and an OpenAlex search was rate limited. Broad searches were screened for possible linkage, without exhaustive supplement review of every citing article.

The smallest useful clarification is the Table 2 row for each exception and the regimen actually shown in Figure 1. This separate question does not change the [six-month survival assessment](../../2026-12-13-emc-response/benchmark/README.md) or warrant a new treatment-effect paper.

Run `python -B check.py` with lxml for offline checks or add the raw cache directory to verify original records and extract PDF text using Poppler. See the [plan and follow-up](plan.txt). This was an AI review pending human verification.
