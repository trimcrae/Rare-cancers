---
id: DOC-EMC-IMPACT-20261219
title: Which findings change the interpretation of EMC evidence?
kind: memo
status: live
date: 2026-12-19
last_verified: 2026-12-19
purpose: Reassess all priority conflicts and conditional comparisons for their consequence to readers.
scope: Existing Tier 1 and 2 evidence through 14d4c7ac9, with the 15 December 2026 cutoff unchanged.
audience: [maintainers, external reviewers]
---

# Which findings change the interpretation of EMC evidence?

**Reassessment complete.** The AI review identified **50 Major findings across 44 reports** and **59 Potentially major concerns across 48 reports**. Fifteen reports occur in both sets, giving **77 distinct priority reports**. A Major finding changes how the evidence can be interpreted. A Potentially major concern needs further evidence or a stated assumption. Neither label establishes author error, patient harm, a public correction or human agreement.

Open the [comparisons](comparisons.csv) or the **Findings** sheet in the [workbook](../../emc-review-progress/EMC-review-progress.xlsx). Filter by finding ID to see related claims and supporting checks. For the original screen, decisions and source links see the [tracker](../../emc-review-progress/README.md). The [plan](plan.txt) and [amendment 7](../2026-12-16-emc-systematic/protocol.md#scope-amendment-7--19-december-2026-1422-utc) describe the change. It was made after inspecting earlier results and a small exploratory sample. The materiality threshold was not prespecified at review inception.

## What to verify first

| Finding | Evidence for a different reading | Consequence and remaining question |
|---|---|---|
| Major · historical chemotherapy benchmark | [Trial protocol](https://euclinicaltrials.eu/ctis-public-api/retrieve/2024-514776-40-00) versions 8 and 12 cite 25% for six-month progression-free survival. [Drilon et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/) report 40% for that endpoint. Eight of 32 courses with at least six months of stable disease give 25%. | Use the 40% estimate when describing that historical endpoint. The course fraction also cannot give an individual patient's chance of durable stability. [Check both versions](../2026-12-18-emc-versions/README.md) before drawing conclusions about use in the trial design. |
| Major · prognostic size comparison | [13-patient series](https://doi.org/10.55730/1300-0144.5422), pp. 1184–1188. Two tumors equal 11 cm. [Replay](../2026-12-16-emc-systematic/surgicalseries/README.md) gives six tumors at or above 11 cm and log-rank P = .0142. Strictly above gives four and P = .0803. | Only the inclusive split reproduces the published performance. The inference is sensitive to the boundary. Neither result validates a clinical decision rule. |
| Major · interpretation of radiotherapy | [ESTRO MO-0147](https://user-swndwmf.cld.bz/ESTRO-2022-Abstract-Book/136/), Results, Fig. 1a and Conclusion. [Five-year local recurrence-free survival](../2026-12-18-emc-horizons/radiation/README.md) was 86% with surgery plus radiation and 68% with surgery alone. The conclusion describes lower recurrence-free survival with radiation. The estimates, curve and adjusted association favor higher local recurrence-free survival. | The wording reverses the direction of the named endpoint. A lower event hazard could explain the wording. The comparison cannot show that radiation caused the difference. |
| Major · external validation | [Prognostic model](https://doi.org/10.7717/peerj.21497), Methods and Fig. S6B. [GSE6481](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE6481) lists 105 samples, no EMC label and 19 myxoid liposarcomas. | The named dataset cannot substantiate external validation in 19 EMC samples. A different accession or a sample map could change that judgment. [The direction of the risk labels](../2026-12-16-emc-systematic/biomarkers/README.md) is a separate unresolved concern. |
| Potentially major · 2013 chemotherapy curve | [Stacchiotti et al.](https://doi.org/10.1186/2045-3329-3-16), Methods, Table 2 and Fig. 2. The text reports 50% progression-free at six months. The submitted curve is near 52%. With the printed times, a common origin and the stated surgical censoring rule, the [reconstruction](../2026-12-16-emc-systematic/surgery/README.md) gives 7/11 or 63.6%. | Censoring at surgery retains prior time under observation. The 63.6% result is conditional. Preserve the published estimate and seek the time origin, event coding and exit times before proposing a correction. |

Independent human review should reproduce these comparisons from the cited versions first. Check the endpoint labels, source population and exposure definition before interpreting a numerical difference. A material laboratory finding concerns the stated model or assay. For example, the [binding comparison](../2026-12-19-emc-resection/README.md) depends on which molecules the valency definition includes. Its EMC cell-line provenance is uncertain. No estimate of clinical benefit follows.

## Reconciliation

The [starting checkpoint](https://github.com/trimcrae/Rare-cancers/tree/14d4c7ac95f85985122437dc9a4b4608395e733f/research/emc-review-progress) supplies the aliases, report decisions and original measures. Code on main at 67928dc1e had the same research inputs. [Baseline](baseline.csv) preserves the group IDs and all 3,416 distinct check IDs. The [decision ledger](../../emc-review-progress/impact.csv) records the first reading, independent assessment where obtained, final judgment, reasons, support and input fingerprint. Use this checkpoint's copy for historical comparisons.

| Starting evidence | Roots assessed | Major | Potentially major | Minor | No material concern |
|---|---:|---:|---:|---:|---:|
| At least one active eligible primary or secondary printed conflict | 526 | 55 | 23 | 448 | — |
| Conditional evidence only | 2,242 | — | 41 | — | 2,201 |
| Total before combining related claims and applying the reporting scope | 2,768 | 55 | 64 | 448 | 2,201 |

- The 598 printed checks contribute 526 groups. The 2,818 conditional checks include 81 groups already represented among those 526. Review included all priority conditional rows, even if eligibility was pending or the source provided context only. A group receives a single decision based on its material comparisons.
- Five consolidations reduce 55 Major source groups to 50 findings. The categorical chemotherapy nonresponse claims in `reviewfig-far-response` and `resp31-footchemo` share the counterevidence in `anemia-chemo`. Two categorical negative stain panels (`drugcourse-stain-generalization` and `wang-desmin`) share the diagnostic exclusion question in `ankle-keratin`. The universal specificity claim `rec37-31-10` joins `dosecheck-specificity`. The component evidence remains visible. These are conservative groupings of the same inference, without assuming copying or a common author.
- Twenty-three printed groups and 36 conditional-only groups contribute 59 Potentially major concerns. Five further conditional concerns remain separate. One has pending eligibility, one is mixed treatment context and three are downstream claims only. Their IDs are `boyd-resistance`, `geis52-summary-weight`, `sitegroup-oneill-dotlic`, `jseries-gusho` and `italian-mixedos`. The comparisons file retains these and contextual rows alongside direct support. Filter `headline=Yes` for contributing rows and deduplicate `finding`.
- Of 220 reports meeting the old raw flag rule, 69 contribute to either new level and 151 contribute to neither. Eight additional reports qualify through conditional evidence. This is a change in classification. The assessment found no basis to calculate an error rate. Partial coverage, selective access, historical checks of different depth and correlated reports limit interpretation.
- Major findings appear in 39 groups with a full audit and 11 in partial audits alone. The corresponding counts for Potentially major are 52 and seven. A fully audited report can still have an unresolved interpretive question. Human verification is recorded separately.

## Review and verification

Five strong AI readers divided the numbered groups by position modulo five, assessed the recorded claims, tests and interpretation notes together and had the original source references available. This was a review of existing comparisons. It did not entail fresh full readings of every article. Independent AI readers received inputs without the first judgments. The initial sample used Python Random(20261219) to draw 60 printed, 60 direct conditional-only and 30 other conditional-only groups without replacement in baseline order. All proposed material findings were challenged. After discordant assessments, independent review was extended to **every printed group**. In total, 699 distinct groups received a second reading, including 173 conditional-only groups. Four overlapping negative controls agreed and count once.

The readers disagreed on 86 classifications. The lead reviewed the 199 groups proposed at either material level, resolving disagreements by consequence and supporting evidence. The final classification differed from the initial one in 78 groups. Of these, 44 moved to Minor, 29 conditional concerns moved to No material concern, three moved from Major to Potentially major and two originally graded Minor were elevated. The latter prompted checks of the related radiation citations and molecular assay comparisons. `italian-30` concerned mesenchymal disease after gross total resection and lost its applicability to residual myxoid disease. Other adjuvant observations remain. In `durmarkers-10`, the type 2 transcript does not settle whether the genomic assay succeeded. Preserve the failed assay and the untested CS6 result separately. These disagreements concern consequence grading. No study outcome, source status or report eligibility was silently amended.

The tracker checks for missing or stale decisions, malformed support, self-challenge, changed eligibility and broken source joins. Run these commands from this checkpoint at the repository root with the [tracker dependencies](../../emc-review-progress/README.md#refresh-on-each-recurring-run).

```sh
python -B research/emc-review-progress/track.py
python -B research/emc-review-progress/verify_tiers.py
python -B research/emc-review-progress/verify.py
python -B research/emc-review-progress/verify_impact.py --at-reassessment
python -B research/analyses/2026-12-16-emc-systematic/surgicalseries/crosscheck.py
python -B research/analyses/2026-12-16-emc-systematic/biomarkers/crosscheck.py
python -B research/analyses/2026-12-16-emc-systematic/surgery/check.py
```

The optional historical comparison needs the starting Git revision. Later runs should use `verify_impact.py` without that switch. During migration the general batch helper routed all 27 limited completions because two derived columns were added. All 27 retained their identical prior challenge, source check count and audit status, with no new material support on those records. Prior independent reviews were reused. The separate impact review above handled the new scientific judgments.

**Run record.** Reassessment began at 14:22 UTC on 19 December. Coverage and the independent workbook checks were verified by 14:41 UTC. No new records, downloads, screens, audits, access or available-only closures, tier changes, reopenings, exclusions or human verifications. The 295 unfinished priorities still need access assessment. The preceding five audit checkpoints had net completions of 5, 0, 3, 2 and 2. This exercise measures reclassification alone. Attributable usage was unavailable.

**Next work.** Verify the completed reassessment on main before releasing the queue. Reconcile the saved, interrupted packet under amendment 7 before assigning another paper. Maintain the priority order and reopen exhausted routes only on new evidence. Hold material interpretations for independent human review before external use.
