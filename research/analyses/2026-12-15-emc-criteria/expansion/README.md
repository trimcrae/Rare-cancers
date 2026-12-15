---
id: DOC-EMC-EXPANSION-LIMITS
title: What the 24-person IMMUNOSARC II cohort tells us about stable disease and treatment order
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Separate best response from the six-month count and prior antiangiogenic exposure from prior treatment of any kind.
scope: Dedicated EMC cohort in ASCO 2025 abstract 11513, protocol definitions and a citation audit.
audience: [external reviewers, maintainers]
---

# At least ten of the sixteen had stable disease as their best response

**The six-month result mostly reflects stability.** [Hindi et al., ASCO 2025, abstract 11513](https://doi.org/10.1200/JCO.2025.43.16_suppl.11513) studied sunitinib plus nivolumab in a later, [separately recruited EMC cohort](../../2026-12-14-emc-lung-growth/membership/README.md). The [abstract text](https://api.crossref.org/works/10.1200/JCO.2025.43.16_suppl.11513) reports 24 enrolled, 22 with metastases at entry, 23 evaluable and 16 of those 23 free of progression at six months. It lists 2 partial responses, 18 stable and 2 progressive as best response by RECIST 1.1.

These counts alone constrain which outcomes could belong to the same people. Assume each count refers to distinct people within the same 24 and each best response is exclusive. No assumption that the various analysis groups are identical is needed.

| Among the 16 described as free of progression at six months | Minimum number | Reason |
|---|---:|---|
| Had metastatic disease at entry | 14 | At most two of the 24 were outside the metastatic group. |
| Had stable disease as best response | 10 | At most six of the 24 were outside the 18 stable cases. |
| Met both descriptions | **8** | At most eight were outside one or both groups. |

For example, the minimum of eight is reached if all six people without a stable best response and two different people outside the metastatic group are among the 16. This illustrates a possible allocation only. The minimum becomes nine if all 22 with reported responses belonged to the 23 evaluable. Membership is unclear. Neither partial response can be assigned to someone with known metastases from counts alone. Both partial responses could have occurred outside that group. No lung site is reported. The overlap does not imply a specific scan at six months, stable measurements throughout, or a drug effect. The [separately reported 77%](../../2026-12-13-emc-response/endpoint/boundary.md) is unnecessary for this calculation.

**Which denominator?** The only integer denominator up to 24 for which 18 rounds to 82% is 22. Both 2/22 values round to 9%. That supports 22 classified outcomes, leaving two enrollees without a reported category. The abstract does not say why. The [version 8 protocol](https://euclinicaltrials.eu/ctis-public-api/documents/2024-514776-40-00/081464dc-a989-47db-8751-8540302b10c4/download), pp. 61–62 and 65, distinguishes response evaluation from the efficacy population. The stage 2 response endpoint uses RECIST 1.1. Choi criteria appear in the stage 1 endpoints and the shared imaging instructions on p. 50. No Choi result is reported for this EMC expansion.

## Can the study tell us to use the combination first?

**No.** The abstract suggests greater benefit earlier. Its comparison splits 23 people by previous exposure to antiangiogenic treatment, meaning drugs that interfere with tumor blood vessel growth. Six with prior exposure had median progression-free survival of seven months versus 13 in the other group (reported p = 0.11). Median overall survival was 28 months versus unreached (reported p = 0.038).

Only 13 of 24 were treatment naïve. Even if all 13 were among the 17 without prior antiangiogenic treatment, at least four of those 17 had received other treatment. If the excluded person was treatment naïve, five had. This assumes complete exposure classification and consistent definitions. The two RECIST partial responses could both be in either exposure group. The comparison cannot establish which line of therapy works better. Prior disease history and selection could also account for differences. Protocol pp. 30–31 allow previous antiangiogenics, untreated EMC and some recently diagnosed metastatic cases. Eligibility cannot provide pretreatment growth rates.

## A citation trail that leads to another trial

[Semantic Scholar's citations for the 2025 EMC abstract](https://api.semanticscholar.org/graph/v1/paper/DOI:10.1200/JCO.2025.43.16_suppl.11513?fields=title,citations.title,citations.abstract,openAccessPdf) included Pozas et al. Its [reverse lookup](https://api.semanticscholar.org/graph/v1/paper/16a8f06e923c1cf265f093bdb907431a2398af39/references?fields=title,externalIds&limit=500) also linked the review to the abstract. These are two views of the same index.

- [Pozas et al., PDF pp. 11 and 13](https://pmc-oa-opendata.s3.amazonaws.com/PMC13367083.1/PMC13367083.1.pdf#page=11), reference 95, gives **2025 abstract 11514** on undifferentiated pleomorphic sarcoma. Reference 142 gives **2024 abstract 11513** on angiosarcoma. Both the [article XML](https://pmc.ncbi.nlm.nih.gov/articles/PMC13367083/) and [publisher-deposited reference list](https://api.crossref.org/works/10.1080/14796694.2026.2672686) contain 151 entries and the same 148 distinct reference DOIs. Neither contains the 2025 EMC abstract. Its absence also checks out in the PDF text and the OpenAlex reference list. The reason for the index discrepancy is unknown.
- The review does list EMC in Table 1 under [NCT05836571](https://clinicaltrials.gov/study/NCT05836571), a separate trial. Its registry listed EMC eligibility, estimated enrollment of 66 across diagnoses and no results. Do not count any EMC participants from that table.
- The [other citing article](https://doi.org/10.47184/tk.2025.04.2) has the correct abstract in its [Crossref references](https://api.crossref.org/works/10.47184/tk.2025.04.2). Its full text was restricted.

## Verification and decision

[Plan](plan.txt) · [Queries, source links, access failures and hashes](sources.json). We reused the [13 December abstract and protocol snapshots](../../2026-12-13-emc-response/endpoint/sources.tsv). A 15 December Europe PMC search for IMMUNOSARC from 1 May 2025 onward yielded 22 records. Screening all 22 XML files for EMC, extraskeletal myxoid and 11513 identified four leads. The [first review, ref. 23](https://pmc.ncbi.nlm.nih.gov/articles/PMC12416487/) and [second review, ref. 50](https://pmc.ncbi.nlm.nih.gov/articles/PMC13203055/) describe the earlier mixed trial. A [third](https://pmc.ncbi.nlm.nih.gov/articles/PMC12404982/) discusses sunitinib monotherapy for EMC, with 11513 referring to an unrelated 2021 abstract. The fourth is the Pozas review. OpenAIRE returned 27 titles including the 2025 abstract. A DataCite search for IMMUNOSARC and a Figshare lookup by DOI supplied no additional results. ASCO access failed. Some searches timed out or were rate limited. Full conference materials and unindexed reports remain unverified.

Run `python -B check.py` for the integer bounds. Add the raw cache directory as the argument to check recorded hashes, protocol and abstract passages, XML screening, DOI lists, PDF text and trial record. AI-assisted checks await human review.

Keep the six-month count, best response and treatment history separate. These exploratory limits do not justify a treatment-sequencing paper or a correction to the clinical review. Seek a published cross-tabulation of prior systemic therapies, best response, baseline sites and six-month status, including the two unclassified enrollees. Require the full original citation before treating an automated citation link as a clinical source.
