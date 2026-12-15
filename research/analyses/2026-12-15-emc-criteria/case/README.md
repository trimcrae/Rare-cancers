---
id: DOC-EMC-IMMUNOSARC-CASE-CHRONOLOGY
title: Can the reported NR4A2 case be assigned to either trial cohort?
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Test timing and age as reasons to question a proposed trial linkage.
scope: One published case history, the original IMMUNOSARC study and the EMC expansion.
audience: [external reviewers, maintainers]
---

# Why the case cannot be assigned to either cohort

**Keep the clinical history, leave the recruitment group unknown.** [Salguero-Aranda et al., Case 1 and Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC10855420/) explicitly place this patient in NCT03277924. The authors describe stopping sunitinib and nivolumab after one year because of severe neurotoxicity and report 16 months of clinical and radiological stability. They do not give an enrollment date, specify when that interval started, or identify a RECIST or Choi category. The next metastasis was in the chest wall. Figure 1A shows peritoneal lesions. Neither establishes a lung outcome.

## Testing the first cohort

The [2019 meeting abstract](https://doi.org/10.1093/annonc/mdz283.002) already lists four cases labeled ECM among 50 eligible people by December 2018. The [2020 trial report, pp. 3–4](https://pmc-oa-opendata.s3.amazonaws.com/PMC7674086.1/PMC7674086.1.pdf#page=3) lists four EMC cases among 52 phase II entrants. At the February 27, 2020 cutoff, five of 52 were still on treatment. The three toxicity discontinuations were attributed to cystitis, psoriatic arthritis and peripheral ischemia.

- **If the four were unchanged**, even enrollment on December 31, 2018 would leave 423 days before the cutoff. A stop exactly one year after enrollment would have occurred at least 58 days before it. A later stop would require more time, for example a delay before treatment, interruptions or rounding. The two accounts might also classify the reason differently.
- **If membership changed**, the last overall enrollment date, April 18, 2019, leaves only 315 days. One year later falls 51 days after the cutoff. Taking the eight individually named diagnosis groups as comparable, their total increased by four, while “other” went from three to one if the remaining final diagnosis is grouped there. Merely adding two entrants with unchanged labels cannot explain this. Changes in grouping could suffice. There is no evidence identifying which people, if any, changed categories.

The [prior analysis](../../2026-12-14-emc-lung-growth/membership/README.md) correctly left later discontinuation open. The tighter limit depends on unchanged membership and a common time origin.

## Testing the expansion

The case gives age 32 **at diagnosis**. About ten months after initial local treatment, additional metastases were detected. The gap to enrollment is unspecified. The [2025 expansion abstract](https://doi.org/10.1200/JCO.2025.43.16_suppl.11513) reports ages 42–83. With ages in completed years and measured at trial entry, a person diagnosed at 32 would need **more than nine years** between diagnosis and enrollment to enter at 42. This would require substantial time absent from the narrative. The temporal sequence alone cannot exclude it.

The maximum of 83 also needs checking. The Stage 2 entry ages are 12–80 in [version 8, p. 30](https://euclinicaltrials.eu/ctis-public-api/documents/2024-514776-40-00/081464dc-a989-47db-8751-8540302b10c4/download#page=30), [version 11, p. 13](https://euclinicaltrials.eu/ctis-public-api/documents/2024-514776-40-00/af39e2b1-541d-43b6-89c1-055ea3532980/download#page=13) and [version 12, p. 30](https://euclinicaltrials.eu/ctis-public-api/documents/2024-514776-40-00/5d6465dd-b2e6-4a5e-a375-19a0763a4f68/download#page=30). The [registry](https://clinicaltrials.gov/study/NCT03277924) also gives 80 as the maximum. Recruitment ran from May 2020 to July 2024. The first of these versions dates to July 2020 and the last to December 2025. We cannot verify all intervening rules, any exceptions or when age was calculated. This is a clarification candidate. It does not establish a protocol violation or an error in the minimum age.

## An age label recurs

The [previously noted “months” label](../../2026-12-14-emc-lung-growth/mixed/README.md) in the initial trial's Table 1 is incompatible with the adult entry rule. The [2018 abstract](https://doi.org/10.1200/JCO.2018.36.15_suppl.11515) specifies 38 **years** (25–78) for phase I, matching that row exactly. The 2019 abstract gives 45 years (19–77) for the smaller interim phase II set. The final table gives 43 (19–77).

The [Moura et al. manuscript, PDF p. 17](https://iris.unito.it/bitstream/2318/2019431/1/ccr-24-1782.pdf#page=17) explicitly gives 40 **years** (20–78). [Table 1, PDF p. 45](https://iris.unito.it/bitstream/2318/2019431/1/ccr-24-1782.pdf#page=45) labels the corresponding age row for the full group and both paired-sample subsets in **months**. If the [same 65 soft tissue participants](../../2026-12-14-emc-pediatric/immune/README.md) were included with identical age definitions, removing only three phase Ib bone cases should retain the phase II minimum of 19. Rounding or timing could explain the difference. The publisher's final version of this manuscript remains unchecked. Verify the published tables and date conventions before any correction inquiry.

## Clinical identity and coverage

Use the authors’ EMC diagnosis with EWSR1::NR4A2, keeping it separate from NR4A3-confirmed disease. The [case numbering conflict](../../2026-12-15-emc-drug/keys/README.md) also precludes joining by row number alone. Other reports describe [EWSR1::NR4A2 in a solid variant](https://doi.org/10.1016/j.humpath.2025.105719), [HSPA8::NR4A2](https://doi.org/10.1007/s00428-025-04352-7) and [FUS::NR4A2](https://doi.org/10.1111/his.70131). Their abstracts support the plausibility of rare NR4A2 findings. The solid variant series reports lung and nodal metastases collectively. Do not transfer them to this case or infer these molecular groups respond alike.

[Initial question](plan.txt) · [Extract](extract.json) · [Source receipts](sources.json). On December 15, Europe PMC and Semantic Scholar each identified the same 13 citing papers. Combining these with nine PubMed search records yielded 19 unique records screened at title or abstract level. Broader Europe PMC, Crossref, registry and OpenAlex checks supplied context and access limits. No explicit recruitment period for Case 1 was identified. Full texts of the three other variant studies were unavailable in these checks. No linked correction appeared in the three Crossref updates queries or targeted PubMed search. The archived meeting abstracts came from OpenAlex, Semantic Scholar and Crossref. Cached PDF and XML files were reused. Run `python -B check.py` for arithmetic or add a raw directory argument to check hashes and selected passages with PyMuPDF and lxml. The version 12 scan was visually checked by AI with separate text verification in its Spanish synopsis. Human review is pending. Reopen with a source specifying cohort, time origin and formal response for the reported case.
