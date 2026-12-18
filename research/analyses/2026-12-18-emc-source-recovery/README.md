---
id: DOC-EMC-SOURCE-RECOVERY-20261218
title: Which patients contributed to the 86% and 19% comparison?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Trace a clinical risk comparison, check case reports and reconcile two diagnostic cohorts.
scope: Packet 36 under amendment 3. Reports through 15 December 2026. Independent human verification pending.
audience: [external reviewers, maintainers]
---

# Which patients contributed to the 86% and 19% comparison?

**Withhold those percentages when describing an individual patient's risk from extraskeletal myxoid chondrosarcoma (EMC).** In a [series of 34 intermediate or high grade chondrosarcomas](https://pmc.ncbi.nlm.nih.gov/articles/PMC12201117/), Ozaki and colleagues compared metastasis among patients with and without local recurrence. Their accessible abstract gives no EMC subgroup. The [2001 case report](https://neuron.mefst.hr/docs/CMJ/issues/2001/42/2/11259746.pdf) repeats both percentages on page 201. A [later EMC paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC2949372/) repeats them in its discussion with reference 2 pointing to the case report.

The original series reports 11 metastatic cases, including six with both events. If the two recurrence groups cover all patients and the percentages round to the nearest integer, 6/7 and 5/27 fit uniquely. Five of the six paired events were close in time. These reconstructed counts do not show how often recurrence preceded spread or whether recurrence caused it. Count one comparison and two uses downstream. Preserve the actual follow-up in the 2001 case, including death 16 months after incomplete cardiac resection.

## Evidence for independent review

