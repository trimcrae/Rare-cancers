---
id: DOC-EMC-OVERLAP-20261218
title: Which EMC patients had metastases or responded to treatment?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Resolve sample overlap, treatment interpretation and source discrepancies for independent verification.
scope: Packet 28 of the systematic review through amendment 3. Public evidence and AI audit only.
audience: [external reviewers, maintainers]
---

# Which EMC patients had metastases or responded to treatment?

**The Swedish series documents three first metastatic events in nine patients with usable follow-up.** The other four of the 13 patients lack interpretable follow-up. One patient had metastasis at diagnosis, one at month five and one at month 28. Six observations ended without a recorded metastatic event. Two later events in the first patient do not represent two additional people. This selected series supplies neither a population risk estimate nor a pulmonary endpoint.

[Clinical worksheet and released data](swedish/README.md) · [Source comparison table](priorities.csv) · [All comparisons](evidence.csv) · [Independent AI readings](challenge.csv) · [Live tracker](../../emc-review-progress/README.md)

## Treatment and patient linkage

| Source and claim | Supported reading | What remains uncertain and why it matters |
|---|---|---|
| [2018 treatment review](surgery/README.md) describes relative anthracycline insensitivity in EWSR1–NR4A3 disease | A separate [2013 series](https://pmc.ncbi.nlm.nih.gov/articles/PMC3879193/) gives four overall partial responses in Table 2. Three had lung disease and disease elsewhere. If nine of eleven had EWS rearrangements as reported, one to three of those three had both rearrangements. | The 55 possible allocations do not identify patients. Two probes cannot establish the joined transcript. Lung shrinkage and the effect of either drug alone remain unknown. Conflicting treatment prose precludes a regimen-specific count. |
| [Swedish supplement](swedish/README.md) lists another EMC specimen in S2 | Fourteen sample keys among 21 calls, 13 cases in the clinical set. Twelve have retained S3 calls and one more has PCR support in the aggregate. | No verified identity for the extra key. Do not add a fourteenth patient or assign the PCR result by elimination. |
| [Nodal case and French reports](geis/README.md) | A prior nodal case and the Swedish baseline event share several features. Age and site differ. A separate French series reports regression in one of two irradiated cases. | No defensible patient merge. No proof of pulmonary response or RECIST measurement in the sinonasal cases. |
| [Two genomic series](genie/README.md) | One patient labelled EMC among NTRK-positive cases. A separate study shows two diagnostic changes to EMC. The fusion plot is panel C. | Sample numbers cannot supply a patient denominator. Reuse of the same GENIE release could duplicate patients. Neither report establishes treatment benefit. |
| [Moroccan cohort](morocco/README.md) | One compatible EMC diagnosis. The EWSR1 result alone cannot specify the partner. | The time-to-event comparisons pool diagnoses. Failure to detect a difference between groups cannot establish that testing has no survival effect. |

**Separate safety finding.** In the [mixed trial](https://www.nature.com/articles/s41467-022-30874-8), Results add a weight unit for nivolumab. Methods, the protocol and [registry](https://clinicaltrials.gov/study/NCT03282344) specify a flat 360 mg dose. A [later review](https://pmc.ncbi.nlm.nih.gov/articles/PMC9853527/) repeats the Results unit in text and a supplement. This is one reporting issue. No administration error or EMC exposure has been demonstrated. Other mixed-cohort discrepancies, including the Swedish validation code and survival counts, remain separate.

## Three new provisional discrepancy groups

| Source | Comparison | Interpretation to verify |
|---|---|---|
| [Cell model](gapdh/README.md) | Figure 6B panels g–i read EMC. The caption, Methods and Results name C28/I2. | Cite the line as described in the text with the label caveat. A repository describes a cartilage origin. The actual material in the image remains unverified. |
| [AYA review](morocco/README.md) | Two EMC fusion rows say bZIP. Reference annotations and the original fusion reports support a nuclear receptor with zinc fingers and RNA-binding partners. | Check the publisher edition and source chapter before attributing the classification. Both rows share one problem. The earlier TCF12 transposition stays under its existing ID. |
| [Major EMC review](central/README.md) | Figure 3C shows TAF15 at 17q12. Text and table use q11.2 and q11. | Current gene mapping supports the figure. Historical translocation notation could explain the difference. Preserve the older observations. The separate five-year recurrence claim remains unresolved. |

Only the cell-model paper was newly flagged. Both reviews already had other flags. The published figure-key reversal in the sequencing cohort moved from partial-only to full coverage. These are AI comparisons awaiting human review. No new public correction was verified.

## Scope, verification and handoff

Relative to [packet 27](../2026-12-18-emc-eligibility/README.md), five additional published reports received full AI audits, three formerly partial. Nine records gained targeted checks. Twelve candidates were added and none excluded. Three existing assignments changed. The Swedish cohort moved from Tier 3 to 1, the nodal case from 2 to 1 and the cell model from 3 to 2. The citation pool has 495 mapped counts among 558 focused candidates. Counts outside the top 100 remain provisional. The top 100 retain 59 Tier 1 and 41 Tier 2 records.

- [Discovery log](additions/discovery.csv) covers 40 returned or directly matched records, including 28 links. [New records](additions/records.csv) include two versions of one preprint and the journal paper, counted as distinct reports in one study family. [Screening](screen/decisions.csv) had one type disagreement. The mixed sequencing paper reports original results and cites an AYA review. Preserve both roles. No exclusions came from screening. All additions fall before the cutoff. The [source receipts](geis/sources.json) preserve the queries, including the separate availability lookup of 219 existing clinical and research records and one failed joint query superseded by narrower checks.
- [Transitions](transitions.csv) and [run](run.csv) cover 156 comparisons across 27 records. Strong independent AI checks covered all 105 routed tasks plus 32 further checks, including every new screen and every completed report. Rechecking both genomic papers against their earlier rows restored eight existing root links. The pooled sample mismatch remains mixed. A second check of the same figure key is not a new discovery. All five completions cover the available published material. Historical identity links, raw data beyond the public release and human adjudication remain open.
- Run `python -B replay.py` here. Supply a local source-cache root as an optional argument to verify original files and reconstruct the ranked screen. The optional mode requires the matching public file versions and section dependencies. `python -B workbook.py review.xlsx` builds the comparison workbook. The [protocol](../2026-12-16-emc-systematic/protocol.md) and [tracker](../../emc-review-progress/README.md) govern decisions. Five-checkpoint history through this packet averages 18.0 net full audits against 27.2 before the pilot. The case mix changed. Actual per-audit usage is unavailable. Keep lower-cost screening suspended.
- **Next** recover the historical case list for MDB 9736 and the 2003 nodal report if a new route opens. In parallel retrieve CR75 of the major review and test the five-year local recurrence figure against the original time origin, censoring and risk set. Check the Japanese journal version and the Scandinavian registry histology tables before using pooled results. Refresh the multilingual search and citation snapshots at synthesis.
