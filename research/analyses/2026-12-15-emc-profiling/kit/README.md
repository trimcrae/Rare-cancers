---
id: DOC-EMC-KIT-TREATMENT-LINKS
title: Two different KIT findings and two different treatment histories
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Separate prolonged response from measurable change in lung metastases.
scope: Published EMC cases with a KIT alteration and a check of related Italian reports.
audience: [external reviewers, maintainers]
---

# What happened in the lungs in the KIT reports?

**One patient with confirmed EMC and bilateral lung metastases had stable disease for three years while taking imatinib.** The [Jennings report, Investigations, Treatment and Outcome](https://pmc.ncbi.nlm.nih.gov/articles/PMC8395296/) describes the NR4A3 rearrangement, a KIT exon 11 change (c.1669 T>G) and lung metastases on the initial CT. The word “response” appears in the title. The follow-up describes stability of the disease overall, without a formal RECIST category, paired lung dimensions or pretreatment lung growth. Figure 1 shows pathology. The baseline dimensions refer to abdominal and groin masses. We cannot conclude that lung tumors shrank, or that treatment caused the stability.

## Why another long response should stay separate

[Urbini et al., Results and Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC6073125/) and the [publisher version](https://www.mdpi.com/1422-0067/19/7/1855) identify a different KIT exon 11 change (p.D579del) in sample 1. The patient had a prolonged response on **sunitinib**. No duration, formal category or site of response is given there. The authors explicitly state that this patient never received imatinib.

In [Supplementary Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC6073125.1/ijms-19-01855-s001.pdf), all 20 cases have an NR4A3 fusion. Nine list distant relapse involving lung, including one also listing lymph nodes. Two list other sites, seven have no recorded distant relapse and two have unknown status. Sample 1 lists **abdomen**. This is a relapse history, without timing relative to sunitinib. Lung disease at another time remains possible. None of the nine lung histories is assigned an individual treatment outcome by this table.

Urbini cites the earlier [two cases](https://pmc.ncbi.nlm.nih.gov/articles/PMC3534218/) and [ten-person series](https://pubmed.ncbi.nlm.nih.gov/24703573/). Case 1 in the two-case paper later had disease in the lungs and elsewhere and a reported response at all sites. Its numerical change concerns a peritoneal lesion. There is no explicit identification of that case as Urbini sample 1. Do not transfer its result to the KIT observation or count the prolonged response as a new independent responder. The [2013 anthracycline series](../firstline/README.md) likewise supplies no crosswalk. [Earlier sunitinib checks](../../2026-12-13-emc-lung-outcomes/history/README.md).

## Checks for further cases

- [Wang et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC9052449/), Discussion and references 20 and 23, recount the two prior treatment histories. Their own KIT exon 13 case received no sunitinib. The [ovarian case preprint](https://doi.org/10.21203/rs.3.rs-2332528/v1) describes another exon 11 change and [surgery without additional treatment, p. 4](https://assets-eu.researchsquare.com/files/rs-2332528/v1_covered.pdf#page=4). Neither supports another treated case.
- [Huang et al.](https://pubmed.ncbi.nlm.nih.gov/36948401/) report KIT p.E554K in 2/48 tested cases. The abstract, text of eight public supplementary files including [Table S4](https://ars.els-cdn.com/content/image/1-s2.0-S0893395223000662-mmc8.docx) and the [previous prognosis review](../../2026-12-13-emc-audit/prognosis/README.md) do not link these cases to a targeted treatment or lung response. The publisher body remained unavailable. Positive protein staining alone cannot establish a KIT gene alteration.

**Decision.** Preserve the imatinib observation as a case with known lung involvement. No site-specific effect, predictive marker, treatment recommendation or trial count follows. Seek a longitudinal report explicitly linking the Italian sunitinib history to the KIT case or clarifying the lung measurements during imatinib therapy.

[Source receipts](sources.json) include the PubMed search (12 records), seven linked citations and two Crossref searches. Searches overlap. Europe PMC timed out. This targeted screen does not establish full coverage of unindexed cases or inaccessible supplements. The 2014 sunitinib and 2023 Huang articles remain limited to available abstract or supplementary evidence. Run `python -B check.py` for the [20 rows](relapse.csv) or supply the raw directory for source checks with lxml and Poppler. AI inspection of the original supplement and clinical reports awaits independent human verification.
