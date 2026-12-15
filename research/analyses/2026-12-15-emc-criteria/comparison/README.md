---
id: DOC-EMC-CHOI-OVERLAP
title: How many Choi responses could be explained by the plotted size changes?
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Test the extent of disagreement between scan methods when assessments are missing.
scope: All initial phase II soft tissue diagnoses, with a separate interpretation for four EMC cases.
audience: [external reviewers, maintainers]
---

# What an imaging response can mean

**At least 16 of the 25 people classified as partial responders by Choi criteria would have been classified as stable or progressing by RECIST if both analyses drew from the 49-person efficacy group.** This result concerns all diagnoses in that trial. No published table we found identifies which EMC participants had both assessments.

## A lower bound without pairing individual scans

[Figure 1 and Results, pp. 3–4](https://pmc-oa-opendata.s3.amazonaws.com/PMC7674086.1/PMC7674086.1.pdf#page=3) show 52 phase II entrants, 49 in the efficacy analysis, 46 assessed by RECIST and 40 by Choi. RECIST counts were one complete and five partial responses, 33 stable and seven progressing. Choi counts were 25 partial responses, ten stable and five progressing. The flowchart places both assessments under the group of 49. The methods define radiologically evaluable patients more broadly by at least one assessment in the intention-to-treat population.

Among 49, at most six of the 25 could be RECIST responders and at most three could be missing RECIST assessments. That leaves at least 16 with a recorded nonresponse, including at least nine stable because only seven progressed. We tested all possible distributions of the 25 across these categories.

| Assumption about the source population | Minimum classified stable or progressing by RECIST | Minimum stable by RECIST |
|---|---:|---:|
| Both assessment groups within 52 entrants | 13 | 6 |
| Both within 49 per protocol, as drawn | 16 | 9 |
| All 40 Choi cases also evaluated by RECIST | 19 | 12 |

The upper row makes the fewest assumptions. The lower row requires a relationship the article does not establish. These are constraints on counts, with no estimate of which method better predicts benefit.

## Does lowering the shrinkage threshold explain all 25?

[Protocol version 8, p. 50](https://euclinicaltrials.eu/ctis-public-api/documents/2024-514776-40-00/081464dc-a989-47db-8751-8540302b10c4/download) allows a Choi partial response based on a fall of at least 10% in measured size **or** 15% in CT density, subject to other rules. [The protocol history](../registry/README.md) matters because this version postdates the initial data cutoff.

[Figure 2, p. 6](https://pmc-oa-opendata.s3.amazonaws.com/PMC7674086.1/PMC7674086.1.pdf#page=6) mixes 14 phase Ib and 46 phase II participants. The chart has 11 progressing, 34 stable bars, two asterisks for unchanged size, 12 partial and one complete response. Counting the asterisks with stable results reconciles both phases. The size change alone cannot classify someone as stable.

- Even including borderline bars, at most 25 of 60 could show a decrease of at least 10%. Seven partial responses belonged to phase Ib. All partial response bars clearly pass this size threshold. At most **18** such bars remain for phase II.
- Allow every phase II person missing from the chart to have met the size threshold. That accounts for at most 18 + 3 = 21 of the 25 Choi responses in the 49-person interpretation. **At least four would need another explanation**. The minimum becomes one among 52 entrants or seven if every Choi case is in the chart.
- These last bounds require the plotted change to capture the largest relevant decrease for the same measurements. The caption does not guarantee this. A change in density, different lesions, readers, scan dates or choice of plotted visit could explain the difference. No count of density-only responses is established.

## The four EMC cases

The [review](https://www.mdpi.com/2072-6694/12/9/2703) gives one RECIST and two Choi partial responses among four. If both concern the same four, that could mean two or three different responders. The [original paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/) confirms a single EMC partial response by RECIST. The [interim abstract](https://doi.org/10.1093/annonc/mdz283.002) lacks a Choi breakdown by diagnosis. Its 13 central RECIST progressions among 43 fall to seven among 46 in the full report. Simply appending three assessments to the earlier table cannot do that. At least six earlier progressive classifications would have to change or leave the analysis if these tables use comparable categories. The reason is unknown. The abstract and paper cannot be treated as independent patients or a fixed list with three additions.

The three EMC arrows in [Figure 3](../esmo/README.md) describe the last central assessment without progression. They make later assessment plausible. Best response evaluability by each method and lung involvement are not identified. Do not turn the two Choi responses into extra people, a lung result or a guaranteed response denominator.

## Verification

[Plan](plan.txt) · [Size chart readings](size.csv) · [Primary records and hashes](sources.json). In the 1,033 by 583 image we sampled 60 centers at equal intervals from x = 84 to 994, including the two zero markers. We used the printed legend, y = 355 for zero and 531 for a 100% decrease. We moved the centers by two pixels, used three color thresholds and allowed each bar end and both scale positions two pixels of error. This tests image precision only. Run `python -B check.py` offline. Add a raw directory for source and image checks. An independent reader should verify the bars and seek the paired assessment table before any method comparison in a paper.
