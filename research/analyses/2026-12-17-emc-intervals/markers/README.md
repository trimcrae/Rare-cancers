---
id: DOC-EMC-INTERVALS-MARKERS-20261217
title: How reliable are the molecular comparisons and case labels in EMC?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Check whether published samples, markers, treatment histories and uncertainty measures support the claims made for EMC.
scope: Fourteen selected molecular, diagnostic and mixed reports including one other-disease comparison.
audience: [external reviewers, maintainers]
---

# How reliable are the molecular comparisons and case labels in EMC?

**Two findings matter especially for reuse of these data.** One spreadsheet calculates uncertainty directly from the mean. An appendix in another report reverses case numbers for two different fusion partners. Neither finding requires changing a patient's diagnosis. These are AI checks on public reports through the 15 December cutoff. Human review is pending.

## Molecular comparisons

* [Brenca et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6766969/) compare seven EWSR1 tumors with five TAF15 tumors. In [Table S1 h](https://pmc-oa-opendata.s3.amazonaws.com/PMC6766969.1/PATH-249-90-s005.xlsx), C4 says TPM MEAN and D4 says SE. D5:D30 divide the corresponding mean by √7. The same average could arise from seven identical observations with zero empirical standard error or from variable observations. The formula cannot distinguish them. A special model assuming standard deviation equals the mean could produce that rule, but no such assumption was identified. The TAF15 ratios vary. **Withhold the EWSR1 standard errors.** The signs in Figure 1C agree with the displayed means. Its bars show log fold changes. No evidence located links its p values to column D. The [correction](https://pmc.ncbi.nlm.nih.gov/articles/PMC8451045/) addresses access only. The [project](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA692081) metadata label all 23 samples as EMC in the tissue field with no cell line values. Twelve tumor profiles plus 11 model replicates would fit, but separate frozen profiles are also mentioned. No sample-level reconstruction of variance is justified from those labels.
* [Filion et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC4429309/) Results P10 report 404 probe sets. The split of 383 higher and 11 lower leaves ten unaccounted for. P11 repeats 383. Neither Tables 1–2 nor the [later use of the 137 comparison samples](https://pubmed.ncbi.nlm.nih.gov/34841430/) resolves the gap. The public supplement links returned preparation pages and the later article's legacy archive link failed. Keep this report **partial**. Figure 1 and P12 distinguish clear signal in five of seven from one faint example. Figures 2–4 support laboratory observations without establishing treatment benefit.
* [Salguero-Aranda et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC10855420/) sections 2.1–2.3, Table 1 and Figures 1–3 link the thigh EMC to NR4A2 and the bone case to BEND2. [Table A1](https://pmc.ncbi.nlm.nih.gov/articles/PMC10855420/#ijms-25-01735-t0A1) assigns the partners in reverse order. A BEND2-only comparison list in S1 can legitimately start at 1. That explanation does not reconcile the three-case appendix with the main report. In Figure 3G the trace label appears to read EWSR1 exon 7 while the schematic, text, appendix fusion entry and S1 favor exon 11. Confirm the transcript convention and case key independently. Keep the authors' atypical EMC separate from confirmed NR4A3 cohorts. The reported 16 months of stability and one year on combination therapy describe different intervals. [Trial registration](https://clinicaltrials.gov/study/NCT03277924) cannot establish case identity.

A second AI reader raised a separate question about [Table S2 i](https://pmc-oa-opendata.s3.amazonaws.com/PMC6766969.1/PATH-249-90-s006.xlsx). At I12–J12 and I19–J19 the stored standard errors of 0.1 are higher than the means of about 0.064 and 0.066. For n independent nonnegative measurements the usual sample standard error cannot exceed the mean. The sum of squares cannot exceed the squared sum, which gives sample variance at most n times the squared mean. Rounding the error to just one decimal or using an error floor could explain both values. They are numeric constants. Check the unrounded original measurements before treating this as another calculation error.

## Marker and outcome checks

| Report | Location and interpretation |
|---|---|
| [Sangoi](https://pubmed.ncbi.nlm.nih.gov/19194275/) | Abstract and Discussion P23 suggest that lack of strong diffuse S100 may help exclude chordoid meningioma. All ten meningiomas lack that pattern in Results P12. Tables 3–5 support retaining this diagnosis when staining is absent or focal. Table 4 performance calculations agree. |
| [Daugaard](https://pubmed.ncbi.nlm.nih.gov/19594492/) | PubMed and article abstract say CD17. Table 1, Table 2, Results and Figure 1L support CD117. All three EMC show some D2-40 signal versus zero of 16 in Sangoi. Thresholds and case selection may differ. |
| [Brčić](https://pubmed.ncbi.nlm.nih.gov/32860002/) | Results Par14 and Figure 1a support focal staining in both EMC without a detected NTRK fusion. The [later citation](https://pubmed.ncbi.nlm.nih.gov/36638315/) uses this distinction. |
| [Toland](https://pubmed.ncbi.nlm.nih.gov/35650682/) | Table 1 and Figure 6 support zero of 15 EMC positive. The abstract appears to substitute staining intensity for extent in the comparator analysis. See P13. The unavailable supplementary image illustrates cerebellar controls according to its caption. |
| [Lee](https://pubmed.ncbi.nlm.nih.gov/32411236/) | Table 2 row 20 contains two calls in one tumor. Avoid assuming a preserved kinase domain for every fusion. Compare [NR4A3](https://www.uniprot.org/uniprotkb/Q92570/entry) and [EWSR1](https://www.uniprot.org/uniprotkb/Q01844/entry). Supplementary Table 1 has 35 nonempty entries and 34 distinct strings for a stated 36 targets. |
| [Yang](https://pubmed.ncbi.nlm.nih.gov/22567163/) | Table 2 separates two previously treated and one untreated EMC. Figure 3D pools them with other tumors. Figure 4B changes which event counts as positive across metrics. |
| [Scheipl](https://pubmed.ncbi.nlm.nih.gov/34367342/) | Results and Figure 2 vs S1 suggest the 678 total may reflect only complex karyotypes. Translocation-associated entries add 406 rows, with placeholders and mixed testing. The 33 reference positives alone cannot estimate specificity. |
| [Nakata](https://pubmed.ncbi.nlm.nih.gov/40755265/) | Results 3.4 give one-year progression-free survival of 31.8% versus 14.3% in the Figure S1 description. The [slide](https://pmc-oa-opendata.s3.amazonaws.com/PMC12320126.1/CAM4-14-e71098-s003.ppt) is near 32% at 12 time units. Neither estimate measures EMC alone. |
| [Moyers](https://pubmed.ncbi.nlm.nih.gov/36288393/) | Table 2 identifies three EMC enrollments. In other histologies the Discussion appears to substitute a percentage for a count and mix specimens with people. Compare [reference 6](https://pubmed.ncbi.nlm.nih.gov/33035459/) and [reference 34](https://pubmed.ncbi.nlm.nih.gov/11406658/). |
| [Denu](https://pubmed.ncbi.nlm.nih.gov/37643131/) | Figures 1D and 4C versus S3 row 47 support 14 labeled EMC in the bone ultrarare grouping. Tier segments cannot establish three independent beneficiaries. Figure 4B shows level 4 alone. |
| [De Los Santos](https://pubmed.ncbi.nlm.nih.gov/33738448/) | Exclude from EMC. Both histories specify EWSR1-CREB1 and a different intracranial diagnosis. Figure lettering and the literature age discrepancy belong to that context alone. |

## Scope and replay

The [ledger](checks.csv) and [section inventory](coverage.csv) cover attributable findings and selected mixed comparisons. They include supported claims and remaining uncertainty. Membership in a pooled series alone does not establish patient-level effects. No original image diagnosis, analysis of raw sequencing, study-wide validation of other tumor types or exhaustive citation search was attempted.

Read the following earlier work together with this extension. Each shared report counts once.

* [Notices](../../2026-12-16-emc-systematic/notices/README.md) and [archive](../../2026-12-17-emc-eribulin/cranium/README.md) share the Brenca access correction. [Overview](../../2026-12-17-emc-guidance/overview/README.md) covers a later title transcription.
* [Identity](../../2026-12-16-emc-recurrence/identity/README.md) covers the Graz diagnosis, case linkage and clinical grid. [Genomics](../../2026-12-16-emc-recurrence/genomics/README.md) covers Nakata response and overall survival discrepancies. The panel denominator extension tests the competing p values.
* [SAMBA](../../2026-12-16-emc-tables/samba/README.md), [smart](../../2026-12-16-emc-safety/smart/README.md) and [partners](../../2026-12-16-emc-safety/partners/README.md) cover enrollment, survival curves, fusion counts and overlap. Retain their limits on attribution.
* [Pathset](../../2026-12-17-emc-reconciliation/pathset/README.md) remains the reference for the Bangerter model identities, Noujaim counts and missing Miettinen supplement. The [selected passages](passages.csv) add no resolution of these issues. The [index](citations.csv) gives Europe PMC counts, including a self-entry for Nakata. Zero selected edges means no passage retained here. Unread citations remain open.

Run `python -B check.py` for ledger and quantitative checks. With the [receipt files](sources.json) locally available, run `python -B check.py ../raw` for hashes, article and passage anchors, tables and spreadsheet formulas. XML P numbers refer to paragraph identifiers. Figures were read visually and need independent verification. Next prioritize the unrounded Brenca measurements, the Salguero-Aranda numbering key and the complete Filion probe lists.
