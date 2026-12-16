---
id: DOC-EMC-SURGICAL-SERIES-11CM
title: What the 11 cm cutoff meant in a surgical series of 13 people with EMC
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Test whether the wording of the size comparison changes its interpretation.
scope: Public reports of the Ankara surgical series and the subsequent use of its cutoff.
audience: [external reviewers, maintainers]
---

# The analysis included tumors measuring exactly 11 cm

**Suggested wording.** In this study, people whose tumors measured **at least 11 cm** had shorter observed survival than those with smaller tumors. The authors chose the dividing point using these same 13 people. The study cannot tell us that risk changes abruptly at 11 cm or establish a rule for clinical decisions.

The [Discussion on p. 1188](https://journals.tubitak.gov.tr/cgi/viewcontent.cgi?article=5450&context=medical) says “above 11 cm.” That leaves out two tumors listed as exactly 11 cm in [Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC10387953/). Results, Figure 3 and Table 3 all include the boundary. The [earlier meeting report](https://boneandjoint.org.uk/article/10.1302/1358-992X.2020.11.005/xml) explicitly includes it too. That report appears to describe the same series and adds no independent patients.

## Why the distinction matters

| Reading of larger group | Group size | Recorded deaths in group | Two-sided survival comparison P |
|---|---:|---:|---:|
| At least 11 cm | 6 | 5 | 0.0142 |
| Above 11 cm | 4 | 4 | 0.0803 |

Only the first reading reproduces the paper’s log-rank P of 0.014 and the [Figure 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC10387953.1/turkjmedsci-52-4-1183f2.jpg) classification numbers. Five of seven people with a recorded death were in the larger group (71.4%). Five of the other six were in the smaller group (83.3%). The two predictive values round to 83% and 71%. These concern death recorded at variable follow-up times. They cannot supply a five-year risk for a patient.

**Alternative explanations tested.** The wording could be shorthand. Underlying sizes may be more precise than the printed centimeters. Trying all four allocations of the two boundary observations leaves only the inclusive grouping matching the displayed classification numbers. The log-rank calculations use the Table 1 order of events, treat Ex as death and blanks as censored, and count an event before a same-month censor. Adding ten months to all times changes neither P value. Moving the tied censor just before the death gives 0.0166 and 0.0900. The contrast still crosses the paper's 0.05 threshold. This does not show the authors ran the second analysis, or that statistical significance identifies a clinical difference.

**A separate statistical sensitivity.** The area under the receiver operating characteristic curve is reproducible. Counting larger tumors among recorded deaths as favorable to discrimination and giving tied pairs half credit yields 34.5/42 = 0.821. Figure 2 shows P = 0.045. As a sensitivity check, assign seven recorded deaths to the 13 fixed sizes every possible way. In 95 of 1,716 assignments the area is at least as far from 0.5 as observed in either direction (P = 0.0554). This exact test assumes the binary labels are exchangeable. It ignores observation time and is distinct from the survival comparison. Test choice and rounding can matter in a small study. The paper names SPSS 22 but provides insufficient detail to identify the test generating 0.045. An [independent AI reanalysis](receipt.txt) reproduced the published value to three decimal places using a large-sample normal approximation. This is evidence against labelling that value an error. The nearest point to perfect sensitivity and specificity selects ≥11 cm while maximizing their sum selects ≥12 cm. The reported grouping can be reconstructed even though the selection rule remains uncertain. [Second implementation](crosscheck.py).

## Other results and limits

- [Checks and locators](checks.csv) cover clinical counts, uncertainty, labeling, prognosis and related reports. The maximum age is 73 in prose versus 75 in both tables. The tables support 28–75. Follow-up is reported on two scales ten months apart. The male and no-recurrence rows each place the median on the wrong side of the five-year estimate under the usual definition. The curves can only stay level or fall. For example, survival at 60 months cannot be 56.3% if it reached 50% at 56 months. Neither conflicting cell can be selected for replacement from that pair alone.
- Replayed the [version checks](../../2026-12-14-emc-japan/turkey/README.md) against cached originals, [survival calculations](../../2026-12-14-emc-japan/timing/README.md) against the original XML and [plot calculations](../../2026-12-14-emc-japan/survfig/README.md) from saved landmarks. Their 51.8% at five years is consistent with the figures and 34.5% with the tabular times. Time zero is unknown. Neither estimate is verified against clinical records. The [pathology and overlap assessment](../../2026-12-14-emc-japan/pathology/README.md) remains relevant. All 13 histologically diagnosed cases were retained. Molecular confirmation, exact treatment timing, lung response and individual toxicity remain unavailable. The paper explicitly lacks functional outcome scores.
- [Sources](sources.json) identify original files, dates and hashes. The 14 December PubMed, Crossref and Europe PMC checks and 16 December 2026 title-notice and meeting DOI checks found no linked correction. PMC XML lists no supplement. These searches can miss unlinked updates.
- The six indexed citing records match the [earlier forward investigation](../../2026-12-14-emc-japan/forward/README.md). We checked the five available article texts for the cutoff, including their citation contexts. None of those passages repeated it. The imaging paper's abstract is insufficient and its full text remains pending. Other index discrepancies and indirect citations remain open.

**Shelve the standalone paper** on this series. Keep the wording correction for the broader review. Existing investigations had already noted the wording, timeline and age concerns. The new tests quantify the impact of the threshold and check Figure 2. This is an AI check of a targeted report, with human adjudication pending. Before promotion, check the original sizes, analysis specification and survival output if available, retrieve the unresolved citing text, and complete secondary-claim verification across the paper.

Run `python -B check.py` offline or `python -B check.py DIRECTORY` with the public originals. Figure 2 labels were read visually from the archived JPEG. The archive check verifies its hash. Public originals are stored outside the repository.
