---
id: DOC-EMC-TRIAL-ADDITIONAL-REVIEW
title: Do three additional trial reports tell us what happened to people with EMC?
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Resolve three baseline histology hits and compare article and registry denominators.
scope: Follow-up to the trial screen. Aggregate outcomes without treatment recommendations.
audience: [maintainers, external reviewers]
---

# Three additional trials name EMC

**Follow-up.** The [original Alliance supplement](../../2026-12-13-emc-validation/supplements/README.md) is now available. The individual EMC outcomes remain unresolved.

**None securely links a specific best response to an assessable participant with EMC in the sources checked.** One registry does rule out any *recorded* objective response across its entire treated population. That distinction matters when some people never reached their first follow-up scan. Keep these trial records separate from the ten previously selected examples. Where the broader search lists the same trial, count it once.

## Selinexor

[Gounder, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC5321073/) lists one EMC among 54 participants. The paper reports zero complete or partial responses among 52 assessed and 30 with stable disease. It does not establish that the EMC participant was among those 52. The target-size analysis mentions 43 in the text and 47 in the Figure 2 caption. Two participants withdrew consent before a follow-up scan.

**The [figure](https://pmc.ncbi.nlm.nih.gov/articles/PMC5321073/figure/F2/) does recover another observation.** In panel B the fifth bar from the top explicitly names EMC, immediately below a separate chondrosarcoma. Its length represents approximately **267 days in the study**. There is no visible target-reduction marker on that bar. Imaging was scheduled every eight weeks. The long observation time makes assessment plausible, but the chart gives no individual response category, progression date or confirmation of uninterrupted treatment. Panel A groups EMC with other diagnoses and appendix Figure A2 labels prior drugs, preventing secure linkage.

For a visual check on the 497 × 638 pixel JPEG, the bar ends near x = 409 at y = 290. The zero and 350-day ticks are near x = 166 and 484. Thus (409 − 166) × 350 / (484 − 166) gives about 267 days. Keep it approximate.

The [posted best-response outcome](https://clinicaltrials.gov/study/NCT01896505?tab=results) uses all treated participants. It reports zero complete and zero partial responses across liposarcoma (19), leiomyosarcoma (12) and other sarcomas (23). This supports **no recorded objective response in the treated EMC case**. It cannot separate stable disease, progression or a missing assessment. Keep this distinct from an evaluable-patient rate. The paper lists four synovial sarcomas separately from its 19 “other” cases. No assumption about where they appear in the registry is needed because all three registry groups report zero.

## Alliance A091401

[Table 1 notes b and c](https://pmc.ncbi.nlm.nih.gov/articles/PMC6126546/) explicitly list one EMC randomized in **each** arm. The two entries are distinct. Figure 1 and the results give the following counts across all diagnoses.

| Initial arm | Assigned | Treated | Eligible treated | Primary analysis in paper | Confirmed responses in registry |
|---|---:|---:|---:|---:|---:|
| Nivolumab | 43 | 42 | 42 | 38 | 2/42 |
| Nivolumab plus ipilimumab | 42 | 42 | 41 | 38 | 6/42 |

One participant declined nivolumab. One received the combination but lacked measurable disease and was excluded from efficacy analyses. Neither exclusion has a diagnosis attached. Both could have involved EMC. The text names only other diagnoses among responders. The waterfall charts lack subtype labels. The [expansion study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11440204/) and its supplemental analyses do not resolve those exclusions.

The [registry](https://clinicaltrials.gov/study/NCT02500797?tab=results) describes its primary population as evaluable and reports 42 in each initial arm. If its six confirmed combination responses are precisely the six in the paper, none was in EMC. Matching counts do not establish identical classifications. Preserve the discrepancy and leave both EMC efficacy records unassigned. No progression requirement applied at entry.

## Regional hyperthermia plus chemotherapy

The [original randomized study](https://pmc.ncbi.nlm.nih.gov/articles/PMC3517819/) and [long-term report](https://pmc.ncbi.nlm.nih.gov/articles/PMC5885262/) describe [one trial](https://clinicaltrials.gov/study/NCT00003052) in localized high-risk disease. Both list EMC under “other sarcoma” without an EMC count or arm. The early table has 38 and 39 in this broad category among 341 randomized. The later table has 37 and 39 among 329 eligible. These totals do not reveal who was excluded.

Original Table 2 reports WHO response after induction for 118 and 126 with measurable disease, including 10 and 11 whose response could not be evaluated. Both arms contain every response category. An induction result is a particular time point. The trial has no posted US results. The [abdominal](https://pmc.ncbi.nlm.nih.gov/articles/PMC4514521/) and [extremity](https://pmc.ncbi.nlm.nih.gov/articles/PMC13110853/) analyses yielded no additional linked EMC outcome.

## Recheck

[Counts and coding](readings.csv) · [Sources and digests](sources.json) · [Access gaps](gaps.json)

The [matched rule](../matched/protocol.md) requires evidence that an EMC participant contributed to the response assessment. In the CSV, paper efficacy means the wider eligible set for Alliance and the measurable baseline set for hyperthermia. Blank counts are unavailable. Retain the selinexor registry finding separately if counting treated participants with no recorded response.

Run `python3 replay.py` offline with Python 3.11 or newer. Add `--cache PATH` with files named by manifest ID for digest, terminology and registry checks. The program verifies arithmetic and the minimum possible overlap of EMC and efficacy groups when counts are known. Human review is needed for classification. Key outstanding checks include the original Alliance appendix and later hyperthermia supplements. Revisit these records if aggregate histology-specific outcomes or diagnoses for exclusions become available.
