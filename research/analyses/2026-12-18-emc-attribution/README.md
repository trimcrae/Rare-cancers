---
id: DOC-EMC-ATTRIBUTION-20261218
title: How long was lung involvement documented before airway treatment?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Reconcile the disease, patient, denominator and date attached to clinical claims.
scope: Packet 30 under amendment 3. Public data and AI checks only.
audience: [external reviewers, maintainers]
---

# How long was lung involvement documented before airway treatment?

The [1993 Japanese case](https://doi.org/10.18907/jjsre.15.2_165) dates the first buttock lump to 1983. The pathological diagnosis and a chest opacity suspicious for metastasis appear in March 1987. Airway treatment followed in July 1992, **about five years and four months after that lung finding**. The nine years in the text fits the first lump. There is no documented 1983 chest finding in this report. Both passages and the [meeting abstract](https://doi.org/10.18907/jjsre.15.4_381_1) concern one probable patient and one timing discrepancy. A prior scan could change the interpretation.

The [images and case chronology](laser/README.md) support short-term airway relief after laser and forceps treatment. The estimates of intraluminal tumor removed and subsequent airway opening have different denominators. Neither demonstrates systemic response or survival benefit. See the [human review questions](priorities.csv) for the conflicting dates, the intermediate spirometry value and a separate possible revision of a pulmonary diagnosis.

## Which interpretations can change clinical summaries?

| Source question | Best-supported interpretation | What remains open |
|---|---|---|
| [Cemiplimab case and trial](safety/README.md) | The case describes an 18% reduction at week eight and stable disease. Appendix Fig 4 has a compatible myxoid chondrosarcoma entry. The 79% responder had myxofibrosarcoma. | Site-specific shrinkage, exact overlap and the cause of fatal encephalitis are unresolved. The death percentage problem concerns a different dose. |
| [J101 count of 22 versus 23](trials/README.md) | The registry efficacy description adds a gastric or gastroesophageal junction case to the published mix. Both sources describe one EMC participant. This resolves the population question in targets-25. | No individual response inferred. The complete public notice about central HER2 staining is still needed. |
| [Radiation review after refs 108–109](geis/README.md) | Refs 110–116 concern solitary fibrous tumor or hemangiopericytoma. Label the disease transition. The 93% includes stable disease. | Wording is ambiguous. No evidence this passage repeats the ESTRO abstract's direction problem. |
| [Michigan series](https://pubmed.ncbi.nlm.nih.gov/36825763/) | 26/44 ever had metastatic disease. Eleven of 15 documented recurrences after surgery were metastatic. | Neither fraction estimates an individual's postoperative risk. The earlier review discrepancy stays under brod-ever. |
| [Pediatric cases](jp/README.md) | Six deaths among nine earlier children. Intervals given for five, with differing starting points across accounts. | Verify historical diagnoses and treatment dates before combining outcomes. |
| [Thigh case, p. C91](https://pacificejournals.com/journal/index.php/apalm/article/download/3332/2168#page=4) | TAF15 is on chromosome 17. Reserve the cited 9 and 22 example for EWSR1. | No patient fusion test established. Keep separate from a prior citation about neuroendocrine features with different bands and source. |
| [Marker study](supplement/README.md) | Kim's tables and figures place PD1 in lymphocytes at 61/105 and tumor PD-L1 at 68/105. The abstract reverses them. A citing paper uses both orders. | One mixed-context problem. No inference for EMC. Two Tier 2 reports still need original attachments. |

## Change from [packet 29](../2026-12-18-emc-horizons/README.md)

- [Six new full AI audits](transitions.csv), all Tier 1, cover two case reports, three meeting abstracts and one registry. Five were pending and one partial. One registry also changed tiers. Three records moved from Tier 3 and one unassigned record entered Tier 1. Thirteen additional Tier 3 records received targeted checks. No exclusions or lost completions.
- [153 comparisons](evidence.csv) on 41 records include 68 compatible, 18 conditional, 54 unresolved and 13 conflicting rows. Seven conflicts concern mixed context and two are downstream repeats. Four primary or secondary rows supply **three new groups** across three partially reviewed reports. These cover the lung timeline, the Bras publication year and the TAF15 chromosome. A fourth group now qualifies because [Murota](diagnostic/README.md) became eligible. Its reference volume issue was already documented as language-17. No new public correction or clinical flag reversal established. All flags await independent human review.
- [59 retrieval entries](additions/discovery.csv) yielded 43 links and 16 additions, three Tier 1 and 13 Tier 3. Routes include direct references, forward links, English and Japanese records, a preprint, a registry and an atlas. Keep the 15 December 2026 cutoff and later versions separate. Refresh at synthesis. One duplicate falx record was [merged](../../emc-review-progress/original_aliases.csv) on title, pages, authors and explicit identifier equivalence. Both source rows remain archived. Across 6,829 candidates, 434 full audits and 67 exclusions leave 6,328 with neither status. Tier 3 targeted work counts separately.
- [Paired readings](screen/votes.csv) and [decision trail](screen/decisions.csv) preserve the initial material votes. Both readers returned negative votes for rank 3. Independent case tracing and the original trial appendix showed why relying on that abstract would miss a clinically relevant link. Rank 15 also required escalation through the case. Rechecked all 16 records and dependent reports, including the mixed marker study with a type disagreement. No record was dropped. Trial leads now bypass routine sampling on additional text signals. Independently escalate known trial links even if the pattern misses them. Cheaper screening remains suspended.
- [182 independent AI checks](challenge.csv) include 107 routed tasks plus 75 additional checks. These cover all 16 screens, all 41 report decisions and 125 claims including the newly eligible earlier flag. Keep the possible pulmonary reclassification unresolved and recheck predicted lung volumes before assigning any replacement percentage. Reused earlier survival arithmetic after independent challenge. The 11.8-year mean of ten Saleh endpoints and the 14.33-year survivor mean answer different questions.
- [Pilot 9](run.csv) and the previous four research checkpoints yielded 12, 13, 5, 11 and 6 net completions in chronological order, mean 9.4 versus 27.2 before the change. Different case mix and tier rules limit comparison. This run also added 13 targeted verifications. Elapsed time through challenge is an overhead measure. No actual usage, cost per audit or savings estimate is available.

## Verification and handoff

Run `python -B replay.py` from this directory. Supply the cache root as an argument for receipt checks and discovery replay. The [source manifest](geis/sources.json) and section manifests retain public retrieval links and hashes. Use `python -B workbook.py review.xlsx` for the correction table and blank human log. Run the [tracker checks](../../emc-review-progress/README.md) separately.

**Next clinical question.** Does the [pulmonary myxoid sarcoma report](https://pubmed.ncbi.nlm.nih.gov/23252871/) describe the patient in [P12-07](https://doi.org/10.2995/jacsurg.22.479_4)? Compare operative date, lobe, dimensions and specimen before transferring molecular results or 5.8-year follow-up. Then seek the cemiplimab trial's full reference 9 passage and case supplement to distinguish enrollment, tumor site and neurologic events. Retry absent attachments on a new repository or version lead.
