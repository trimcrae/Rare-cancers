---
id: DOC-EMC-LOCAL-DRILON-20261217
title: Which numbers describe lung spread, survival and surgery in the two-center series?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Reconcile the published populations, prognosis and treatment comparisons and trace reuse.
scope: All sections of the Drilon report, three figures, five tables and 39 cited sources at the accessible level.
audience: [external reviewers, maintainers]
---

# Which patients contribute to each estimate?

**The lungs were the most common first site of spread. The exact count is unclear.** In [Drilon and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/), the reported 80% includes people whose first distant disease also involved another site. It applies to people who developed metastases. It cannot estimate an individual’s risk of lung spread or response to treatment.

The [abstract](https://pubmed.ncbi.nlm.nih.gov/18951519/) describes 87 people. Patient Selection, Follow-up, Table 1 and Figure 1 support 86 in the analysis. The 1975–2006 body dates and March 2008 censoring date offer a possible explanation for the abstract’s 1975–2008 window. No patient flow accounts for the extra person. This audit keeps the [previously recorded discrepancy](../../2026-12-16-emc-combination/courses/README.md) as one issue.

## Reconstructing the denominators

| Reported claim and location | What can be verified | Recommended interpretation |
|---|---|---|
| Clinical Features, paragraph 1 and Table 3 note. Primary size documented for 68 of 86 overall and only 53 of 73 in the recurrence group. | Only 13 people fall outside that group. They cannot account for the difference of 15. The lower bound inside is 55 under a common definition and 54 even allowing 87 people. | Retain 53 as the reported analysis count. Check for additional exclusions or different measurement rules before interpreting the size comparison. |
| Clinical Features, paragraph 2. Ever metastatic 34%, first site lung alone 63%, concurrent with other sites 17%, other sites only 20%. | At ordinary whole-percent rounding 34% of 86 implies 29. Neither 29 nor the 28 with follow-up gives the first-site split. Among denominators 1–33 only 30 fits all four site figures including the combined 80%. | Quote the percentages as approximate and preserve the underlying uncertainty. The candidate split of 19, 5 and 6 is only a mathematical possibility. |
| Same paragraph and Follow-up and OS, final sentence. Median survival following metastasis is given as 1.7 years and 17.8 months. | Even the low end of 1.7 rounded years is about 19.8 months. Only 17.8 months has an explicit denominator of 28 and fits Discussion paragraph 3’s under 18 months. | Keep the count with the second figure. Unknown analysis sets, estimation or diagnosis versus detection dates could explain the difference. Neither figure is an expected survival time for a new patient. |

Of 76 initially localized cases, 73 received treatment with curative intent. Under complete classification, the 86-person analysis allows ten presenting with metastasis, 19 later distant recurrences and up to three more outside the curative group. Using 87 instead raises the upper bound to 33. An alternative reconstruction with 76 localized and 11 initially metastatic gives 87% and 13%. Adding 19 would give 30 of 87, or 34%. This fits all the site percentages but cannot establish a different cohort or correct the paper. Approximate rounding, a separate site-information subset or a change in case selection remains possible.

## Surgery and prognosis

- **Radiation.** Table 2 compares 51 treated with surgery alone with 22 who also received radiation at various times. Local events were 18 and nine, distant events ten and nine, and any events 23 and 13. Five people in each arm must have had both kinds of recurrence under those definitions. Two-sided exact tests give .7923, .0812 and .3151 respectively. This identifies the most plausible endpoint for the otherwise ambiguous P=.79 in Treatment Outcomes. Figure 2 pools the arms. Differential baseline risk may matter. See [the earlier downstream radiation checks](../../2026-12-17-emc-eribulin/radiation/README.md).
- **Margins.** The same paragraph reports local recurrence for two of 24 with clear margins, three of 12 with microscopic involvement (25%), and five of seven with incomplete excision (71%). A three-group exact test gives .00260, consistent with P below .01. If these are the same local events, ten of 43 in the margin analysis leaves **17 of 30** among those without margin data. This difference limits generalization. The R1 group’s 25% is a crude fraction over available follow-up.
- **Time.** Table 2 gives 3.3, 3.2 and 3.2 years to local, distant and any recurrence. An event-only summary could explain these. [Figure 2](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ece3/2779719/d9a30dd2a67e/nihms139129f2.jpg) panels A and C cross 50% near the reported 7.0 and 4.7 years. B stays above 50%. D has its own scale and denominator. Preserve the [earlier comparison](../../2026-12-16-emc-combination/courses/curves.csv) between the printed 58% overall survival at 15 years and the plotted value near 52%. Neither value resolves the other.
- **Final status.** Follow-up was a median of 3.6 years from diagnosis. The survival methods specify wide excision as time zero. Timing for everyone outside the 73 remains unclear. The counts of 22 alive with disease, 14 dead of disease and four dead with disease leave 46. If 46 of 73 were disease free at last follow-up, at least nine would have had a previous recurrence. Successful salvage is one possible explanation.
- **Prognosis.** Only the extremity site comparison for local recurrence has a P value below .05 among the twelve in Table 3. Methods describe three size groups while the row names one threshold. Neither the estimates nor the log-rank tests can be reconstructed. The multivariable survival finding for metastases at presentation also lacks the model sample, coefficients and event times. The 18 reported deaths cover the entire cohort.

## What the treatment figures measure

Two preoperative, three postoperative, two local-recurrence and 32 metastatic courses total 39. Between 25 and 32 of the 32 evaluable courses could have been for metastatic disease. All 18 regimen rows in Table 4 agree with the grouped totals. Eight investigational courses share one label. Only 17 other regimen names appear. This allows several explanations for 25 regimens across the entire series.

The 21 people contributed 32 evaluable courses. Of these courses 11 showed progression, 13 had stability under six months and eight had longer stability. No radiologic partial or complete response was reported. [Earlier checks](../../2026-12-16-emc-combination/regress/checks.csv) preserve the misleading patient units. Table 5 uses courses and people separately. WHO, RECIST and clinical evidence were permitted. Neither pretreatment growth nor lung-specific change is measurable here.

[Figure 3](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ece3/2779719/265ab9bedd6a/nihms139129f3.jpg) crosses 50% near 5.2 months. Timing was available for 29 courses, potentially 18–21 people. The graph lacks a risk table. Toxicity led to censoring. The paper moves between time to progression and progression-free survival without specifying death handling. These historical observations cannot separate treatment activity from slow growth.

## Sources and reuse

[Each reference](references.csv) has a location and a source-level assessment. PubMed summaries support the two response types in McGrory and the lack of objective response in Patel. They leave several durations and detailed Table 5 classifications unresolved. The [Japanese series](https://pubmed.ncbi.nlm.nih.gov/12599237/) supports local control after wide excision. Its overall survival figures alone cannot demonstrate a survival benefit. The 31% metastatic figure cannot stand as a general upper bound given [six of 13 initially localized cases](https://pubmed.ncbi.nlm.nih.gov/11153986/) in another cited study.

In Discussion paragraph 5, the specific assertion about the tumor fusion exceeds [reference 33, Figures 1–5](https://www.jstage.jst.go.jp/article/bpb/28/9/28_9_1603/_pdf). The study tests NOR1 and its domains. Its mention of EWS is background. Whether the sarcoma fusion behaves similarly remains unresolved. Keep this separate from the [earlier PPARG direction check](../../2026-12-16-emc-landmarks/arrays/checks.csv). The trial forecasts refer to [perifosine](https://clinicaltrials.gov/study/NCT00401388) and [R1507](https://clinicaltrials.gov/study/NCT00642941). Only the second record here gives an EMC-specific start count in posted flow.

[Passage screening](passages.csv) combines 154 OpenCitations edges with 75 PubMed links. Two edges resolve to a single report via DOI and PMID, leaving 153 unique OpenCitations records. PubMed adds three. Of 156 leads, 69 had accessible text for this screen. A citation alone says nothing about agreement. The 87 without a screened passage remain open for this purpose.

- [Discussion, reference 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC3177793/) repeats 1.7 years and the compatible 21% ten-year disease-free estimate.
- [Introduction, references 1 and 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC12863220/) gives 80% pulmonary involvement without the first-site qualifier. Attribution to a single report is uncertain.
- [The later review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12504171/) correctly assigns 25% for R1 and five of seven for R2 to Drilon in block 85. It attributes 41.6% to another source. Its 17.8 months in block 10 cites [the pazopanib trial](https://pubmed.ncbi.nlm.nih.gov/31331701/), whose abstract does not establish this value. The numerical match to Drilon does not prove direct reuse.

## Verification and remaining work

[Claim checks](checks.csv), [coverage](coverage.csv) and [receipts](sources.json) cover the public author manuscript. No additional supplement appeared in the PMC asset listing, XML or Europe PMC record. No linked correction was identified via PubMed or Crossref. Publisher text and artwork could not be independently accessed. The [journal record](https://doi.org/10.1002/cncr.23978) remains the next version check. Many cited studies were available only at abstract level. AI review only. Independent human verification pending.

Run `python -B check.py` from this directory for aggregate replay. Exact tests sum tables with the same margins and probability no greater than the observed table. Percentages use nearest whole percent with halves rounded up. Median crossing coordinates in original image pixels from upper left are approximately (284,187), (218,623) and (370,337), using 29.4 pixels per year from x=79 in Figure 2 and 44 per month from x=140 in Figure 3. These are reading checks, without reconstructing censored observations.

With the archived public downloads, run `python -B check.py /workspace/scratch/emc-1217-0626/drilon/raw` using lxml, Pillow and pdftotext to verify hashes, source text, tables, figures, registries and passage selection. The indexes column numbers OpenCitations edges from zero. Passage blocks start at one in document order, using the selectors in check.py. E marks an explicit link in the block, R a possible numeric range and S a signal elsewhere. The screen tests selected numbers and phrases. It can miss paraphrases or a citation in an adjacent block.

**Next independent check.** Compare the final journal version’s Table 3 footnote and documented size counts. Then establish whether the two survival estimates from metastatic diagnosis use the same people and dates. Keep both uncertainties visible until that evidence is available.
