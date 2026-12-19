---
id: DOC-EMC-BINARY-20261219
title: Which EMC findings change a material interpretation?
kind: memo
status: live
date: 2026-12-19
last_verified: 2026-12-19
purpose: Record the binary reassessment of every prior priority finding before resuming paper work.
scope: The 109 findings at da0cb1249, with the 15 December 2026 cutoff unchanged.
audience: [maintainers, external reviewers]
---

# Which EMC findings change a material interpretation?

**92 of 109 findings met the Major standard.** They affect 68 distinct eligible reports, including 57 fully audited reports. Of the 92 findings, 75 have support in at least one full audit and 17 occur only in partial audits. Separately, 17 of the 109 received a **Not major** decision. The two counts of 17 refer to different sets.

[Read the decisions and both AI assessments](decisions.csv) · [Compare the published passages and tests](comparisons.csv) · [Open the tracker](../../emc-review-progress/README.md)

| Previous decision | Major now | Not major now | Reviewed |
|---|---:|---:|---:|
| Major | 49 | 1 | 50 |
| Potentially major | 43 | 16 | 59 |
| Total | 92 | 17 | 109 |

The increase of 42 over the previous Major count comes entirely from reassessment. The old two groups together covered 77 reports. Under the new test 66 Tier 1 reports and two Tier 2 reports have at least one Major finding. Coverage, eligibility, tiers and source access did not change. No new papers were audited, screened or added. No waiting case was reopened.

## What the decision means

[Amendment 8](../2026-12-16-emc-systematic/protocol.md#scope-amendment-8--19-december-2026-1520-utc) asks whether the public evidence demonstrates a material change in what a reader can conclude. A consequential conflict can invalidate a particular inference even when the right answer is unknowable. Unverified assumptions about whether there is a material problem fall short. Keep uncertainty about underlying data visible in either case. A Major judgment alone establishes neither patient harm nor an author or publisher correction. The selected findings cannot measure the prevalence of errors in the literature.

- **58 · Major.** In the [2013 chemotherapy report](https://doi.org/10.1186/2045-3329-3-16), censoring at surgery retains observation time up to surgery. With 11 starting together, five at risk and at least two earlier surgical withdrawals, [every ordering of the six exits](../2026-12-17-emc-completion/riskset/README.md) gives a six-month plateau of at least 5/9 (55.56%). The [published times](../2026-12-16-emc-systematic/surgery/README.md) give a tighter lower bound of 7/11. The reported 50% and plotted level near 52% cannot both be reconciled with those inputs. The exact clock, exits or risk count may differ. Neither bound supplies a corrected efficacy estimate.
- **74 · Major.** The [trial design](https://euclinicaltrials.eu/ctis-public-api/retrieve/2024-514776-40-00) requires 13 successes among the first 20, then 15 among 22. Meeting the final threshold already guarantees the first. For independent binary outcomes with a 50% success probability, the chance of passing both is 6.69%, above the stated 5%. This affects confidence in the written design. It does not show that the trial was conducted differently or that the observed result changes.
- **93 · Not major.** The [imaging comparison](https://pubmed.ncbi.nlm.nih.gov/41074947/) lacks enough detail to reconstruct the actual analysis. A plausible table of 4/6 versus 6/28 yields an asymptotic likelihood-ratio P of 0.034706, consistent with the printed 0.035. This counterexample rules out a claim of impossibility. It does not establish the actual cells or test.
- **34 · Not major.** A [review](https://doi.org/10.1177/17534666251406045) labels diagnostic performance as staging performance. The cited passage does not establish use of those numbers to estimate staging performance specifically in EMC. Retain the endpoint mismatch in the record without counting a material EMC finding.

## How the decisions were made

This retrospective amendment followed inspection of the [previous results](../2026-12-19-emc-impact/README.md). We froze the [prior comparisons](../2026-12-19-emc-impact/comparisons.csv) at [da0cb1249](https://github.com/trimcrae/Rare-cancers/commit/da0cb12490120d1944e7698d0af2d1bdb7d041bd) and recorded the [decision rule](plan.txt) before the new readings. The 109 finding IDs include 114 original roots and 160 source checks. Each row in comparisons.csv links the reported claim, test, guidance, source, locator and original ID. Only rows marked decisive support a Major count. Count each finding and each affected report once.

Three pairs of AI readers in separate contexts handled 37, 36 and 36 findings. We shuffled sorted IDs with Python seed 202612191520 and distributed them cyclically. Both readers saw the same archived public comparisons and limitations with prior grades and impact reasons withheld. They did not see each other's votes. They agreed on 104 decisions, including 93 Major and 11 Not major. The lead assessed each comparison and its alternatives. Of five disagreements, only 6 met the standard. The released code cannot reproduce the stated model as supplied, which limits reproducibility without proving bias or leakage. Cases 17, 34, 47 and 49 lacked a demonstrated material change. In two further cases the lead overruled concordant Major readings. Case 8 allowed separate mechanical relief and subsequent radiation response. Case 78 explicitly described progression and did not define the disputed event as progression. See the individual reasons and check IDs in decisions.csv.

The other 2,654 roots were outside the 109. The tracker carries forward 448 lower-level discrepancies, 2,201 earlier decisions without material concern and five context or eligibility exceptions as Not major for reporting. They received no new readings here. Underlying evidence status, including conditional analyses and public corrections, stays separate. A new use or new evidence can trigger reassessment.

All decisions were made by AI. Shared model limitations and errors in the original extractions can affect both readings. This exercise evaluated the existing source comparisons and selected calculations. It did not repeat every full-text audit, obtain private data or independently reproduce experiments. No human review is required or claimed.

## Reproduce the checks

From the repository root at this checkpoint, run

```sh
python -B research/analyses/2026-12-19-emc-binary/check.py
python -B research/analyses/2026-12-17-emc-completion/riskset/check.py
python -B research/analyses/2026-12-16-emc-systematic/surgery/check.py
python -B research/emc-review-progress/track.py
python -B research/emc-review-progress/verify_tiers.py
python -B research/emc-review-progress/verify.py
python -B research/emc-review-progress/verify_impact.py --at-reassessment
```

The dated check regenerates the comparison table in memory and tests three calculations. Only its optional `--write` saves that join. The checkpoint comparison requires Git history. On later revisions run `verify_impact.py` without the checkpoint flag. These tests validate accounting and reproducibility. They cannot decide scientific importance.

**Next run.** Verify the current tracker on main first. Reconcile the interrupted packet 49 separately under the new rules, reusing completed checks. Resume existing Tier 1 work before Tier 2. No additional audit credit or attributable usage estimate follows from this reassessment.
