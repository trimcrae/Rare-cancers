---
id: DOC-EMC-CLINICAL-SERIES-20261219
title: Chemotherapy response and late wound complications in EMC
kind: memo
status: live
date: 2026-12-19
last_verified: 2026-12-19
purpose: Check how clinical claims should be used and link reports likely to describe the same observations.
scope: Packet 63. Twenty-six existing reports through 15 December 2026, all Tier 1 after review.
audience: [maintainers, external reviewers]
---

# What the source studies can support

Two findings meet the [Major standard](../2026-12-16-emc-systematic/protocol.md#scope-amendment-8--19-december-2026-1520-utc). Each changes a clinical inference. Neither establishes individual harm, a treatment recommendation or a public correction.

## Chemotherapy response remains possible

The [2003 chest wall case](https://pubmed.ncbi.nlm.nih.gov/14521439/) concludes its treatment discussion with “The tumor is unresponsive to chemotherapy.” The sentence survives in the [indexed text](https://api.openalex.org/works/W2118751844), S053 positions 900–905 counting from zero. The quiz patient's own course supplies no test of that claim. The source is a 948-word extract. The original plates and full reference list are missing.

| Clinical evidence | What was observed | How to use it |
|---|---|---|
| [Patel, 1995](https://pubmed.ncbi.nlm.nih.gov/7900708/) | Ten of eleven patients received chemotherapy. No objective responses were reported. | Supports the interpretation of generally low activity. |
| [McGrory, 2001](https://pubmed.ncbi.nlm.nih.gov/11153986/) | Six patients received chemotherapy for systemic disease. Four progressed, one had a partial response and one a complete response. | The published exceptions predate the quiz. Modern confirmation and response assessment cannot be assumed. |
| [Drilon, 2008](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/) | No objective responses over 32 evaluable courses in 21 treated people. | Courses and people are distinct units. |
| [Stacchiotti, 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3879193/) | Eleven patients with molecularly supported EMC were treated, ten evaluable. Best reported responses were four partial, three stable and three progressive. | Later evidence supports the possibility of response even allowing for historical diagnostic uncertainty. |

Do not use the absolute statement to rule out a response. The studies do not provide a common probability of response or a survival benefit. Preserve the original response classifications separately from the previously audited surgical censoring and time-to-event questions.

## A four-month endpoint cannot quantify risk years later

[Larkin and colleagues](https://doi.org/10.70709/m8bbm9mmi4) report new symptoms and persistent wound drainage 2.5 years after combined hamstring repair and gluteal EMC excision followed by radiation. In the [archived Discussion](https://web.archive.org/web/20260612174455/https://aoao.org/2025/07/29/title-incidental-extraskeletal-myxoid-chondrosarcoma-of-the-left-gluteus-maximus-discovered-during-hamstring-injury-a-case-report/), the authors cite reference 8 for chronic wound complication rates as high as 20%.

[O’Sullivan et al.](https://pubmed.ncbi.nlm.nih.gov/12103287/) randomized 94 patients to preoperative and 96 to postoperative radiotherapy in a mixed limb sarcoma population. The public primary endpoint was wound complications **within 120 days of surgery**. Among evaluable patients the figures were 31/88 (35.23%) and 16/94 (17.02%), respectively. Median follow-up of 3.3 years does not extend that endpoint. Rounding 17% toward 20% cannot answer how many early events persisted or how many first appeared years later. Withhold the cited number for late-risk counseling. A separate analysis of chronic events would require its own source, denominator and observation window.

The late event and lack of reported recurrence at last follow-up stand. The case does not establish causation by radiation or vaccination. We recovered all three figure groups, including the original-resolution MRI after a smaller version failed. The preoperative narrative conflicts with the postoperative caption. The visible mass does not establish postoperative residual disease. The scan date and the specific NCCN version 2.2024 recommendation remain unverified. The report is audited to available evidence only.

## Results that held up and likely overlaps

- [GEIS](https://pubmed.ncbi.nlm.nih.gov/34340159/) correctly reports 58% distant recurrence-free survival and 65% overall survival at ten years. [Drilon Fig 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/) uses 73 patients treated for localized disease and 86 overall. The estimates must stay separate.
- [Suemitsu et al.](https://pubmed.ncbi.nlm.nih.gov/40828003/) report 20 samples from 18 patients. The fusion group means fit 19 plus 11 additional alterations across 18 patients. Associations with disease-free and overall survival can coexist with no detected association with ever developing metastasis. The survival results warrant Tier 1. The [earlier abstract](https://doi.org/10.1016/j.labinv.2024.102311) shares five authors and a question. Its indexed open version remains a lead. Keep sample overlap unresolved.
- The [French NR48 summary](https://linkinghub.elsevier.com/retrieve/pii/S0221036306877383) places irradiation before resection while breast metastasis was suspected. [Dulou et al.](https://pubmed.ncbi.nlm.nih.gov/22426765/) likely report the same patient. Do not infer an independent second observation or a response to irradiation for known EMC. The [groin bypass](https://doi.org/10.1016/j.ejso.2025.111002) and [later case 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC13049615/) also plausibly overlap. No case was merged or counted twice in a pooled analysis.

## Access, verification and next work

The [run log](run.csv) covers 25 existing Tier 1 records and one linked report promoted from Tier 2. Five strong AI readers worked on pairs of reports in two ten-paper waves and divided the remaining six. One separate AI reader challenged all 26 decisions, including access and all ten consequence decisions. The lead resolved differences using public sources. The same model family can share mistakes. No external verification is required or implied.

The [source log](sources.json) holds 188 new requests with 164 retained responses, including metadata, redirects to previews, images and error pages. These are neither 164 papers nor 164 usable sources. The [prior route log](prior_routes.csv) preserves earlier outcomes including deferred queries. The [version register](versions.csv) supplies checksums for reused evidence. We examined original HTML and embedded article data, including the four pediatric thigh figure legends and the whole lung letter’s 13 reference entries. The first assessment of the quiz left the treatment claim unresolved. A targeted comparison with studies available at the time and later clinical reports changed that judgment before integration. No broader screening shortcut was applied.

The [decisions](decisions.csv), [coverage](coverage.csv), [52 checks](evidence.csv), [independent comparisons](challenge.csv), [adjudications](impact.csv) and [correction table](corrections.csv) retain the limits. Reproduce the checks from the repository root with `python -B research/analyses/2026-12-19-emc-clinical-series/replay.py`. Append `/workspace/scratch` to verify saved public sources. No article files are distributed.

Of 179 unfinished records, 22 leave after independent access decisions and one after all available evidence was assessed. No full audit was earned. Three of these 26 remain open. The [tongue case](https://linkinghub.elsevier.com/retrieve/pii/S0031302516328987) and NR48 have coherent indexed summaries that could be the complete meeting contributions. Match journal pages S106 and 1496 to the indexed text and check for displays if new evidence appears. Until then, withhold both access closure and full text credit. For abstract 88 check a new functioning publisher or meeting copy. Do not retry the same unresponsive paths. Continue with remaining Tier 1 journal and native-language records before other Tier 2 work.
