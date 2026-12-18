---
id: DOC-EMC-ANTIGENS-CASECOURSES-20261218
title: Which treatment and recurrence findings can be assigned to EMC?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Separate documented treatment exposure from response, toxicity and survival across four clinical reports.
scope: Three mixed studies and one pulmonary recurrence report. AI audit. Human review Pending.
audience: [external reviewers, maintainers]
---

# One pulmonary relapse and three studies with treatment exposure

[The clinical case](https://pmc.ncbi.nlm.nih.gov/articles/PMC8080480/) identifies extraskeletal myxoid chondrosarcoma (EMC) in primary pathology on PDF p. 1. The abstract shortens the diagnosis. Wide excision and postoperative radiation preceded roughly three years of follow-up without reported recurrence. The March 2020 cough presentation precedes the outbreak start stated in the abstract, December 2020. The Discussion itself describes initial reporting in January 2020.

On p. 2, Figure 1 shows pulmonary opacities. The authors report a positive pharyngeal viral test and a lung biopsy interpreted as recurrent myxoid sarcoma. They attribute the metastasis to the prior cancer. No paired molecular verification or way to assign each opacity to a cause is given. References 8 and 9 address bone chondrosarcoma and early lung cancer. The Discussion assigns azithromycin and tocilizumab to infection. Case presentation paragraph Par13 records subsequent palliative chemotherapy, while Discussion Par16 on p. 3 describes planning it after recovery. Both could be true in sequence. Preserve the administration statement with that qualification. No drug, timing, tumor response or subsequent survival can be extracted.

## Mixed studies

- [KW-2450](https://pmc.ncbi.nlm.nih.gov/articles/PMC4832855/) Table 1 on PDF p. 4 identifies one EMC. All 13 had metastatic disease, prior surgery and at least one study dose. Three lacked response assessment. Four of the remaining ten had stable disease and six progressed. The individual EMC outcome is unknown. Table 2 and Figure 3 give no histology key. Figure S1 and Data S1 concern preclinical work. [NCT00921336](https://clinicaltrials.gov/study/NCT00921336) agrees on enrollment.
- [Fruquintinib](https://pmc.ncbi.nlm.nih.gov/articles/PMC11456709/) Table 1 on PDF p. 4 names EMC in the dagger footnote for nine other soft tissue sarcomas. A count of one requires one exclusive label per person. The seven chondrosarcomas have their own row. All included patients had prior TKI treatment. The resistances listed as one through four have counts totaling 124, with the first three printed percentages inconsistent with those counts. Table 3 gives 28 of 33 with soft tissue sarcoma disease control. Figures 1–3 lack an EMC curve or symbol. Tables 1 and 4 and supplementary Figure S2 support 18 monotherapy patients. Figure 4 and supplementary Tables S1, S3 and S6 support 17. A different combination definition might explain the difference. No regimen assignment follows for EMC. [NCT06202599](https://clinicaltrials.gov/study/NCT06202599) agrees on 124 and was first posted after completion.
- [AMXT 1501 plus DFMO](https://pmc.ncbi.nlm.nih.gov/articles/PMC12451337/) Table 2 on PDF p. 4 lists one EMC and a separate chondrosarcoma. The DFMO header misses the lower dose in part 1. Figure 1 names diagnoses accounting for 13 of 14 expansion patients, so the missing EMC label cannot exclude participation in expansion. Figure 2A on p. 10 shows 25 bars including three labeled sarcoma. The activity population required imaging and numbered 35 of 56 treated. The text assigns the two confirmed partial responses to diffuse midline glioma and breast cancer. Excluding one short stable glioma leaves 17 of 35 meeting clinical benefit criteria. Figures 2B and 3 give no EMC outcome. [NCT03536728](https://clinicaltrials.gov/study/NCT03536728) links the same report.

## A safety qualifier matters

The AMXT abstract reports no grade 4 or 5 treatment-emergent adverse events. Tables 3–4 on pp. 5–6 count patients by worst severity. One had grade 4 and 15 had grade 5. The fatal outcome row agrees with the latter. **Zero applies to events classified as treatment-related at these grades.** The tables establish neither study-drug causation of those deaths nor the EMC participant's status. Tables 5–6 also require clarification of the related-event window, gastrointestinal counts and hypocalcemia grade block. See [checks](checks.csv) for alternative readings. These are mixed-population observations.

## Audit limits and replay

[Coverage](coverage.csv) distinguishes unavailable individual linkages from missing documents. PMC XML, PDF, listed figures and supplements were available for all applicable sections. No posted result set accompanied the three registry records. The cached PubMed records had no correction links. Crossref returned no update links for the case and AMXT and rate-limited the other two requests. These checks cannot rule out later notices. No forward citation transfer was established. No matching earlier checks were found by PMID, DOI or registry identifier. Different studies do not establish four unique people. Do not pool them.

Use [shared receipts](../courses18/sources.json). Run `python -B check.py` here for packet checks and `python -B check.py PATH_TO_CACHE/courses18/raw` for original hashes and content tests. Reinspect figure images independently. Prioritize the AMXT attribution labels and the fruquintinib treatment split before using pooled safety or regimen estimates. Human review Pending.
