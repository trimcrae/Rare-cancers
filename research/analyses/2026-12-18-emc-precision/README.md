---
id: DOC-EMC-PRECISION-20261218
title: Checking EMC trial populations, stability and disease identity
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Resolve conflicting clinical interpretations and identify overlooked EMC evidence in mixed reports.
scope: Packet 26 under the systematic review through amendment 3. AI review only.
audience: [external reviewers, maintainers]
---

# Checking EMC trial populations, stability and disease identity

**A treatment review directs readers to the wrong trial population.** Page 9 of [Dey et al.](https://doi.org/10.5603/ocp.114539) describes [NCT04551430](https://clinicaltrials.gov/study/NCT04551430) as EMC-focused. The study excludes translocation-driven sarcomas except alveolar soft part sarcoma. The [original trial abstract](https://doi.org/10.1200/JCO.2023.41.17_suppl.LBA11504) independently supports the distinction. Page 8 correctly identifies [NCT05836571](https://clinicaltrials.gov/study/NCT05836571), which permits EMC among four diagnoses and tests a different comparison. A correction should retain the valid passage and remove the unsupported EMC attribution. Neither eligibility nor response in other sarcomas demonstrates benefit for EMC.

| Source | Best-supported reading | What still needs verification |
|---|---|---|
| [Early pazopanib trial](geis/README.md) | 17 of 20 assessed patients had stable disease by count, or 85%. The abstract prints 75%. One partial response remains 5%. | The 658 and 800 mg/day figures imply a ratio of 82.25% on the same time basis. Verify the printed 0.82% against the exposure calculation. |
| [Combination trial](geis/checks.csv) and [review](chondral/README.md) | The review repeats both 77% and 16/23. A crude fraction and a survival estimate can differ. Country notifications separate recruitment and study completion. | Obtain risk sets and actual UK dates. Keep one timing conflict and one unresolved estimator question. |
| [Radiation comparison](radiation/README.md) | The cited 35.5% five-year survival covers all 80 metastatic patients including 20 already resected. The age criterion was below 30. | Verify the intended comparison. These mixed populations cannot give an EMC treatment effect. |
| [Imaging association](variants/README.md) | The reported p-value can arise under a three-category test. That explanation survived an independent recalculation. | The actual cross-tabulation and test remain unknown. A difference across groups would not identify which group drives it. |
| [Computational classification](reverse/README.md) | The supplement and figure classify EMC as a blood cancer. Moving the two fusions to solid tumors leaves overall recovery at 269/483 with predictions fixed. | The change in aggregate classification performance requires original predictions. |
| [Pediatric molecular series](pediatric/README.md) and [treatment catalogue](catalogue/README.md) | A knee EMC and two recommendations were detectable in structured data despite abstracts without explicit EMC. | Check the pooled class counts separately and obtain the historical guideline before claiming fidelity to the original. |

These examples have different evidence strength. The [human verification table](priorities.csv) lists claims, exact locations, counterchecks, implications and open questions. No author or publisher confirmation is inferred. The [2019 erratum](https://pubmed.ncbi.nlm.nih.gov/31579002/) is a linked public notice with unknown scope. It supplies no correction to the 2017 abstract.

## Which records changed?

The [transitions](transitions.csv) cover 52 records. The [evidence ledger](evidence.csv) contains 174 checks in 48 reports, including 60 compatible comparisons, 68 conditional readings, 31 unresolved questions and 15 conflicts as printed. The conflicts include six in mixed context and one repeated registry root. Eight newly counted roots come from this packet, including the earlier observation about 17 stable patients now attached to the primary report. Two older laboratory roots enter through a new eligibility decision. This gives **ten more active groups, five more flagged records**. One previously flagged record gained an additional issue. Of the five newly flagged records, two have complete reviews. One previously flagged partial report also reached full coverage, bringing the increase among fully audited flagged records to three. No extrapolation to error prevalence is warranted.

Twelve additional full audits include seven articles and five published meeting abstracts. Five were partial, five pending and two newly registered. The already complete registry NCT03277924 has fresh evidence and gains no second credit. Another 15 Tier 3 records receive targeted credit only. The clinical queue adds a corrected trial attribution review, an erratum and an EMC-eligible trial from Tier 3. The 2022 model report moves from Tier 1 to Tier 2. Its sole implanted model was marketed as EMC. Disease identity in the model remains uncertain and there were no human treatment results. New records add four Tier 1 and nineteen Tier 3 assignments. The remaining Tier 1 and 2 full-review queue fell from 418 to 414.

[History and scope](plan.txt) follow the [protocol](../2026-12-16-emc-systematic/protocol.md), [previous handoff](../2026-12-18-emc-durations/handoff.txt) and [live tracker](../../emc-review-progress/README.md). The [anatomical linkage audit](anatomy/README.md) retains the jugular deposit separately and provisionally counts the same patient once. The [clinical course checks](courses/README.md) distinguish primary lung disease and progression elsewhere. The [molecular evidence](assays/README.md) distinguishes repeated printing from separate observations. The [trial citation checks](cohorts/README.md) follow the eight new citing reports to the correct populations.

## Discovery and independent checks

On 18 December the [Europe PMC and OpenAlex requests](geis/sources.json) included an updated trial search from 1 April 2026, forward citations to two abstracts and reversed word orders. The [discovery log](additions/discovery.csv) maps 63 lookups to 40 existing and 23 new records. The first reversed English phrase returned 28 records, six new. A second returned an administrative index without a resolved article. The hyphen variant and the combined Spanish, French and Japanese inversions returned none. A separate multilingual publication or creation date window from 16 to 18 December and a later-citation check for the 2019 trial returned no hits in those requests. This does not establish completeness. Keep later versions and updates distinct. The UK record documents a pre-cutoff trial, with an undated summary revision. The 2021 case deposit shares [W4286378256](https://openalex.org/W4286378256) with its article. A second rank would double-count the work. The model adds 18 citations at rank 109. The correction had no exact match. The top 100 membership is unchanged.

Two independent strong AI readers screened 23 new ranked inputs. One material disagreement concerned LBA11504. One type disagreement concerned a diagnostic RNA series. Both are retained. [Routing reasons](screen/decisions.csv), [votes](screen/votes.csv) and [source challenges](challenge.csv) preserve the distinction between provisional screens and adjudication. All 138 routed tasks were checked, including six compatible controls and two completed records. The full challenge log has 197 entries, including added risk checks. A reviewer stopped at a column break. The page check confirmed the sentence continues at top right. We moved the non-small-cell comparator conflict to mixed context and retained the conditional statistical alternatives. No new exclusion or prior withdrawal. The two public identifiers for the same probable jugular report remain separate pending direct comparison of the deposited copy.

## Reproduction

Run `python -B replay.py` here to check the evidence joins, dispositions, routing and individual arithmetic. With the separate versioned cache, supply its directory as the argument to also verify captured bytes and discovery. Each section has source receipts and a coverage ledger. External replay uses the recorded paths by section and may need pdftotext. Regenerate a new ranked file with `python -B discovery.py CACHE NEW.jsonl`. Rebuild the review workbook with `python -B workbook.py OUTPUT.xlsx`. These tests check consistency. They cannot adjudicate scientific interpretation or verify missing source material.

The [fifth pilot log](run.csv) closes the comparison. Net completions were 41, 65, 46, 14 and 12, mean 35.6 versus 27.2 before. The runs include recovered work, protocols, abstracts and different clinical workloads. Usage and cost were unavailable. No per-audit saving or causal speedup can be established. Keep evidence reuse with version checks, deterministic joins, disjoint source review and independent challenges. Continue the suspension of lower-cost screening. Do not use the run mean as a quota or completion forecast.

[Next actions and unresolved sources](handoff.txt)
