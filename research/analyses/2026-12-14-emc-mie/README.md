---
id: DOC-EMC-MIE-EVIDENCE
title: Lung spread in EMC and what survival after ablation means
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Evaluate lung-specific evidence and reporting discrepancies before using the studies in a clinical review.
scope: Public Mie and related reports, targeted Japanese retrieval and an alternative explanation for apparent shrinkage.
audience: [external reviewers, maintainers]
---

# What did the Japanese reports add about lung spread in EMC?

**An additional lung history.** A [2026 joint replacement report, case 1](https://www.jstage.jst.go.jp/article/nishiseisai/75/1/75_1/_pdf/-char/ja/#page=3) describes a person with extraskeletal myxoid chondrosarcoma (EMC) alive with disease **at least 1,417 days, about 3.9 years, after lung metastasis was first reported**. The authors first report lung spread on day 285 after surgery and later describe multiple lung metastases. Day 1,702 is the last reported status. The [Japanese abstract](https://cir.nii.ac.jp/crid/1390589441457878912) names EMC but leaves out this course. This is follow-up in one person. We cannot call the disease stable, date the transition to multiple lesions or tell how treatment affected survival.

Radiation in this case addressed a painful local recurrence near the knee. The chemotherapy described in the adjacent column concerns a second person with a different sarcoma. [Full-page and search checks](variants/README.md) also identified an older abstract that mentions multiple lung metastases “50 months later.” It does not specify how long the person lived after that point.

## What can we learn from three people who received lung ablation?

**In a separate 2011 study, three were reported alive. At most one could have been listed as free of detectable disease at the table's follow-up**, assuming those three came from the four people with lung spread in the same study. The investigators used radiofrequency ablation (RFA), which heats individual tumors. A treated lung tumor might be controlled even when disease persists elsewhere. The accessible report supplies no scan pair establishing how the treated tumors changed.

### What the table actually allows

The [2011 Japanese summary](https://doi.org/10.15106/J00764.2011288556) reports all three alive. The [first printed page, Table 1](https://webview.isho.jp/cover/first?img=J00764.2011288556.png), identifies 11 people with extraskeletal myxoid chondrosarcoma (EMC). Four had lung metastases. The table omits who had RFA.

| Recorded outcome among the four | Count | Possible count in any three |
|---|---:|---:|
| No evidence of disease | 1 | 0–1 |
| Alive with disease | 2 | 1–2 |
| Died of disease | 1 | 0–1 |
| Spread outside the lungs also listed, at any point | 3 | 2–3 |

The last row overlaps the others. The [calculation](check/check.py) takes all four possible groups of three from the [transcribed table](check/status.csv). It needs no assumptions about which people were treated beyond membership in those four. At least two had spread elsewhere recorded at some time. That could have happened before or after treatment.

**If the table and summary refer to the same follow-up**, the three survivors exhaust the treated group. One had no evidence of disease and two were alive with disease. This stronger inference is conditional. The summary assigns 13 outcomes to 11 people, giving three with no evidence of disease where the table has one. The group of four continuously disease-free people is a separate category in both sources. Do not report a clearance rate, compare the survivors to the remaining person or infer whether RFA prolonged life.

## Two distinct checks for a paper

1. **A survival estimate that needs its method.** The [earlier check](../2026-12-14-emc-lung-growth/east/README.md) depended on the printed follow-up times. A [stronger test](check/README.md) uses only the group size. With at most 11 people entering together, no ordinary unweighted Kaplan–Meier calculation gives the summary's **82.1% five-year survival** after rounding. The closest possible estimates on either side are 81.82% and 83.33%. This figure describes the whole series. [Two alternative calculations](alternate/README.md) also miss it. A synthetic example shows how interpolation could give it. The method is unknown. Do not propose a replacement figure or assign the problem to the article without pp. 514–516.
2. **A reproducible search miss.** On p. 513 the English keywords spell the disease *chondrosarcoma*. The English title footnote spells it *chondrosaroma*. The [CiNii search comparison](jp/README.md) missed this article among 361 records with the standard English query. The variant found it among three. A Japanese query also found it. [Comparing identifiers](variants/README.md) across four Japanese spellings recovered 40 of 73 records absent from the standard query. Eleven of those 40 carry distinct DOIs also absent from that query. These are records. They include duplicates, nonclinical material and other diseases. This exploratory search cannot establish how many eligible studies a systematic review would miss.

## What else changed

- [2017 growth study](double/README.md). The investigators measured tumor growth on two scans before treatment without intervening chemotherapy. Three broad diagnoses omit the word *myxoid*. A [separate study](multi/README.md) actually lists extraskeletal chondrosarcoma and extraskeletal myxoid chondrosarcoma separately. Keep the broad diagnoses unassigned. In the growth study, the abstract lists 40 final outcomes among 48 people. The main text lists 48, and Figure 1 disagrees with the text at both three and five years. At five years the graph is near one third and the text says 16.8%. Neither should be used as an EMC survival rate.
- [Treatment reports](rfa/README.md). Of the 48 participants in the 2017 report, 27 had appeared in the earlier growth series. The 2026 Mie ablation study includes 18 people from an earlier ablation report. The [multicenter study](multi/README.md) also lacks a definitive subtype breakdown. Do not sum their counts. In 2026, 22 of 25 incomplete treatments occurred with rapid progression between planned procedures. Completion groups were strongly selected by what happened after treatment began.
- [Checks on the mixed studies](mixed.md). The local progression comparison by size survives a three-tumor gap in reporting. Missing follow-up beyond those 266 tumors could change its direction. Several patient counts and a prognostic estimate conflict. These issues belong in a separate audit of the mixed studies. They do not establish errors in EMC-specific outcomes.
- [Regression reports](regression/README.md). In one case a scan showed lung lesions getting smaller after pelvic surgery. The previous scan was 31–91 days before the operation. The change could already have begun. The publisher's images from another report lack timing and measurement information. The [airway case rereading](fujita-reading.txt) supports the [previous distinction](../2026-12-14-emc-lung-growth/east/README.md) between improving breathing and shrinking lung tumors overall.

## Decision and handoff

**Keep the clinical corrections and retrieval project active.** The 2026 clinical history is a concrete example of an outcome missed at two steps, the English query and the Japanese abstract. Consider it for an illustrative supplement after independent Japanese review. Keep it outside the original [659-paper comparison](../2026-12-13-emc-clinical-search/README.md). A known positive found by targeted searching cannot validate a general retrieval advantage. No standalone ablation paper, pooled benefit estimate or change to the care of patients is supported.

For the next public-data run, follow the [1987 chemotherapy citation](https://cir.nii.ac.jp/crid/1573105975743576576) forward through papers that quote it, including variants in the volume, page and disease name. [The title and library holdings](regression/README.md) are already verified. A [later citation](../2026-12-13-emc-clinical-search/series/README.md) names cisplatin and doxorubicin. Seek primary confirmation of the regimen, dates, diagnostic basis and measured lung change. If no new text is accessible, move to the unscreened Japanese clinical records and resolve citation duplicates before counting evidence. Do not repeat the same Mie searches until a new source identifies the subtype or provides pp. 514–516. Verify the printed survival method and treatment assignments before suggesting a correction. The [earlier trial interval question](../2026-12-14-emc-lung-growth/precision/README.md) remains open.

## Reproduce

Run `python -B replay.py` with Python 3.12 for the offline calculations. Run `python -B extract.py --online` for the three versioned XML reports, `python -B variants/check.py --fetch` for the search comparison, `python -B variants/verify_report.py` for the original Japanese report and its indexed description (requires Poppler), and `python -B double/check.py --fetch` for the 2017 plot (requires Pillow). Each section links source receipts and further checks. Live records can change. The [public inputs](sources.json) and existing extracts were checked against source versions and rendered pages. The [11-row transcription](check/status.csv) repeats the [earlier table](../2026-12-14-emc-lung-growth/east/clinical.csv) so the arithmetic can be rerun independently.

This [targeted investigation](plan.txt) started on 14 December 2026 around 05:00 UTC from fe3694ae40. One coordinator and six parallel workers used seven available slots, followed by checks of the alternative estimators, retrieval variants, overlapping reports and the airway timeline. Settings were inherited and usage unavailable. The numerical checks and source readings are AI-assisted. Human verification is pending. The search is incomplete, including restricted pages, records without accessible full texts and potential duplicate reports. No manuscript promotion or outreach follows from these checks.
