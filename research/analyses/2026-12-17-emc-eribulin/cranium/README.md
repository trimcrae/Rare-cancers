---
id: DOC-EMC-ERIBULIN-CRANIUM-20261217
title: Which radiation comparisons support the intracranial EMC review?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Reconcile a case review with its clinical sources, diagnostic evidence and archive links.
scope: One 2022 case review, a linked passage in a 2020 review and a 2021 repository correction.
audience: [external reviewers, maintainers]
---

# Which radiation comparisons support the intracranial EMC review?

[Zhu et al.](https://doi.org/10.12998/wjcc.v10.i13.4301) describe recovery after surgery and radiation for a tumor diagnosed as extraskeletal myxoid chondrosarcoma (EMC). The patient had no reported recurrence at one year. The source cannot tell us whether radiation made the difference. The earlier [intracranial audit](../../2026-12-16-emc-diagnosis/cranial/README.md) shows why the printed comparison of postoperative radiation and surgery alone remains unreliable. This extension checks the other clinical evidence used to support it.

## Two passages, one comparison

[Zhu, p 4309, ref 55](https://pmc-oa-opendata.s3.amazonaws.com/PMC9131214.1/PMC9131214.1.pdf#page=9) describes better local control with radiation in a study of 87 patients. [The 2020 review, section 3, ref 52](https://doi.org/10.3390/cancers12092703) also describes a favorable trend and acknowledges limited data. Both cite [Drilon et al.](https://doi.org/10.1002/cncr.23978). The abstract says 87, but Methods and Results have 86 evaluable, 76 initially localized and **73 treated with curative intent**. The 30% and 70% treatment shares in the 2020 review fit those 73.

| Drilon Table 2, local recurrence | Recurrences | Observed fraction |
|---|---:|---:|
| Surgery alone | 18/51 | 35.3% |
| Surgery and radiation | 9/22 | 40.9% |

**Suggested wording.** In this cohort the published counts show no lower local recurrence proportion with combined treatment. The observed proportion was 5.6 percentage points higher. The two-sided Fisher test gives P = 0.792. Patients could have received radiation before, during or after surgery. Differences in patient selection and follow-up prevent a causal conclusion about benefit or harm.

Could the authors have meant control over time? Drilon reports a pooled survival curve for local recurrence in Figure 2A. Table 2 gives pooled estimates at five and ten years. Neither that table nor the prognostic comparisons in Table 3 supply a radiation-specific time analysis. A differently adjusted or time-specific comparison might change direction. We cannot recover it here.

[Bishop et al.](https://doi.org/10.1097/COC.0000000000000590) **do** report higher estimated ten-year control with combination therapy, 100% versus 63%, in a separate 41-patient series. Of 33 receiving both, 23 had radiation before surgery and ten after. The one combined-treatment relapse occurred at 143 months. Bishop's Discussion also compares Drilon's pooled 37% crude recurrence to the 37% ten-year estimate in Bishop's surgery-only group. Equal numbers can describe different populations and endpoints. [The 156 assessable SEER cases](https://pubmed.ncbi.nlm.nih.gov/27819877/) concern cancer-specific survival. These findings cannot establish a postoperative effect on intracranial recurrence.

The two review passages share one source comparison. Similar wording does not establish who relied on whom. Preserve the separate [prior checks](../../2026-12-16-emc-combination/courses/checks.csv) of Drilon's denominator and recurrence counts. The distinct claim about **distant** spread is outside this local comparison.

## Two statements worth fixing before reuse

* **Radiation criteria.** Zhu p 4309 attributes a rule based on any one of depth, size over 5 cm or high grade to soft tissue sarcoma guidance. [ESMO 2018 p iv53](https://helda.helsinki.fi/server/api/core/bitstreams/7d46d556-a6da-4387-ba85-1e38dd5fb1f5/content#page=4) combines these features for the standard indication, discusses exceptions and addresses other selected patients. [SEOM, Surgery and radiotherapy](https://doi.org/10.1007/s12094-020-02534-0) says incomplete combinations call for discussion. Both allow different timings. Neither supports automatic postoperative treatment for any one feature. The [ESMO correction](https://doi.org/10.1093/annonc/mdy321) concerns authorship.
* **Drug classes.** Zhu p 4309 groups three examples under anthracyclines. [Doxorubicin](https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/name/doxorubicin/description/JSON) belongs to that class. [Ifosfamide](https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/name/ifosfamide/description/JSON) is an alkylating agent and [gemcitabine](https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/name/gemcitabine/description/JSON) an antimetabolite. SEOM discusses ifosfamide in combination and gemcitabine among later options. The original sentence may have meant a broader list of agents. These historical general guidelines cannot determine care for an individual with intracranial disease.

## Who was counted?

The [two tables on pp 4305–4306](https://pmc-oa-opendata.s3.amazonaws.com/PMC9131214.1/PMC9131214.1.pdf#page=5) list 15 earlier profiles plus Zhu's case. Two other distinct reports already appeared online before submission on 29 December 2021. [Selvaraj](https://pubmed.ncbi.nlm.nih.gov/34567242/) described a 27-year-old man with a right lateral ventricular tumor and no recurrence reported at 29 months. [Hong](https://pubmed.ncbi.nlm.nih.gov/34725988/) described a 36-year-old man with a fourth ventricular tumor and a three-month scan. Their ages, clinical courses and reported sites distinguish them from the earlier ventricular profiles and each other. Neither appears in the tables. Say “15 selected previous cases”. The review gives no replicable search cutoff. Criteria or diagnostic uncertainty could explain some omissions. Do not infer an exact worldwide total, add the entire earlier review tables or recompute a treatment effect by appending these cases.

Zhu p 4308 attributes a confirmed EWSR1–NR4A3 fusion to [Cummings, ref 13](https://pubmed.ncbi.nlm.nih.gov/15581026/). The available abstract documents only disruption at the EWS locus. An [independent series of three mimics](https://pubmed.ncbi.nlm.nih.gov/29924341/) illustrates why this matters. One had an EWSR1–CREB1 fusion. None had an NR4A3 rearrangement. These results do not reclassify any specific case in Zhu. Verify the original assay and any later testing before counting a confirmed partner. The index patient declined molecular testing.

For the full AI reading, [case links and imaging](pairs.csv) preserve the printed row order even where attribution is contested. [Source map](references.csv) gives the strongest version examined for each of the 65 references. The audit covers all sections, Figures 1–3, Tables 1–2 and the available linked evidence. The primary case and literature review are a single report. Four of the 15 earlier case papers were available in full here. Others were checked at abstract or index level. Unsettled details include Dulou's radiation sequence, the test behind the fusion attribution and stain-specific denominators. The [coverage map](coverage.csv) and [comparison ledger](checks.csv) supplement the earlier intracranial checks. The 2020 review still needs a full audit.

## Corrections, citations and reproducibility

The separate [Brenca correction, p 606](https://pmc.ncbi.nlm.nih.gov/articles/PMC8451045/) concerns ref 63. It replaces a defunct data link with an archive for raw reads. [ENA project metadata](https://www.ebi.ac.uk/ena/browser/api/xml/PRJNA692081) links back to [the original report](https://doi.org/10.1002/path.5284). The run listing has 23 distinct run and sample accessions. The original abstract describes 12 EMC specimens, and the study also includes models. No 23-person cohort, processed-data restoration or exact sample mapping follows from the archive count. This completes the notice reading and extends the same issue as notices-04. The [ref 19 notice](https://pubmed.ncbi.nlm.nih.gov/29390404/) changes author information. The [ref 60 notice](https://pubmed.ncbi.nlm.nih.gov/31579002/) remains unresolved in scope.

PubMed relations and Crossref update searches showed no linked correction for Zhu, Drilon or the 2020 review. That cannot exclude other changes. A Europe PMC citing query failed. OpenAlex, PubMed and the archived Semantic Scholar lookup identify four distinct citing records. See [passage dispositions](passages.csv), including the [Russian PDF p 106, ref 19](https://radiag.bmoc-spb.ru/jour/article/download/1173/720#page=5) and an inaccessible passage. No assumption of endorsement from citation.

Run `python -B check.py` for offline counts and tests. Add the raw directory as an argument to compare archived XML, PDFs and metadata using Poppler and the 69 successful [receipts](sources.json). Raw copies stay outside the repository. The [plan](plan.txt) records the extensions. The public comparison is suitable for independent checking. Human verification is pending. Have a second reader transcribe treatment columns and time horizons blind to these results, then obtain Cummings and Dulou in full. No evidence here justifies a clinical recommendation or estimates how often errors occur.
