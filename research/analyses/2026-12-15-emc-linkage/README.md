---
id: DOC-EMC-LINKAGE-20261215
title: Checking a 78% complete response claim and recovering EMC outcomes across formats
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Test whether trial results can be assigned to an EMC participant or to lung metastases and identify material reporting discrepancies.
scope: Follow-up of selected trials, reviews and the five known positive groups in the fixed retrieval study.
audience: [external reviewers, maintainers]
---

# What the original trial records change

**A review reports a 78% complete response rate. The cited trial accounts for all 37 participants with zero complete responses.** The trial included one person with extraskeletal myxoid chondrosarcoma (EMC). Their individual response remains unresolved. Separately, checking how readers get to an EMC result revealed a missing appendix in one PDF and a link to the wrong trial phase in another paper. No new lung response could be verified.

## Highest priority for independent human review

1. Read the right column of [Husain et al., p. e235, reference 55](https://pmc-oa-opendata.s3.amazonaws.com/PMC10166169.1/PMC10166169.1.pdf#page=3). Find the sentence on doxorubicin and pembrolizumab in trial NCT02888665.
2. Compare [Pollack et al., Table 1 and Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC7489365/#cbr200012t1). Seven people had a confirmed partial response, 22 had stable disease, seven progressed and one could not be evaluated. Together they account for 37. The first two categories add to 29/37, or 78.4%. Stability and partial shrinkage are both different from a complete response. The origin of the review's figure is unknown.
3. Verify the design and survival claims in the same sentence. The trial was nonrandomized and reported median overall survival of 27.6 months. The review's own [Table 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC10166169.1/PMC10166169.1.pdf#page=5), the [earlier abstract and final report](companion/README.md) and the [registry](https://clinicaltrials.gov/study/NCT02888665?tab=results) provide different checks on the claim. None supports 78% complete response.

The discrepancy is large enough to warrant a **separate, narrow correction inquiry if independently confirmed**. Check for a newer publisher correction first. The finding arose during a search for a missing outcome. It tells us nothing about how frequently reviews make errors. Keep it separate from the six-month EMC letter.

The [36 bars in the trial figure](pollack/README.md) also differ from the table in two diagnostic groups. Removing one unevaluable person cannot explain both differences. A separate plot would suggest stable disease for the participant with EMC if its five curves represent the five chondrosarcomas in the table exactly once. We lack a key to verify this. Neither an overall response category nor a change in lung tumors can be assigned to this individual with confidence.

## How a real outcome disappears

Among the [five known trial groups](../2026-12-13-emc-validation/README.md) with an assignable best overall response for at least one person with EMC, three answers were in the PDF text or tables. Reading the anlotinib chart added a fourth. The [sorafenib PDF](https://europepmc.org/articles/PMC2716936?pdf=render) mentions two chondrosarcomas. Only the [online appendix, Table A3](https://pmc.ncbi.nlm.nih.gov/articles/PMC2716936/#TA3) distinguishes one EMC from one conventional chondrosarcoma and shows stable disease in each. Both were among participants on study for at least six months. Stability alone cannot tell us whether treatment slowed growth.

The [paired format comparison](formats/README.md) is a retrospective check of **known positives**. These counts cannot estimate search sensitivity across 659 records, the frequency of missing data or the likelihood of treatment success. Retain five groups. For a fresh validation, specify the records and outcome rules in advance, include negatives and record which PDF text, figures and online supplements an independent human reviewer needed. The evidence-retrieval paper still needs that validation.

A second obstacle is the [link in reference 62 of an EMC review](interim/README.md). The reference names a phase II report but opens the phase I abstract. The [full trial report](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/) confirms one partial response by standard size criteria among four people with EMC enrolled in phase II of sunitinib plus nivolumab. It does not tell us which organs responded. Two responses reported under another scan method may overlap with this one.

## Follow-up of the original leads

| Question | Decision and supporting evidence |
|---|---|
| Can we assign the two Michigan outcomes by matching counts? | No. The [same review](michigan/README.md) grouped the two sorafenib participants together despite their different diagnoses. It excluded EMC studies but retained a mixed trial containing EMC. Its two Michigan chondrosarcomas with one stable case cannot be assumed to be the two known EMC participants. |
| Did the marked chest findings represent lung metastases? | The [citation search](legend/README.md) found no caption identifying the lesions. The separate combination study's marker analysis cannot identify who responded. Its reported association needs the original analysis definitions. |
| Did other trial reports supply an individual outcome? | The [George tables](george/README.md) disagree on the 24-week stable total. The [Gounder abstract](gounder/README.md) gives 56 weeks in myxoid chondrosarcoma without specifying extraskeletal disease. Do not merge this with a later 51-week measurement of selected tumors. |
| Did a person with EMC describe the burden of disease? | [One patient report](cincinnati/README.md) identifies difficulties on five of seven measures following multiple treatments. The corrected table layout matters for reading the scores. No baseline or single-drug attribution is available. |

**Next public source.** Seek the oral presentation or slides for [ESMO 2019 abstract 1669O](https://doi.org/10.1093/annonc/mdz283.002). The abstract alone cannot distinguish the EMC cases by response method. Look for identifiers linking the four cases to RECIST and Choi categories, sites and pretreatment scans. Keep the meeting report and final analysis within the same trial. Reopen the Italian and Michigan searches only with a caption, patient table or a new route to those materials.

## Verification and scope

Run `python -B replay.py` in this directory for the nine local checks. Add a cache root with one `<section>/raw` directory per analysis to check hashes and selected source passages, tables, links and image colors. Source receipts, calculations and access limits are in each section. See also the [PubMed record](pubmed.json). The original reports are excluded from the archive. Some snapshots came from earlier searches. Checks used Python 3.12, PyMuPDF, lxml, NumPy, Pillow and pdftotext. They cannot verify clinical interpretation, missing sources or patient identity.

The [initial plan](plan.txt) followed the [previous handoff](../2026-12-15-emc-followup/README.md) at 19:59 UTC on 15 December 2026 from b4f6c41b9e. Seven slots covered coordination and paired source checks, the Italian caption, Michigan, Pollack companion records, George, Gounder and Cincinnati. The correction and format comparison arose during review. AI readers used inherited model and effort with shared context. No independent human adjudication. Usage unavailable. About 16 minutes before repository checks. This targeted public evidence review has incomplete full-text coverage.
