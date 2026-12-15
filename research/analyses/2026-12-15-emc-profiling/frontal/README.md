---
id: DOC-EMC-FRONTAL-PRIOR-LINES
title: When were patients tested in the Portuguese FRONTAL registry?
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Separate options, actual treatment and sarcoma outcomes and verify the prior treatment count.
scope: Portuguese profiling cohorts, FRONTAL reports and a limited check of linked records.
audience: [external reviewers, maintainers]
---

# When were patients tested in the Portuguese FRONTAL registry?

**The median implied by the published counts is two prior palliative treatment lines. The authors report three.** This concerns the entire registry. The new study does not identify an additional patient with extraskeletal myxoid chondrosarcoma (EMC).

## Timing of the genetic test

[Tavares et al., Results §3.1 and Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC12939597/#curroncol-33-00066-t003) count successive treatment regimens before comprehensive genomic profiling. The [PDF, pp. 7–8](https://pmc-oa-opendata.s3.amazonaws.com/PMC12939597.1/PMC12939597.1.pdf#page=8), [publisher page](https://www.mdpi.com/1718-7729/33/2/66) and [December 2025 preprint](https://www.preprints.org/manuscript/202512.1740/v1) agree on both the frequencies and the stated median.

| Prior lines | Patients | Cumulative |
|---|---:|---:|
| 0 | 17 | 17 |
| 1 | 52 | 69 |
| 2 | 52 | 121 |
| 3 | 42 | 163 |
| More than 3 | 42 | 205 |

The middle person, number 103 in order of prior treatment, falls in the two-line group. Even omitting all 17 untreated people, ranks 94 and 95 of 188 fall in that group. No allocation of the last 42 within the reported range can change the result. The printed percentages match the counts. A different time point, population or summary statistic could explain the discrepancy. Obtain human verification before raising a correction. The calculation does not identify anyone's treatment line when starting a new drug.

## Can a sarcoma outcome be identified?

**Across all diagnoses** 104 of 205 had an actionable finding, 56 received a treatment recommendation, five died before starting and one declined. Of the 50 who actually received a matched treatment, 30 had no progression at 16 weeks. The abstract's 14.6% uses all 205 as the denominator. The Results and Table 6 explicitly give 60% among those treated. Neither is an EMC response rate. Disease control includes stable disease and gives no measure of lung shrinkage.

**For the 28 sarcomas** the source gives two partial histories.

- [Table 5, row 70](https://pmc.ncbi.nlm.nih.gov/articles/PMC12939597/#curroncol-33-00066-t005) lists the only entry labeled sarcoma among the 30 controlled cases. It reports an ALK fusion, alectinib and 17 weeks of control.
- [Results §3.3](https://pmc.ncbi.nlm.nih.gov/articles/PMC12939597/#sec3dot3-curroncol-33-00066) describe progression within 13 weeks for a PIK3CA-altered sarcoma treated with everolimus. This was the only sarcoma among the three matched treatments in 17 people who had received no previous palliative line at testing. Nine of the 17 had sarcomas.

Thus at least two sarcomas received matched therapy, assuming consistent categories. At most 20 did, comprising that one patient plus all 19 with prior palliative therapy. These are outer limits from the reported margins. No exact treated denominator, histologic subtypes or pretreatment lung growth can be assigned. The 27 Heme tests in §3.2 are a different count from the 28 sarcoma patients. Assay counts sum to 206, with one patient tested twice. There is no public patient-to-assay key.

## Could the previously reported patient be included?

The [earlier report](https://pmc.ncbi.nlm.nih.gov/articles/PMC9693140/) covers January 2020 to June 2021 at a Portuguese sarcoma center. The later registry spans 2020–25. Both use FoundationOne Heme, cite Santa Maria in Lisbon and share two author names after accent normalization. These support possible overlap without establishing a shared patient. Importantly, [case 29](../../2026-12-15-emc-drug/regcases/README.md) received pazopanib in routine care independent of testing. A registry table restricted to controlled cases on genomically guided therapy cannot rule out that patient's enrollment. Neither the two ALK and PIK3CA histories nor the registry's aggregate outcomes justify adding an EMC case.

## Verification and limits

- **Evaluated.** Crossref links the preprint to the journal article. Their 30 controlled rows and all Table 6 data rows match. [ASCO 2025](https://doi.org/10.1200/jco.2025.43.16_suppl.e23273) describes 146 patients from the same registry. Count no independent cohort. PMC lists four article formats and three figures, with no supplement. The journal specifies access by request. No contact was made.
- **Coverage.** Targeted FRONTAL, profiling, author and Portugal searches returned 46 unique PubMed records. PubMed did not recognize the quoted FRONTAL registry phrase. Crossref title and author searches located the companion records. The ClinicalTrials.gov Portugal title checks, BioStudies, DataCite and Figshare did not supply a case key. Europe PMC supplied 17 citing records for the earlier study, including a [Japanese panel analysis](../panels/README.md). Other mixed cohorts require separate review.
- **Unavailable.** [ESMO 150P](https://doi.org/10.1016/j.esmoop.2025.105727) was identified by metadata. Publisher access failed. One Europe PMC search timed out and an OpenAlex citing-record query was rate limited. [Receipts](sources.json) record the queries, hashes and failures. No linked correction appeared in the Crossref update check.
- **Decision.** Retain the median discrepancy as a reporting question for human review. Do not change the EMC letter. Reopen if a public histology-to-treatment table or clarified line-count definition appears.

Run `python -B check.py` for the [aggregate checks](inputs.json). Add a directory containing the saved originals to repeat source verification with lxml. AI visual inspection of the preprint and journal PDF confirmed the Table 3 counts. Human review remains pending.
