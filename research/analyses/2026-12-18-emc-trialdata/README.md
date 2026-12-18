---
id: DOC-EMC-TRIALDATA-20261218
title: How do the trial documents change the reading of EMC treatment evidence?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Check progression, adverse events, treatment attribution and protocol versions against public sources.
scope: Packet 33 under the tier amendment. Existing priority queue and one linked safety source through 15 December 2026. Independent human review pending.
audience: [external reviewers, maintainers]
---

# How do the trial documents change the reading of EMC treatment evidence?

**No change to an individual EMC outcome was established.** Two trial documents give conflicting rules with potentially important implications. The reported EMC group in ImmunoSarc consists of adults. The Alliance trial includes two EMC assignments, but its results do not identify either person's scans or event grades. Keep these issues in the mixed-trial evidence.

## Comparisons for independent verification

| Evidence | Original claim or earlier reading | Best-supported reading | Why it matters and what remains unknown |
|---|---|---|---|
| [ImmunoSarc](uk/README.md), GEIS-52 v12 pp27,54–55 | The pediatric maintenance diagram uses >40 kg. The text uses ≥40 kg. | The diagram implies 120 mg at exactly 40 kg, while the text implies 240 mg. The v11 synopsis and US summary support the text. | Twofold difference in a hypothetical example. Verify the operator and national versions. No evidence a child received either amount. These comparisons are unsuitable for dosing. |
| [UK and Spanish summaries](uk/checks.csv), uk33-09,13,15–16 | Fixed pediatric amount without the weight exception. The UK summary credits v11 with introducing two chemotherapy cohorts. | The fixed amount matches earlier v8. The master history dates the additional cohorts to v10 and design revisions to v11. | Site adoption and information actually given to families are unknown. No evidence of copying. Neither extra cohort was to open in the UK. |
| [Alliance](alliance/README.md), results 3–7 and Update 12 §11.4.3.2 | Registry uses growth of at least 50% from nadir. | For target measurements the protocol requires at least 20% and at least 5 mm. A sum rising from 50 to 65 mm passes the latter test alone. | Counting progression later could change apparent benefit. Other progression criteria and confirmation rules also apply. No participant reclassification without the scans and rules used. |
| [Safety](alliance/checks.csv), all33-07 | Our earlier [al29-13](../2026-12-18-emc-horizons/alliance/checks.csv) called 19 and 25 of 42 grade 3 or worse. | **Withdraw that extraction.** Those are grade 3 rows. Grades 4 and 5 appear separately. The distinct counts for grades 3–5 can only be bounded at 19–27 and 25–35. | Overlap is unknown across event categories. These are all-cause grades. A serious adverse event count answers another question. |
| [Spartalizumab](pdr/README.md), phase I and outcomes 14,18,21,25 | [reg32-10](../2026-12-18-emc-followup/registry/checks.csv) gave a median of 1.8 months for the dose group. | **Qualify the units.** Months are plausible but the registry labels these times as percentages. One EMC course shows best stable disease, then progression. | Do not infer a patient's survival time, lung response or immune response from a mixed group or an exposure bar. The full check covers all 27 outcomes and both public attachments. |

The [lung radiation case](limb33/README.md) remains diagnostically unresolved. Neither a cited mesenchymal case nor the shoulder history establishes myxoid disease. The simulated alternative was never delivered. Later health does not establish local control for every lesion.

Two [Japanese abstracts](society/README.md) preserve the distinction between cytologic suspicion and tissue diagnosis. One reports four wide excisions and one untreated patient. Both now have full AI audits. Two [USCAP editions](uscap/README.md) reproduce one unresolved INSM1 count, 35 overall versus 19 + 14 by grade. The comparison with an earlier series holds under either reading. Keep both versions and one root. The [archive review](histology/README.md) locates reversed chromosome labels in a public database record. It does not establish a paper error.

## Scope, decisions and rework

- [Six completed](transitions.csv) among 20 reviewed records. Four had partial audits. Seven remain partial. Seven were inaccessible including one previous access gap. No exclusions or merges. The one Tier 2 promotion was completed after treatment was verified. [Original priority queue](baseline.csv) at d11da29dc3 had 402 open records. Of those, 384 remain, plus two subsequent safety sources. Since 53e3a1d86b, 391 minus six completions plus one addition gives 386. No ranking refresh.
- [One addition](additions/discovery.csv) registers the European trial record previously used as a comparator. Its dosing diagram directly covers the cohort containing EMC. The [two independent title readings](screen/votes.csv) differed on type and agreed on uncertain material. The [source decision](screen/decisions.csv) required original inspection. Verify the exact title against the public registry, then use the protocol and reported cohort to adjudicate. Do not add a patient. The [US registry](../2026-12-18-emc-precision/geis/checks.csv) and UK summary remain distinct.
- [118 checks](evidence.csv) on [13 records](reports.csv) include 52 compatible, 34 conditional, 19 unresolved and 13 conflicting as printed. Twelve conflicting checks are mixed context and one concerns the archive. No new qualifying primary or secondary conflict. Two previously flagged records moved to full, moving their single shared root from partial-only to full. No public correction established. No downstream repetition assigned from citation alone.
- [Independent AI challenge](challenge.csv) covered all 74 routed tasks and additional checks of disputed boundaries, clinical attribution, comparison sources, completeness and access. The 139 rows comprise one screen, 118 specific comparisons and 20 report decisions. Readings were grouped by source with conclusions withheld. A visual check reversed an OCR concern at body surface area 1.7. A ratio reading qualified the apparent dose increment conflict in design33-02. Rechecked the chronology against the amendment table and repeated routing. No lower-cost screening. These checks do not replace [human review](priorities.csv).
- [Run 12](run.csv) records time before release checks. Including this checkpoint the five latest net completions are 11, 6, 5, 5 and 6, averaging 6.6 versus the earlier 27.2. Two of this run's six are versions of one proceedings collection. Case mix and scope differ. Usage and cost per audit are unavailable. No efficiency gain inferred.

## Reproduce and continue

Run `python -B replay.py` here. Append a cache directory with receipt-keyed files under each section's raw directory, ranked inputs and both votes for source checks. These tests check the saved evidence, calculations and record joins. Visual comparisons still require the originals. Run `python -B workbook.py /tmp/EMC-trialdata.xlsx` for the correction table, scope changes, source links, challenges and independent review fields. Refresh and verify the [live tracker](../../emc-review-progress/README.md) separately.

Next, compare the Spanish translations and the remaining CTIS documents with the v9 change log and later treatment schedules. Check the UK-specific version if released. Seek the earlier Alliance amendment and unavailable appendices on new evidence. Use any newly available scan of the Japanese lung chemotherapy report, volume 31 p182 and continuation, to resolve [jp29-07](../2026-12-18-emc-horizons/japan/checks.csv). For Tier 2, prioritize original assay supplements and archived source pages before drawing sample-level conclusions. Defer collateral Japanese index leads, unlinked shoulder cases and broad citation searches to synthesis. Keep later work separate.
