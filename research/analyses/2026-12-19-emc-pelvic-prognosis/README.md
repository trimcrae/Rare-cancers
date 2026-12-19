---
id: DOC-EMC-PELVIC-PROGNOSIS-20261219
title: Can four p53-positive cases explain the observed Ki67 difference?
kind: memo
status: live
date: 2026-12-19
last_verified: 2026-12-19
purpose: Test prognostic overlap, duplicate case evidence and attribution of treatment outcomes.
scope: Packet 55. Ten existing Tier 1 records through 15 December 2026.
audience: [maintainers, external reviewers]
---

# Can four p53-positive cases explain the observed Ki67 difference?

**They cannot fully explain the difference in observed disease deaths if the same 27 people contributed to both analyses.** The tables alone cannot show whether Ki67 predicts a patient's survival independently of other factors.

[Comparisons](evidence.csv) · [Coverage](coverage.csv) · [Independent checks](challenge.csv) · [Access decisions](decisions.csv) · [Impact judgments](impact.csv) · [Tracker](../../emc-review-progress/README.md)

## What the tables allow

[Giner et al.](https://pubmed.ncbi.nlm.nih.gov/36376703/) report 31 stained tumors, with 14 above 5% Ki67 and 17 at or below that threshold in [Table 1](https://link.springer.com/article/10.1007/s00428-022-03453-x/tables/1). The two marker comparisons in [Table 2](https://link.springer.com/article/10.1007/s00428-022-03453-x/tables/2) each sum to 27. Keep the eight disease deaths apart from the ten deaths from all causes.

Six of 12 in the higher Ki67 group and two of 15 in the lower group died of disease. All four p53-positive patients died of disease and had local and distant events. If the same people and marker classifications apply throughout, at most two p53-positive patients could have had low Ki67. Subtracting all four leaves just three possible allocations.

| p53-positive cases with high Ki67 | Disease deaths, high vs low among p53 negatives | Local events, high vs low | Distant events, high vs low |
|---:|---:|---:|---:|
| 2 | 4/10 vs 0/13 | 7/10 vs 7/13 | 7/10 vs 7/13 |
| 3 | 3/9 vs 1/14 | 6/9 vs 8/14 | 6/9 vs 8/14 |
| 4 | 2/8 vs 2/15 | 5/8 vs 9/15 | 5/8 vs 9/15 |

The smallest crude difference for disease deaths is 11.67 percentage points, rounded. For either other outcome it is 2.50 points. Matching totals need not mean the same people experienced local and distant events. Different sets of 27 could invalidate the exercise. The published Ki67 P values of .030 for disease-specific survival, .082 for local recurrence-free survival and .169 for metastasis-free survival apply to the original comparisons. The time ordering, censoring and adjustment required to estimate survival after removing four patients remain unavailable. This sensitivity analysis changes no treatment recommendation.

## Two publications, probably one observation

The [French journal record](https://latunisiemedicale.org/index.php/tunismed/en/article/view/3343) and the [Rabat thesis](https://doi.org/10.83129/toubkal-10682) describe an 18-year-old woman with five months of pelvic pain, an infiltrative pelvic mass, surgical biopsy, incomplete removal because of depth and radiation. Two of the three [article authors](https://pubmed.ncbi.nlm.nih.gov/30325000/) match [thesis collaborators](https://toubkal.imist.ma/server/api/core/items/8c1e5763-6742-45af-bfe4-0f42ce9ee00b) by surname and initial. The article adds normal staging. Its French observation describes what happened and the bilingual conclusions describe typical treatment. Keep incomplete resection for this patient.

Preserve both reports in one probable case cluster. Reused wording could explain the match. There is no definitive identifier or demonstrated double count in an effect estimate. Four years between publications supplies no follow-up.

## Other clinical safeguards

- [Mavrogenis](https://pubmed.ncbi.nlm.nih.gov/19309044/) describes multiple lung nodules detected before primary resection and about twenty removed one month later. Histology supports metastasis. The two-year disease-free observation does not establish survival benefit, cure or positivity of every nodule. A background fusion fraction also depends on the denominator. [Okamoto](https://pubmed.ncbi.nlm.nih.gov/11679947/) found 12 EWS-CHN in 18 tested or 15 with one of the detected fusions. Giner reports 19 EWSR1 and seven TAF15 among 31 cases. Neither comparison establishes a universal minimum or the genotype in this surgical case.
- [Yi](https://pubmed.ncbi.nlm.nih.gov/15157219/) describes excision, urethroplasty and combination chemotherapy. The three-year outcome in [Ibrahim, p. 425](https://pubmed.ncbi.nlm.nih.gov/25550031/) remains secondary. The adjacent named drugs belong to a different patient. [Testicular involvement](https://pubmed.ncbi.nlm.nih.gov/18308379/) presented four years after surgery and three local recurrences. The date of first distant spread is unknown.
- [Two irradiated patients](https://pubmed.ncbi.nlm.nih.gov/12909830/) had one regression and one EMA-positive stain. Four assignments fit these counts. The stain and regression may belong to different patients. A [French neck case](https://pubmed.ncbi.nlm.nih.gov/16337717/) reports regional nodes in its title. A pelvic article citing it adds no nodal event. The [E752 poster](https://doi.org/10.1016/j.ijrobp.2017.06.2411) title and [Wilson citation](https://doi.org/10.2106/jbjs.cc.18.00458) do not establish response magnitude, timing or repetition of the claim.
- Match [Rao](https://pubmed.ncbi.nlm.nih.gov/11917595/) by author in [Sharma Tables Ia and Ib](https://pmc.ncbi.nlm.nih.gov/articles/PMC9248243/). Row 18 in Ia maps to row 21 in Ib. Row 18 in Ib describes Beltaos. Retain mastectomy as secondary for Rao and avoid importing the other patient's radical operation or drugs. The [earlier comparison](https://pubmed.ncbi.nlm.nih.gov/17676582/) supports chest wall presentation.

## Reproduction and stopping decisions

Run `python -B research/analyses/2026-12-19-emc-pelvic-prognosis/replay.py` from the repository. It uses the [published table transcription](../2026-12-17-emc-comparisons/subtype/endpoints.csv) and [42 source versions](versions.csv). With the private workspace cache path as an optional argument it verifies local public bytes and the French passages. Source files stay outside Git.

[47 additional routes](sources.json) yielded 39 responses with digests and eight inconclusive failures. Two archived pages only redirected. No new complete text emerged. Prior publisher, repository and index evidence plus independent checks support ten access closures. A failed request alone carries no such implication. Nine reports remain partial and the poster remains inaccessible. Eligibility remains pending for the neck letter and poster. Each report has a specific reopening trigger. Neither closing access nor resolving two eligibility judgments earns a full audit.

The [run log](run.csv) records 12 comparisons, including two beyond the 20 routed tasks, and ten access challenges. Five conditional groups received binary review. No new Major finding. All decisions are AI assessments. Next test the treatment claims at ranks 129 and 330 and the MRI analyses at 227 and 310.
