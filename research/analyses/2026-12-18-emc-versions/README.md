---
id: DOC-EMC-VERSIONS-20261218
title: Which chemotherapy benchmark did the ImmunoSarc protocol use?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Check published endpoints, recover trial materials and resolve prior partial reviews.
scope: Packet 34 under amendment 3. Original cutoff 15 December 2026. AI review with independent human verification pending.
audience: [external reviewers, maintainers]
---

# Which chemotherapy benchmark did the ImmunoSarc protocol use?

The cited study gives **40%** for six-month progression-free survival. Both English protocols call it 25%. The latter matches a different calculation in the same paragraph, eight of 32 treatment courses with stable disease for at least six months. The protocol reproduces the 5.2-month median correctly. Its own null hypothesis is 50%. The public record does not show how the historical statement affected design or conduct.

## Comparisons to verify

| Claim and source | Best-supported reading | Open question and importance |
|---|---|---|
| [GEIS-52 v8 and v12](geis/README.md), cohort 2, refs 37 and 71 | Use [Drilon Results and Figure 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/) for the 40% estimate. One secondary discrepancy persisted across versions. | The 15-point difference affects the historical comparator only. Origin of the substitution unknown. No change inferred in trial efficacy. |
| [ImmunoSarc abstract](https://doi.org/10.1200/JCO.2025.43.16_suppl.11513) reports 77% and 16/23 | The protocol allows both proportions and survival estimation. The fraction gives 69.6%. | Verify estimators and event dates before interpreting. Do not substitute the crude percentage. |
| [Third biopsy and pediatric summary](geis/checks.csv) | For Stage 2 cohorts 1–6 the amendment, schedule and Spanish forms support optional third tissue collection. Section 12.4 calls it mandatory. Spanish v12 omits a pediatric weight exception. | Verify governing versions. Mixed protocol provisions can affect the description of consent and burden. No procedure or pediatric EMC exposure established. |
| [Alliance trial manuscript](a091/README.md) and [registry](japan/README.md) | Two initial EMC assignments. The recovered [appendix, printed p6](https://ars.els-cdn.com/content/image/1-s2.0-S1470204518300068-mmc1.pdf#page=7) names eight confirmed responders, none labeled EMC. The monotherapy rows support the main Results over the manuscript abstract. | No individual EMC outcome follows. Apparent inconsistencies in both overall survival curves can disappear under boundary censoring. Seek the exact convention and remaining safety appendix. |
| [Shoulder report](response/README.md), ED02 | Prior [cases32-34](../2026-12-18-emc-followup/cases/checks.csv) reverses the published distribution back to 62% lower and 17% upper. The missing waist reference checks out. | References 1–7 and 9–13 were examined previously, including the unrelated breast passage. Recovery of ref 8 completes coverage. The exact 85% upper survival estimate remains unattributed after testing the source chain. No time to recurrence can be assigned. |
| [Pathology and outcomes](morphology/README.md) | In Huang the 58 confirmed cases narrow to 53 and 44 in different survival panels. Qin reports seven recurrences and two distant events among 14 followed. | Reconcile exclusions and overlapping events. Verify the TFC12 versus TCF12 figure labels separately from the survival findings. |
| [Pulmonary presentation](thorax/README.md) | Lung findings preceded discovery of two limb primaries by ten and two years. Sixteen months on interferon in another report does not establish duration of response. | Seek complete reports before dating spread or pooling cases. The [Japanese chemotherapy lead](japan/README.md) still requires original measurements. |

See the [26 questions for independent human review](priorities.csv), [claim-level evidence](evidence.csv) and [adjudications](challenge.csv). No public correction established in these checks. The cited source mismatch is a research finding pending verification. No new recommendation, pooled effect or manuscript submission.

## Handoff and limits

Compared with c85c15dfb7, one of the 384 still-open original priority records reached full AI review. **383 of 402** from d11da29dc3 remain open. The [live priority queue](../../emc-review-progress/README.md) stayed at 386. Two pathology reports moved from Tier 2 to Tier 1 after review of survival and recurrence. The [GEIS clinical review](https://pubmed.ncbi.nlm.nih.gov/34340159/) moved from Tier 3 to Tier 1. Original paired screen 120 and the indexed abstract in response receipt geismed establish coverage of EMC among eleven groups. This justifies priority for clinical advice. No particular treatment recommendation or audit credit follows from the abstract.

* [Decisions](transitions.csv) cover 20 existing records. [Sixteen](reports.csv) have 101 new checks. Two previously pending sources lack usable article text. The Japanese lung citation stays partial. The GEIS review stays pending. No new screen, addition, exclusion, merge or ranking refresh. The original paired votes remain in their dated packets.
* Of 36 compatible, 33 conditional, 20 unresolved and 12 conflicting checks, only geis34-02 adds a qualifying root. The other secondary finding repeats or31-mats. Nine mixed-context and one research discrepancy remain separate. The previously flagged shoulder record moved one group into full audits. Both checkpoints used their own aliases and eligibility decisions.
* Disjoint strong AI source reviews and independent challenges covered 70 routed tasks plus 51 additional checks and scopes. Corrected the provisional ED03 and Table 2 locators to ED02 and Table 1. Rejected a mistaken OCR threshold and tested boundary-censor alternatives. A missing journal version can still qualify the interpretation of manuscript wording. No shortcut reinstated.
* [Pilot 13](run.csv) includes time through challenge. The latest five net completions including this run are 6, 5, 5, 6 and 1, averaging 4.6 against the earlier 27.2. This run emphasizes multi-document trials and difficult partial reports. Case mixes differ and neither usage nor cost per completion was available. No savings inferred.

Run `python -B replay.py` offline and `python -B workbook.py /tmp/EMC-versions.xlsx` here. Pass the receipt cache root to replay for the source checks. It expects the six section names with raw subdirectories and the saved batch inputs and tasks. Scanned images require visual review. Rebuild the live tracker separately. The [baseline](baseline.csv) is frozen for this packet.

Next, obtain the GEIS Part II clinical section using article identifier S0305737221001080 and check the actual recommendation and its sunitinib citations. Seek the historical GEIS-52 analysis plan and remaining Alliance attachments on new routes. For Tier 2 prioritize the biphasic report's full diagnostic comparison before linking outcomes. At synthesis revisit [Narhire](https://statperson.com/Journal/ScienceAndTechnology/Article/Volume12Issue1/12_1_30.pdf) as a candidate in its own right and the three [incidental lung citation leads](thorax/README.md). Defer broad discovery and keep later material separate.
