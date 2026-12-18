---
id: DOC-EMC-ANTIGENS-20261218
title: EMC treatment, surgery, diagnostic evidence and citation checks
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Identify which outcomes can be attributed to people with EMC and test the claims against their sources.
scope: Dated systematic review packet 24 under amendment 3, including work begun before tier assignment.
audience: [external reviewers, maintainers]
---

# What the published observations support

**One patient with extraskeletal myxoid chondrosarcoma (EMC) had a marked response in tissue removed after radiation. Another study recorded 696 days of stable disease on drug therapy.** These observations answer different questions. Neither establishes a cure, a benefit over observation or a response in lung metastases.

[Human verification questions](priorities.csv) · [All comparisons](evidence.csv) · [Record changes](transitions.csv) · [Tracker](../../emc-review-progress/README.md) · [Next steps](handoff.txt)

## Why the distinctions matter

| Finding | Supported reading | Remaining question |
|---|---|---|
| [UC Davis, Tables I–II and Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4153787/) | The authors classified one of two EMC tumors as a complete pathological response. This 7 cm upper extremity tumor was one of three responders among 30 sarcomas after radiation alone before surgery. | Methods require more than 95% dead tumor tissue. Other sections include exactly 95%. The individual measurement is unavailable. We cannot tell whether the wording changed any classification. No individual long-term outcome can be read from the pooled curve. |
| [Munich, §3.1 and Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC12897786/) | Local recurrence was reported 188 months after surgery with clear margins, over 15 years later. This is a single event. | The amputation time origin is inferred. The separate revision date and the rate of such late events in EMC are unknown. |
| [Idasanutlin, Clinical activity, S1 and Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC8541972/) | Stable disease lasted 696 days in the reported EMC case. In the whole trial the fatal adverse event row prints 20.0% for two of 99, which gives **2.0%**. Five other deaths were attributed to progression. | Only one of the two events was considered possibly related. No individual EMC toxicity or expected benefit can be assigned. Duration to last dose differs from duration of stability. |
| [AMXT 1501 and DFMO, abstract and Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC12451337/) | Among 56 patients there was one grade 4 and there were 15 grade 5 outcomes across causes. Zero at those grades applies to treatment-related events. The abstract needs that qualification. | The EMC patient's outcome and individual causation cannot be inferred from the pooled table. |
| [TNT, Figure 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC10206273/) | The labeled EMC bar indicates about a 4% decrease in the sum of target diameters at week six. | New lesions or progression elsewhere remain possible. The figure cannot establish overall stable disease, partial response or the site of change. |
| [Trabectedin citation, refs 8–9](https://pmc.ncbi.nlm.nih.gov/articles/PMC7453529/) and [Morioka, Tables 1–2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4946242/) | The citing account calls a randomized comparison single-arm. Both EMC patients received trabectedin and had stable disease. All three supportive-care controls and the only partial responder had mesenchymal chondrosarcoma. | The mixed medians reproduce with censoring. There is no untreated EMC comparison. Keep reused trial participants linked across papers. |

The [surgery audit](resect18/README.md) and [perioperative comparisons](perisurg/README.md) detail denominators, censoring and timing. For example, [the Bordeaux series](https://pmc.ncbi.nlm.nih.gov/articles/PMC13255587/) describes 86 disease deaths among 219 patients. Its tables allocate 60 to this cancer, 19 to other causes and seven to unknown causes. Even assigning all seven to this cancer gives 67. This is a mixed-cohort discrepancy.

The [early trials](phaseone/README.md) separate stable disease on spartalizumab and anlotinib from approximate time on therapy. The [combination trials](therapy18/README.md) address reclassification and pooling. [Axi-STS Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC10628187/) reverses the response threshold labels compared with the protocol. There is no evidence of reversed analysis coding or an attributable EMC outcome. The [case and safety review](casecourses/README.md) keeps chemotherapy administration uncertain where a pulmonary recurrence report also calls it planned. The [secondary comparisons](claims18/README.md) preserve accurate descriptions alongside discrepancies.

## Diagnostic and citation evidence

[Endo, Table 1](https://www.nature.com/articles/modpathol2014155/tables/1) lists zero qualifying positives in five EMC specimens. NY-ESO-1 positivity required moderate or strong staining in more than half of tumor cells. A [review citing Endo as reference 55](https://pmc.ncbi.nlm.nih.gov/articles/PMC8155983/) associates EMC with positivity. This revisits the earlier antigen issue. Cutoffs, samples and disease identity matter. These data cannot determine trial eligibility for an individual. See [staining](antigen/README.md), [diagnosis and molecular findings](lineages/README.md) and [assay and figure checks](specimens18/README.md).

We inspected [198 citation links](passages/edges.csv) returned by Europe PMC for [Endo](https://pubmed.ncbi.nlm.nih.gov/25412843/), [the review](https://pubmed.ncbi.nlm.nih.gov/34069269/) and [Gounder](https://pubmed.ncbi.nlm.nih.gov/35110418/). XML was available for 42, 53 and 36 links respectively. Of 131 available, 127 had a direct reference link. Four needed indirect or unresolved matching. In the 53 available for the review, including 52 direct links, we found no clear repetition of this specific positive-staining assertion. Seventeen additional links to the review lacked XML. Across the three searches 67 links lacked XML, including five preprint records. Citation alone cannot establish transmission. The [discovery register](additions/discovery.csv) retains versions and repeated hits.

### Trial links and eligibility

- [Review B72](https://pmc.ncbi.nlm.nih.gov/articles/PMC10247984/) links a sarcoma comparison to [NCT00833417](https://clinicaltrials.gov/study/NCT00833417), a basal cell carcinoma study. [The cited sarcoma trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC9187109/) identifies [NCT01154452](https://clinicaltrials.gov/study/NCT01154452). Its condition list includes adult EMC. Its pooled results cannot establish individual EMC benefit. The review passage does not repeat a specific EMC tumor measurement.
- [Trial overview, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC5362672/) gives a placebo comparator for SARC021. The narrative, [study](https://pmc.ncbi.nlm.nih.gov/articles/PMC7771354/) and [registry](https://clinicaltrials.gov/study/NCT01440088) support open-label doxorubicin alone as control. [GeDDiS](https://pmc.ncbi.nlm.nih.gov/articles/PMC5622179/) formally excluded EMC, yet central review identified an EMC case in the gemcitabine and docetaxel arm. Both ineligible participants received treatment and were analyzed. An individual docetaxel dose and outcome remain unknown. Further versions and trial comparisons remain open in [the six checks](registry18/checks.csv) and [coverage](registry18/coverage.csv).

## Review accounting

[Protocol and amendments](../2026-12-16-emc-systematic/protocol.md) · [Integration plan](plan.txt) · [Report crosswalk](reports.csv) · [Independent AI challenges](challenge.csv) · [Pilot log](run.csv)

Work started before the December 18 tier change. Final assignments use amendment 3 and the December 15, 2026 cutoff. Later work and unresolved dates stay separate from synthesis. The selected comparisons cannot estimate the literature's error rate.

- The citation searches, a [90-hit Europe PMC combination search](courses18/sources.json) and linked leads produced 324 occurrences. We linked 54 to tracked records, attached five aliases and added 265 candidates. The [paired reads](screen/votes.csv) and [independent assessment](screen/decisions.csv) cover all new ranks in the [roster](screen/roster.csv). Five lack abstracts. Uncertainty on either reading remains open for source review. The new items did not establish another EMC-focused title for the citation ranking. Preserve the ranking snapshot and review ambiguous mixed papers individually.
- Across 85 disposition reviews, 46 full audits closed, 29 remain partial and ten are excluded with reasons. Six completions were previously partial. All full reviews have section and result inventories in their linked coverage files. An unresolved individual measurement can remain after complete examination of a report. Missing applicable source material keeps a review open. The 342 comparisons on 77 records comprise 140 compatible, 87 conditional, 47 unresolved and 68 conflicting as printed.
- Seven conflicts meet the eligible primary or secondary record rule, one per newly flagged record. Five are in full audits and two in partial audits. The other 61 concern mixed context. Five older problem groups on a single radiation report moved from partial-only to full coverage. The TCF12 spelling issue reuses an earlier conditional root now supported by a printed discrepancy in another source. Copying is unproven. No new public correction was verified. Independent human review is pending throughout.
- Strong readers performed paired screening, disjoint audits and independent challenges. Lower-cost screening stayed suspended. The router selected 132 screens, 216 checks including 14 compatible controls, and 15 report decisions including all exclusions and five sampled completions. The ledger marks those 363 tasks and includes other independent readings, including every remaining screen. Eleven material and two type disagreements were referred for verification. The TNT title resolves the registry link. The schedule discrepancy remains. We moved the 33 versus 34 ultra-rare subtype breakdown to mixed context because the EMC entry is explicit. A possible frameshift from a small deletion stays conditional. These revisions affect interpretation or grouping. No shortcut was used to exclude a record.

## Reproduce

Run `python -B replay.py` in this directory to verify the dated tables, section checks, arithmetic, challenges and transitions. Use `python -B replay.py PATH_TO_CACHE` with the original archives for source hash and extraction tests. Python, Pillow, openpyxl and Poppler tools are needed for the full replay. Place each receipt key under `PATH_TO_CACHE/section/raw/`. The four treatment sections use [courses18](courses18/sources.json), with additional receipts in [additions](additions/sources.json), [passages](passages/sources.json), [geddis](geddis/sources.json) and [registry18](registry18/sources.json). Interpretations of images and unlinked subjects require inspection of the originals. A successful replay establishes the encoded checks only.

Use `python -B workbook.py OUTPUT.xlsx` with XlsxWriter and openpyxl to build and verify a separate review workbook for this packet. The first sheet lists the seven newly flagged records. The human review log is blank. The cumulative tracker is maintained separately.
