---
id: DOC-EMC-DENOMINATORS-REGIMENS-20261217
title: Which mixed sarcoma regimens can be linked to an EMC outcome?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Reconcile enrollment, treatment exposure, response and harms against original reports.
scope: Eleven previously checked reports with linked sources and earlier audit packets.
audience: [external reviewers, maintainers]
---

# Which mixed sarcoma regimens can be linked to an EMC outcome?

**AI audit, human review Pending.** The clearest newly checked case is progressive disease in the only EMC row of the [NDLS study](https://pmc.ncbi.nlm.nih.gov/articles/PMC6881752/). Table 2 identifies cyclophosphamide as the partner. All three metastatic responses in Figure 1 were in gemcitabine combinations for other diagnoses. Clinical decisions cannot follow from that comparison.

## What the primary reports establish

| Original report and location | Finding and boundary |
|---|---|
| [NDLS](https://pubmed.ncbi.nlm.nih.gov/31827370/) §§3.1–3.4, Tables 1–3, Figures 1–2 | Six of seven metastatic cases assessed. Three deaths are printed as 18.18%. That percentage fits two of eleven. Three visible survival drops favor three events. Two nodal cases use eleven as denominator while adjacent rows use seven. At least two people had both grades of adverse events if counts refer to unique individuals within grade. No specific toxicity or survival time is reported for EMC. |
| [Olaratumab](https://pubmed.ncbi.nlm.nih.gov/32391141/) Methods, first two Results paragraphs, Tables 1–3 and Figure 1 | Three EMC among 172 evaluable. Histology rows sum to 162 and sex counts to 177. Abstract and Results give 2 complete, 34 partial, 79 stable and 58 progressive, totaling 173. Named partial responses sum to 33. Substituting 33 would fix the total but break the repeated 36/172 response result. No EMC is named among responders. The discrepancy prevents inferring zero. Overall survival was immature despite the abstract comparison. |
| [Doxorubicin with pembrolizumab](https://pubmed.ncbi.nlm.nih.gov/32910151/) Tables 1–2, Figure A–B, Supplements 1–2 and [registry outcomes](https://clinicaltrials.gov/study/NCT02888665?tab=results) | One EMC among five chondrosarcomas. Neither three regressions nor two durable regressions identify that person. Initial pembrolizumab preceded combination therapy. Registry survival uses 37 while response timing uses five. Correlative and safety analyses give no separate EMC estimate. |
| [GeDDiS](https://pubmed.ncbi.nlm.nih.gov/28882536/) Figure 1 and Appendix Tables 2–4 and 8 | Local malignant solitary fibrous tumor became EMC on central review. One patient started in the combination arm. Day eight docetaxel receipt remains unknown. Local baseline labels govern subgroup analyses. Keep the [previous audit](../../2026-12-16-emc-safety/geddis/README.md) for mixed efficacy, safety, time windows and interval discrepancies. |
| [Early trials](https://pubmed.ncbi.nlm.nih.gov/35255445/) Table 1, Supplement Tables S1–S2 and S7 | Three EMC entries across settings represent two to three people. The Other histotype group contains 37 entries, seven with severe toxicity. Zero through three affected EMC entries remain possible. [Earlier work](../../2026-12-16-emc-safety/phase/README.md) addresses repeated participation, screening, response and survival. |

## Where the reviews lead

* [Trabectedin](https://pubmed.ncbi.nlm.nih.gov/27234989/) Table 1 and reference 49 lead to [CTOS Poster 036](https://www.ctos.org/Portals/0/PDF/2015%20CTOS%20Final%20Program.pdf) pp 149–150. Five myxoid cases lack specific confirmation. The poster names CT only. Keep the [prior age and toxicity caveats](../../2026-12-17-emc-completion/posters/README.md). The prolonged median belongs to mesenchymal disease.
* [Facts and Hopes](https://pubmed.ncbi.nlm.nih.gov/32601077/) Table 3 calls EMC “ECM” and [Emerging Trends](https://pubmed.ncbi.nlm.nih.gov/36905579/) Table 2 uses “ESMC”. The [interim abstract](https://doi.org/10.1093/annonc/mdz283.002) reports four EMC, 43 centrally evaluable overall and three partial responses. [Final IMMUNOSARC](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/) Table 1 and Results include four EMC and identify one EMC partial response among five across diagnoses. Retain one study. [Previous comparison](../../2026-12-16-emc-recurrence/links/README.md) documents the differing analysis populations.
* [Immunotherapy landscape](https://pubmed.ncbi.nlm.nih.gov/36686827/) Table 1 and supplementary T-VEC row 4 pp 20–21 point to [Kelly](https://pmc.ncbi.nlm.nih.gov/articles/PMC6990941/) Table 1 note b and the Results paragraph listing responders. These support one EMC exposure. The seven named partial responses include one first observed at week 32. None carries an EMC label. [Italiano](https://pmc.ncbi.nlm.nih.gov/articles/PMC5833654/) Table 1 note a gives two extraskeletal chondrosarcomas without specifying myxoid. The primary ancillary PDF requests returned HTML. Disease identity remains open. See [previous recovery](../../2026-12-17-emc-guidance/immunoreview/README.md) for Starzer, Alliance, Liu and pediatric cases. S1 row 25 preserves the severe grade qualifier omitted in the review narrative.
* [Pazopanib case](https://pubmed.ncbi.nlm.nih.gov/37736255/) Table 2 reference 46 describes an initial EMC diagnosis. [Original case 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC6458862/) supplies a differential, negative NR4A3 testing twice and an alternate fusion. Keep as diagnostic context only.
* [MAPK review](https://pubmed.ncbi.nlm.nih.gov/40909947/) Sunitinib references 67 and 69 concern separate single-agent and combination evidence. The Cabozantinib paragraph gives a [registry identifier](https://clinicaltrials.gov/study/NCT01755195?tab=results). The [original publication](https://pmc.ncbi.nlm.nih.gov/articles/PMC8776602/) Table 1 and confirmed response paragraph place one EMC partial response among six overall, with three EMC among 54 treated. The 49.3% six-month progression-free estimate applies across histologies.

## Limits and replay

[Coverage](coverage.csv) records sections, table and figure readings, attachments and unresolved interpretations. [Checks](checks.csv) add tests to earlier work. Sources include original XML, actual display images, listed supplements, registry records, PubMed links and Crossref update queries. Search negatives cannot exclude later revisions. Commentary metadata supplies no formal correction. Radiographic labels were read as published. No independent imaging adjudication, linkage across studies or patient-level pooling was attempted. Keep the landscape review partial pending the unqualified histology and linked supplements. The historical trabectedin and diagnostic mimic reports remain contextual for eligibility. All other named reports have section coverage for the EMC question with the limitations above.

Run `python -B check.py` here for ledger checks and arithmetic. Append the path to the private raw cache to verify [receipts](sources.json), original XML, registry, HTML and supplementary table assertions. Image and PDF readings are manual with hash checks. For independent review, prioritize the olaratumab response allocation, the NDLS survival count and the primary pathology description behind reference 49.
