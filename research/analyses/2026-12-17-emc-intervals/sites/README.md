---
id: DOC-EMC-INTERVALS-SITES-20261217
title: Which systemic treatment results follow the EMC patients?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Link exposure, response, follow-up and toxicity to the correct diagnoses.
scope: Twelve records for mixed sarcoma treatment and related clinical claims.
audience: [external reviewers, maintainers]
---

# Which systemic treatment results follow the EMC patients?

**Two people with extraskeletal myxoid chondrosarcoma (EMC) received trabectedin in the initial treatment arm. Neither was in the crossover cohort.** Cabozantinib has a documented EMC responder. Anlotinib maintenance and one combination series contain EMC but do not identify an individual response. A major subgroup discrepancy involves another disease, alveolar soft part sarcoma (ASPS).

This is an AI assessment. Human review is pending. The [plan](plan.txt) records prior knowledge and the expansion through citations. The [checks](checks.csv) extend earlier results. [Coverage](coverage.csv) concerns all relevant EMC clinical and research claims. Checks in other diseases are contextual controls. A completed review may still contain unresolved claims.

## Follow the patients

- [Endo, Table 1 and Figures 1–5](https://pmc.ncbi.nlm.nih.gov/articles/PMC7286446/) distinguishes 37 efficacy participants from 29 after crossover. [Morioka, Tables 1–2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4946242/) gives EMC treatment durations of 15.6 and 8.9 months against centrally assessed progression-free survival (PFS) of 13.0 and 7.4 months. Both had stable disease. Endo allowed continuation after RECIST progression. Visit dates would be needed to explain these differences. Figure 5 shows other patients by age. The late response at 328 days in Figure 2 concerned mesenchymal chondrosarcoma.
- [The mesenchymal review, pp. 6 and 9](https://pmc.ncbi.nlm.nih.gov/articles/PMC12650801/) describes 29 receiving crossover therapy. [Araki, Results](https://pubmed.ncbi.nlm.nih.gov/26845175/) gives 30 crossed. [Takahashi, Introduction](https://pmc.ncbi.nlm.nih.gov/articles/PMC5553952/) explicitly separates 30 crossed from 29 analyzed. Its Discussion uses 29 within the initial randomized efficacy set. [Endo S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC7286446.1/CAM4-9-3656-s001.pdf) gives 21 of 29 with response or stable disease versus 69% control in the review. Verify assessment rules and cutoff. [Takahashi S5](https://pmc-oa-opendata.s3.amazonaws.com/PMC5553952.1/supp_the2016-0064_onco12125-sup-0002-suppinfo02.pdf) also gives eight people with bilirubin increases against components of six and zero. Endo's nine in Table 2 use a potentially broader event definition.
- [Cabozantinib, Table 3 and Figures 1–3](https://pmc.ncbi.nlm.nih.gov/articles/PMC8776602/) and [S2](https://pmc-oa-opendata.s3.amazonaws.com/PMC8776602.2/ccr-21-2480_supps2.pdf) support grade 2 or higher hypertension in the ongoing EMC responder, previously documented. Counting starred bars gives three with hypertension among six confirmed responders versus 27 among 48 others. Longer exposure gives more time to develop hypertension. Five responders reduced dose. Their aggregate counts cannot identify the EMC dose. Historical references support poor chemotherapy response and [some sunitinib activity](https://pubmed.ncbi.nlm.nih.gov/24703573/) without proving comparative superiority.
- [Anlotinib maintenance, Tables 1–3 and Figure 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC10520347/) retains one EMC among seven other subtypes. One partial response and six stable courses do not identify the EMC course. The metastatic categories sum to 60 entries against at least 70 distinct sites. Several organs collapse into Other, which could explain the gap. [Appendix Table 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC10520347.1/mmc1.pdf) contrasts induction durations with just five patients beyond six cycles.

## The combination figures require a patient key

In [Liu, p. 6, Figures 2 and 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC9992731.1/PMC9992731.1.pdf#page=6), the two orange bars in Figure 2 match EMC. Magenta and teal near zero lack matching swatches. Figure 3 replaces EMC with EOS in the key while retaining EMC in the caption. Mapping EOS to EMC and the unmatched colors to synovial sarcoma and liposarcoma could balance the counts. The response marker placement undermines this interpretation.

The eight first-response diamonds appear on rows 1, 2, 4, 5, 6, 7, 10 and 12 from the top. The fourth row is EOS. The single epithelioid sarcoma (ES) bar has no diamond. The efficacy paragraph names ES among responders and omits EMC. The eight bars beyond 30% shrinkage in Figure 2 agree by diagnosis with the paragraph. Withhold any EOS duration or response from EMC. [Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC9992731.1/Table_1.docx) reverses the lymphocyte comparator from the text. Reciprocals approximately reconcile the estimates. Only univariate columns are displayed.

## Why the 73% ASPS estimate needs fresh extraction

[The meta-analysis, pp. 3–6](https://pmc.ncbi.nlm.nih.gov/articles/PMC12578506/) lists four EMC in the Broto row under ECM. The ASPS subgroup is separate. Figure 4 shows 64 responses in 88 participants, including these rows.

| Input | Source check |
|---|---|
| Grilley-Olson 13/18 | [Meeting report](https://doi.org/10.1200/jco.2023.41.16_suppl.11503) on angiosarcoma. Thirteen of the first 18 evaluable and 13 of 21 treated responded. Neither analysis is ASPS. |
| Liu 22/30 | [Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC9662895/) gives 9/12 ASPS and 11/30 overall. Table 1 gives 22/30 for prior chemotherapy. Coincidence cannot establish the origin of the input. |

Removing angiosarcoma and substituting 9/12 for Liu while retaining the other two inputs gives a crude 38/52, again about 73%. This coincidence cannot validate the interval, heterogeneity or trial selection. [Tan](https://pubmed.ncbi.nlm.nih.gov/39453774/) distinguishes 29 enrolled from 28 evaluable. Verify overlap and population definitions before refitting. Figure 5 uses 18 for Grilley-Olson safety. A threshold for an individual event type cannot establish total severe toxicity.

Figure 2 and [S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC12578506.1/oyaf337_supplementary_data.pdf) differ. The four plotted study estimates with standard errors approximated by interval width divided by 3.92 reproduce both means with their respective variance estimates. The first fits a maximum likelihood score and the second a restricted maximum likelihood score. This explanation remains conditional without analysis code. Neither plot estimates a median.

[Ref 90 in the later immunotherapy review](https://pmc.ncbi.nlm.nih.gov/articles/PMC13406894/) carries forward 73% and calls PFS a median. [Ref 106 in the bone tumor review](https://pmc.ncbi.nlm.nih.gov/articles/PMC13798157/) cites approximately 33% in certain soft tissue sarcoma subtypes. This matches the abstract while Figure 3 gives 30% overall. The [passages](passages.csv) cover seven indexed citing records with one unresolved in-text location and one unavailable full article.

## Scope and earlier checks

- The four primary studies and two reviews above are joined by two secondary sources. The [cabozantinib case, p. 4, refs 18–19](https://pmc.ncbi.nlm.nih.gov/articles/PMC9791217/) cites pazopanib control across diagnoses. [Ref 18](https://pmc.ncbi.nlm.nih.gov/articles/PMC5837964/) concerns conventional disease. [Ref 19](https://pmc.ncbi.nlm.nih.gov/articles/PMC6280406/) concerns EMC with pelvic progression and radiation as well as systemic treatment. The index case is mesenchymal. The [radiation review, p. 2, refs 13 and 16](https://pmc.ncbi.nlm.nih.gov/articles/PMC10093143/) supports extremity predilection and often slow growth. Its conventional tumor discussion supplies no EMC-specific radiation result.
- The [dual checkpoint series, Table 1, p. 6 and Table S1](https://pmc.ncbi.nlm.nih.gov/articles/PMC13584204/) stays partial. The dedifferentiated case has tumor mutation burden values of four and five per megabase. Different specimens or assays are possible. Resolve the separate myxoid diagnosis and unmatched exposure, progression and safety records before inclusion.
- Exclude [etoposide, p. 100](https://pubmed.ncbi.nlm.nih.gov/18521209/) and [liposomal doxorubicin, Table I](https://pubmed.ncbi.nlm.nih.gov/18521419/) for absent identifiable EMC content. Seven and eight unspecified cases leave actual diagnoses open. The [30-person Liu comparison](https://pmc.ncbi.nlm.nih.gov/articles/PMC9662895/) accounts for all histologies without EMC. Keep these controls outside the EMC denominator.
- Count shared issues once with [trabectedin](../../2026-12-16-emc-recurrence/trial/README.md), [cabozantinib safety](../../2026-12-16-emc-context/core/README.md), [cabozantinib trial](../../2026-12-16-emc-survival/cabozantinib/README.md), [combination](../../2026-12-16-emc-recurrence/combination/README.md), [maintenance](../../2026-12-16-emc-diagnosis/maintenance/README.md), [response](../../2026-12-16-emc-tables/response/README.md), [pooling](../../2026-12-16-emc-tables/pool/README.md), [versions](../../2026-12-16-emc-recurrence/links/README.md), [apatinib](../../2026-12-16-emc-survival/apatinib/README.md) and [mixed trials](../../2026-12-17-emc-transfer/mixed/README.md).

## Replay and remaining review

Run `python -B check.py` here or supply the [source cache](sources.json) directory as the first argument for hash, text, table and image checks with Poppler and Pillow. Page 6 of the 39-person study embeds images of 1636 × 901 and 1264 × 1151 pixels. The script samples legend and bar colors at three RGB distance limits and checks early first-response diamonds. The rest of each graph and other plot readings involve manual review.

Crossref update fields, Europe PMC citation titles, article supplements and selected linked reports were inspected. No corrective notice surfaced in this bounded check. The review registration page did not supply a usable protocol. Some comparator texts, complete case mappings and model code remain unavailable. Prioritize independent verification of Figure 4 against the two original diagnoses and of Figure 3 marker placement against the response paragraph before reuse.
