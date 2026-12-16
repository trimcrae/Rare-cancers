---
id: DOC-EMC-PAZ-SYMPTOMS-20261216
title: Did patients feel better while taking pazopanib?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Test whether reports of control on scans also document symptom relief.
scope: Targeted follow-up of published EMC case histories outside the prospective trial analysis.
audience: [external reviewers, maintainers]
---

# Symptom relief and stable scans answer different questions

**A patient who started without chest symptoms was described as remaining asymptomatic. A potentially overlapping report described side effects.** These observations can coexist. The reports checked here cannot establish who obtained symptom relief or how many participants met the trial's combined endpoint. None identifies an individual as a participant with that outcome.

## A treatment history visible only in the full report

A search in Spanish led to [Gama et al., 2024, pp. 141–145](https://doi.org/10.1016/j.patol.2023.12.002). The [publisher's complete text](https://www.elsevier.es/es-revista-revista-espanola-patologia-297-articulo-extraskeletal-myxoid-chondrosarcoma-metastasis-meckels-S169988552400014X) adds a drug history beyond the abstract.

- The Case report describes abdominal pain, surgery for a bowel emergency and a diagnosis of extraskeletal myxoid chondrosarcoma (EMC) metastatic to another tumor. At discharge, one week after surgery, there were multiple lung metastases. The authors report death eight months later due to disease progression.
- The Discussion identifies **pazopanib and sirolimus** after lung metastases were discovered, following extensive chemotherapy including 49 cycles of trabectedin. Treatment dates and whether the drugs overlapped are unspecified. The lung lesions are attributed to sarcoma by imaging. A separate adenocarcinoma complicates attribution. The report gives no comparable lung measurements or paired symptom assessments around pazopanib.
- Do not treat eight months as time on treatment or time without progression. Keep this account separate from the [Portuguese profiling history](../../2026-12-15-emc-drug/regcases/README.md). The reported courses differ and there is no participant crosswalk. A national match alone cannot confirm or exclude overlap.

## Check the sequence of symptoms

| Original source | What the report establishes |
|---|---|
| [Elarabi, Case and Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC8339337/) and [Murshed, Case](https://pmc.ncbi.nlm.nih.gov/articles/PMC9263521/) | The first report documents absence of shortness of breath, cough and chest pain before treatment, then stable lung nodules and no symptoms. The second describes stable lung lesions alongside fatigue, high blood pressure, endocrine failure, diarrhea and a two-month interruption. [Possible overlap](../../2026-12-14-emc-interferon/origin/README.md) precludes counting two independent observations. Neither documents improvement from baseline respiratory symptoms. |
| [Jones, Tables 1–2 and patient 8](https://pmc.ncbi.nlm.nih.gov/articles/PMC5574947/) | Rows 6 and 7 cover one myxoid and one mesenchymal case, both with lung disease. Both tables together support stable disease on pazopanib with fatigue reported for both. Tumor pain occurs in only one row and the abbreviation key is unclear. The excellent quality of life described on pazopanib belongs to patient 8 with clear cell histology. |
| [Omote, Case presentation](https://pmc.ncbi.nlm.nih.gov/articles/PMC9831112/) | Pazopanib began July 2020. Lung disease was described as controlled while the pelvic tumor grew. After pelvic radiation in April 2021, dyspnea and cough appeared in October 2021 with pleural effusion. Effusion improvement followed eribulin. The report does not isolate the cause of the symptoms or date drug discontinuation clearly enough to assign them to pazopanib. |
| [Cardio-oncology series, case 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC9830299/) | Response to pazopanib in 2016, progression by 2020. Breathlessness began during subsequent trabectedin. |
| [Bupathi, Tables 1–4](https://pmc.ncbi.nlm.nih.gov/articles/PMC5687737/) | The EMC case had 19 months of stable disease on monotherapy. Adverse events in Table 2 cover the combination cohort collectively. They cannot establish symptom changes for this person on pazopanib alone. |

These are clinical narratives and safety records. They provide neither a common symptom scale nor comparable evidence of how patients rated a change in symptoms. No inference of absent benefit or treatment-related harm follows from missing observations.

## Search and checks

[Plan](plan.txt) · [Source receipts](sources.json). On 16 December 2026 we revisited the linked cases and used four OpenAlex searches combining the disease and drug in English with symptom terms, Japanese, Chinese and Spanish. Title screening yielded 24, zero, zero and two records respectively. A [Marrakech case](https://doi.org/10.36347/sjmcr.2024.v12i08.031) mentions pazopanib in the discussion and references. The [conventional chondrosarcoma study](https://api.crossref.org/works/10.1002/cncr.32515) explicitly excluded EMC. We reused the [Filannino chronology](../../2026-12-13-emc-clinical-search/series/README.md) after the Zenodo PDF returned HTTP 403. Breathlessness occurred after subsequent treatments. Mixed meeting proceedings, unindexed sources and incompletely described treatment courses remain gaps. This is a bounded check with incomplete coverage.

Run `python -B check.py` for manifest checks and add the snapshot directory named by manifest keys for source hashes, selected passages and search counts with lxml and PyMuPDF. AI extraction awaits human review. Seek reports with paired symptom assessments before and during the same course of pazopanib, preferably with collection method, scan dates and other interventions.
