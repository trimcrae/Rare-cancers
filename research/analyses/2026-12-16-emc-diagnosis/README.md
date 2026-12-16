---
id: DOC-EMC-DIAGNOSIS-20261216
title: Which EMC results change when we check the original records?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Verify who was studied, how diagnoses and exposures were assigned and what outcomes the original data support.
scope: Fifth linked evidence packet under the December 16 systematic review protocol, including clinical, secondary and research reports.
audience: [external reviewers, maintainers]
---

# Four people sit exactly at the published tumor-size cutoff

In a series of 23 people with extraskeletal myxoid chondrosarcoma (EMC), four had tumors exactly 10 cm across. Two of them died of disease. [The study](https://doi.org/10.1038/modpathol.3880161) groups those four with the larger tumors. [Several later reports](eleven/README.md) describe the cutoff as over 10 cm. That wording moves 40% of the larger group.

**There is also a problem inside the original study.** [Table 2 and Figure 6A](figures/README.md) disagree about who could still be under observation after 22 years. The only longer follow-up in the table belongs to someone with a 9 cm tumor. The graph shows someone still under observation in the larger group. The printed sizes give a median of 9 cm, compared with the reported 9.5 cm.

| Reading of the study | Larger group | Deaths in that group | Overall survival p | Metastasis-free p |
|---|---:|---:|---:|---:|
| Published Table 4, at least 10 cm | — | — | 0.033 | 0.027 |
| Recalculated from Table 2, at least 10 cm | 10 | 5 | 0.0062 | 0.0177 |
| Same observations, over 10 cm | 6 | 3 | 0.1935 | 0.1891 |

The statistical comparison is sensitive to which side of the line those four people fall on. The study cannot establish a sharp change in a person's outlook at 10 cm. Several other comparisons reproduce closely. A hypothetical change in grouping plus one omission reproduces the plotted steps and both published tests. More than one omission works. No patient record can be changed on that basis. [Patient rows](eleven/mayo.csv) · [Checks](eleven/tests.csv) · [Separate R calculation](refit/README.md)

[Start with 18 independent questions](priorities.csv) · [Evidence and corrections](evidence.csv) · [Report links](reports.csv) · [Paired readings](screen/README.md) · [Next work](handoff.txt)

## What else should a reader use?

| Clinical or research question | Best-supported reading | Limit |
|---|---|---|
| [Did radiation after surgery prevent recurrence?](cranial/README.md) | Zhu reports recurrence in four of five after gross total surgery alone versus one of four with postoperative radiation. The only matching recurrence in the table has radiation before surgery. | Earlier accounts disagree. Verify the sequence in the original case. No revised estimate of benefit is justified. Historical diagnoses also need checking. |
| [How many had lung involvement?](sites/README.md) | In the registry, 25 of 164 assessed EMC records showed distant spread at diagnosis and 23 involved lung. Seven of 99 had positive nodes in a separate analysis. The mixed exclusion count should read 2,689. Both subtraction and the plotted starting groups support this. | The EMC survival curve for lung involvement lacks a starting count. The 459 total registrations cannot be used as the denominator for each subset. |
| [What happens when these results travel?](additions/README.md) | A surgical review cites the registry for a benefit from removing lymph nodes. A different Liu paper listed earlier in that review fits the question, but its surgical analysis covers other sarcomas. | No direct repetition of the 2,698 figure was identified in 19 citing bodies checked. Seven were unavailable by this route. Keep the citation mismatch separate. |
| [Did apatinib responses vary by diagnosis?](model/README.md) | The five published counts give an exact test p of 0.777. The result remains inconclusive across possible allocations of six confirmations. The plotted survival estimate is reproducible under stated assumptions. | The separate p of 0.08 has multiple possible explanations. All patients received the drug. A treatment advantage for EMC cannot be inferred. |
| [What does 6.96 months on anlotinib mean?](maintenance/README.md) | A review labels the pooled time without progression as following chemotherapy failure. Two of the three studies selected patients already responding or stable. The pooled number can be reproduced. | This is a mixed estimate. One maintenance study reported an EMC participant without individually assignable response or lung involvement. |
| [Which study data should be used?](methyl/README.md) | The journal accession leads to 363 salivary tumors. [GSE279837](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE279837) matches the author manuscript and all 30 study labels. Table 1, the workbook and a figure support case 21 for EMC where supplemental prose gives 16. | The lung or pleura case remains uncertain. Ten earlier EMC profiles reappear as classifier references. Avoid treating them as new independent samples. |
| [Who belongs in older series?](eleven/README.md) | A series of ten soft-tissue primaries and one bone primary reported four patients with spread. Three or four of the ten could account for those events. | The full paper and five [historical reports](language/README.md) still need original-language verification. No lung count follows from those four events. |

## What is still provisional?

This is an interim correction catalogue under the [dated protocol and amendments](../2026-12-16-emc-systematic/protocol.md). The [plan](plan.txt) extends the [previous handoff](../2026-12-16-emc-survival/handoff.txt) with targeted checks. Each row gives the published claim, locator, test, status, advice for the reader and a root label. A conflict identifies incompatible reporting. A suggested repair is provisional unless supported by a public correction. A conditional result depends on explicit assumptions. Compatible checks and unresolved questions remain in the same ledger.

This packet adds 254 checks across 52 report keys. Of these checks, 92 agree, 52 identify conflicting statements, 67 depend on assumptions and 43 remain unresolved. The five ledgers together contain 1,159 checks under 182 report keys. Several checks can concern one error. One report can contain multiple studies or repeat a cohort, and comparator sources can involve other diseases. Root labels help trace relationships and still need adjudication across ledgers. None of these totals measures error prevalence.

Two AI readings cover [368 more records](screen/README.md). They include 360 from the linked queue, bringing that queue to 681 of 1,850. Human review of claims and eligibility remains pending. The new [19 candidate records](additions/records.csv) and related citation leads still require reconciliation. No changes to the frozen search, earlier votes or manuscript.

## Reproduce

Keep the five adjacent December 16 directories ending in `emc-systematic`, `emc-tables`, `emc-recurrence`, `emc-survival` and `emc-diagnosis`. Run from this directory with Python 3.11 or later, NumPy and SciPy.

- `python -B replay.py` checks the current transcriptions, calculations, joins and screening counts offline. Prior packets have separate replay instructions.
- `python -B replay.py /path/to/archive` adds verification against external archived sources under each section name followed by `raw`. See section receipts for names and hashes. Use PyMuPDF, lxml, openpyxl and Poppler. Source files may change or become unavailable. This replay cannot adjudicate interpretation or reproduce the original investigators' missing decisions.
- In [refit](refit/README.md), run `R --vanilla --slave -f verify.R` with survival. The second implementation shares the source extraction.
- `python -B workbook.py /path/to/EMC-diagnosis.xlsx` with XlsxWriter creates the five-ledger workbook and 77 blank human review prompts. Read the originals before opening Key readings. Supplementary links outside the five folders require the repository.
- `python -B reader.py /path/to/EMC-diagnosis.pdf` with ReportLab, PyMuPDF and Linux DejaVu fonts creates a one-page briefing.