| Published observation | What the public evidence supports | Unknowns and clinical implications |
|---|---|---|
| [Cardiac specimen, pp 200–201](cardiac/README.md) | The text gives 8 × 3 cm and Figure 2 gives 10 × 7 cm. CT gave 8 × 6 cm before surgery. Figure 3 and the text describe nuclear size differently. | Unspecified measurement planes could matter. Seek gross pathology and slides. The two discrepancies do not change the death interval. The [1998 abstract](https://openalex.org/W3126313433) probably describes the same patient. Verify page 65 before counting patients. |
| [Finger lesion, p 489](hand/README.md) | The text names panels A–E. Figure 1 and its legend end at D. A separate S100 panel is called negative despite focal positivity in the prose. | Confirm the missing callout. A negative field may coexist with focal staining elsewhere. Preserve the reported molecular result. Neither this case nor the elbow case establishes recurrence risk. |
| [Finger report, p 490](hand/checks.csv) | Reference 8 concerns ossifying fibromyxoid tumors. Reference 9 supports an observational EMC local control comparison. The cancer-specific survival estimate comes from a separate analysis. | Keep clinical endpoints and potentially overlapping registry years separate. No causal survival effect or treatment sequence inferred. |
| [PRAME workbook](prame/README.md) | Both readers scored the same five EMC tumors negative. The [fixed-panel analysis](fixed/README.md) uses those observations again. Four have recorded ancillary support. | No independent replication. The primary article is still partial. Recheck three disputed binary calls in other diagnoses and verify the main text. |
| [NY-ESO-1, Table 1](stain/README.md) | Twelve EMC comparators were negative. Endo's five remain separate. | The observed panel cannot exclude rarer positivity. Conflicting liposarcoma localization and breakpoint wording do not change the EMC count. |
| [Fixed panel, year sensitivity](fixed/checks.csv) | Four distinct EMC patients contribute to matched comparisons. Omitting 2019 leaves two and changes the score from 0.81111 to 0.43333, as disclosed by the authors. | The reversal illustrates dependence on a small group. No treatment efficacy or safety inference follows. |

The [122 checks](evidence.csv) include 57 compatible findings, 44 conditional readings, 13 unresolved questions and eight conflicts as printed. Three direct discrepancies in two newly flagged clinical reports enter the provisional counts. The other five concern other diagnoses. No existing group entered through a status change, and no public correction is claimed. The [review questions](priorities.csv) preserve contrary explanations. All [72 routed tasks and 22 additional risk checks](challenge.csv) received independent AI review. No human verification is recorded.

## What limited throughput

Before audit, the [whole-queue pass](entry.csv) verified cached receipts for 378 open priority records at 560 distinct URLs. It required no fresh requests. Of 37 records with a PDF or XML candidate, 34 were existing partials. The two pending files comprised a preprint with attachments and a one-page preview. The inaccessible record had a conference program. Two of these 37 ultimately closed.

Further grouped retrieval used NCBI LinkOut for the remaining 187 PubMed identifiers, publisher and volume links, embedded journal files, deposited metadata and PMC identifiers. The [same queue](intake.csv) then had 726 distinct URLs in [733 record and location pairs](routes.csv). Six additional records had PDF or article XML candidates. Three were newly usable clinical reports, two were alternate copies of already checked material with ambiguous histology, and [one was an alternate registration](identity/README.md) of a fully audited article. The [attachment ledger](attachments.csv) includes three preprint files and the recovered PRAME workbook. URL totals concern main routes, separate from metadata, attachments and references.

**Five full audits passed, 20 short of 25.** Five papers had sufficient verified materials for the completion attempts. We had no 32–35 paper reserve and made no numerical forecast before retrieval. All five closed. The main constraint was assembling reviewable sets. For the other 37 file-bearing records, the [access ledger](access.csv) carries forward the specific gap. These include unavailable supplements, missing comparative sources and uncertain diagnosis. Prior carryovers received no new credit.

There were three Tier 1 and two Tier 2 completions, including two previous partials and one previously inaccessible paper. A Tier 2 duplicate left the queue and an existing unassigned conference record entered Tier 1. No additions to the inventory, new exclusions or reopened full audits. The [open priority count](baseline.csv) fell from 378 to 373, including 369 of the original 402. The five logged runs 11–15 closed 5, 6, 1, 8 and 5 priority papers. The mean of 5.0 is below the target. The earlier 27.2 all-tier baseline had a different mix. [Attributable usage and cost](run.csv) are unavailable.

The tracker refresh and tier checks passed. The separate workbook regression test initially expected the previous canonical counts. It now verifies the unchanged 2,930 frozen source IDs and 481 named entries, then compares the actual record sets after the documented alias mappings. The corrected test verifies the advance and print identifiers resolve together.

## Handoff and verification

Run the [pool refresh](../../emc-review-progress/README.md) on current main. Use `python -B compare_pool.py CACHE NEW_CSV` here to verify file hashes and compare against this packet by record. Review new bytes, HTML and new source leads together with the carried gap before assigning any audit. A matching hash can still support a new question. For the next grouped recovery, prioritize the surgical series behind the Michigan recurrence comparison and the missing evidence on systemic therapy lines. Seek the Michigan institutional manuscript or meeting version with the curative-intent denominator. For [the surgical review](https://pmc.ncbi.nlm.nih.gov/articles/PMC6286915/), seek the EORTC report and trial tables for references 67 and 68 through the trial groups. Publisher full and PDF paths returned access errors. Do not repeat them without a new lead.

At synthesis check possible overlap between the two imaging cases in Janaki reference 7 and cases 8 and 9 of reference 2. Verify the contrast-enhanced CT case labels in reference 2 before quoting a fraction. Revisit the earlier posting logged in the fixed-panel section. No unrelated expansion or ranking refresh.

Run `python -B replay.py` for offline checks. Supply the packet scratch directory as an optional argument to verify original receipts and routed assignments. Run `python -B workbook.py /path/to/review.xlsx` to rebuild the reviewer workbook. See the [dated method](plan.txt) and [status changes](transitions.csv). A matching check is evidence about a specific result only. Publication decisions require independent review.
