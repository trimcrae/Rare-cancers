---
id: DOC-EMC-GUIDANCE-OVERVIEW-20261217
title: What can eleven patients tell us about R1507?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Reconcile a trial with its design, posted outcomes and later review.
scope: Two publications and one registry results record, with selected source comparisons.
audience: [external reviewers, maintainers]
---

# What can eleven patients tell us about R1507?

The [posted results](https://clinicaltrials.gov/study/NCT00642941?tab=results) show no confirmed objective responses in 11 people with EMC. All 11 started treatment. Ten stopped for progression and one withdrew. We cannot tell which lesions grew. A [later review](https://pmc.ncbi.nlm.nih.gov/articles/PMC7563993/) mentions activity. That may refer to stability and gives no reason to claim lung shrinkage.

## A design calculation that does not reproduce

The [journal copy at Leiden](https://scholarlypublications.universiteitleiden.nl/download/1887/105329/1?col=81522199330002711), p2450, and the [author manuscript](https://pmc.ncbi.nlm.nih.gov/articles/PMC7009782/) agree. For each of the less common diagnoses including EMC, stop if the first ten have zero responses. Otherwise accrue another ten. Reject a true response probability of 5% if at least four respond overall. If the drug's true response probability were 30%, the paper gives this design a 94.5% chance of meeting its goal.

[Independent calculation](check.py) sums the probabilities of all pairs of response counts under independent binomials. Keep pairs with at least one response in the first ten and at least four in total. Two AI readings agree, with no human verification yet.

| Calculation | Chance at 30% | False positive at 5% |
|---|---:|---:|
| Published claim | 94.50% | 1.50% |
| Stated rule | 88.30% | 1.53% |
| Relax threshold to at least three | 94.71% | 6.86% |

Even ignoring early stopping the chance of at least four of twenty is only 89.29%. Conditioning on reaching stage two gives 90.87%. The larger-stratum calculation reproduces the stated 87% power. The 6.2 percentage point difference concerns the planned design, without changing a single response count. A distinct unpublished design or amendment could change interpretation. Verify the protocol and statistical plan before proposing a correction.

### A bound that does not depend on the stopping rule

The [typeset article, p. 2450](https://deepblue.lib.umich.edu/bitstream/handle/2027.42/108104/cncr28728.pdf?sequence=1#page=3) specifies 20 patients, 5% versus 30% response probabilities, and one-sided alpha of 1.5%. Under those assumptions and independent binary responses, the [Neyman–Pearson bound](https://stat135.berkeley.edu/fall-2026/Modules/19-LikelihoodNPLemma.html) is **88.41% power**, even allowing any stopping or decision rule, all 20 outcomes, and randomization. A stopping rule can be evaluated on a full sequence by ignoring the outcomes after it would have stopped.

For a binomial total B from 20 observations, the likelihood ratio increases with B. Reject for B ≥ 5 and for a fraction f of B = 4, where f = (0.015 − P₀(B ≥ 5)) / P₀(B = 4) = 0.9323563891. Then P₁(B ≥ 5) + f × P₁(B = 4) = 0.8840910499. Allowing 1.55% false-positive probability to cover rounding still gives a bound of 88.90%.

An alternative stopping threshold alone therefore cannot reconcile the printed power and false-positive rate under this model. Before proposing a correction, compare the original protocol's denominator, response model, and error convention with the printed assumptions. This is about planned power, not observed response or trial conduct; independent human verification remains pending.

## What else changes

* The journal copy now resolves one access gap from the [earlier follow-up](../../2026-12-15-emc-followup/r1507/README.md). It retains the same counts under the same labels in Table 1. That rules out a conversion artifact in PMC. It cannot restore a crosswalk of reviewed diagnoses. The [32% stable claim](../../2026-12-13-emc-audit/r1507/README.md) remains unresolved. Keep the earlier sensitivity checks, including discrepancies in other histologies.
* The Results give 11.2 months overall survival across cancers. The abstract rounds to 11. The Discussion gives 13 with no separate analysis identified. The registry has conflicting descriptions of the EMC survival population. No EMC median is supported. [All endpoint groups](endpoints.csv) use one-based order and include nonapplicable rows. The [adverse event table](events.csv) preserves all 240 terms including zero counts. It covers all-cause reporting, unlike the paper's treatment-related summary.
* Table 5 gives 15 Ewing patients and 11 responses. The [original Ewing analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC3236654/) has 115 eligible. This is a different analysis of the same trial. Another apparent discrepancy resolves. [Juergens](https://pmc.ncbi.nlm.nih.gov/articles/PMC3236653/) reports one response in phase 1 plus 15 in phase 2. Retain 16 across phases. [Schöffski](https://pubmed.ncbi.nlm.nih.gov/23835252/) reports 113 enrolled and includes 18 Ewing patients in the reported 12-week strata, which total 111. Keep stage-one targets separate from analyzed counts.

## Checking the clinical review

The 2020 review's section 3 gives 23 (18%) receiving radiation with surgery. [Paioli Table 1](https://link.springer.com/article/10.1245/s10434-020-08737-7/tables/1) gives 23 (34%) and 44 treated with surgery alone. [Table 2](https://link.springer.com/article/10.1245/s10434-020-08737-7/tables/2) gives P=.17 for local recurrence-free survival. The difference in treatment frequency cannot estimate benefit. For subsequent relapse the [prior diagram audit](../../2026-12-17-emc-local/paioli/checks.csv), paioli-14, allows 75–90% across possible overlaps. Over 80% is possible. A second relapse need not be distant. The underlying survival analysis remains open.

Section 4 calls the [trabectedin trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC4946242/) phase III. The source says phase 2. The two EMC patients had stable disease, and a partial response occurred in another diagnosis. For the [ten trial entries](trials.csv), dates are last updates in the retrieved records. Text hits in results can include eligibility labels.

Figure 2A's TGF differs from the supported [TFG symbol](https://rest.genenames.org/fetch/symbol/TFG) in the [primary fusion report](https://pubmed.ncbi.nlm.nih.gov/22581839/). The [intracranial paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC9131214/) also prints TGF with two references. [Another report](https://pubmed.ncbi.nlm.nih.gov/37705036/) uses TFG correctly. These are linked observations. A co-citation cannot establish the route of the spelling change. Compare the separate NR3A3 problem in the [UK guidelines](../ukguide/README.md).

[References](references.csv) and [citing records](forward.csv) provide the retrieval map. Of 36 review citations in this PubMed snapshot, 32 had accessible XML with an explicit paragraph link. Of 129 trial citations, 115 had XML and 92 had explicit paragraph links. The numbers index body paragraphs from one. Ranges, alternate versions and grouped references can be missed. We reviewed selected contexts in [checks.csv](checks.csv), including the review's own paragraph 25 citing the trial. No general endorsement or completeness of downstream checking follows. The two DOI update queries returned no records. That is a bounded search result.

Two new partial checks illustrate the eligibility boundary. [Starzer](https://pubmed.ncbi.nlm.nih.gov/33762319/) has an explicit EMC entry with progression on pembrolizumab and lung plus soft tissue disease in the [recovered supplement](../immunoreview/README.md). The [Peking series](https://pmc.ncbi.nlm.nih.gov/articles/PMC7944271/) reports a partial response in ESCS on combination treatment. The latter lacks an explicit myxoid identification. Do not combine those observations.

Use [coverage](coverage.csv) for component scope, [source receipts](sources.json) for retrieval and the parent replay command for checks. Source mode also uses the Starzer PDF from the immunoreview cache. Numerical replay cannot independently verify a diagram, the correctness of a diagnosis or the original analysis population.
