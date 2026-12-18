---
id: DOC-EMC-TRIALDATA-USCAP-20261218
title: Two journals print the same USCAP marker counts
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Reconcile the two 2020 meeting collections and check every identifiable EMC observation.
scope: Bone and soft tissue pathology abstracts 37–109. AI audit only.
audience: [external reviewers, maintainers]
---

# Two editions of one meeting collection

[Modern Pathology](https://www.nature.com/articles/s41379-020-0463-x) 33 supplement 2, pp 174–239 ([PMID 32139822](https://pubmed.ncbi.nlm.nih.gov/32139822/)) and [Laboratory Investigation](https://www.nature.com/articles/s41374-020-0377-8) 100 supplement 1, pp 34–99 ([PMID 32139852](https://pubmed.ncbi.nlm.nih.gov/32139852/)) each lists a version of record dated 5 March 2020. Covers and citation instructions differ. Page text and page images rendered at 72 dpi match throughout PDF pages 3–66. Retain both reports. Count each of the two relevant studies once across editions. No patient identifiers support pooling or deduplication across studies.

The [earlier checks](../../2026-12-17-emc-transfer/wang/checks.csv) wang-30 through wang-37 were repeated against both originals. This extends them to the entire collection, including visual review of all 31 embedded body images and comparison of every rendered page. The two journal page ranges differ from the pagination printed inside the PDFs.

## Diagnostic claims

Meredith et al., abstract 77, printed p 69 in [Modern Pathology](https://www.nature.com/articles/s41379-020-0463-x.pdf#page=40) and [Laboratory Investigation](https://www.nature.com/articles/s41374-020-0377-8.pdf#page=40), report whole-section INSM1 (A-8) and NR4A3 (H-7) stains. Grade groups exhaust all 57 tumors. Every displayed percentage fits its own fraction, including 5/8 rounded half up to 63%.

| Stain | Low grade (39) | High grade (18) | Sum | Overall reported |
|---|---:|---:|---:|---:|
| INSM1 | 19 | 14 | 33 | 35 |
| NR4A3 | 20 | 17 | 37 | 37 |
| Either | 28 | 18 | 46 | 46 |

**One discrepancy, wang-us77.** Both editions imply 57.9% by grade versus 61.4% overall. No ungraded cases remain to supply two extra positives. Inclusion–exclusion gives 11 + 13 double positives by grade versus 26 overall. This inherits the same difference. Changing the overall count or changing the grade counts could reconcile the arithmetic. The originals do not select a repair. The reported high-grade fractions exceed the low-grade fractions for both stains. The combination detects more tumors than either stain alone under either INSM1 total, yet misses 11. Exact paired results require the original scoring table.

The comparator set comprises 8 myoepitheliomas, 12 myoepithelial carcinomas and seven groups of ten, including skeletal myxoid chondrosarcoma. INSM1 stained two ossifying fibromyxoid tumors. NR4A3 positives in the five reported groups sum to 20 (5 + 2 + 1 + 7 + 5). Only one of these is an ossifying fibromyxoid tumor. Thus at least 21 mimics would stain on an either-positive rule. The abstract gives no joint control table. A single positive stain cannot establish the diagnosis.

Neither abstract supplies a bibliography. The earlier [Yoshida series](https://www.nature.com/articles/modpathol2017189.pdf) provides a relevant comparison for the unnamed prior result. Detection was 28/31 under a defined threshold, with 11/187 positive mimics. Its lack of association between staining extent and cytomorphology does not test the meeting's binary positivity by grade. Later [17-case data](https://pubmed.ncbi.nlm.nih.gov/36563884/) show 13/16 positive at ≥5% cells with any intensity but only 31% with moderate or strong staining in >25% of cells. [Giner](https://pubmed.ncbi.nlm.nih.gov/36376703/) reports 38.7%. These abstract comparisons caution against transporting a rate across scoring schemes. None resolves the missing counts.

The meeting reports break-apart testing at either locus. [Huang](https://pubmed.ncbi.nlm.nih.gov/36948401/) supports the predominant partner and [Qin](https://pubmed.ncbi.nlm.nih.gov/41644428/) the morphologic range. [A later exceptional case](https://pubmed.ncbi.nlm.nih.gov/41315062/) reports HSPA8::NR4A2. Recurrent NR4A3 fusion should not be read as a universal finding. No assay split or paired fusion assignment can be recovered for the meeting series.

## Other observations and limits

Dehner et al., abstract 53, printed pp 43–44 in [Modern Pathology](https://www.nature.com/articles/s41379-020-0463-x.pdf#page=14) and [Laboratory Investigation](https://www.nature.com/articles/s41374-020-0377-8.pdf#page=14), studied four EMC among 20 tumors. TRPV4 staining was positive in two and negative in two. No grade, molecular confirmation, drug exposure or follow-up is given for these four. Neither abstract reports treatment efficacy.

No additional attributable EMC emerged. Abstracts 71 and 94 leave some sarcoma diagnoses unspecified. In 75 an EWSR1 rearrangement spans several other entities. In 76 the EWSR1 partners shown across four cases are VEZF1, TFCP2 twice and CREB3L1. In 102 the angiosarcoma result illustrates another marker pitfall. Unlisted histologies remain unknown. Reopen if case-level data identify EMC.

The [public receipts](sources.json) reuse the prior publisher files, PubMed search and records, OpenAlex searches and Crossref updates queries. Neither DOI returned a linked update and neither PubMed entry lists a notice. No matching subsequent full paper was established by author, marker or count. Search and indexing gaps remain possible. Seek a dated correction or paired grade and marker table before revising either number. Independent human verification remains pending.
