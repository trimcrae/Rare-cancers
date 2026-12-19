---
id: DOC-EMC-CLINICAL-DENOMINATORS-20261219
title: Can the reported recurrence counts explain the survival estimates?
kind: memo
status: live
date: 2026-12-19
last_verified: 2026-12-19
purpose: Test recurrence denominators, local and distant events and radiological response.
scope: Packet 54. Four existing Tier 1 reports through 15 December 2026.
audience: [maintainers, external reviewers]
---

# Can the reported recurrence counts explain the survival estimates?

**Both US series admit plausible survival calculations.** The abstracts cannot establish the actual risk sets. Treating recurrence counts as five-year risks would misrepresent what patients can learn from these studies.

[Five source checks](evidence.csv) · [Coverage](coverage.csv) · [Independent challenges](challenge.csv) · [Report decisions](decisions.csv) · [Impact](impact.csv) · [Tracker](../../emc-review-progress/README.md)

## Two tests that could have exposed a contradiction

The schedules below are mathematical examples. They reconstruct neither patients nor dates. All participants contribute their observed time until an event or censoring. A censor removes someone only from later risk sets.

**[Gusho and colleagues](https://pubmed.ncbi.nlm.nih.gov/35962783/), Results.** Among 60 patients the authors report 25 relapses and 41.4% five-year recurrence-free survival. Suppose that all 60 entered together, only relapse counted as an event and survival used the ordinary Kaplan–Meier estimator. At most 25 failures can contribute by five years. Moving a censor ahead of a failure reduces the risk set at that failure and lowers the survival estimate. Even putting 17 censors first and counting all 25 failures would leave 18/43 or 41.86% recurrence-free. Eighteen early censors suffice. Three failures followed by 18 censors and 22 failures give (57/60) × (17/39) = 41.41%. Death as an event or another starting population could change this bound.

The separate primary-tumor figure still needs its denominator. Twelve of 44 is 27.3%. Twelve of 40 would give 30.0%, but the abstract does not establish that four patients were excluded. The loss of treatment significance in the primary subset does not distinguish confounding, effect modification and lost precision. Keep the [earlier cohort checks](../2026-12-17-emc-local/evidence.csv) with these qualifications.

**[Brodsky and colleagues](https://pubmed.ncbi.nlm.nih.gov/36825763/), Results.** Of 15 documented recurrences after surgery, 11 were metastatic. The proportion describes the patients who recurred. The number who underwent surgery is missing. If the surgical population was 15–34 and the two recurrence counts capped the corresponding failures, the five-year survival figures cannot be simple fractions of a common denominator.

| Postoperative result | Crude fractions compatible with those caps | Example with one common censor |
|---|---|---|
| Disease-free survival 43% | 9/21 or 10/23 | (14/20) × (8/13) = 43.08% |
| Metastasis-free survival 53% | 8/15, 9/17 or 10/19 | (16/20) × (10/15) = 53.33% |

Start the example with 20 patients. Four have a first distant recurrence and two a first local recurrence. One event-free patient then leaves observation. Five more first distant recurrences occur by year five. Patients with a local recurrence remain under observation for distant disease. Two further distant and two local first recurrences after five years yield the reported totals. The fit cannot establish how many actually had surgery. The 43% progression-free estimate at one year starts with first-line therapy for metastatic disease and answers a different question.

## Two case reports

| Published observation | What the sources support | What remains unknown |
|---|---|---|
| [Rahman](https://doi.org/10.4103/joasis.joasis_6_26) reports two disease-free years and describes reductions in local and distant recurrence. | In [listed reference 10](https://pmc.ncbi.nlm.nih.gov/articles/PMC7771031/) combined therapy was associated with better ten-year local control. Five-year distant metastasis-free survival was 67% with combined treatment and 75% with surgery alone (Table 2, P = .91). | The comparison establishes neither distant benefit nor harm. The case paper’s exact attribution is unavailable. Follow-up itself was never compared as a preventive intervention in this series. |
| [Ravisankar](https://doi.org/10.9734/aorj/2026/v9i1159) describes possible partial regression during chemotherapy before the diagnosis changed. | In the [HAL abstract](https://hal.science/hal-05886264) the longest reported dimension fell from 16 to 14 cm. If comparable and rounded to the nearest centimetre, the largest possible decrease is bounded by 1 − 13.5/16.5 = 18.18%. | For a single matched target that remains below the [RECIST 1.1 threshold](https://recist.eortc.org/wp-content/uploads/sites/4/2015/03/RECISTGuidelines.pdf) of 30%. The abstract names no response rule. Keep qualitative shrinkage and withhold overall classification. |

The original [Bishop series](https://pmc.ncbi.nlm.nih.gov/articles/PMC7771031/) also constrains the possible link between local and distant relapse. In the Results section, 15 patients recurred, five locally and 13 distantly, including 12 with lung involvement. If these are patient counts within the same 15, at least three and at most five patients belonged to both local and distant sets. **At least eight of the 13 distant recurrences and at least seven of the 12 lung recurrences occurred in patients without a recorded local relapse.** Two nodal recurrences need not be distinct from the other groups. Patient-level dates are missing. The counts cannot establish the order of events in those who had both or whether better local treatment could reduce distant risk. The original authors recommended combined treatment. A recommendation and a measured treatment effect carry different evidentiary weight.

## Verification and remaining work

The [search receipts](sources.json) document 24 requests, including 22 saved responses. The Deep Blue request failed and one DataCite title request timed out. Neither supplies negative evidence. [Twelve reused entries](versions.csv) include two MED records, deposited abstracts and the original comparator. Earlier checks are identified in the coverage table. The [run log](run.csv) distinguishes new comparisons from completion credit.

Four independent AI readers each challenged one report using public sources. All five comparisons and both access decisions received independent review. The two cohort searches met the current access stopping rule. The case reports have affirmative open-access indications but no verified article files. Both stay unfinished pending a working version. No new Major finding, full audit or clinical recommendation follows. No human or experimental validation is claimed.

Run `python -B research/analyses/2026-12-19-emc-clinical-denominators/replay.py` to check the calculations, decisions and receipt links. Append `/workspace/scratch` on the original machine to verify cached bytes. The raw files remain outside Git.

**Next** check the French pelvic thesis at rank 409 against the 2018 case at rank 296 for matching treatment dates. Keep a possible shared patient separate from the two report records. Pursue a new source for the prognostic methods at rank 134. Skip unchanged access failures.
