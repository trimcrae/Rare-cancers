---
id: DOC-EMC-OUTSIDE-BODY-SCREEN
title: What the tables outside the article body add
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Check whether the XML position of a table hid a diagnosis or platinum treatment.
scope: A fixed public article frame and one external positive control.
audience: [maintainers, external reviewers]
---

# What the tables outside the article body add

**One trial participant with EMC was missed, and an appendix supplies survival information for five other reported cases.** Neither source assigns lung response, treatment response or a platinum regimen to EMC. There is no additional best-response category under the previous criteria.

## Correct the record for the pediatric study

The [earlier supplementary screen](../../2026-12-13-emc-trials/survey/extra.csv) excluded PMC2987713 as a grading analysis “without explicit EMC.” This rationale is incorrect. Retain the original file as the search record. Use **one explicit EMC in a pooled trial pathology study, no assignable response** in future work. The corrected observation belongs to the supplementary records, outside the fixed 659-paper comparison.

[Khoury and colleagues, 2010](https://pmc.ncbi.nlm.nih.gov/articles/PMC2987713/), Methods, Results and Tables 1–6. Among 130 patients included in the analysis of Pediatric Oncology Group (POG) trials 8653, 8654 and 9553, Table 1 lists one extraskeletal myxoid chondrosarcoma (EMC), separately from a mesenchymal chondrosarcoma. Table 5 also lists one EMC, FNCLCC grade 2 and POG grade 3. These are two appearances in the same study. The three trials enrolled patients under different conditions, with observation among the options in one trial. Trial number, metastasis status, actual therapy, response and survival cannot be attributed to this individual. Three pathologists reviewed morphology and sometimes consulted earlier ancillary results. The report does not establish molecular confirmation for this case. Do not add a second patient from any component trial.

The Methods link the three trials to the following reports. These checks used PubMed abstracts. The publisher HTML and PDF requests returned 403, and OpenAlex listed no open full text. None of the abstracts names EMC.

| Trial and source | What the component report establishes |
| --- | --- |
| [8653, Pratt et al., ref. 9](https://pubmed.ncbi.nlm.nih.gov/10561182/) | After resection, 81 eligible patients received adjuvant chemotherapy or observation. Only 30 accepted randomization. |
| [8654, Pratt et al., ref. 19](https://pubmed.ncbi.nlm.nih.gov/9473754/) | Of 75 entrants, 61 were eligible for analysis of chemotherapy with or without dacarbazine. Eleven of the 36 receiving the regimen without dacarbazine were not randomized, despite the pooled Methods describing random assignment of 75. |
| [9553, Pappo et al., ref. 18](https://pubmed.ncbi.nlm.nih.gov/15767644/) | The phase II trial included 39 eligible patients receiving vincristine, ifosfamide and doxorubicin. The reported response rate is for the mixed cohort. |

The pooled Methods describe 217 entrants, 185 with representative slides and 55 exclusions, leaving 130. They also mention three without outcome data. How those three figure in the counts is unclear. Keep the reported pathology denominator and avoid inferring individual follow-up.

Two further issues need a check against the typeset version.

- Table 2 includes “Myxoid chondrosarcoma” under POG grade 1. Table 5 assigns POG grade 3 to the explicitly extraskeletal myxoid case. The labels differ and the historical definitions need checking. Avoid assigning an alternative grade.
- Table 4a's grade counts sum to 132 under both systems (4 + 38 + 90 and 12 + 75 + 45). The abstract and Table 6 give 130. The Results state that no FNCLCC grade 3 case had a lower POG grade. The two grade 3 totals, 90 and 45, would then imply 45 discordant high POG grades. Table 5 lists 44 and Table 6 gives groups of 42, 44 and 44. These are checks of archived XML. The versioned PDF route returned 404. Verify the [publisher version](https://doi.org/10.1002/cncr.24929) before attributing any discrepancy to the article.

## What the 59.2 months measure

[Younger and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC7757586/) studied 455 young adults treated at the Royal Marsden for metastatic soft tissue sarcoma in 1990–2012. The original screen flagged this paper, whose figure caption defines EMC. [Appendix Table A1 in the main PDF, p. 638](https://pmc-oa-opendata.s3.amazonaws.com/PMC7757586.1/PMC7757586.1.pdf#page=11) defines EMC and reports a median of **59.2 months for five cases** under overall survival from metastatic disease. The 25th and 75th percentiles are 33.9 and 73.4 months, with a range of 4.1–81.7 months. The table supplies no confidence interval. Figure 1b, p. 631, agrees visually. Its axis reads overall survival in months even though its caption says age in years.

The Methods define survival from diagnosis of metastatic disease to death, with censoring at last follow-up. **Use 59.2 as a descriptive appendix value.** It is unclear how the appendix handles censoring. For example, the same 68 synovial sarcomas have a median of 17.5 months in A1 and 19.5 in Table 2. A1 also lists a phyllodes median of 117.8 above its maximum of 19.7. These checks do not establish an error in the EMC row. The number of deaths and a Kaplan–Meier median for EMC cannot be verified from these summaries.

Table 2 and [Supplementary Tables S1–S3](https://pmc-oa-opendata.s3.amazonaws.com/PMC7757586.1/Supp_Tables1-3.pdf) give no separate EMC treatment or trial results. Keep the observational exclusion in the prospective screen. The five cases cannot establish a lung-specific outcome or a regimen effect, and overlap with other center reports remains unresolved.

## Platinum mentions

[Trabectedin plus doxorubicin, Table 2 footnote](https://pmc.ncbi.nlm.nih.gov/articles/PMC2777645/) lists prior agents including carboplatin and cisplatin. Seven patients had prior systemic therapy. [Oxaliplatin and etoposide, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC2852396/) adds dose and toxicity details to a regimen already found by the text search. Neither table links platinum treatment to EMC.

## What was tested

The [original frame](../../2026-12-13-emc-trials/survey/frame.csv) supplied 944 searchable reports, 724 XML and 220 HTML, including 659 in the main comparison. One originally limited record remains outside this fixed test. Its [later recovery](../../2026-12-14-emc-mie/check/README.md) identified four and six EMC cases in two surgical groups. Keep it separate. The trigger was [Drilon and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/), used only as an external positive control. Its XML places both EMC and platinum terms in tables under the back section.

The script found 74 additional XML table wrappers in 25 records. The HTML aside check overlaps the earlier spaced text search and found no tables. It searched nonreference XML beyond the body, abstract, floats and title, HTML article asides and selected alt, title and accessibility attributes. We tested both joined and spaced text. Nineteen reports produced additional disease-expression matches, 18 already flagged. Ten had platinum terms, nine also in the baseline text. The four reports above account for all disease and platinum matches in these additional tables. None of the extra aliases or attributes yielded another report. The other matches were repeated mentions, abbreviations or metadata. Article labels do not imply enrollment. External supplements, image-only data, incomplete web views and alternative wording remain gaps.

[Source hashes](sources.json) and [screen](scan.csv) support replay. Run `python check.py` offline or with lxml and `--raw DIRECTORY --frame PATH_TO_FRAME_CSV --control PATH_TO_DRILON_XML` to verify the cached bytes and tables. Add `--follow-up DIRECTORY` for the follow-up receipts and component abstracts, using the receipt IDs as local filenames. The ledger uses core 2 for the control, hit for either original disease flag, base_p for the comparison platinum scan, out for extra sections, tab for tables, alt for attributes, and e, p, x for the original disease expression, platinum terms and additional aliases. This is an exploratory AI check. Independent human review and the full component trial tables are still needed before assigning any patient to a specific trial or treatment.
