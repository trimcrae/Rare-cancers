---
id: DOC-EMC-SUNITINIB-PAZOPANIB-HISTORY
title: Can prior sunitinib be linked to later pazopanib outcomes?
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Test which records can establish treatment sequence in EMC.
scope: Public Ohio State series, GEIS-32 and IMMUNOSARC reports.
audience: [external reviewers, maintainers]
---

# Can prior sunitinib be linked to later pazopanib outcomes?

**One documented treatment history, no verified lung response.** One person with extraskeletal myxoid chondrosarcoma (EMC) in an Ohio State series had prior sunitinib treatment and 19 months on pazopanib with stable disease as the best overall response. The series does not say how the cancer responded to sunitinib or whether the person switched directly between the two drugs. A second series from the same center mentions two potentially relevant diagnoses, but its table does not identify them.

## Which Ohio State observations can we use?

- [Bupathi et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC5687737/), patient 2 in Tables 1, 3 and 4. This [previously located case](../../2026-12-15-emc-drug/bridge/README.md) has an EWSR1–NR4A3 fusion. Results explicitly put sunitinib, radiation and nivolumab before pazopanib. Their relative dates and whether sunitinib was given alone are unclear. The 19 months are tabulated as treatment duration. All eight evaluable patients progressed on pazopanib and continued it with added temozolomide. Patient 2 had progressive disease on the combination and two months of treatment. This was continuation after progression. No separate restart, individual scan date, baseline growth rate or measured lung change is established.
- [Koehler et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC5006122/), [PDF pp. 540–541](https://europepmc.org/articles/PMC5006122?pdf=render). Treatment reports 18 patients on pazopanib and one on sunitinib. Results count **two myxoid chondrosarcomas** and separately two mesenchymal chondrosarcomas and two myxofibrosarcomas. Table 1 also has 19 patients. Rows 3 and 16 are mesenchymal, row 10 is myxofibrosarcoma and row 14 says only “Myxo.” Even assigning that ambiguous term to myxoid chondrosarcoma would leave a second row unidentified. Rows 12 and 13 list osteosarcoma and small blue round cell, categories absent by those names from the prose. Neither the intended labels nor extraskeletal origin are resolved. The table gives no drug per row. Do not assign its 92 days for row 14, any lung site or the lone sunitinib course to EMC.
- Shared authorship and location alone cannot establish overlap. [Pisano et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6742936/) include an “Other” category and a medication supplement. [Quiroga et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7275332/), Table 1 footnote a, list chondrosarcoma, mesenchymal chondrosarcoma and myxoid sarcoma separately. Their supplement shows survival by regimen. Neither resolves the linkage.

## Why the trials cannot fill in that history

- The [GEIS-32 appendix](https://ars.els-cdn.com/content/image/1-s2.0-S1470204519303195-mmc1.pdf) permits up to four prior chemotherapy lines for metastatic disease, but exclusion 3 on printed p. 2 bars prior antiangiogenic drugs. [Sunitinib belongs to that class](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/). [ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT02066285) and EudraCT E.4 for [Spain](https://www.clinicaltrialsregister.eu/ctr-search/trial/2013-005456-15/ES), [Italy](https://www.clinicaltrialsregister.eu/ctr-search/trial/2013-005456-15/IT) and [France](https://www.clinicaltrialsregister.eu/ctr-search/trial/2013-005456-15/FR) agree. Eligibility does not verify each participant’s actual history.
- The [2017 interim abstract](https://doi.org/10.1200/JCO.2017.35.15_suppl.11062) lists 18 untreated, two with one previous line and one with more. The counts cover 21 of 24 entrants without explaining the remaining three. The [mature abstract](https://pubmed.ncbi.nlm.nih.gov/31331701/) reports 26 starters and four objective responses among 22 evaluable participants. Neither provides a prior drug for each responder. The mature main text remains unverified here.
- The reverse direction remains possible. The [initial IMMUNOSARC article](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/) reports four phase II EMC cases. Its [supplement, PDF p. 9](https://pmc-oa-opendata.s3.amazonaws.com/PMC7674086.1/jitc-2020-001561supp001.pdf) reports prior antiangiogenic treatment in 11 of 52 across diagnoses. The [later EMC cohort](https://doi.org/10.1200/JCO.2025.43.16_suppl.11513) reports six of 23 with prior antiangiogenic therapy, allowed by [stage 2 criteria](https://clinicaltrials.gov/study/NCT03277924). Median progression-free survival on sunitinib plus nivolumab was seven versus 13 months by prior exposure (p = 0.11). The prior drugs, prior trial membership and lung outcomes cannot be assigned. A nonrandomized comparison by drug class cannot establish which treatment to give first.

## Verification and decision

The [PubMed search recorded under puboh](sources.json) returned 21 author or affiliation matches. Titles led to the three Ohio State companion checks. Seven citing titles for Bupathi in Europe PMC yielded no clear sequel. Two broader Europe PMC searches (ep1, ep2) returned 94 and 70 records with overlap. These provided leads, with selective full-text checks. No linked correction was apparent in the Koehler PubMed and Crossref records. These checks cannot exclude another version or a correction elsewhere.

Two AI readers independently flagged the Koehler discrepancy. HTML and PDF reproduce it. No independent human review. [Plan](plan.txt) · [Results counts and separate Table 1 labels](labels.csv) · [Verification](check.py). Run `python -B check.py` offline or add a directory of files named by the [source keys](sources.json) to check hashes, all 19 PDF and HTML rows, and selected source statements with lxml and pdftotext.

Keep the known history as a single observation. This adds no verified lung response and supports no change in clinical recommendations. Reopen if a correction or companion table maps histology, prior and current drugs, and site-specific scan changes to the same participants.
