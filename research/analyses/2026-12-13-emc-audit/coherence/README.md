---
id: DOC-EMC-CHIUSOLE-AUDIT
title: Can the second-line disease control rate be recovered?
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Reconcile the reported treatment lines with all compatible integer counts.
scope: One retrospective two-institution study of EMC.
audience: [external reviewers, maintainers]
---

# Can we reproduce 46.1% disease control?

**No, if the total and the component rows refer to the same assessable patients and use the same definition.** [Chiusole and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC7308468/) reported this percentage after a second treatment regimen in the abstract, Results and Table 3. These are three locations for one result. An independent reading of the [journal PDF](https://www.frontiersin.org/journals/oncology/articles/10.3389/fonc.2020.00828/pdf) gave the same counts as the XML. Results are on printed page 3 and Table 3 on page 4. Methods on page 2 mention RECIST 1.1 for measurable metastatic disease. The exact rule for counting disease control is unclear.

## Reconstruct the first line as a check

For this test, disease control means a complete or partial response or stable disease as the best recorded result. Assume that each person contributes once per line and that the groups partition that line. Each group may include people who were treated but could not be assessed.

| Treatment | Treated | Published | Compatible controlled / assessed |
| --- | ---: | ---: | ---: |
| Anthracycline | 11 | 60% | 6/10 |
| Oral cyclophosphamide | 4 | 25% | 1/4 |
| Other | 5 | 50% | 2/4 |
| **First line** | **20** | **50%** | **9/18** |

The paper explicitly identifies ten assessable patients in the first group. The other denominators follow from the counts, rates and the assumptions. Using 20 as the denominator for all treated patients would miss the reconciliation.

## Apply the same test to the second line

| Treatment | Treated | Published | Compatible controlled / assessed |
| --- | ---: | ---: | ---: |
| Anthracycline | 3 | 0% | 0/3 |
| Trabectedin | 3 | 66% | 2/3 |
| Other | 7 | 28.5% | 2/7 |
| Pazopanib | 1 | 100% | 1/1 |
| **Sum of components** | **14** | | **5/14** |
| **Published overall** | **14** | **46.1%** | **6/13 only if truncated** |

The rows imply 35.7%. **Do not substitute this for the published result.** Every fraction from 0/1 to 14/14 was considered at the precision of its cell, allowing ordinary rounding or dropping extra digits separately for each cell. No fraction with denominator up to 14 rounds conventionally to 46.1%. Even allowing one percentage point of error in every displayed rate leaves no common solution.

A separate check drops all the subgroup percentages. The wording specifies five stable outcomes and eight progressions, counting “progression in all other patients” as five of the seven on other regimens. The third trabectedin outcome is unclear.

| If the unclear outcome was… | Fraction | Rate |
| --- | ---: | ---: |
| Unassessable | 5/13 | 38.5% |
| Progression | 5/14 | 35.7% |
| Disease control | 6/14 | 42.9% |

Reaching 6/13 would require both an additional control and exclusion of a reported progression under this reading. Counting only traditional chemotherapy and dropping pazopanib also fails. A different eligibility set, time window, classification of response, or an unstated exclusion could change the calculation. No linked correction was evident in the retrieved Europe PMC record or Crossref relations. These sources can miss updates.

## What would settle it

Ask for aggregate counts by second-line regimen for complete response, partial response, stable disease, progression and unassessable status, with the rule and assessment window for inclusion in the overall rate. No patient records are needed. This is a narrow clarification candidate. The study cannot determine how patients would have fared without treatment.

Run `python check.py` to test [the transcribed inputs](groups.csv) offline. Zeros in the two total rows are lower bounds without information from the components. With the archived XML, `python check.py --xml PATH` also verifies the exact digest and every displayed cell in Table 3. The narrative constraints are manually abstracted. [Retrieval details](sources.json) and [forward citation search](../forward/README.md).
