---
id: DOC-EMC-COMPARISONS-SURVREG-20261217
title: How many deaths would the trial survival figures require?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Check survival and mortality within each registry and compare definitions.
scope: Two linked adult trial result records and a separate pediatric comparison.
audience: [external reviewers, maintainers]
---

# How many deaths would the trial survival figures require?

The two registry reports of EZH-202 both give five deaths from all causes in a 32-person group that included EMC. **Five cannot describe all deaths in the survival analysis.** The three survival percentages together require 16 deaths by week 56 under the stated Kaplan–Meier method, including 10 by week 24. The paper's 22 deaths over longer observation are compatible with that finding. We cannot determine which patients died, the cause, or how the registry fields were populated. The EMC entries shown in the paper have stable disease as their best response. This check changes no individual outcome or treatment recommendation.

## Original comparisons

- [ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT02601950?tab=results), version posted 22 June 2025. Compare the group **Other INI1-Negative, cohort 3** in participant flow (death as a reason for stopping, 3), outcome 8 (overall survival at 24, 32 and 56 weeks) and Adverse Events, All-Cause Mortality (5/32). [Analysis plan, PDF page 37](https://cdn.clinicaltrials.gov/large-docs/50/NCT02601950/SAP_001.pdf#page=37) specifies time from first dose to death from any cause, censoring at last contact and Kaplan–Meier by cohort.
- [European results](https://www.clinicaltrialsregister.eu/ctr-search/trial/2015-002469-41/results), 23 February 2025, trial code EZH-202. Compare the overall survival rate endpoint against the two death rows under serious adverse events. Both registers describe collection of deaths up to 5.75 years from day one, separately from adverse event collection through 30 days after the last dose. The EU final analysis date is 28 September 2023, the primary completion analysis flag is No and the trial ended 26 February 2024. These dates leave room for different extracts. Identical values across two public displays do not establish independent confirmation.
- [Article](https://doi.org/10.1038/s41467-026-69708-2), Table 2, Fig 1C and [prior audit](../../2026-12-17-emc-checkpoint/perifosine/README.md). The five published groups 1, 2, 3, 4 and 7 give 23, 28, 22, 12 and 10 deaths respectively. The following check needs neither these counts nor assumptions about censoring at progression. Link all rows on this issue to perifosine-mortality.

| Group | Treated | All causes in each register | Deaths from adverse events in EU | Minimum deaths by week 56 using points alone |
|---|---:|---:|---:|---:|
| 1 | 32 | 9 | 9 | 20 |
| 2 | 33 | 2 | 2 | 9 |
| 3 | 32 | 5 | 5 | 16 |
| 4 | 14 | 3 | 3 | 9 |
| 5 | 62 | 8 | 8 | 8 |
| 6 | 69 | 6 | 6 | 9 |
| 7 | 18 | 2 | 2 | 4 |
| 8 | 7 | 0 | 0 | 3 |
| Sum | 267 | 35 | 35 | ≥78 |

An immediate check is group 8. Zero deaths would leave survival flat wherever observable. Yet the same group has 44.4% survival at week 56 and median survival of 49.6 weeks. This is another histology. The arithmetic difference between the columns cannot be interpreted as deaths missing from safety reporting.

**A plausible explanation with a direct source.** The [analysis plan §9](https://cdn.clinicaltrials.gov/large-docs/50/NCT02601950/SAP_001.pdf#page=23) and [safety section](https://cdn.clinicaltrials.gov/large-docs/50/NCT02601950/SAP_001.pdf#page=40) specify a separate summary through 30 days after last dose. Reasons include progressive disease, disease under study and unknown causes. A later summary specifically addresses treatment-related deaths. That design could yield a much smaller count than the survival analysis. A maximum trial duration of 5.75 years would not guarantee that each participant was followed in both fields until the same date. No document examined links the smaller numbers directly to this particular table. Keep the displayed inconsistency separate from its unresolved explanation.

All eight all-cause counts also equal the sums in the EU fatal term rows. Group 3 lists four under Death and one under Staphylococcal bacteraemia. None is designated treatment-related. A common filter or window is plausible. Neither shared coding nor a specific cause of the discrepancy is proved. The [pediatric US register](https://clinicaltrials.gov/study/NCT02601937?tab=results) and its [separate EU report](https://www.clinicaltrialsregister.eu/ctr-search/trial/2015-002468-18/results) give 90 all-cause deaths, with zero in the EU deaths resulting from adverse events summary and 14 fatal term entries. A fatal outcome and an event causing death can differ. Do not equate occurrences with people. This limited comparison also argues against assuming automatic field equivalence. It supplies no EMC enrollment count.

## How to verify the bound

Use ordinary unweighted Kaplan–Meier with a fixed group entering at first dose. Allow arbitrary losses to follow-up. A death with r people still at risk multiplies survival by (r−1)/r. Several simultaneous deaths expand into consecutive factors by cancellation. Censoring removes people from subsequent risk sets without changing the curve. This makes strictly decreasing integer risk sizes sufficient. No event times, identities, uniform censoring or reconstructed patient files are needed.

1. For group 3 start at 32. Enumerate every decreasing risk sequence whose product rounds to 68.8%, then all continuations reaching 56.3%, then 49.6%. Accept both rounding boundaries at ±0.05 percentage points. Prune only if another death would drop below the admissible band. There are 8,808, 4,536 and **two** surviving prefixes at the three successive steps. Both final paths use sizes 32 through 23, then 22 through 19, then either 18 and 15 or 17 and 16. That forces 10, 14 and 16 cumulative deaths. Exact products are 11/16, 9/16 and either 119/240 or 135/272. The first two require rounding that permits a half upward. Excluding the upper edge gives the same final two paths. Counting only the first landmark in isolation would throw away information.
2. As an independent check across all arms, work backwards from at least one survivor. Divide successive rounding bands conservatively to obtain a permissible multiplier interval [l, h]. If at least y people must remain for the subsequent segment, d deaths can multiply survival by no less than y/(y+d) and no more than (N−d)/N. Test all candidate d from ceil(y(1−h)/h) to floor(N(1−l)). Starting risk must reach both y+d and ceil(d/(1−l)). Search decreasing risks for a feasible product, pruning by the extreme products from consecutive factors. Once a starting size is feasible, larger death counts with lower bound at least that size cannot improve either minimum. Carry the smallest required start back and add the smallest death count per segment. Allowing extrema independently across intervals can only weaken the bound. These are conservative minima, no claim of sharpness across groups. For group 3 the steps require at least 10, 4 and 2 deaths. Doubling the rounding width still gives at least 16 here and leaves the same seven groups incompatible. The program also tests against every three-segment positive-drop partition with positive final survival for starting sizes 4 to 9 (1,524 tests).
3. Group 5 is inconclusive on that bound alone. As a sensitivity analysis only, assume conventional normal 95% complementary log-log limits with Greenwood variance. For each failure let a = log(r/(r−1)). By Cauchy–Schwarz on the integral of 1/x from r−1 to r, a² ≤ 1/[r(r−1)]. Hence (sum a)² ≤ D times the Greenwood sum for D deaths. The transformed interval width w equals twice the 97.5th normal percentile times the square root of that sum divided by sum a. Thus D ≥ (2z/w)². Widen each endpoint by the full rounding allowance. Group 5 then requires at least 25 deaths. Keep this separate because the posted transformation does not establish every variance detail.

## Two apparent problems that have explanations

- In cohort 3 the paper counts three deaths as first events for progression-free survival. They combine with 23 progressions to make 26 events. Someone dying after progression can add a death to overall survival without adding another progression-free event. The separate flow count of three is no proof of identical individuals.
- Cohort 2 appears to improve from 15.2% progression-free at week 16 to 15.9% at week 24. [The analysis plan on PDF page 33](https://cdn.clinicaltrials.gov/large-docs/50/NCT02601950/SAP_001.pdf#page=33) counts missing assessments as failures at week 16. Week 24 uses Kaplan–Meier. These values are not two points on the same curve.

## Remaining checks and next step

[All endpoint cells](endpoints.csv) and [bounds](mortality.csv) accompany the [coverage log](coverage.csv). Compare the three primary and seven secondary endpoints across groups. Infer integer numerators only where the proportion and exact binomial interval both agree. Preserve Kaplan–Meier estimates as such. EU 99999 codes correspond to unavailable US limits. No durations are assigned to groups with no responders. The survival summaries cannot reproduce exact patient follow-up. The age field also needs version context. Compare [protocol amendment 11, PDF page 51](https://cdn.clinicaltrials.gov/large-docs/50/NCT02601950/Prot_000.pdf#page=51), [French E.3](https://www.clinicaltrialsregister.eu/ctr-search/trial/2015-002469-41/FR), [GB E.3](https://www.clinicaltrialsregister.eu/ctr-search/trial/2015-002469-41/GB) and [cohort 5 Methods](https://pubmed.ncbi.nlm.nih.gov/33035459/). Seven adolescent enrollees cannot be judged against the latest minimum age alone.

The two AI approaches to cohort 3 were developed separately. The second reader saw the question before enumerating risk sets. These are exploratory checks following the earlier disparity. A human statistician should reproduce the enumeration from outcome 8. Next seek public results histories, mortality definitions, numbers at risk, linked trial reports and separate table cuts. Verify how later follow-up after discontinuation and rollover was assigned. Preserve the survival endpoint and flag the mortality field pending that evidence. No public notice settling this question was identified.

Run check.py alone for the integer searches and sensitivity checks, then with the raw directory to verify the source hashes, trial and age comparisons, flow, baseline, event terms, endpoint rows and binomial intervals. The archive excludes third-party articles and raw downloads.
