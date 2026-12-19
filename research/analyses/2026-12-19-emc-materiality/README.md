---
id: DOC-EMC-MATERIALITY-20261219
title: Which gaps prevent a reliable judgment?
kind: memo
status: live
date: 2026-12-19
last_verified: 2026-12-19
purpose: Apply the change in stopping rules to the frozen group of unfinished priority reports with text.
scope: AI review of existing source dossiers and two linked comparisons under amendment 4.
audience: [external reviewers, maintainers]
---

# Which gaps prevent a reliable judgment?

[Amendment 4](../2026-12-16-emc-systematic/protocol.md#scope-amendment-4--19-december-2026-0040-utc) changes the stopping rule after earlier findings were known. The [58 records](cohort.csv) are exactly the incomplete priority records with documented texts at [9d68d71fe5](https://github.com/trimcrae/Rare-cancers/commit/9d68d71fe59fbcea503b37217544269aff1b5099). All were partial. These are selected report records, including related versions. Keep their study links and do not generalize their distribution to EMC literature.

| Prior assignment | Reassessed | Complete | Complete with limitations | Blocked with work possible | Blocked awaiting new evidence |
|---|---:|---:|---:|---:|---:|
| Tier 1 | 47 | 0 | 2 | 18 | 27 |
| Tier 2 | 11 | 0 | 1 | 5 | 5 |
| Total | 58 | 0 | 3 | 23 | 32 |

Three reclassifications moved priority coverage from 370/721 to 373/721 and open work from 351 to 348. Without limited completions the former count is unchanged. Earlier full audits are not graded retrospectively by default. No new full audit, addition, exclusion, tier move, reopening or human verification. Three earlier flags moved into the completed group across two reports. All 589 provisional groups and 245 flagged records persist. The trial comparisons below change no active root.

## Decisions that changed

| Report and evidence | What survives | Limit on use |
|---|---|---|
| [Aspiration case](https://doi.org/10.55730/1300-0144.4256), pp 399–400, both figures and [cases32-01–13 and 24](../2026-12-18-emc-followup/evidence.csv) | Aspiration indicated a malignant myxoid neoplasm. EMC remained provisional until the reported histologic confirmation after excision. Follow-up was 18 months. | The first reader treated the missing classification texts as material. After independent review, the lead found that even a matching passage could not make a single case a validation of diagnostic accuracy. The differential and conclusion were examined. Withhold exact taxonomy attribution, identity of the earlier masses and any exact recurrence count. The reference mismatch stands. |
| [Tracer uptake case](https://tech.snmjournals.org/content/19/3/161.full.pdf), pp 161–163 and [casesb35-01–08](../2026-12-18-emc-completion-pilot/evidence.csv) | Figure 4 supports regional DTPA activity on retrospective inspection. Figure 3 uses MDP. All four figures and the case were checked. | The cited observations in other tumors cannot establish kinetics in this patient. Withhold mechanism, specificity, diagnostic lead time, historical priority and the precise comparator attribution. |
| [Adolescent and young adult review](https://pmc.ncbi.nlm.nih.gov/articles/PMC4803597/), Table 1, Figures 1–3 and [MA28-19–26](../2026-12-18-emc-overlap/evidence.csv) | Independent fusion and protein sources settle the TCF12 name and the protein class comparisons in the archived manuscript. The plots supply no EMC-specific outcome. | The missing chapter and publisher version affect provenance. Do not transfer the finding to an unseen edition, attribute the origin of the wording, or use 75% as an age-specific prevalence. Reopen if a different edition or relevant denominator becomes available. |

Each prior dossier linked in the cohort retains all six coverage areas. The [current decisions](../../emc-review-progress/materiality.csv) document locator, limitation, materiality and next action with [audits.csv](../../emc-review-progress/audits.csv). Keep these decisions linked to the original versions. Of the 55 blocked records, 52 are eligible. Three still need histology or enrollment evidence for eligibility. No claim that every missing item in a blocked report is itself material.

## Treatment evidence and independent verification

1. **Prior anthracycline treatment.** Correct our [criteria-09 reading](../2026-12-18-emc-durations/evidence.csv). The [review](https://pubmed.ncbi.nlm.nih.gov/28332083/) includes the requirement in Table 2. The [T-SAR publication](https://doi.org/10.1016/j.annonc.2021.04.014) states it twice on p 1035. Figure 1 allocates 52 and 51. Table 1 lists prior anthracyclines in 50 and 50, or 100/103 (97.1%). Check the chemotherapy rows and notes b and c. No published patient linkage here distinguishes coding, incomplete histories or possible exceptions. The 17 patients in other histologies do not establish EMC enrollment. Preserve the difference between planned eligibility and recorded exposure.
2. **Trabectedin.** Compare [Table 1 and ref 67](https://pubmed.ncbi.nlm.nih.gov/30603724/) with the [phase II paper](https://doi.org/10.1200/jco.2004.02.098), pp 1484–1485. The complete response and one partial response were liposarcoma, the other partial response leiomyosarcoma. Table 1 names two malignant schwannomas and leaves five other histologies unspecified. Table 2 combines these seven. A minor response is separate from objective response. Neither EMC enrollment nor a sequence after a kinase inhibitor is established. This narrows [drug28-04](../2026-12-18-emc-overlap/evidence.csv).

The [two updates](evidence.csv) retain their earlier roots. No publisher correction is inferred. The [challenge record](challenge.csv) gives independent AI readings for all three closures, both updates and additional risk and routine checks, 38 distinct reports in total. The blinded routing step selected five of these reports. No new title screens. Prior paired decisions were retained. The recheck reversed our incomplete treatment criterion reading and resolved one classification disagreement. No lower-cost screen or automated decision was used.

## Next handoff

Start with Check available evidence in the workbook. For Hara, compare Table 1 on p 402 with cases 3 and 5 in the [recovered pediatric reading](../2026-12-19-emc-interval-check/README.md). Reuse the same evidence on p 425 of the other [pediatric report](https://pubmed.ncbi.nlm.nih.gov/25550031/). Check the postoperative and historical time origins separately. Prioritize remaining trial safety and endpoint material alongside these comparisons. The 23 possible assignments identify work on specific questions. There is no guarantee that the whole report can close. Wait for a new source or materially different question on the other 32.

The original combined pass reviewed 351 open priorities and 674 distinct URLs. All 58 existing main files verified locally. No new primary file or archive lead. An index rate limit led to alternative checks. The [retired requests](retired.csv) preserve 22 deferred parent-source links and three completed checks, leaving 135 active links. A deferred link for one paper does not retire the same source for every use. At synthesis reassess materiality and refresh the multilingual inventory. Keep the 15 December cutoff.

**Replay.** From this folder run `python -B replay.py` with repository history. Add the local source pool as the first argument to verify packet and source digests. Use the [tracker checks](../../emc-review-progress/README.md#refresh-on-each-recurring-run) to rebuild the current decisions and workbook. Private source files stay outside git.

This was a methods reassessment from c7ccb9b00f on 19 December UTC, starting about 00:39. Five strong AI readers assessed separate records sequentially, with an independent Astra 6.3 challenger and lead adjudication. The last five ledger changes before this checkpoint yield 5, 22, 1, 0, 0 net audits, including 73aa67fa95 for source preparation. The last five audit runs excluding that preparation were 8, 5, 22, 1, 0. Neither series establishes efficiency against the historical 27.2 all-tier baseline. Attributable usage is unavailable. Human adjudication and coverage remain inadequate for manuscript conclusions.
