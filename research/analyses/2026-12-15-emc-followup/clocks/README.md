---
id: DOC-EMC-PARSAI-TIMES
title: Why the Cleveland totals cannot supply the missing lung follow-up
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Test whether the mixed-cohort counts constrain the individual outcome on sunitinib.
scope: Parsai final article, Table 2 and all four metastatic histories.
audience: [external reviewers, maintainers]
---

# What happened after the eight-month scan?

**The individual history ends with starting sunitinib.** The [four histories](https://pmc-oa-opendata.s3.amazonaws.com/PMC7718495.1/mmc1.docx) cover two other patients starting chemotherapy six and two weeks after resection, one starting sunitinib after lung progression eight months after local treatment, and one without systemic treatment. The original group includes people with long prior metastatic histories. Eight months is the interval after local treatment of the primary tumor. The individual lung scan dates before progression, elapsed time on drug and subsequent course are missing. See the [case linkage and follow-up search](../parsai/README.md).

The [published PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC7718495.1/PMC7718495.1.pdf) and [full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC7718495/) add three constraints.

1. Surveillance included chest CT and primary-site MRI. The 13 people with no local failure had more than three months of radiologic follow-up for the **local** endpoint. A tumor behind the knee can be under control while disease grows in the lungs.
2. Both deaths among the 16 were in patients with metastatic disease at local treatment. Even treating the four supplemental histories as the exact candidate group, there are six possible pairs for those deaths. Three include case 3 and three do not. These are logical possibilities, not probabilities. Group totals cannot assign survival.
3. The median follow-up was 10.7 months. The abstract on p. 1274 gives a maximum of 33.2 months and Results on p. 1276 gives 32.0. Neither tells us how long case 3 was followed after drug initiation. Subtracting eight from the median would be invalid. Separately, the abstract and Table 2 on p. 1277 put ten primary tumors in the lower limb and four in the upper limb. Results reverses those counts. All give 16 overall including two trunk cases.

The discrepancies are ancillary. Do not silently pick the longer maximum or assign an outcome from it. The PDF states that research data are in an institutional repository and available on request. A useful aggregate clarification would be whether the single EMC case had a subsequent chest CT on sunitinib, the interval and any reported change before another treatment. No such scan was verified here.

[Plan](plan.txt) · [Source records and site counts](sources.json). Run `python -B check.py` for internal checks or `python -B check.py ../raw` with PyMuPDF and the archived PDF, XML and Word attachment to verify passages. AI extraction and visual inspection require human review.
