---
id: DOC-EMC-RECURRENCE-ULTRASOUND-20261216
title: When an early ultrasound finding did not necessarily move up the next scan
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Check the timing, units and confirmation of findings in two Asan imaging reports.
scope: Park et al. surveillance series and the related search for residual disease studies at Asan.
audience: [external reviewers, maintainers]
---

# What did the scans show?

**Two patients with extraskeletal myxoid chondrosarcoma (EMC) illustrate different questions.** In one case ultrasound identified a recurrence that the study says was confirmed at surgery. In another, both types of MRI raised concern about tumor left behind after an initial operation, but the next operation found scar tissue. The latter example is an acknowledged false positive. The reporting discrepancies concern the numbers around those cases.

## Short-interval ultrasound

[Park et al.](https://doi.org/10.1186/s40644-023-00645-9) studied operations from January 2010 through June 2020 at Asan Medical Center in Seoul. The analysis covers 198 people with grade 2 or 3 sarcomas selected for complete surveillance, negative margins and no local recurrence or metastasis at presentation. Follow-up for this analysis ends at three years. Table 2 on page 5 identifies five EMC diagnoses and a separate mesenchymal chondrosarcoma. Table 3 lists only one EMC among 20 local recurrences. No molecular confirmation or detailed timelines for the other four are provided.

**Patient 4, page 6.** A 10.5 cm grade 2 primary was removed from the buttock. Both treatment flags for radiation and chemotherapy are negative. The nonpalpable subcutaneous recurrence row lists 0.8 cm and describes two masses. Count one person. The Results state that all seven patients whose recurrences were detected by short-interval ultrasound had wide excision and pathological confirmation. The authors allowed imaging confirmation elsewhere, so do not extrapolate this to all 20. Figure 3 depicts a different diagnosis.

The Discussion on page 5 says just one of these seven patients kept the original MRI appointment because the 0.8 cm finding was too small to prompt a confident decision. **Patient 4 is the only size match in the seven.** The second 0.8 cm entry, case 9, was detected by physical examination. This suggests that the EMC patient's MRI stayed on schedule, provided the discussion and table refer to the same measurement. The authors do not give a case number there. The table's 12 months refers to recurrence. Figure 1 schedules MRI at 12 months and ultrasound at months 9 and 15. Patients 3 and 4 both have 12 months listed. Diagnosis, detection and confirmation dates could differ. No exact time gained, earlier surgery, better local control or survival advantage can be assigned.

### Two percentages appear on the wrong scale

In [Supplementary Material 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC10797984.1/40644_2023_645_MOESM3_ESM.docx), Table e-1 labels the column as percent. Match the **original** sizes of the first seven patients of Table 3 to Table 2 denominators. Each size stratum includes multiple sarcoma types.

| Original size | Ultrasound detections / all patients in group | Printed | Recalculated |
|---|---:|---:|---:|
| Under 5 cm | 5/94 | 5.3 | 5.3% |
| 5 to under 10 cm | 0/62 | 0 | 0% |
| 10 to under 15 cm | 1/30, the EMC case | 0.03 | **3.3%** |
| At least 15 cm | 1/12, case 5 | 0.08 | **8.3%** |

The last two numbers fit rounded proportions. The latter is even below its displayed lower confidence bound of 1.4. No detected case falls exactly on a size boundary. The two corrections are a single scale issue. They change how to read the table, without showing a size effect. The other eight subgroup point estimates agree. Two-sided Fisher tests with fixed margins match for grade, depth, radiation and chemotherapy. For size, enumerating all four groups gives P = 0.1623 rather than 0.13. A split at 5 cm gives 0.260. The exact settings and original coding remain unknown. None of these comparisons establishes a difference at 0.05.

### Checks that limit interpretation

- Six of the seven ultrasound detections prompted earlier MRI. All seven ultrasound false referrals also prompted earlier MRI. Both represent 3.5% of 198. The 35% of 20 describes ultrasound's share of detected recurrences. There is no parallel routine-only group. Five additional nodal detections were outside the MRI field. Keep the detection yields separate from survival and from diagnostic sensitivity.
- [Interval comparisons](rates.csv) show the reported and calculated summaries for both outcomes, false referrals and all e-1 groups. Wilson 95% intervals reproduce several results but differ at some bounds. The paper does not specify the interval method. Its total false referral interval starts at 5.3% versus 4.3% by Wilson. The pooled 12/198 in discussion rounds to 6.1% at one decimal. The printed 6.0% could be the sum of rounded percentages.
- The median of the displayed recurrence months is 18. Both middle values are 18. The paper gives 18.5, which could reflect dates with finer precision. All 15 reported events through 24 months check out. The 19 available recurrence sizes reproduce the 1.7 cm median. Case 14 lacks imaging size.
- Figure 2 gives 41 lost and 34 inadequately followed. Table e-2 compares only 73 incompletely followed patients with 198 completers. Two may have missing data. Its lower extremity count of 131 matches 115 plus 16 buttock cases under a broader definition. The abstract and Results give 94 women. Tables 1 and e-2 indicate 104 women. Table 1's percentages fail for either assignment. Ten patients received chemotherapy twice by timing category, explaining the apparent excess.

## A different Asan study of residual disease

An institutional search retrieved [Ahn et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC10646632/) by PMC HTML after the earlier XML route was unavailable. It covers November 2019 to January 2022, 32 patients after unplanned excision, MRI and subsequent wide re-excision within six months of the first surgery. The recruitment windows partially overlap. The back and buttock EMC illustrations have different ages and sites. The table does not permit exclusion of overlap with every other patient. Do not pool.

**Table 1 and Figure 4.** The sole EMC is among nine without residual tumor. The conventional scan suggested a nodular lesion. The dynamic contrast-enhanced MRI (DCE-MRI) measure of 8863 exceeded the study threshold of 4174. Pathology found scar. Count the same negative re-excision once. No molecular confirmation is stated for this case.

**Results around Table 4.** The paper says 22 DCE positives (78.1%). In the first conventional category DCE yielded eight true and three false positives. In the second, 13 true and one false. **25/32 is 78.1%.** The stated 22/32 would be 68.8%. The 21 true and four false positives also independently follow from the sensitivity and specificity and the reference counts. Keep 23 pathology positives separate.

All six proportions for conventional, DCE and combined assessment reproduce. The paper gives P = 0.06 for both conventional versus DCE comparisons. The paired discordances for sensitivity are eight versus two and for specificity three versus zero. Uncorrected McNemar tests give P = 0.0578 and 0.0833. Exact two-sided tests give 0.1094 and 0.25. With continuity correction the values are 0.1138 and 0.2482. Verify the test output before replacing the specificity P value. Two AI readings agree on these counts. The combined 23/23 sensitivity can give a zero-width normal interval. A two-sided exact 95% binomial interval runs from 85.2% to 100%, even before accounting for selection of the imaging parameter and cutoff in this dataset.

## Coverage, versions and limits

On 16 December 2026 the [source manifest](sources.json) recorded PubMed, Crossref, OpenAlex, Europe PMC, journal and archive routes. No linked public correction was identified for either report. Park's publisher PDF matches the archived PDF byte for byte. The three supplements include a checklist, manuscript and tables. The archive has no separate underlying patient dataset. The report offers data on request. For Ahn, the PMC article was readable, but publisher access failed, and the PDF and supplementary links yielded preparation pages or errors. Verify the journal version, supplement and any later changes before promotion. Other institutional hits include a 2003–2014 PET/MRI surveillance series (PubMed [27488833](https://pubmed.ncbi.nlm.nih.gov/27488833/), overlap possible, abstract insufficient for case linkage) and a uterine series outside Park's anatomic scope.

Of eight candidate Park links on OpenAlex, five texts were evaluated in [the ledger](checks.csv). The [nodal review](https://doi.org/10.5603/ocp.100872) reproduces both yields on PDF page 4. The [dynamic MRI review](https://doi.org/10.3390/diagnostics16010136) cites Park with a dynamic study in support of added reliability. Park did not perform that comparison. The [bibliometric paper](https://doi.org/10.20473/joints.v15i1.2026.56-67) refers to combined surveillance on PDF page 8. No inspected passage repeats the size percentages. Two citation contexts were unavailable (slots 3 and 7). Slot 6's publisher reference 3 names a different breast article despite Crossref's DOI match. Do not treat it as reuse. The single OpenAlex Ahn hit, [reference 3 in a postoperative review](https://doi.org/10.3390/diagnostics14242794), discusses imaging generally. Other sources and future updates remain open.

Run `python -B check.py` for calculations, or `python -B check.py ../raw` with receipt-keyed source files and pdftotext for hashes and source checks. These checks are partial and AI-only. Independent human review should verify the exact size column, actual dates of imaging versus confirmation, study overlap, diagnostic assignments and supplementary figures. Keep the corrected counts in the broader review. Neither paper by itself warrants new surveillance advice.
