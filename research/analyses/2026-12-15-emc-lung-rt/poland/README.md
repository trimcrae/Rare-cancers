---
id: DOC-EMC-WARSAW-LINKS
title: What can be linked to the two Warsaw radiation cases?
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Check shared cohorts and avoid mistaking local responses for lung outcomes.
scope: Warsaw author, protocol, registry and citation leads, with an Italian case and a multicenter diagnostic series.
audience: [external reviewers, maintainers]
---

# The treatment site remains unresolved for the two Warsaw cases

[Spałek et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC8848098/) report two people with extraskeletal myxoid chondrosarcoma (EMC) among patients treated in 2010–21. No companion record checked here establishes which sites those two had treated.

- [EP-1630, 2018, pp. S877–S878](https://doi.org/10.1016/s0167-8140(18)31939-x) is a single-institution meeting report about the same treatment family in bone and soft tissue sarcoma. Spalek, Borkowska and Rutkowski also appear on the later report. The timing permits overlap. The publisher routes failed and neither OpenAlex nor Semantic Scholar supplied an abstract. Keep this as a possible earlier account. No cohort size, diagnosis or response can be recovered from the metadata alone.
- The ethics approval number KB/9/2011 identifies a series of projects. The [melanoma report](https://pmc.ncbi.nlm.nih.gov/articles/PMC12351170/) carries the same number and overlapping authors. This is a direct counterexample to treating an approval number as a patient link.
- The [six registry records](registries.csv) are search hits. None supplies an explicit link to these EMC cases. Generic criteria for rare tumors cannot establish treatment.

## An individual response in a citing paper

[Timon et al., case presentation and Figure 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC12659415/) cite the Warsaw paper as reference 13. The treatments occurred after the Warsaw study period. **The irradiated nodules were abdominal.** This illustrates what a mixed local and overall outcome looks like.

| Treatment and assessment | Treated lesions | Disease elsewhere |
|---|---|---|
| September 2023 to May 2024 | The two abdominal lesions had a reported complete response. | A new 12 mm abdominal wall nodule appeared. |
| December 2024 to March 2025 | Four nodules had a reported complete response. The largest of the five went from 16 mm to 6 mm. | The authors also described a 10 mm progressing abdominal wall nodule and further treatment. |

The [image](https://pmc-oa-opendata.s3.amazonaws.com/PMC12659415.1/cro-2025-0018-0001-548238_F03.jpg) shows five rows of abdominal targets. The sizes come from the text. The original five sizes were reported on the October scan, before December treatment. This is neither a lung measurement nor a formal overall response. The case history also describes earlier chemotherapy. The authors report EMC, with no molecular confirmation identified here.

## Do two revised diagnoses mean two more patients?

A [six-center sequencing report](https://pmc.ncbi.nlm.nih.gov/articles/PMC12529307/) includes a Polish center, Warsaw affiliations and patients from 2008–23. [Supplementary Table 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC12529307.1/mmc5.docx) lists seven EMC diagnoses. Main Table 2 records two changes into EMC, one from myxofibrosarcoma and one from sarcoma without a specific subtype. No change out of EMC is listed.

**Seven probably already includes the two revised diagnoses.** The supplement does not explicitly date the classifications. We tested both interpretations using [all 62 changes](changes.csv) and [102 inventory rows](inventory.csv). If these are the same 694 people counted once, every diagnosis on the relevant side of the change table needs at least that many places in the inventory.

- After lowercasing and replacing hyphens with spaces, every corrected count fits. The original labels fall short by 17 places under the same rule. Some differences reflect abbreviation or spelling. More decisively, three original renal cell carcinomas have no corresponding row.
- If this is the final distribution and the changes are complete, reversing them gives five original EMC labels and seven after testing. This is a conditional calculation. Adding the two to seven would risk double counting. The paper also lists four tumors with an EWSR1 and NR4A3 fusion. No person-level connection to the seven or to radiotherapy is established.
- The article mentions 90 distinct sarcoma subtypes. The 102 rows include other diagnoses and label variants, so these counts need not agree. The [sex rows](totals.csv) in Table 1 add to 692 including unknowns. The stage rows and supplement add to 694. No basis exists to assign the difference to EMC.

Neither the seven nor the two revised cases can be allocated to Warsaw from these tables. Table 3 has no explicitly labeled EMC treatment. Keep this series separate from any radiation counts.

## Checks and reopening

The [plan](plan.txt) covers the Warsaw question. The sequencing count test was exploratory. The [search receipts](sources.json) record dates, queries, responses and failures. Three PubMed searches located 14 records. Europe PMC and Semantic Scholar yielded another 17 distinct PubMed-linked citing reports in combination. See the [title screen](screen.csv), [author and ethics searches](related.csv) and original study links above. We used OpenCitations as a supplementary check and screened Crossref meeting metadata. Crossref's update filters returned zero for the Warsaw paper, Timon and the sequencing study. Searches are incomplete, particularly for meeting records and unlinked updates. Title screening alone cannot rule out a hidden subgroup.

Run `python -B check.py` for the arithmetic or add a raw response directory for hashes, table extraction and text checks using lxml. The latter requires the files named in the receipts. AI checks only. Prioritize the EP-1630 proceedings pages and look for a site by histology table before adding an individual lung outcome. No manuscript change.
