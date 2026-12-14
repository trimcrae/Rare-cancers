---
id: DOC-EMC-LUNG-SEQUENCE-MARRAKECH
title: Which scan would represent this course of treatment?
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Separate pulmonary nodule counts, serial clinical descriptions and target measurements.
scope: One published case from Marrakech and related retrieval checks.
audience: [external reviewers, maintainers]
---

# Which scan would represent this course of treatment?

**A first stable scan followed lung progression, and another scan showed renewed growth two months later.** The [2024 case from Marrakech](https://doi.org/10.36347/sjmcr.2024.v12i08.031) had already surfaced in a citation search about a different question. Reopening the full report for scan timing adds a useful clinical sequence. Treat it as one person throughout.

## What the report actually documents

Printed p. 1483 follows the same person's lung nodules through several changes in drug availability. The report gives months of scans and some last treatment dates. It does not give exact dates of starting the individual drugs.

| Scan | Treatment context | Lung finding |
|---|---|---|
| September 2015, January and June 2016 | VAC-IE, then CIE | Stable on each assessment |
| November 2016 | After three courses of combined docetaxel and gemcitabine | Stable |
| March 2017 | After four courses of gemcitabine alone | Some larger, new nodules, count rose from 9 to 15 |
| June 2017 | After three courses of docetaxel alone | Stable |
| August 2017 | After six courses of docetaxel alone | Almost all nodules larger, liver nodules appeared |
| April 2018, May 2019 | Following the move to palliative care | Stable on both scans |
| June 2020 | Further follow-up | Lung nodules enlarged. Authors report a 73% increase in the sum of target lesions |

The March count does not specify the earlier counting date. **Six more nodules cannot be translated into a change in the sizes of existing tumors.** The 73% in 2020 lacks a target list and comparison date. The later stable scans do not document an untreated interval. Neither the preceding growth nor subsequent stability proves what the next drug did.

The [scan record](timeline.csv) extends through July 2023, including the later overall stability statements and subsequent increase in pleural and lung disease on p. 1485. A size reported for a thrombus in 2022 cannot be substituted for a lung nodule measurement. Figures 1 and 4 do not identify a matched set of lesions around treatment. The original pathology favored EMC on morphology and immunohistochemistry. A later lung biopsy was compatible with high-grade sarcoma. The discussion describes molecular testing in general, without providing a case-specific fusion result. Keep the authors' diagnosis with that qualification.

## Two benchmarks that need context

* The introduction on p. 1482 and discussion on p. 1486 refer to 25% of **patients** stable for six months and more than six months, respectively. Both cite reference 8. [Drilon and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/) also use patient language, but the supporting tabulation is eight of 32 evaluable **courses** with stability lasting **at least** six months. There were 21 treated people. A separate Kaplan–Meier estimate was 40% at six months. The case report illustrates how the ambiguity travels and supplies no new denominator.
* In the EMC treatment discussion, p. 1486 quotes median overall survival of 17.6 months and progression-free survival of 7.9 months from reference 33. Those numbers match [Chow and colleagues](https://pubmed.ncbi.nlm.nih.gov/31509242/). The cited trial studied conventional chondrosarcoma and explicitly excluded EMC. The case report describes the trial broadly as chondrosarcoma. Preserve its wording and exclude these estimates from EMC outcomes.

## Other records and gaps

[Public source records](sources.json) document exploratory searches on 14 December 2026. OpenAlex, Crossref, DataCite and Europe PMC included alternate spellings in Spanish, Portuguese, French and Turkish, posted reports, proceedings, pulmonary spread and drug names. The English-language OpenAlex search with pazopanib recovered the Marrakech paper. The new PDF has the same SHA-256 digest as the earlier citation screen. Ranking and access failures limit coverage.

- **Evaluated at the indicated level.** The [ECR exhibit](https://epos.myesr.org/poster/esr/ecr2019/C-2915/findings%20and%20procedure%20details) describes preoperative primary tumor imaging of four cases. A [Rabat thesis abstract](https://doi.org/10.83129/toubkal-10682) describes pelvic surgery and radiation. An [abdominal wall poster](https://doi.org/10.13140/RG.2.1.3899.6084) describes surveillance and suspected local recurrence. None of those passages supplies serial lung targets. Research Square cases involving the [buttock](https://doi.org/10.21203/rs.3.rs-2660921/v1), [shoulder](https://doi.org/10.21203/rs.3.rs-824533/v1) and [ovary](https://doi.org/10.21203/rs.3.rs-2332528/v1) describe follow-up without metastatic recurrence in their case narratives. No separate counting across versions.
- **Unavailable evidence.** A [2017 conference record](https://doi.org/10.26226/morressier.596cd2b8d462b80292388085) specifically names EMC metastasis to the lung. A [2018 mixed report](https://doi.org/10.26226/morressier.5b4709866f4cb30010952066) appears in the [program on p. 159](https://www.esp-pathology.org/wp-content/uploads/esp-member/2025/03/ECP-2018_Final-Program.pdf). The Morressier entries and the two Springer abstract-volume routes did not yield the presentation texts. Neither title establishes a treated lung lesion. The Latin American BVS portal and some article routes were inaccessible.
- **Pending accessible analysis.** The remaining ranked hits, ancillary materials, unverified regional records and mixed-diagnosis reports are discovery leads. These checks cannot establish absence of a usable case elsewhere.

**Shelve the standalone treatment claim.** The most informative public addition would be a table specifying the scan with nine nodules, the March, June and August targets, their individual dimensions and drug start dates. Until those exist, retain the sequence and benchmark distinctions without calculating growth rates.

Run `python check.py` for chronology and classification checks. Pass the downloaded 2024 PDF as a positional argument for a digest and selected text checks with Poppler pdftotext. The clinical interpretation and correspondence of lesions require separate assessment.
