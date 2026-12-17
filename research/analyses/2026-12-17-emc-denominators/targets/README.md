---
id: DOC-EMC-DENOMINATORS-TARGETS-20261217
title: What do the EMC figure labels and table notes establish?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Verify treatment assignments, response displays, biomarkers and disease labels in mixed reports.
scope: Eight reports selected for EMC mentions in tables, notes or figure keys.
audience: [external reviewers, maintainers]
---

# What do the EMC figure labels and table notes establish?

**AI audit. Human review Pending.** Two studies display individual target changes. One has competing labels. The other has a correction to a biomarker table. Keep measured changes separate from overall response and time to progression.

## RO4929097 with or without vismodegib

The [trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC9187109/) reports 76 treated. [Supplementary Table 1](https://doi.org/10.1158/1078-0432.22487940.v1) explicitly covers randomized phase II only. Its columns sum to 34 and 33 and identify one extraskeletal myxoid chondrosarcoma (EMC) per arm. The combination arm separately includes three generic and one clear cell chondrosarcoma.

| Display | Reading | What remains open |
|---|---|---|
| Figure 5A, middle pair | EMC, stable disease, 51 weeks on study. The on-treatment NOXA band is darker. | Results assign this analysis to phase Ib. Preserve this as an apparent additional course. Time on study does not measure duration of stable disease. |
| Figure 3A and Figure 5C, third pair | Monotherapy EMC, about +5% target change and 18 weeks in both displays. | The trial reported no randomized complete or partial responses. No individual overall response follows from the small change. |
| Figure 3B, EMC between epithelioid sarcoma and osteosarcoma | Six weeks with a black bar ending near +26%. | Figure 5D, fourth pair, prints −1% and 18 weeks for combination EMC. The second generic chondrosarcoma row near the top of Figure 3B would fit that annotation. |

The [radiographic image](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c5e3/9187109/8797cb831f20/nihms-1813171-f0003.jpg) aligns the zero line with black changes and yellow treatment durations. The [biopsy image](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c5e3/9187109/f5be1f166ecf/nihms-1813171-f0005.jpg) labels time on study. Different clocks might explain duration alone. They leave the opposite changes unresolved. Figure 5B also reverses the arm labels for clear cell sarcoma and chordoma relative to its legend and Results. These are other diagnoses. Do not silently swap any labels.

The [registry](https://clinicaltrials.gov/study/NCT01154452?tab=results) explains the phase Ib difference between ten starts and nine treated through one untreated entry. The phase II difference remains open. Table 1 has three plus eight among nine phase Ib patients. Supplementary Table 2 calls seven nausea cases 21% in phase Ib. That percentage fits 33. Seven of nine would be 77.8%. Study eligibility, safety and dose timing questions appear in [checks](checks.csv).

## Trastuzumab deruxtecan

The [study](https://pmc.ncbi.nlm.nih.gov/articles/PMC8292921/) Table 1 note a names one EMC among 22 Other cancers. [Figure 3C](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/affd/8292921/111614dccfbf/nihms-1723894-f0003.jpg) maps the first bar and upper rising trajectory to Ex. The central labels read IHC 1+ and ISH negative. The best change appears close to +10%, with later growth above +20%. These are approximate visual readings. The image does not determine local eligibility testing, individual confirmed response, toxicity or an event date. Table 3 has six central and nine investigator-confirmed responses in Other. The [registry](https://clinicaltrials.gov/study/NCT02564900?tab=results) reports 23 in its Other response analysis despite 22 expansion starts.

The [published correction](https://pubmed.ncbi.nlm.nih.gov/32611736/) concerns Table 1 central IHC. The [indexed excerpt](https://api.openalex.org/works/https://doi.org/10.1158/2159-8290.cd-20-0703) identifies a labeling and count problem. Archived score rows account for 54 of 60. Residual counts are arithmetic checks only. Publisher access failed and the excerpt ends before the full change. Keep partial until the replacement table and effect on the figure interpretation can be verified.

## Other disease boundaries

* [Pazopanib exposure](https://pubmed.ncbi.nlm.nih.gov/35745797/) Table 1 note names EMC. Subtype rows add to 88 in 95. Figure 3 starts with 92 at risk and uses strict inequalities. Exact membership and exposure remain unknown. The clinical findings apply to pooled STS.
* [Pediatric review](https://pubmed.ncbi.nlm.nih.gov/34944614/) Table 3, NCT03277924, reports a partial response in emCS. [Original STS results](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/) Table 1 and Figures 1–2 support four enrolled with one named response. Age eligibility for the broader trial cannot establish pediatric EMC treatment. See [earlier denominator checks](../../2026-12-16-emc-tables/response/README.md).
* [Rare histologies](https://pubmed.ncbi.nlm.nih.gov/34824604/) Table 4 reference 38 cites the [original trial](https://pubmed.ncbi.nlm.nih.gov/31331701/). Four responses among 22 evaluable explain 18% even though 26 started treatment. No local EMC appears among the 33 in Table 3. Keep the two-year landmark conditional on the [prior appendix reconstruction](../../2026-12-13-emc-pazopanib-stability/overall/README.md).
* [Profiling study](https://pubmed.ncbi.nlm.nih.gov/34572886/) Table 1 includes two EMC among 69 mesenchymal samples. The pooled biomarker relationships do not identify those cases. Retain as pathology context without inferring treatment benefit.
* [REGOSARC biomarker analysis](https://pubmed.ncbi.nlm.nih.gov/33322802/) Table 1 note lists eligible histologies only. Supplementary Table S1 pools 34 Other cases. Proposed exclusion from clinical EMC evidence for this report alone.
* [Alliance](https://pubmed.ncbi.nlm.nih.gov/29370992/) Table 1 notes b–c identify one EMC in each assignment. Figure 1 shows a cancellation in the single arm and an ineligible treated participant in the dual arm. Primary responses use 38 per arm. The [registry](https://clinicaltrials.gov/study/NCT02500797?tab=results) initial groups remain separate from expansion. No responder list names EMC. Monotherapy diagnoses differ between abstract and Results. Keep partial because the two linked attachments remain inaccessible.

## Replay and next review

[Coverage](coverage.csv) follows all eight reports and identifies unresolved material. JATS originals, figures, supplementary files, registry snapshots, linked study comparisons and notice searches are indexed in [sources](sources.json). Crossref and PubMed searches cannot exclude other changes. Some attachment requests returned HTML. AACR Figshare supplied the two oncology trial supplement sets. No patient-level joins across studies or claims of independently reviewed scans were made.

Run `python -B check.py` here for tables and calculations. Append the private raw directory path to verify hashes, XML, DOCX, registry, trial allocations and correction links. PDF and figure readings are manual with hash checks. Prioritize an independent reading of Figures 3B and 5D and the corrected HER2 table. Obtain the Alliance appendix before closing that report.
