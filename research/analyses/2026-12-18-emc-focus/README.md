---
id: DOC-EMC-FOCUS-20261218
title: Metastasis counts, survival dates and drug attribution in EMC
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Reconcile patient outcomes, denominator choices and the clinical evidence behind reported treatment effects.
scope: Packet 31 under the tier amendment. Existing priority records and two regulatory sources, through the original cutoff.
audience: [external reviewers, maintainers]
---

# Which events were counted?

In the [Korean 17-patient series](korea/README.md), both abstracts give 15 distant metastases. The body and [Table 2](https://jkoa.org/ArticleImage/0043JKOA/jkoa-57-300-i002-l.jpg) support 12 patients with a metastasis recorded. The patient table also explains how a count of 15 can arise, though the reason for the abstract wording is unknown.

| Patient-level calculation | Count | Why the distinction matters |
|---|---:|---|
| Metastasis listed at diagnosis | 6 | Already present at baseline |
| Additional patients with metastasis listed later | 6 | One inguinal-only entry requires site adjudication |
| Lung specifically listed at any time | 11 | Includes all six baseline cases |
| Local recurrence alone | 3 | Cases 10–12 add to the combined endpoint only |
| Any local recurrence or metastasis | 15 | 12 local plus 12 metastatic minus nine with both |
| Neither recorded | 2 | Follow-up varies |

Keep the printed tumor measurements and the table counts visible beside any proposed correction. Referral after recurrence, variable observation and the site ambiguity preclude treating the fraction as prospective postoperative risk. Table 2 records disease deaths with follow-up of 7 and 56 months. [Figure 1](https://jkoa.org/ArticleImage/0043JKOA/jkoa-57-300-g001-l.jpg) first falls near month 39. The published five-year point agrees with the graph. No replacement estimate is defensible without reconciling dates and censoring.

## Corrections and limits for clinical readers

| Source and claim | Supported reading | Remaining question |
|---|---|---|
| [US and European safety reviews](lung/README.md) and a case in a broad trial | The US narrative identifies EMC and permanent discontinuation. The case gives 18% shrinkage with stable disease. | Link the 3 mg/kg group to the case before interpreting the two zeros for discontinuation and fatal outcome. Neither causality nor an EMC risk estimate follows. |
| [KIT case histories](kit/README.md) | The original deletion case had a reported sunitinib response. Imatinib was the drug never received. A different patient on imatinib had stable disease. | No duration for the deletion case and no proven predictive value. A drug-name discrepancy remains distinct from the later wording change. |
| [Foot case and two preoperative reports](response/README.md) | Some systemic series documented responses. One foot paper uses studies of mesenchymal chondrosarcoma for EMC. Complete pathological response in the chest wall followed three modalities. | No isolated hyperthermia effect, proof of distant protection by radiation or chemotherapy effect from the foot case. |
| [Nodal spread and surgery](surgery/README.md) | Three of 30 had nodal disease at presentation and three developed it later. In a different cohort a ten-month shift reproduces survival summaries. | No staging benefit established. The time shift is a test of the mismatch, with no independent support for changing dates. |
| [Japanese cases](ortho/README.md) | Both languages describe one ankle amputation but disagree on side. | Check original side markers. Preserve the three-month observation. |
| [Fusion and prognosis](fusion/README.md) | The Japanese item describes a metastasis in the fifth year. Comparative vital status counts cannot establish a significant five-year difference. | Obtain the time-to-event analysis and separate diagnostic expression from prediction of drug response. |

## Review record

[Protocol](../2026-12-16-emc-systematic/protocol.md) and [previous handoff](../2026-12-18-emc-attribution/README.md). No changes to the 15 December 2026 cutoff, ranking or definition of eligibility. We revisited 24 existing priority records. Two had no usable results. The [two new sources](additions/discovery.csv) could resolve a fatal event, a treatment stop and competing safety denominators. Both titles omitted histology. Two independent strong AI readers differed on both report type and materiality. Both assessments were retained and routed. The original US narrative established eligibility. The European assessment remains contextual with a targeted check and pending eligibility. No broad discovery, exclusion, alias change or human verification.

Five additional full AI audits cover two preprints, two meeting abstracts and the current trial registration. Two were partial and three pending. The abstract and registration decisions cover only those public versions. One Japanese item and the fusion case moved from Tier 2 to Tier 1 for documented metastasis. One of these also reached full coverage. The other Tier 2 diagnostic series remains partial. Of 402 outstanding priority records, 397 remain open plus one new US assessment. The 398 comprise 283 pending, 108 partial and seven inaccessible. The related [tracker](../../emc-review-progress/README.md) includes the current workbook.

- [Evidence](evidence.csv) has 216 checks on 24 records. [Transitions](transitions.csv) also include both access gaps. Keep 89 compatible, 55 conditional, 43 unresolved and 29 printed discrepancies separate. One discrepancy concerns a pulmonary mimic outside the clinical tally. The 28 clinical rows represent 26 groups. Five already counted on related versions. Two previously downstream-only comparisons now have direct secondary evidence in the preprints. Nineteen are newly documented groups. All ten newly flagged records have new comparisons. Nine became eligible this run. No prior eligibility decision alone generated a flag.
- The [baseline](baseline.csv) and checkpoint trackers give 202 to 212 flagged records, 181 to 183 fully audited among them. Active groups move from 508 to 529, split 467 with a full audit and 62 partial only. No reversal or public correction established. A flag is a prompt for verification. Do not treat these counts as prevalence or as proven errors.
- [Paired decisions](screen/decisions.csv), [independent challenges](challenge.csv) and [review questions](priorities.csv) preserve competing readings. Independent strong AI reviews covered all 139 routed tasks plus 51 risk checks, including all 26 report scopes, all unresolved, conditional and conflicting rows, and a sample of clean checks. Nine supplementary readings matched claims at shared locators. The trial precaution remains active. No routing loss identified. Source access and independent human verification remain limitations.
- [Pilot log](run.csv) records the interval through challenge, excluding release checks. Net completions across five runs including this one were 13, 5, 11, 6 and 5, averaging 8.0 against 27.2 before the pilot. Two preprints, multilingual patient tables, two registration and safety questions and publication linkage differ from earlier batches. No measured usage per audit or cost data. No savings inference. The initial build rejected missing identifiers on eleven nonconflict rows. Stable check IDs resolved that validation issue. Split XML tags were normalized for the fusion spelling test.

## Reproduce and continue

Run `python -B replay.py` here for offline checks, or append the run cache directory to verify public receipts and ranked inputs. `python -B workbook.py review.xlsx` builds and rereads the comparison workbook. Each section links the public originals and supplies its own coverage, retrieval receipts, checks and limitations. No clinical source files are bundled.

Next prioritize other open Tier 1 and Tier 2 reports, especially obtaining the escalation article's exact case-citation passage and disposition coding if a new route opens. For the Korean cohort seek an annotated print table and dated risk sets. Avoid repeating failed routes. At synthesis rerun the multilingual search, reconcile the deferred Japanese bibliography in [orthopedics](ortho/README.md), the [citing lead](response/README.md) and the [pelvic and ovarian links](kit/README.md), then update rankings and check for public corrections. Keep later reports separate.
