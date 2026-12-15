---
id: DOC-EMC-PROFILING-DIAGNOSIS
title: Two treatment histories where labels and genetic findings point in different directions
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Prevent treatment or lung outcomes from being assigned to the wrong diagnosis.
scope: A carcinoma series, an independent check of a related regimen and a circulating DNA study.
audience: [external reviewers, maintainers]
---

# Can either of these histories be attributed to confirmed EMC?

**Keep the everolimus case as a lead. Count neither record as an additional confirmed EMC drug response.** One report has the expected genetic finding without the clinical diagnosis. The other gives the diagnosis alongside an unusual genetic finding. Only the original studies can settle these questions.

## A treatment link hidden under carcinoma of unknown primary

In [Subbiah et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC5538848/), Tables 4 and 5 both use consecutive numbers 1–17. The Methods describe review by an institutional pathologist to confirm cancer of unknown primary before genetic profiling.

- Row 13 of Table 4 has epithelioid histology, three prior systemic treatments and EWSR1–NR4A3. Row 13 of Table 5 has vandetanib plus everolimus, listed as unmatched to the molecular findings. Best response was progressive disease with 2.7 months of progression-free survival. The age columns refer to different contexts. Table 4 specifies diagnosis. The paper also distinguishes age at referral.
- **Row 14**, a separate case with squamous histology, has stable lung lesions and a growing liver lesion. It would be a mistake to attach that lung observation to row 13.
- The combination of morphology and fusion deserves a pathology check. [A molecular case series](https://pubmed.ncbi.nlm.nih.gov/36754860/) shows how EMC can resemble other tumors. The carcinoma paper supplies no final reclassification to EMC. Do not relabel the patient on the strength of a table.

### Does a later trial resolve the diagnosis?

The [MD Anderson phase I report](https://pmc.ncbi.nlm.nih.gov/articles/PMC7973128/) studied the same combination at the same center. Its January 2013 to August 2016 screening period overlaps the end of the earlier 2011–13 referral window. The [trial record](https://clinicaltrials.gov/study/NCT01582191) gives 123 enrolled across the study. The paper describes 80 treated patients, 72 evaluable, with 64 measured changes in Figure 1A. These denominators represent different populations.

The decisive detail is in the [original supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC7973128.1/mmc1.docx). Table S3 lists an **EWSR1–NR4A3 fusion under sarcoma**. The table reports common alterations by tumor group. Figure 1 has no patient key for that fusion. Table S4 gives all seven partial responders. The two sarcomas are labeled undifferentiated pleomorphic sarcoma and epithelioid sarcoma. Neither row names this fusion. The reported 74% reduction belongs to the epithelioid sarcoma row. The similar wording in the unknown-primary series does not identify the same person.

Whether the two reports overlap, represent a later diagnosis change, or describe distinct people remains unknown. Do not add the records, claim a response for the fusion, or infer progression from absence in Table S4. A linked pathology review or an explicit trial subtype and best response would change that decision.

## A lung history in a blood test study

[Mc Connell et al., Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC7761870/) identify M2 as EMC with a chest-wall primary, lung metastasis and prior radiation. **Three months is the time from last treatment to blood sampling.** The report lacks a radiation site or paired lung outcome. It reports MEAF6–PHF1, also seen in [ossifying fibromyxoid tumors](https://pmc.ncbi.nlm.nih.gov/articles/PMC4053209/). Retain the original authors' diagnosis, flag the discrepancy and avoid assigning a different diagnosis or asserting NR4A3 confirmation. This resolves the [earlier flag](../../2026-12-15-emc-lung-retrieval/flags.csv) as far as this source permits.

Run `python -B check.py` on the [extracted fields](extract.csv) or add the original download folder for hash and table checks including the Word supplement. Final columns for the three kinds of rows are respectively best response and months, partial response and cycles, and metastasis site and time to sampling. [Receipts](sources.json) include targeted PubMed searches, 20 and 14 citing records returned by PubMed, trial lookups, files and update checks. These searches cannot exclude a later unlinked diagnostic reassessment. AI interpretation, pending independent human review.
