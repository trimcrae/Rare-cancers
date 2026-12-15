---
id: DOC-EMC-ITALY-LUNG-RADIATION
title: Which studies do the Bologna lung radiation comparisons describe?
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Identify what the Italian lung treatment papers support about EMC and resolve a reference discrepancy.
scope: Sambri, Navarria, associated reports and all external entries in Longhi Table 5.
audience: [external reviewers, maintainers]
---

# Every outside study in Longhi Table 5 points one paper too early

[Longhi et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC11544818/#cancers-16-03593-t005) explicitly list five patients with extraskeletal myxoid chondrosarcoma (EMC) among 102 treated with focused radiation to lung metastases. Following the comparison table to look for other treated patients revealed a second source of confusion. **All five numbered entries in Table 5 point to other studies.** The same numbers appear in the [PDF, page 10](https://pmc-oa-opendata.s3.amazonaws.com/PMC11544818.1/PMC11544818.1.pdf#page=10) and article XML. This issue is separate from the later [review supplement](../../2026-12-15-emc-bone/rad/README.md).

| As printed | Where the link goes | Matching paper | Patients |
|---|---|---|---:|
| Lindsay 2018 [22] | Fossa | [23 · Lindsay](https://pubmed.ncbi.nlm.nih.gov/29808081/) | 44 |
| Baumann 2020 [31] | Gutkin | [32 · Baumann](https://pubmed.ncbi.nlm.nih.gov/32588468/) | 44 |
| Navarria 2015 [15] | Frakulli | [16 · Navarria](https://pubmed.ncbi.nlm.nih.gov/25686482/) | 28 |
| Gutik 2023 [30] | Lebow | [31 · Gutkin](https://pubmed.ncbi.nlm.nih.gov/36859309/) | 18 |
| Lebow 2023 [29] | Carbonnaux | [30 · Lebow](https://pubmed.ncbi.nlm.nih.gov/37532104/) | 66 |

The first author and year uniquely identify each reference after correcting the spelling of Gutkin. Each match agrees with the corresponding PubMed DOI and patient count. The one-place shift is a result of the check, not a matching rule. Apply it only to these five entries. There is no evidence here that the link error changed Longhi's estimates.

**Two survival questions merit human review.** Longhi's Baumann row gives 43% survival at two years. Baumann's original abstract reports 46% at 24 months. Longhi's own row uses 49% at five years. [Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC11544818/#cancers-16-03593-t001) places 49% under survival from first metastases and 37% under survival from first radiation. The table would be easier to interpret with a starting event for every estimate. None estimates survival for EMC specifically.

## What the Italian studies can tell us

**Bologna.** [Sambri 2020](https://pubmed.ncbi.nlm.nih.gov/31982870/) describes 61 patients with grade 2 or 3 chondrosarcoma. The record is indexed under bone neoplasms. The [later bone sarcoma comparison, Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC8028220/#Tab3) dates this cohort to 1992–2017. This overlaps the [Longhi 2010–21 window](../../2026-12-15-emc-bone/mixedbone/README.md). Neither a common center nor overlapping years establish shared participants. No explicit EMC diagnosis appears in the Sambri abstract. Keep the series outside confirmed EMC counts.

- The two grade counts, 44 and 17, add to 61. The displayed 66.7% and 25.8% both use a denominator consistent with 66. For 61 the values would be 72.1% and 27.9%. The treatment counts of 29 and 32 reproduce the printed 47.5% and 52.5% with 61. These inconsistencies cannot identify omitted patients or explain the origin of the percentages.
- Those deemed unfit for surgery received chemotherapy and radiation. The five-year post-relapse survival estimates of 55.1% and 13.1% compare differently selected groups. The latter is a combined-treatment observation. Neither is a measured lung tumor response.

**Milan.** [Navarria 2022](https://pubmed.ncbi.nlm.nih.gov/35987453/) reports 44 patients with 71 lung metastases from March 2015 to December 2020. Its 98.5% local control at 12 months concerns treated lesions free of progression. It cannot establish that 98.5% of patients improved, that tumors shrank or that disease elsewhere was controlled. The [review supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC12804006.1/mmc5.docx) includes chondrosarcoma among other histologies, without an EMC link. No paired pretreatment growth or EMC-specific control was recovered.

[Humanitas registry record NCT02561559](https://clinicaltrials.gov/study/NCT02561559) is a plausible lead based on center, investigator, treatment, disease and 12-month outcome. Keep the link unresolved. It records 37 actual participants, a June 2015 start, prospective observational design and no posted results. It says fewer than four lung lesions, whereas the paper allows up to four. The registry labels its primary outcome local control of treated lesions but describes the proportion of patients free from progression. Its only listed reference is the earlier paper marked as background. Do not add the 37 and 44 or explain the gap through unreported histologies.

The [2015 series](https://pubmed.ncbi.nlm.nih.gov/25686482/) describes 28 people with 51 lesions. [Lee Table 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC10105948/#Tab5) separates 2008–14 and 2015–20. The [2017 mixed series](https://pubmed.ncbi.nlm.nih.gov/28258344/) reports 20.5% sarcomas among 200 people. [Cariboni](https://pubmed.ncbi.nlm.nih.gov/30048248/) reports surgery in 154 people and groups chondrosarcoma with synovial sarcoma for prognosis. Neither supplies an explicit EMC assignment in its abstract. Repeated treatment or participant overlap remains possible.

### Follow-up time and survival need a common starting point

The 2015 abstract gives median follow-up of 65 months from diagnosis and 21 months from radiation. It reports two- and five-year survival of 96.2% and 60.5%, without an explicit starting point in that sentence. Lee gives 55.7% and 43.3% for those times. [Cammelli Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC8702420/#Tab3) gives 56% at two years while [Shah Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC8508247/#cancers-13-04775-t001) gives 96.2%. Different starting events could explain this. The later review supplement uses 14 months of follow-up and 96.2% two-year local control for Navarria 2015. The abstract gives 96% five-year local control. These summaries alone cannot resolve which estimates should be compared.

## Verification and next step

[Plan](plan.txt) · [Five linked comparisons](pairs.csv) · [61 unique PubMed titles](search.csv) · [Source URLs, timestamps, hashes and access failures](sources.json)

Four PubMed searches covered the two lead authors, Cariboni, institutions, registry and disease terms. Two clinical registry queries returned the same single record. Five PMC searches produced 54 distinct records, of which 48 XML files were available for targeted text and table checks. We also used Crossref, OpenAlex and Semantic Scholar for meeting records, citations and access routes. A meeting extract for a 2018 lung abstract instead described intraoperative treatment of recurrent retroperitoneal disease. It was unsuitable for inference. Indexed Crossref update queries returned zero for the two Navarria papers, Longhi, Lee and Sambri. No fresh independent clinical adjudication was performed.

Sambri and both Navarria primary abstracts were evaluated. Publisher and institutional routes failed to yield their full texts. This prevents verification of complete histologies, attachments, study identifiers and survival definitions. The lead to pursue first is the full 2015 survival figure or an accepted manuscript defining time zero, followed by a link between the 2022 cohort and registry. Human-check Longhi's PDF and references before proposing a narrow correction. Keep these findings separate from the clinical letter.

Run `python -B check.py` for the arithmetic and table matching checks. Append the path to the raw cache for the source replay including Poppler's pdftotext. Receipt timestamps on reused files reflect their original fetch.
