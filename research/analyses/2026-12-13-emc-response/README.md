---
id: DOC-EMC-RESPONSE-OVERVIEW
title: "Lung metastases, treatment response and historical controls in EMC"
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Explain the results and identify the contribution worth sharing.
scope: Public clinical evidence and cross-cohort expression analysis.
audience: [external reviewers, maintainers]
---

# Can public data tell us which EMC patients will respond?

**The useful finding concerns how treatment results are measured.** A frequently used question in extraskeletal myxoid chondrosarcoma (EMC) is how many people remain alive without their disease worsening for six months. A percentage from a small chemotherapy study is still being quoted. Its table, graph and description of surgery do not fit together under the stated assumptions. This warrants a short letter asking for clarification.

The [lung biopsy signal](../2026-12-12-emc-lung/README.md) remains an observation about where tissue was sampled. I would stop work on a treatment predictor from the current data. Neither result tells patients which treatment to choose.

**[Read the draft letter](note/letter.md)** · [Check the source and calculation](benchmark/README.md) · [Explore the newer trial’s decision rule](endpoint/boundary.md) · [Reproduce the analyses](#reproduction)

## Why the six-month benchmark needs clarification

[Stacchiotti and colleagues](https://doi.org/10.1186/2045-3329-3-16) studied 11 patients with advanced EMC. Two patients had surgery without recorded progression at month five. The study says their follow-up stopped then. In a standard Kaplan–Meier calculation, which estimates the chance of remaining alive without progression, **ending follow-up alone cannot cause the curve to drop**. Yet the graph falls from about 73% to 52% that month, with no other patient listed as leaving the study then.

![The curve falls at month five. At six months its height is below both conditional lower bounds.](note/comparison.png)

The next entry is at month seven. There are only four earlier possible events. All 256 ways of assigning the eight unmarked records to event or censoring, keeping the three surgical marks, give at least 63.6% at six months. Ordinary nearest-month rounding leaves that bound intact. Even ignoring the order of departures, if five remain at risk at six months with no event then and at least two earlier surgical censors, the minimum is 55.6%. The published graph and a calculation consistent with the surgical marks can both have a median of eight months.

**Neither limit is a corrected survival estimate.** We assumed the same patients, starting point and endpoint across the summaries, no delayed entry and standard tie handling. Different definitions, more substantial timing differences or a transcription issue could resolve the discrepancy. The [stress tests](benchmark/README.md) include a case that weakens the result with a larger timing error and a step at exactly six months. That step is absent from the graph.

The original authors suggested that studies like theirs could provide comparisons for future trials. A [2026 clinical review](https://doi.org/10.5603/ocp.108816) repeats the 50% figure. A [search for corrections and other uses](citations/citation-review.md) found no resolution and no verified adoption of the figure as a formal trial control. **Qualify this historical comparison.** The missing information is an aggregate count at each time of patients still under observation, events and departures without an event.

## A separate question about a newer trial

The [public GEIS-52 protocols](endpoint/README.md) identify a specific two-stage rule for the sunitinib plus nivolumab EMC cohort. The interim decision in the text lets the trial proceed with 13 successes among the first 20. Under the usual binary model, the chance of recommending further study when the true rate is 50% would be 6.69%, above the stated 5% limit. Requiring 14 at interim and 15 overall out of 22 yields 4.84% and 90.89% power. [Exact enumeration](endpoint/boundary.md) found that this is the only rule of the specified kind with up to 22 patients meeting both targets. The same calculation reproduced four neighboring cohort designs.

The [abstract](https://doi.org/10.1200/JCO.2025.43.16_suppl.11513) does not reveal which interim rule was used. Its 16/23 count and 77% estimate can coexist under incomplete follow-up. The written protocol permits extra enrollment. No actual trial error or change in conclusions has been established.

**Update to the [August endpoint memo](../../manuscripts/endpoint/emc-endpoint-alternatives-2026-08-08.md), sections 3–4.** Use the EMC-specific Simon design for this question. The earlier fixed-sample calculation for 16/23 is hypothetical. The protocol cites Drilon’s chemotherapy study in its rationale, quoting 25%, the fraction of courses with stable disease for at least six months. [Drilon](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/) separately reports 40% six-month progression-free survival by Kaplan–Meier. We found no derivation of the trial’s 50% threshold from the Italian series. Retain the older memo as a record of what was known then.

## What happened to the lung and treatment-response hypothesis?

The first question was whether the lung metastases themselves respond differently. In the Italian table, four people had only lung listed at chemotherapy. Two had stable disease and two progressed. All four partial responses were in the six evaluable patients with other disease distributions. These small groups are selected, and the table gives responses for whole patients. [Other reports](benchmark/README.md#what-the-rows-say-about-lung-only-disease) include shrinking pulmonary lesions on another regimen. None of this establishes a lung-specific drug effect.

The second question was whether gene activity in a biopsy could predict response to pazopanib. The broad list contains 200 genes from an exploratory comparison of ten EMC samples. The smaller list has ten signaling genes. We kept their original directions and asked how often a responder scored higher than a nonresponder. The same person can appear in many comparisons.

| Public evidence | What changed |
|---|---|
| [Original EMC trial](original/README.md) and [specimen linkage](linkage/README.md) | The smaller list wins 22 of 24 comparisons for formal response. Twenty wins reuse the split that helped select those genes. Which organs supplied the trial RNA remains unresolved. |
| [Japanese pazopanib study](raw/README.md), 23 other sarcomas | The broad score wins 116 of 130 pairs. A technical flag for measurement background alone orders 114 of 130. Requiring reliable detection in at least 19 samples reduces the score to 94 of 130. Of 5,000 matched random gene lists, 1,839 do at least as well after this filter. Measurement quality is a serious alternative explanation, though it does not explain every comparison. [Checks on the study authors’ own markers](published/README.md) reproduce selected probe values. |
| [Korean combination trial](korean/README.md), 28 sarcomas | The broad score wins 129 of 171 comparisons for formal response and 132 after removing normal lung peaks. Only five comparisons share a named diagnosis. For any shrinkage, the original gene selection question, it wins 99 of 187. The drugs were given together. No EMC subgroup was identified. |
| [Paired preservation study](ffpe/README.md), 41 sarcomas | The ten-gene score is lower in fixed tissue than in frozen tissue in 39 of 41 cases. The broad score changes less consistently. Handling can matter even within the same person. |
| [Randomized kidney cancer study](motion/README.md), 263 RNA samples | The smaller list tracks response on sunitinib, with weaker separation than an established kidney cancer gene set. Its direction reverses on a combination arm. A different cancer and different drugs cannot validate an EMC treatment decision. |

**Reopen the prediction question** when public pretreatment samples link biopsy site, quality and diagnosis to outcomes with comparable treatment groups. A controlled treatment comparison is needed to distinguish sensitivity to a drug from generally slower disease. Reopen the spread question with primary EMC tumors linked to time to first lung metastasis, size, grade and follow-up. [Sarcoma study search](sarcoma/sarcoma-review.md) · [Earlier clinical and molecular evidence](../2026-12-12-emc-lung/README.md)

## Publication assessment

**Continue toward a short technical letter** on the 2013 discrepancy. The natural audience is readers of the 2026 review in *Oncology in Clinical Practice*. The draft is under the journal’s [1,000-word correspondence limit](https://journals.viamedica.pl/oncology_in_clinical_practice/about/submissions). It asks for a clarification that readers can verify from the published study. The separate GEIS-52 calculation belongs in the evidence record pending a full cohort analysis or dated statistical plan. [Decision record and limitations](decision.md).

The letter is an unsubmitted research draft. Independent AI checks addressed [methods](review/verified_method.txt) and [readability](review/verified_reader.txt). The [initial draft](review/initial.md.txt) and [first](review/method_review.txt) [reviews](review/readability.txt) preserve the revision trail. The [second design calculation](review/designcheck.txt) uses a separate implementation. These checks do not replace a human author’s verification of the sources, judgment about submission, disclosures or journal requirements. No author identity, affiliation, external review or publication approval is assumed.

## Reproduction

Use the repository layout with the [previous analysis](../2026-12-12-emc-lung/README.md) and the original figure and axis calibration in `research/modalities`. Python 3.12.14 was used. For the letter, the only Python library outside the standard library needed for image measurement is Pillow. Matplotlib draws the figure. The first command below fetches the source article XML. The other numerical checks work offline.

```bash
set -euo pipefail
python benchmark/check_2013.py | diff -u benchmark/result.txt -
python note/landmarks.py
python endpoint/design.py
python review/replay_design.py
python note/plot.py
```

The [source audit](endpoint/README.md) has separate retrieval instructions. [Additional fetch receipts](fetches.json) record verified identifiers. For the larger comparisons install the [prior dependencies](../2026-12-12-emc-lung/requirements.txt) plus Pillow 13.0.0. These commands retrieve public inputs as needed. Reuse a cache for the raw arrays.

```bash
export GEO_CACHE="$(mktemp -d)"
python original/audit.py
python linkage/bounds.py ../2026-12-12-emc-lung/dfsp/baseline.csv
python korean/analyze.py
python korean/challenge.py
python motion/replay.py
python ffpe/analyze.py
python raw/evaluate.py
python published/review.py --xlsx
```

Review hashes refer to the exact draft read at each pass. The final letter and numerical results match the second pass. To reproduce the second reviewer’s auxiliary file hashes after import sorting, a wording clarification and document links, run `patch -p1 < review/restore-reviewed.diff` **in a disposable copy of this directory**.
