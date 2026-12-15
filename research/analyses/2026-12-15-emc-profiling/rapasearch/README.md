---
id: DOC-EMC-RAPALOG-PMC-SCREEN
title: Two trial participants and a separate lung progression before sunitinib
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Separate trial participation, drug exposure and lung outcomes in mixed cohorts.
scope: Targeted PMC search, two primary reports and selected supplements.
audience: [external reviewers, maintainers]
---

# One title hit missed two useful reports

The PMC title search found [Davis](https://pmc.ncbi.nlm.nih.gov/articles/PMC5400622/). Changing to body text, adding EWSR1-NR4A3 and limiting the drug list to eight names gave 89 records including Davis. These are different queries. The searches and article receipts are in sources.json under mtqTitle, mtqBody and the file keys in screen.csv. Counts are regex matches on flattened XML bodies or HTML articles. Abbreviations, pathway language, indexing differences and other diagnoses prevent reading them as patient counts. This was AI screening with targeted follow-through, without independent human review or exhaustive supplement coverage.

## Pulmonary progression preceded sunitinib

[Parsai et al., Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC7718495/) lists one EMC among 16 patients and no other chondrosarcoma. [Supplement, metastatic patient 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC7718495.1/mmc1.docx) calls the disease myxoid chondrosarcoma. That makes the link strong by elimination, without molecular confirmation. The lungs already had metastases at diagnosis. The primary mass received radiation and surgery. The team deferred systemic therapy until imaging showed progression. Lung disease progressed eight months after local treatment and sunitinib then started. This establishes the sequence but gives neither a growth rate nor a response on sunitinib. The temsirolimus recipient was patient 2 with Ewing-like sarcoma. Check later reports from this center for post-sunitinib imaging before counting another case.

## Two participants, unknown follow-up

[Yang et al., Methods, Table 2 and Figure 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC3342254/) and the [same table in Excel](https://plos.figshare.com/articles/dataset/_Characteristics_of_Sarcoma_Patients_Evaluated_/314590) agree. In table.json each row gives histology, refractory count and chemotherapy-naïve count. Two EMC patients belonged to the 49 metastatic refractory participants in the cyclophosphamide and sirolimus trial. The third belonged to the separate 22-person New Mexico cohort.

All 71 gave baseline serum. Yang alone does not verify each dose. Anywhere from zero to both EMC participants could be among the 41 sampled after cycle one or the 12 stable after four cycles. Figure 4 shows change in serum DR6 protein, not lesion size. Even the leiomyosarcoma subgroup uses 18 samples versus 16 refractory patients in Table 2. Units or membership need clarification. Avoid assigning individual outcomes or adding participants to other trial reports.

Run `python -B check.py` offline. With the original downloads named by receipt key, `python -B check.py ../raw` also verifies hashes, replays both result lists and text counts, compares both table formats and checks the clinical passages using lxml and xlrd. No full reports are included.
