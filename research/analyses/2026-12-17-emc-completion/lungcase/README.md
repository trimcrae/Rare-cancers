---
id: DOC-EMC-COMPLETION-LUNGCASE-20261217
title: How many patients received chemotherapy around surgery in the pulmonary EMC review?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Reconcile the pulmonary case, its six review tables and what subsequent articles carried forward.
scope: One complete report audit and a selected cross-format comparison in a linked pulmonary myxoid sarcoma review.
audience: [external reviewers, maintainers]
---

# Twenty-one people received chemotherapy across several settings

[Balanzá et al., Table 5, p. 100](https://pmc-oa-opendata.s3.amazonaws.com/PMC5011171.1/PMC5011171.1.pdf#page=5) places **21 in each of three columns** for the Drilon series. These are overall chemotherapy, before surgery and after surgery. A person can receive both timings, so adding the last two columns alone cannot show a problem.

[Drilon et al., Results, chemotherapy](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/) gives **21 patients and 39 treatment courses**. Two courses were given in preparation for surgery, three as additional treatment after surgery, two for local recurrence and 32 for metastatic disease. At most two patients could have received the first kind and three the second. The table cannot support 21 patients in each of these treatment settings. If the authors meant chronological timing around any operation, including treatment of relapse, those dates are unavailable. Quote the four course counts by purpose and leave the patient split unknown. This check does not change a drug response estimate.

There is a useful opposite example in the same table. [Oliveira et al., Table 2 and Results](https://www.nature.com/articles/3880161.pdf#page=2) describes ten radiation recipients with two treated before and nine after surgery. One received both, eight received only postoperative treatment and one only preoperative. The numbers work.

## Other decisions that matter for extracting patient outcomes

- **Whose follow-up?** [Table 3, p. 99](https://pmc-oa-opendata.s3.amazonaws.com/PMC5011171.1/PMC5011171.1.pdf#page=4) lists 14 deaths in Drilon. Four other patients died of different causes with disease present. Label 14 as deaths from disease and 18 as deaths reported across both categories. Recurrences in Drilon Table 2 refer to 73 patients receiving treatment intended to cure. The review's 43.2 months, age 49.5 and size 6.8 cm are medians in Drilon. Only 68 sizes were recorded.
- **Which molecular finding?** [Flucke et al., Tables 2–4](https://pmc.ncbi.nlm.nih.gov/articles/PMC3371325/) supports four tumors with evidence of an NR4A3 rearrangement among five classified as cellular EMC. Only one has a documented EWSR1–NR4A3 transcript. Another has a TAF15–NR4A3 transcript despite an EWSR1 break. Two specific transcript tests failed. Four in the narrower column of Balanzá Table 4 overstates confirmation. The same source mentions lung involvement despite a zero in the follow-up lung column. Timing could explain the difference.
- **How many lung events?** In Oliveira Table 2, seven of eight later metastatic cases list lung involvement. One also involved bone. The review count of six could refer to lung alone. The same table's 23 sizes total 202 cm and give a mean of 8.78 and a median of 9. The source calls 9.5 the median and the review lists 9.5 as the mean. Check measurement definitions before using any of these summaries.
- **How many pulmonary primaries?** [The index case, p. 97](https://pmc-oa-opendata.s3.amazonaws.com/PMC5011171.1/PMC5011171.1.pdf#page=2) describes surgery for a right lower lobe tumor with negative margins. It lacks a reported molecular confirmation or complete exclusion of another primary. The three-month table value and six-month narrative might be different visits. The four prior cases combine lung, pleural and arterial sites. The [Goetz abstract](https://pubmed.ncbi.nlm.nih.gov/1553915/) gives male where the table gives female. The [Zhou report](https://pmc.ncbi.nlm.nih.gov/articles/PMC3487864/) supports 32 months of follow-up. The review cites [Endicott et al.](https://doi.org/10.5430/jst.v6n1p18), already online in November 2015. Its left upper lobe case of the same age is absent from Table 6. Add it to screening while preserving diagnostic uncertainty. None of this yields a metastatic lung response.

## What happened in later papers?

[A later case report](https://pmc.ncbi.nlm.nih.gov/articles/PMC12863220/) repeats 22q11 for the common translocation, citing both 2 and 7 in Discussion. Balanzá, reference 7 there, uses 22q11 in Discussion and Conclusion but 22q12.2 in the abstract. Drilon and Flucke support **22q12.2** for EWSR1. The later paper also repeats the prognosis figures. Shared wording and citation cannot establish the transmission path.

A separate risk arises when software follows a reference. [Xu et al., Table 1 row 33, p. 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC11223313.1/PMC11223313.1.pdf#page=3) describes a 75-year-old with a 4.7 cm tumor in a series on primary pulmonary myxoid sarcoma (PPMS). Compare the following versions.

- [PDF p. 7](https://pmc-oa-opendata.s3.amazonaws.com/PMC11223313.1/PMC11223313.1.pdf#page=7) names Agaimy at 16. [Agaimy, case and Table I](https://doi.org/10.5114/pjp.2017.71535) describes a 48-year-old with a mass over 14 cm, no EWSR1 abnormality and survival with disease at 23 months. Review row 24 shares some features, including age and COPD, but differs on molecular result and outcome. A later update or another case is possible.
- [PMC reference 16](https://pmc.ncbi.nlm.nih.gov/articles/PMC11223313/#CR16) instead names Balanzá, whose case was age 69. [Crossref key 3085_CR16](https://api.crossref.org/works/10.1186/s12890-024-03085-8) combines Agaimy text with the Balanzá DOI. Both published formats also list Balanzá at 21 for a legitimate diagnostic comparison. Reference 17 has a similar title and identifier mismatch involving Matsukuma and Flucke.
- Neither identified report substantiates row 33. A targeted PubMed title and abstract search for PPMS with age 75, immunocompromise or 4.7 returned no match using the exact terms in receipt `possible`. That search cannot exclude another source. Keep the link unresolved. Do not transfer a PPMS row into EMC. Attribution of the version mismatch remains open. Xu has only a partial check.

## Scope, replay and handoff

AI review only. Independent human verification pending. [Coverage](coverage.csv) maps six pages, five figures, six tables, all sections and prior tests. No supplementary files or indexed correction surfaced in the recorded sources. [Checks](checks.csv) adds 33 tests of [Balanzá](https://doi.org/10.1016/j.ijscr.2016.08.025) and two linked tests of [Xu](https://doi.org/10.1186/s12890-024-03085-8). The 20 earlier checks are retained once in their original packets. Unavailable details of cited reports remain unresolved. These series may overlap.

[Passages](passages.csv) covers 15 candidate citing records from OpenAlex, Semantic Scholar, OpenCitations and PubMed. Nine had readable context, one had a snippet and five remain citation leads. No unambiguous repetition of the chemotherapy timing cells was established in the passages examined. No claim about all citing articles follows.

Run `python -B check.py` here for independent arithmetic and ledger checks. Add the raw cache directory as the argument for source hashes, XML and PDF checks with Poppler pdftotext. [Receipts](sources.json) include exact queries and failed retrievals. Raw papers stay out of the repository. Next verify the treatment headings and fusion assays independently, seek the full [Ogura](https://pubmed.ncbi.nlm.nih.gov/22678528/) and [Ehara](https://pubmed.ncbi.nlm.nih.gov/17437101/) tables, and reconstruct Xu's reference mapping before interpreting its case counts.
