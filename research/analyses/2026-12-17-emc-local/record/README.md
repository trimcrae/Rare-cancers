---
id: DOC-EMC-LOCAL-RECORD-20261217
title: Where does 41.6% belong, and what happened in the lungs?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Separate any relapse from local recurrence after surgery and distinguish lung observations from overall progression.
scope: Two complete case reports, selected comparisons in four reports, linked sources and uncertainty. AI review only.
audience: [external reviewers, maintainers]
---

# Where does 41.6% belong, and what happened in the lungs?

**Use counts and identify the group.** R1 means that a surgeon removed all visible tumor but tumor was present at a microscopic margin. Two papers explicitly provide counts for local recurrence after R1 surgery.

| Primary observation | Best reading | What cannot be concluded |
|---|---|---|
| [Drilon](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/) treatment outcomes, paragraph 2 | 3 of 12 after R1 (25%). The R0 and R2 comparisons are 2/24 and 5/7. | Only 43 of 73 with curative treatment have a known margin. No fixed time attached to these fractions. |
| [Chiusole](https://pmc.ncbi.nlm.nih.gov/articles/PMC7308468/#T2) Results and Table 2 | 5 of 12 after R1 (printed 41.6%, about 41.7%). Seven of 12 developed metastases. | The two counts could overlap. The table cannot tell us how many had both events. |
| [Gusho](https://pubmed.ncbi.nlm.nih.gov/35962783/) abstract | 25 relapses in 60 people (printed 41.6%), of whom 18/60 had locoregional recurrence. | No separate R1 rate is visible in this abstract. Full tables remain unavailable. |

A [2025 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12504171/) explicitly assigns the 41.6% R1 value to Gusho in the paragraph on resection margins. [Wąż and colleagues](https://journals.viamedica.pl/oncology_in_clinical_practice/article/download/108816/86091#page=5) use the same two references together for 25% to 41.6%. Treat this as one attribution question. There is a direct source for the high end in Chiusole. Finding that match does not identify the writers' source. Of all integer fractions with denominators 1–60, none rounds to 41.6% to nearest tenth. Truncation produces five possibilities, including **both** 5/12 and 25/60. An independent R1 subgroup in Gusho remains possible. Do not pool the two small margin groups, present them as a personal risk range or infer a benefit from more extensive surgery.

### Two other surgical findings

* The R0 metastatic count in Chiusole is four among 26. The table says 15.2%. The abstract and Results say 15.4%, which matches the counts. The R0 local count of two is a separate outcome. Of the 49 curative-intent patients, 14 had local recurrence and 20 developed metastases. If the extent counts refer to those same 49, the 11 outside R0 and R1 must account for seven local and nine metastatic events, with at least five people experiencing both. This is possible. Baseline metastases and missing margins complicate individual assignment.
* Gusho describes 44 primary cases and 12 locoregional recurrences at 30.0% in that subgroup. Twelve out of 44 is 27.3%. **Forty** is the only denominator through 44 yielding 30.0% from 12 under rounding or truncation. A different assessable set could explain it. The abstract does not say that four people were excluded. The reported adjusted associations for radiation and chemotherapy can reproduce the rounded intervals and tests. The authors themselves flag confounding. No causal treatment claim follows.

### The earlier distant relapse question

The [buttock report](https://pmc.ncbi.nlm.nih.gov/articles/PMC12376927/) cites Gusho alone in the sentence about over 80% developing new distant disease despite complete resection. Even allowing overlap between local and distant events, a common complete partition of 25 relapses into those categories with 18 locoregional allows 7–25 distant cases. A proportion over 80% with at most 25 events would require at most 31 patients. This cannot be the observed proportion of all 60 or all 44 primary cases under those assumptions. A time-dependent probability or a narrower group could differ.

The US bibliography includes [Paioli](https://doi.org/10.1245/s10434-020-08737-7). The [earlier comparison](../../2026-12-17-emc-eribulin/gluteal/README.md) and [new diagram checks](../paioli/README.md) distinguish removal of metastases from surgery for primary disease. The full US text is needed to trace whether a metastasis-specific observation was transmitted. This extends gluteal-35 under its existing root. The [12 citing records](passages.csv) include ten accessible contexts. The 8 PubMed, 10 Semantic Scholar and 6 OpenCitations hits all fall within the OpenAlex 12. These are citation links, with two passages still unavailable.

### What was actually observed on treatment?

[Omote](https://pmc.ncbi.nlm.nih.gov/articles/PMC9831112/) reports control of lung metastases during pazopanib alongside enlargement of a pelvic tumor. Neither a lung diameter series nor formal overall response criteria are supplied.

| Event in Case presentation | Interval check |
|---|---|
| November 2019 surgery and January 2020 postoperative radiation | Distinct from salvage treatment. Three years of local control by January 2023 could refer to the original site. |
| July 2020 pazopanib | First systemic drug for known recurrent disease in the abstract sequence. |
| April 2021 pelvic radiation after enlargement | 17 calendar months after surgery. Discussion says seven. This could reflect recurrence before treatment, or another course, but neither explanation is documented. |
| October 2021 effusion and mediastinal nodes | 15 months from first drug initiation. Pelvic growth was treated by month nine. The date of switching drugs and the rule for progression are missing. |

Preserve the authors' stated 15 months with this limitation. The month-nine observation cannot supply a replacement progression time. The abstract and conclusion describe recurrence outside the initial field. The Discussion may instead refer to the second field. Keep the two radiation schedules exactly as printed pending plan review. The second-line doxorubicin interval, effusion improvement during eribulin and later trabectedin use describe different outcomes. The grouped first-line citation in the review at CR85 does not turn this patient's doxorubicin into first-line therapy. Two of four citing passages were accessible.

[The thigh case](https://pmc.ncbi.nlm.nih.gov/articles/PMC9827227/) reports postoperative treatment and a reassuring examination and MRI at two years. The exam and MRI sizes before surgery represent different assessments. There is no demonstrated shrinkage from that comparison. Use the pathology diagnosis with a flag on the introductory wording and absence of molecular confirmation. Both indexed citing contexts were checked.

### Scope and reproducibility

The [comparison ledger](checks.csv) and [coverage file](coverage.csv) identify every section, figure, outcome, citation boundary and open item for both cases. Figures were visually compared by AI. Original slides and acquisition data were unavailable. The US series, Chiusole and the two later margin reports remain partial. A separate AI reading checked the margin comparison and the Omote chronology. Human verification remains pending.

See [sources and hashes](sources.json). Crossref targeted updates for the US, Italian, two later margin papers and Omote returned zero, with an alternate encoded Omote query after a rate limit. Xia has no DOI in the linked PubMed metadata and no indexed correction identified there. These searches cannot exclude silent changes. The linked [staging reference](https://pubmed.ncbi.nlm.nih.gov/19367689/) carries a notice on carcinoma staging, separate from this case. No disease-specific public correction is established.

Run `python -B check.py` for arithmetic checks. Supply a keyed raw archive directory to verify source inputs and comparisons, including PDF text with Poppler. Exact figure and passage interpretation still needs independent inspection. Next obtain the US surgical eligibility flow and margin table, then compare the original case treatment dates and radiation fields against any public addendum.
