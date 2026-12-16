---
id: DOC-EMC-SURVIVAL-20261216
title: Checking survival and treatment claims in EMC
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Resolve which reported outcomes belong to people with EMC and what the evidence can support.
scope: Seven handoff targets, additional clinical and diagnostic leads, 270 paired screens and linked reporting.
audience: [external reviewers, maintainers]
---

# What can patients and clinicians take from these studies?

**Three patients cannot establish that apatinib works especially well for EMC.** The study describes a statistically significant association with longer time before progression or death. Its reported p-value fails the paper’s own screening threshold. The plotted comparison is also uncertain. Even a clear difference between tumor types on the same drug would leave open whether they naturally grow at different rates. The study had no untreated comparison group.

[Questions for a fresh reading](priorities.csv) · [Evidence and proposed corrections](evidence.csv) · [Source index](reports.csv) · [Screening decisions](screen/decisions.csv) · [Handoff](handoff.txt)

## How to use the clinical evidence

| Source and question | What holds up or needs correction | What remains uncertain |
|---|---|---|
| [Xie, pp. 3515–19](apatinib/README.md) · Does the EMC comparison reach the stated threshold? | The text calls p = 0.08 significant. The methods use p below 0.05 to select variables. Figure 4 shows p = 0.14 and a hazard ratio of 0.31 with limits 0.07–1.44. Those limits allow either direction. | The two tests may differ. Three of 33 analyzed had EMC and lung involvement. The [response discrepancy](../2026-12-16-emc-systematic/landmark/README.md) remains open. The text counts one partial response and the appendix labels two. Individual confirmation and lung response are unavailable. |
| [Kapoor, Table 1](imaging/README.md) · When did disease spread? | Seven months is the median of 12 recorded intervals from diagnosis to metastasis anywhere. Their sum is 272 months and mean 22.67. Five are zero. The other seven have a median of 40 months. | “Average” from presentation could refer to another clock. The series cannot give a countdown from surgery to a new lung lesion. A [later review](https://pmc.ncbi.nlm.nih.gov/articles/PMC5011171/) makes a disputed follow-up average more specific without resolving its definition. |
| [O’Sullivan Coyne, Figures 1–2 and S1](cabozantinib/README.md) · Is the reported cabozantinib response credible? | One confirmed overall partial response in EMC and visible chest improvement. In the full trial six bars with no scan reconcile 48 listed outcomes with 54 treated and six responders. The pooled and subgroup survival estimates can all hold. | Three with EMC enrolled. The nonstarter's diagnosis is unknown. Two years of observation before treatment do not give a growth rate. The 99 cycles include time before response. |
| [Palmerini, Figure 1 and Tables 2–3](posthoc/README.md) · Which patients count toward six-month results on trabectedin? | In EMC, two stable and one progressing, with two of three observation bars exceeding six months. Elsewhere the heading refers to responders only. Two of the three displayed percentages are impossible with one responder per diagnosis. Using all plotted patients in each diagnosis reproduces the figures and comparison. | Preserve the EMC result separately. No link between each EMC bar and its response category or a lung site. Event labels are absent. |
| [Canter, journal Tables 1–2](death/README.md) · Does a disputed death count affect EMC? | The title and multiple independent sums support 181 disease deaths. A header gives 182. The seven attributed to EMC among 33 EMC diagnoses remain supported. | Seven is a count over available observation. Follow-up varies. Versions differ in handling other causes of death. Do not infer a fixed-time risk. |
| [Younger, Appendix A1](young/README.md) · What does 59.2 mean? | The paper reports median survival in months from diagnosis of metastatic disease among five young adults with EMC. The figure caption assigns years of age to both panels. | Censoring and calculation details matter. This summary cannot predict an individual outcome or establish chemotherapy resistance. |
| [Chen, Tables 3–4 and Figure 1](subsets/README.md) · Did margin groups differ after surgery and radiation? | The distant recurrence paragraph repeats the local estimate of 0.59. Table 4 and Figure 1B support 2.07 for distant recurrence. The direction changes, while both confidence intervals include 1. | Only one patient with EMC among 52, no separate outcome. The study cannot establish equivalent safety of margin strategies for EMC. |

### Where the underlying analysis matters

The [independent apatinib graph check](curves/README.md) favors **about 75.9%** progression-free at six months for the combined diagnoses. The two tables print 72.9% and 76.4%. Reconstructing the graph gives 75.91% and reproduces the printed confidence limits. Inverting the limits alone gives a similar estimate under the same transformation. This strengthens [an existing concern](../2026-12-16-emc-systematic/landmark/README.md). It remains a sensitivity analysis. For overall survival the plot crosses 50% near 42.1 months with only two people left at risk. Do not apply either estimate to EMC.

A [later case report, Discussion reference 16](https://pmc.ncbi.nlm.nih.gov/articles/PMC11024735/) uses 4.7 months as the apatinib comparison. That figure matches the chemotherapy row in Xie Table 3. The apatinib row gives about 12.4 months. The case at 11.8 months changes from above to below the quoted benchmark. This numerical reversal cannot compare treatment effects. The mechanism of the citation error is unknown.

### Diagnosis, methods and secondary reporting

- [Diagnostic revisions](classification/README.md) belong in the search record. One diagnosis changed from EMC to a BCOR-rearranged sarcoma. Attribute 87 months without disease to the revised diagnosis. The same case appears in a later review as seven years expressed in months. Retain the revised diagnosis once. A different [trial](subsets/screening.csv) reclassified an angiosarcoma recruit to EMC and excluded the patient from primary efficacy analysis.
- [Zhang, Table 1 and supplement](radiomics/README.md) give two progressions among three EMC cases. This reconciles despite problems with the larger table. The prediction model needs a separate check. Six validation scores require at least 312 comparable pairs for one common unweighted calculation. Seventeen individuals yield at most 136. Different splits, resampling or weighting could explain this. Request the test-set definition and code before drawing conclusions.
- [Historical reports](historical/README.md) include a categorical statement about chemotherapy resistance despite earlier reported responses. A different case has two later reports giving different recurrence times. Preserve both readings while the original time remains unverified.
- [Publication links](additions/README.md) include six candidates, one alias, a linked editorial and a preprint. A bulk archive recovered the preprint after direct access failed. It and the published version use the same resistance statement and reference. This is one line of reporting. A source describing poor survival cannot alone establish drug resistance.
- [One apparent unit problem disappeared](cabozantinib/README.md) when the printed pages were inspected. The text layer changes micro to milli and loses comparison strokes. Keep the printed units. Check the earlier adverse-event reversal separately.

## Scope and remaining work

This is a targeted extension under the [dated protocol and amendments](../2026-12-16-emc-systematic/protocol.md). The [plan](plan.txt) follows the [previous handoff](../2026-12-16-emc-recurrence/handoff.txt). All seven requested reports received checks. Earlier signals were known. Secondary and newly screened leads are exploratory. [Two AI readings](screen/README.md) covered 270 records, including 39 earlier differences, 27 additions and 204 further linked records. The linked set now has 321 of 1,850 paired readings. Five earlier pairs still differ on routing. A title or translated abstract is insufficient for final eligibility. No new human screening, human adjudication, complete claim coverage or final exclusion is claimed.

The 283 checks concern 30 report keys. Five keys recur from earlier ledgers. Of these checks, 115 agree with the sources, 62 identify conflicting statements, 61 depend on assumptions and 45 remain unresolved. **These are checks, never a count of errors.** Mixed-population context accounts for 158 rows. One issue can generate many comparisons, including controls. The same patients may recur across papers. No new public correction was established in this set. The [screen](screen/README.md) retained an already known notice despite two new readers classifying its title as laboratory research.

[Workbook generation](workbook.py) joins the four ledgers into 905 checks under 135 report keys. Root labels connect related tests within reports and across versions. Use the [crosswalk](additions/crosswalk.csv) and population notes as well. Root labels alone cannot establish independent issues or unique cohorts. All readings are AI-assisted and need human review. Do not estimate the prevalence of errors, pool clinical outcomes or make treatment recommendations from this selection.

## Reproduce

Keep the four adjacent December 16 directories ending in `emc-systematic`, `emc-tables`, `emc-recurrence` and `emc-survival`. Run from this directory using Python 3.11 or later with NumPy and SciPy.

- `python -B replay.py` checks this packet’s transcribed inputs, calculations, votes, joins and controls offline. Earlier ledgers have separate verification procedures.
- `python -B replay.py /path/to/archive` adds archived checks. Place source files under each section name followed by `raw`, using receipt keys and original bytes in each section’s sources.json. This mode also uses PyMuPDF, Pillow, lxml and Poppler utilities. Source archives are external. A changed or inaccessible file can prevent exact replay. Numerical consistency cannot establish intent or reconstruct missing records.
- `python -B reader.py /path/to/EMC-survival.pdf` creates a one-page reader summary with the recorded intervals in order. It uses ReportLab, DejaVu fonts on Linux and PyMuPDF.
- `python -B workbook.py /path/to/EMC-survival.xlsx` uses XlsxWriter. The first sheet contains 59 questions and blank reviewer fields. Record initial readings before opening the interpretation sheets. Links to work preceding the four ledgers require the repository.

[Next step](handoff.txt) · Verify which patients developed metastases in the historical soft tissue and bone series, then check the molecular comparator specimens and the remaining multilingual queue.
