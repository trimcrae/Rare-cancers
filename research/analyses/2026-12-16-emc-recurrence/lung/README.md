---
id: DOC-EMC-RECURRENCE-LUNG-20261216
title: Which paper supports each drug and what did the second case receive?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Flag conflicting units in a primary treatment report and resolve the clinical references in a lung case review.
scope: Targeted checks of Balanzá references 13 through 16 and linked Italian reports.
audience: [maintainers, external reviewers]
---

# A thousandfold unit discrepancy in a two-patient report

**Flag the gram entry as unsafe to reuse.** In the 2012 sunitinib report, the second patient's increase is given as **50 mg/day in the abstract and 50 g/day in the case narrative**. The latter converts to 50,000 mg/day. Both passages use milligrams for the starting amount. A missing letter in the case description is plausible. Use the abstract unit when describing what the abstract reports. The actual administration remains unverified. This discrepancy gives no evidence that anyone received the gram quantity or was harmed. These historical figures are unsuitable for prescribing.

Check [publisher text](https://link.springer.com/article/10.1186/2045-3329-2-22), [publisher PDF](https://link.springer.com/content/pdf/10.1186/2045-3329-2-22.pdf) and [PMC PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC3534218.1/PMC3534218.1.pdf), page 1 Results against page 3 right column. The conflict survives both PDFs, the publisher HTML and archived XML. [PubMed](https://pubmed.ncbi.nlm.nih.gov/23058004/) reproduces the abstract. These versions share a source. An independent human reader should check those two pages first, then look for a public correction or source documentation establishing the administered unit before assigning actual exposure.

## What the two histories show

Stacchiotti et al. (10.1186/2045-3329-2-22) describe two pretreated patients with progressive metastatic extraskeletal myxoid chondrosarcoma (EMC) in an Italian report led from Milan, both with lung disease. The authors assign EWSR1–CHN (NR4A3) to both. The first history gives separate break-apart tests for the two genes. The second provides less assay detail.

- **First case.** Age 53 at diagnosis in October 2006 fits age 58 at treatment in June 2011. The abstract places the series start in July. At month six, Figures 2C and 3D imply two months off treatment, the case narrative five, and Discussion four. Stopping after five weeks supports roughly five months off by month six. The progression time from baseline is clearer than the interruption length. Keep the reported overall RECIST response, the earlier metabolic response, and Figure 3's peritoneal example distinct. The text describes shrinkage across sites without a separate measured lung response.
- **Second case.** The abstract gives age 63 and the case narrative 67. Keep age unresolved. The text reports stable disease three months after the October 2011 start, followed by a size response at six months. The latter observation supplies neither a percentage change in lung tumors nor an explicit RECIST partial response. It cannot establish the effect of the increase.
- **Overlap.** The [later ten-patient abstract](https://pubmed.ncbi.nlm.nih.gov/24703573/) explicitly builds on the two earlier observations, with treatment starting from July 2011. Treat overlap as likely and avoid adding the groups. Its common starting regimen cannot establish an individual escalation. Prior chemotherapy in the first case also leaves possible overlap with the separate Italian chemotherapy cohort. No identity linkage is assumed.

## How the lung review points to these reports

[Balanzá et al.](https://pmc-oa-opendata.s3.amazonaws.com/PMC5011171.1/PMC5011171.1.pdf) (10.1016/j.ijscr.2016.08.025), Discussion pages 98–99, references pages 100–101. Their own Mexican case concerns a presumed primary lung tumor treated by resection in a report published in 2016. No individual NR4A3 test is evident. Keep it separate from systemic treatment of metastatic EMC.

| Read on page 99 | Where to verify |
|---|---|
| Stacchiotti's anthracycline activity attributed to reference 15 | **14**, [2013 original](https://pmc.ncbi.nlm.nih.gov/articles/PMC3879193/), 10.1186/2045-3329-3-16, Results and Conclusions. Four partial responses in ten evaluable among eleven treated. Reference 15 discusses historical chemotherapy, including an earlier response from Han, and prior therapy in case one. Its own two treatment observations address sunitinib. |
| Sunitinib linked to reference 16 | **15**, the two-patient report above. The [public abstract for 16](https://pubmed.ncbi.nlm.nih.gov/21547635/) (10.1007/s11748-010-0674-z) concerns chest tumor rupture, surgery and recurrence. The publisher offered only a preview. Whether that paper also discussed sunitinib is open. |

An adjacent-reference explanation also fits the primary CT features and MRI preference attributed to 14. [Kapoor et al., reference 13](https://pmc.ncbi.nlm.nih.gov/articles/PMC4110079/), Results and Discussion, directly describe them, with primary CT in only two cases and MRI in four. The ten-year distant risk language on page 98 has a closer match in 14's introduction than in 15, which mentions about 40% without specifying that interval. These are leads for source tracing. **Do not shift every reference.** All five Stacchiotti table entries correctly point to 14.

## Six lung cases can coexist with ten

Balanzá Tables 2–3 give four metastatic at diagnosis and then seven metastatic including six lung during clinical follow-up. In the Milan and Italian Rare Cancer Network series (January 2001 to June 2013), source Table 2 has four already metastatic at diagnosis (3, 7, 8, 11). Of the seven initially localized, six had lung involvement at chemotherapy and one had bone involvement. Including the original four gives **ten with lung involvement at chemotherapy**. This timing interpretation exactly reconciles the lung counts. The review does not specify how it counted other sites or define every follow-up denominator.

Table 5 gives eleven for chemotherapy and zeros in specific surgical columns. The source records complete resections after chemotherapy in patients 1, 7 and 10. Those operations need not match the listed local procedures. Keep observation time up to qualifying surgery under the [original censoring rule](../../2026-12-16-emc-systematic/surgery/README.md). The review supplies no independent patient times and does not repeat the disputed six-month progression-free percentage. The [prior molecular check](../../2026-12-16-emc-systematic/downstream/README.md) stands. Eleven NR4A3 and nine EWS rearrangements do not establish eleven specific fusions.

## Limits and reproduction

AI-only exploratory follow-through on a previously flagged review. The [15 checks](checks.csv) are tests, not independent error counts. The citation problem and the primary unit conflict are distinct. No public correction surfaced in PubMed linked notices or Crossref updates for the four central reports on 16 December 2026. An earlier same-day cached result covers the rate-limited Crossref call for Balanzá. A supplementary PubMed search warned that the quoted title was unavailable. PMC listed version 1 for the two-patient report.

PubMed cited-by returned 16 records for the 2012 paper and nine for Balanzá. Accessible texts covered 15 and eight respectively, with one publisher preview in each group. A bounded text search found no literal 50 followed by g or mg there. It misses alternative wording, images and unindexed reports. The direct link from Balanzá to the two-patient report does not repeat its unit discrepancy. Check future versions for a unit correction. No patient outcome or prescribing conclusion follows from the screen.

Run `python -B check.py` locally. For archive verification, save each successful response from [the manifest](sources.json) under its receipt key in a separate directory and pass that directory as the argument. Requires `pdftotext`. Dynamic pages may change. Stored hashes identify checked versions. Manual judgments still require reading the cited passages.
