---
id: DOC-EMC-COCHIN-PAZOSARC
title: Can PAZOSARC connect blood levels of pazopanib to lung outcomes in EMC?
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Check whether a recent study at the same Paris hospital resolves missing treatment outcomes in EMC.
scope: Cochin–Port Royal pazopanib series, companion records and a targeted French thesis search.
audience: [external reviewers, maintainers]
---

# Can PAZOSARC connect blood levels of pazopanib to lung outcomes in EMC?

**No individual link was recoverable.** The newer study gives a lung count, a blood level analysis and a diagnosis list. Those three pieces appear separately. Even the diagnosis is less specific than in the older report. Keep the study as a lead and leave the EMC response count unchanged.

## What the two reports actually show

- [Minot-This et al., 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9231369/) (Methods, Table 1 and Abstract) analyzed 95 soft tissue sarcoma patients treated from December 2013 through October 2020. Entry required a drug concentration after at least 15 days of treatment. Table 1 lists “Extraskeletal myxoid chondrosarcoma” in a footnote. Its 13 “Other” cases cannot be read as an EMC count.
- [Lefèvre et al., 29 November 2026](https://doi.org/10.1038/s41598-026-78990-5) ([accepted article PDF](https://www.nature.com/articles/s41598-026-78990-5_reference.pdf), Methods, Tables 1–3) required a blood sample within two weeks **before** starting pazopanib. The [supplement](https://static-content.springer.com/esm/art%3A10.1038%2Fs41598-026-78990-5/MediaObjects/41598_2026_78990_MOESM1_ESM.docx) shows 88 candidates, one desmoid tumor exclusion and 87 analyzed. The training and later validation groups comprised 52 and 35 patients. Of the 87, 77 had lung metastases at entry. Table 1 groups 18 as “Other” and lists “extraskeletal chondrosarcoma” among four labels. It gives neither a separate count nor a myxoid qualifier. The supplementary tables cover assays, biomarker screening and adjusted analyses. The three figures show selection and biomarker distributions. None supplies the missing diagnosis-to-outcome link.
- Crossref explicitly connects the [July preprint](https://doi.org/10.21203/rs.3.rs-9595294/v1) to the November paper. Its wording “extrasqueletal chondrosarcoma” adds no specificity. The two plots in its [supplement](https://assets-eu.researchsquare.com/files/rs-9595294/v1/618dc4ee1f32c58d19f2dec9.docx) are byte-identical to the later supplement’s plots. Count one study.

The distinction matters for searches. A screen that requires the exact disease name would miss the new companion. Simply accepting the shorter label as EMC would create an unverified diagnosis. Baseline lung involvement alone supplies no change in lung lesions, pretreatment growth, symptoms or overall tumor response.

## Is this an independent test of the earlier result?

The same hospital and overlapping dates make duplication possible. PAZOSARC 1 ran from December 2013 through February 2020, PAZOSARC 2 from March 2020 through February 2023. Reference 44 cites the older study for the exposure threshold. No crosswalk is supplied. The newer eligibility rule can exclude people from the older series and include others. Do not add the sample sizes or substitute one cohort's lung count into the other.

An exploratory check limits how much the groups **could** coincide if they recorded the same baseline performance status at the same treatment start. The older series has 71 people with scores 0–1 and 24 with scores ≥2. The newer series has 35 and 52 respectively. Thus at most 35 + 24 = 59 records could agree across these categories. Even in the early 52, whose calendar window fits inside the older one, the maximum is 11 + 24 = 35. This conditional ceiling gives no lower bound above zero and no EMC-specific overlap. Different scoring, treatment episodes or time points could invalidate it.

The earlier study found higher adjusted odds of progression by three months for lower day-15 drug levels (below 27 mg/L, odds ratio 4.21, 95% CI 1.47–12.12). The later study estimated trough levels from blood samples using a model. Table 1 reports 51 of **81** at or above the equivalent 27 µg/mL cutoff. Six of 87 lack that classification. For **higher versus lower** levels, the unadjusted hazard ratios for progression-free survival were 0.84 (95% CI 0.47–1.51, 49 evaluable) and 0.55 (0.24–1.25, 32 evaluable). Both intervals include 1. These comparisons use different models, time horizons and reference groups. They neither refute the earlier result nor validate a dosing threshold for EMC.

## Search boundary and next step

[Search receipts](sources.json) include query URLs, dates, hashes and access failures. [Screen](screen.csv) lists all 23 distinct PubMed records from the investigator, French exposure and French EMC queries, plus nine doctoral records. Searches also covered HAL, Crossref, Europe PMC citations and ClinicalTrials.gov. The exact PAZOSARC registry query returned no studies. At [theses.fr](https://theses.fr/), eight records matched pazopanib, zero PAZOSARC and one “chondrosarcome myxoïde”. Checking those nine abstracts identified [a preclinical EMC model](https://theses.fr/2019CLFAS021) and [a drug monitoring methods thesis](https://theses.fr/2023TOU30176) among other topics. No abstract supplied a Cochin EMC outcome. This is a targeted metadata and abstract screen with selected full reports. It cannot exclude an unindexed thesis or buried subgroup.

The [2017 letter](https://doi.org/10.1158/1078-0432.CCR-17-1873), [2021 poster 1549P](https://doi.org/10.1016/j.annonc.2021.08.879) and [2025 poster 2727P](https://doi.org/10.1016/j.annonc.2025.08.3337) remain unresolved beyond metadata. Access failures cannot exclude relevant data. The November report offers data by request. No request was made. **Next** check the final typeset version when it replaces the article in press, especially Table 1 and any new supplement. Reopen the poster checks if an accessible copy appears. To change the paper, require an explicit EMC diagnosis tied to treatment and an outcome, and separate lung measurements for a lung claim. No manuscript promotion from this check.

Run `python check.py` for the offline [cohort](cohorts.csv) checks. With the receipt-keyed source cache and Poppler, run `python check.py /path/to/cache` to test the hashes, search counts, version link, PDF and XML anchors, and supplementary files. The extraction and figure inspection were AI-assisted. Human review remains outstanding.
