---
id: DOC-EMC-INTERVALS-RADIATION-20261217
title: Which sarcoma imaging and radiation results apply to EMC?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Separate observations in named EMC cases from pooled imaging, treatment and immune results.
scope: Nine previously checked reports in the expanded systematic review through 15 December 2026.
audience: [external reviewers, maintainers]
---

# What can be attributed to EMC?

One local recurrence in the ultrasound series and one pelvic treatment plan can be located in individual records. The treatment plan still has an uncertain prescription. **None of the new discrepancies establishes a change to a treatment outcome in extraskeletal myxoid chondrosarcoma (EMC).** The [checks](checks.csv) concern mixed cohorts and contextual evidence. See [section coverage](coverage.csv) for unresolved claims and [the plan](plan.txt) for prior knowledge. All assessments are by AI. Human review remains pending.

## Reports with direct clinical evidence

* [Pelvic imaging](https://pmc.ncbi.nlm.nih.gov/articles/PMC11663967/) gives one labeled EMC in Table 1. At that position Appendix A gives gross tumor overlap of 0.88 on T2, higher than on each T1 sequence. An overall preference for T1 is compatible with exceptions. The [earlier dose comparison](../../2026-12-16-emc-tables/carbon/README.md) remains open. Neither the disputed 66 Gy total nor a reconstructed 60 Gy establishes delivered dose.
* [Intraoperative brachytherapy](https://pmc.ncbi.nlm.nih.gov/articles/PMC10216760/) Tables 3–4 place two EMC cases in the group without recorded local failure. Methods describes postoperative external radiation as about 60 Gy, then specifies 50 Gy after wound healing. Results also supports 50 Gy among recipients. General practice and actual treatment may differ. Avoid assigning either dose to the two cases. The [prior recurrence analysis](../../2026-12-16-emc-recurrence/brachy/README.md) covers the external radiation exceptions, reversed subtype percentages and conditional time bounds. Section 3 promises age as a mean with standard error. Section 4 reports a median with range. No distribution is supplied to convert between them.
* [Ultrasound surveillance](https://pmc.ncbi.nlm.nih.gov/articles/PMC10797984/) Table 3 has two masses in one EMC recurrence. The nonpalpable case is consistent with the detection criteria. At month 12 Figure 1 schedules MRI, so an earlier MRI cannot be inferred from that row alone. Preserve the [earlier route, uncertainty and scale findings](../../2026-12-16-emc-recurrence/ultrasound/README.md). The Discussion's broad statement about missing surveillance details should be qualified. [Reference 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC4021531/) describes baseline MRI and variable subsequent imaging. [Reference 8](https://pmc.ncbi.nlm.nih.gov/articles/PMC3971232/) addresses visit frequency and chest imaging.

These three have report-level AI coverage with the linked checks. Unavailable patient histories prevent some recalculations. Specific unresolved tests remain visible even with all report sections examined.

### Three imaging distinctions

1. The pelvic paper's abstract assigns the largest median deviations to the planning target volume. Results, Discussion and Appendix B1–B2 indicate the clinical target volume. Use the latter description provisionally. One volume was cropped and the excluded dosimetry case is unnamed.
2. Results places the 0.74 mm minimum for the Elastix pelvis preset at gross tumor. Averaging Appendix A over five people gives 0.88 mm there and 0.76 mm at the clinical target. The latter allows 0.74 after source rounding. Unequal weighting could change the comparison. Figure 3 describes averages over people.
3. The first patient's rectum comparison in Discussion matches the T1-F rows in both numbers, while Figure 4 and Table 2 identify T1-opp. The two sequences give the same direction against the stated comparator. This example concerns chordoma. Clarify the sequence and mask before reusing quantitative comparisons. The printed relative dose differences in Tables S1–S4 pass a separate arithmetic check.

## Reports with open material or eligibility

* [HYPORT](https://pmc.ncbi.nlm.nih.gov/articles/PMC9817485/) includes two baseline EMC diagnoses. Table 1 supports the pooled grade statement with all 120 as denominator. [Comparator checks](../../2026-12-17-emc-treatment/compare/README.md) and [trial analysis](../../2026-12-17-emc-panels/hyport/README.md) retain their original wound and flow issues. Supplement 1 is still missing.
* [Radiomics](https://pmc.ncbi.nlm.nih.gov/articles/PMC11161510/) has six EMC entries in training and none in testing. The 16 histology totals reconcile. [Cohort analysis](../../2026-12-17-emc-checkpoint/hucohorts/README.md) and [validation](../../2026-12-17-emc-guidance/huvalidation/README.md) cover the split and survival questions. Both PDFs are readable. External ST4–7 and method M1 remain open.
* [Combined treatment](https://pmc.ncbi.nlm.nih.gov/articles/PMC13158947/) identifies two EMC cases in Results. The 13 with limited burden and nine selected for that reason answer different questions. Keep [prior attribution](../../2026-12-17-emc-eribulin/reuse/README.md), [curve checks](../../2026-12-17-emc-treatment/compare/README.md) and [selection analysis](../../2026-12-17-emc-panels/interval/README.md) linked. Additional publisher attempts did not retrieve Appendices 1–2.

Keep these three eligible and partial. For the [maturity biomarker report](https://pmc.ncbi.nlm.nih.gov/articles/PMC13255587/) Tables 1–3 and workbook notes include EMC in Other. No specific count was recovered. Retain uncertainty about actual membership. The [prior aggregate review](../../2026-12-16-emc-recurrence/margins/README.md) covers mortality, density and endpoint issues. The new numerical screen covers 117 individual estimates across Tables 2–3 and S6 and S8. It compares hazard ratios with geometric interval centers and reconstructs approximate two-sided Wald probabilities from log interval width. It cannot verify patient selection, censoring or the final S8 endpoint definition.

## Descriptive pathology

[Earlier](https://pmc.ncbi.nlm.nih.gov/articles/PMC4241354/) Table 1 and [later](https://pmc.ncbi.nlm.nih.gov/articles/PMC4735941/) Table 3 describe a spinal sarcoma by tissue features. The [previous scope analysis](../../2026-12-17-emc-completion/scope/README.md) links likely overlap. Neither report establishes EMC. Exclusion from attributable EMC evidence is proposed on the available text. Earlier Figures S1–3 remain unavailable. Reopen if a pathology review or public supplement supplies a diagnostic link.

The later report's immune categories sum to 13 although ten responders are reported. Table 3 supports ten positive rows with a different partition. The survival curve in Figure 1b stays above half. A simple median of observed times is close to the stated 57 months but would ignore censoring. Both questions are contextual.

## Verification

Run `python -B check.py` here for aggregate checks. Pass the directory of receipt-keyed originals as an argument with openpyxl installed for hash verification, XML and attachment tests, model comparisons and Crossref checks. [Receipts](sources.json) include public originals, index queries and failed retrievals. Keys 0 through 8 follow the order in the plan. Crossref updates returned no matching notices for the nine DOIs. This index cannot exclude silent revisions. Figures were read visually and their hashes checked. The PubMed landing page responses for linked references were insufficient, so the linked abstract comparisons use Europe PMC records with keys beginning with ab.

For independent review, check the pelvic target and sequence labels against the original appendix, then reconcile the external-beam dose wording against the timing of each course. Keep the earlier issue groups linked when counting affected outcomes.
