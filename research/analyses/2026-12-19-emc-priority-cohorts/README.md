---
id: DOC-EMC-PRIORITY-COHORTS-20261219
title: Which patients contributed to reported EMC outcomes?
kind: memo
status: live
date: 2026-12-19
last_verified: 2026-12-19
purpose: Test relapse, prognosis, surgical and diagnostic claims using available public evidence.
scope: Packet 52. Seventeen existing priority reports through the 15 December 2026 cutoff.
audience: [maintainers, external reviewers]
---

# Which patients contributed to reported EMC outcomes?

**The Italian cohort cannot give the relapse risk for previously untreated patients from its aggregate counts alone.** Only 40 of 67 patients were untreated on admission. Another 14 had previous inadequate surgery and 13 presented with local recurrence. Among the 35 subsequent relapses, at least eight must have occurred in the untreated group if the three entry categories are mutually exclusive. As many as 35 could have occurred there. The corresponding bounds for the 26 distant relapses are zero to 26. These are counting limits, not estimated probabilities.

[Public comparisons](evidence.csv) · [Independent checks](challenge.csv) · [Binary decisions](impact.csv) · [Report coverage](coverage.csv) · [Access decisions](decisions.csv) · [Tracker](../../emc-review-progress/README.md)

## Clinical comparisons

| Source | Supported comparison | What remains unknown |
|---|---|---|
| [Paioli, 67 patients](https://pubmed.ncbi.nlm.nih.gov/32572850/) | Table 1 uses a 1 mm margin criterion. A close, clear margin could meet it. The last disease-free survival drop in Figure 2 can reflect a single local event with two patients at risk. | How many of 16 R1 resections had tumor at the cut surface, the detailed endpoint definitions and the order of events. Retain the existing assessment of this report. |
| [Oshiro, 36 tumors](https://pubmed.ncbi.nlm.nih.gov/11493979/) | Three had rhabdoid features, 20 had cytokeratin results and 26 had follow-up. Both survival percentages and the reported significance are mathematically compatible. | How many of the three contributed follow-up, their event times and whether the feature independently predicts poorer survival. |
| [Shao, 40 cases](https://pubmed.ncbi.nlm.nih.gov/27402218/) | Of all common integer denominators through 40, only 25/35 and 21/35 give 71% and 60% to the nearest percent. Starting with 40 and censoring five before any event also works. | The two landmarks cannot establish five exclusions or identify the actual number of deaths. |
| [Demicco, five](https://pubmed.ncbi.nlm.nih.gov/23588370/) and [Finos, three](https://pubmed.ncbi.nlm.nih.gov/28249774/) | Compare primary bone disease separately. At identical age origins, a median of 54 and maximum of 77 in five patients allow at most one to match ages 62, 69 and 73. | Patient independence, individual assay results and comparative risk against soft tissue disease. Avoid adding these series as eight distinct patients. |
| [Liu-Shindo](https://pubmed.ncbi.nlm.nih.gov/2508028/) | Greater cellularity was proposed as a reason to consider adjuvant therapy. A [prognostic comparison](https://pubmed.ncbi.nlm.nih.gov/10955458/) tests survival by phenotype. | Whether treatment benefit differs by phenotype requires different evidence. The available comparisons cannot settle that question. |

**A check against a false alarm.** In an illustrative group of 26, seven deaths before any censoring give 73.08% survival. Five subsequent censorings and two further deaths give 62.64%. Suppose just two patients with rhabdoid features entered follow-up and died first and ninth. The ordinary untied log-rank calculation gives expected events 0.493493, variance 0.464497 and two-sided normal p = 0.027074. Together these reproduce 73%, 63% and p = 0.0271. The example tests compatibility only. We cannot reconstruct the original analysis or infer any patient's history.

**Separate exposures from outcomes.** In the [knee case](https://pubmed.ncbi.nlm.nih.gov/10450885/), distal pancreatectomy does not establish the site of metastasis and the reported intervals do not identify duration of chemotherapy benefit. [Gross total removal](https://pubmed.ncbi.nlm.nih.gov/15581026/) establishes surgical extent without establishing durable control. In the [vulvar case](https://pubmed.ncbi.nlm.nih.gov/15992919/), the original describes myxoid disease and local excision. The six-month result is secondary. Retain prior downstream checks separately.

## Decisions and limits

Two AI readers per access decision found no specific remaining lead to free full pages as of 19 December. These 17 access decisions include 16 partial assessments and one inaccessible report. None qualifies as a full audit. No new Major finding survived review. This selected set cannot estimate the frequency of errors. Review was AI-only without human or experimental verification.

- Ranks 68, 84 and 85 move to Tier 2 by citation rank. The [pleural](https://pubmed.ncbi.nlm.nih.gov/1553915/) and [finger](https://pubmed.ncbi.nlm.nih.gov/11981607/) reports have diagnostic evidence. For the [thigh](https://pubmed.ncbi.nlm.nih.gov/2256420/) case, the resected specimen supports diagnosis, without a documented therapeutic result. Historical explicit diagnoses qualify for review independently of molecular confirmation. Restore clinical priority on clinical evidence.
- [Cytology Table 3, p 303](https://pubmed.ncbi.nlm.nih.gov/17676582/) separates the metastatic right groin from the primary buttock case in [Niemann](https://pubmed.ncbi.nlm.nih.gov/7534681/). Its single status field for [Domanski](https://pubmed.ncbi.nlm.nih.gov/14708728/) cannot rule out nodal involvement. [Source receipt 25](../2026-12-18-emc-recovered/sources.csv) identifies the version.
- Keep the [pineal case](https://pubmed.ncbi.nlm.nih.gov/8310804/) pending given unresolved intracranial mimics and outcome attribution. The [epiglottic report](https://pubmed.ncbi.nlm.nih.gov/1901157/) lacks an abstract. The [later Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC4727951/) cites four references for three cases, precluding individual attribution. It earns no scientific check. [Dissemination at autopsy](https://pubmed.ncbi.nlm.nih.gov/3953507/) supports a historical report of metastatic disease without establishing the cause of death.

## Reproduction and next work

Reused the [MED records](versions.csv), [publisher and service receipts](routes.csv), [Semantic Scholar](semantic.json), [index searches](indexes.json) and [earlier FT routes](../2026-12-19-emc-text-access/sources.json). The [new routes](sources.json) comprise a Lund catalogue record and 17 archive searches. Two searches located contents or indexes only. The others returned no matches. The Lund entry supplies identifiers without a manuscript. Failed and rate-limited requests provide no negative evidence. The Bologna and Florence access labels at rank 66 come from OpenAIRE. We corrected the index name in the review record. No case was closed on a failed request.

The prior 35 checks remain in place. The 82 new comparisons include all 56 routed checks. The 17 report challenges cover every access decision. The original series year agrees with the citation in the Oshiro example. The later table discrepancy remains under dosecheck-osh. The [earlier risk rows](../2026-12-17-emc-local/paioli/risk.csv) and [display receipts](../2026-12-17-emc-local/paioli/sources.json) support the survival tests. Run `python -B research/analyses/2026-12-19-emc-priority-cohorts/replay.py` from the repository root. Append the local source pool path to validate the cached responses. See [run log](run.csv) for throughput. Five previous checkpoints had zero new full audits. Their scope differs from the historical baseline. Attributable usage is unavailable.

**Next** work through the existing Tier 1 clinical and meeting reports outside the top 100. Start with the sunitinib update, surgical outcomes and the two pediatric versions. The only unfinished top-100 Tier 1 reports, ranks 27 and 48, already await specific evidence. Leave them on hold until a new lead appears.
