---
id: DOC-EMC-TREATMENT-FUSION-20261217
title: Two downstream uses of human EMC diagnostic studies
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Separate evidence about EMC from borrowed diagnostic definitions and disease labels.
scope: Veterinary pathology and chondrosarcoma expression analysis, including public sample metadata.
audience: [external reviewers, maintainers]
---

# Two studies cite EMC research without identifying an EMC group

**Exclude both reports from the eligible EMC series.** Keep their links in the downstream record. Both fall inside the original search window. Neither identifies a human or animal EMC case, a model of EMC or a substantive claim attributed to EMC in the article itself. In both papers two reference titles name EMC. The protocol and both 16 December amendments distinguish use of a source from evidence about the disease.

This was an AI review of eligibility across the full reports, with additional checks of selected contextual results. The checks below contribute **zero** eligible EMC reports or independent EMC error counts. They are not full audits of the unrelated science. Independent human verification remains pending.

## A borrowed definition changed

[Lenz and colleagues, 2026](https://doi.org/10.1002/vms3.70801) describe 62 guinea pig tumours. The [supporting file](https://pmc-oa-opendata.s3.amazonaws.com/PMC12865729.1/VMS3-12-e70801-s001.docx) identifies six ordinary and two starred myxosarcomas. The note compares the latter to low-grade fibromyxoid sarcoma. Neither that resemblance nor a myxoid background identifies EMC.

The [article](https://pmc.ncbi.nlm.nih.gov/articles/PMC12865729/) cites the human Lenz study twice in §2.3, p 4. The first comparison concerns the extent scale. The second claims the same positivity criteria. This distinction resolves the earlier [question about scoring](../../2026-12-17-emc-local/lenz/README.md).

| Source | Definition supported by that source | Implication |
|---|---|---|
| Veterinary §2.3 | More than 5% with moderate or strong staining | Extent score 1+ starts at 5%. Scoring extent and declaring positivity are separate steps. |
| [Human Lenz abstract](https://pubmed.ncbi.nlm.nih.gov/36563884/) | At least 5%, any intensity | Retain 13 positives among 16 examined. Five weak positives make intensity material. Exact category boundaries still require the full paper. |
| [Yoshida pp 744, 747](https://www.nature.com/articles/modpathol2017189.pdf) | At least 5%, moderate or stronger | The threshold differs only at exactly 5%. No case count can be assigned to that boundary here. |

The animal study makes a methods comparison without reporting human EMC performance. Its own text and supplementary table support eight myxosarcomas despite six in Table 2. Section 3.4 supports 2/8 for keratin AE1/AE3. The printed 2/6 cannot give 25%. All eight marker numerators add up, including desmin and S100 despite two conflicting percentages. See fusion-01 through 09 and 21 for the comparisons, including shifted references to the morphology panels. Reopen eligibility if a specimen mapping, revised version or explicit interpretation identifies EMC.

## Which disease and which denominator?

[Huang and colleagues, 2025](https://doi.org/10.3389/fonc.2025.1477649) define OC as osteochondroma. Table 4 uses OC while the discussion addresses CHS. Neither reading delineates EMC. The EMC marker evidence from references 58 and 68 belongs to the [previous comparisons](../../2026-12-17-emc-eribulin/marker/checks.csv) under one existing issue, marker-oc. The local clinical data include 35 CHS, 35 OC and five normal samples. The broad sarcoma category in the other cancer analyses cannot identify individual histologies.

An independent check of the [article](https://pmc.ncbi.nlm.nih.gov/articles/PMC12060168/) against [E-MTAB-7264](https://www.ebi.ac.uk/biostudies/arrayexpress/studies/E-MTAB-7264) also fails to identify an EMC group. [Nicolle and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC6789144/) specify that accession for mRNA. All 164 [sample records](https://www.ebi.ac.uk/biostudies/files/E-MTAB-7264/E-MTAB-7264.sdrf.txt) specify expression arrays, despite the RNA-seq description in Huang §2.3. All 102 sample and patient pairs in [Supplementary Data 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC6789144.1/41467_2019_12525_MOESM3_ESM.xlsx), sheet MOMsamples, link exactly and agree on grading labels. The other 62 records have blank grades. Do not assume they represent additional patients.

| Reconciliation | Observations |
|---|---|
| Huang §§2.3–2.6 and 3.2 | Of 102 linked records, five lack a grade label. The remaining 97 include eight benign and 16 dedifferentiated labels. Adding those to 17 G1 and 17 G3, respectively, reproduces 25, 39 and 33 with G2 unchanged. This is a possible grouping only. |
| Original study | [Supplementary Table 1, p 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC6789144.1/41467_2019_12525_MOESM1_ESM.pdf) lists 18 G1 and seven named benign diagnoses. The workbook gives 17 and eight. The original survival methods measure from surgery, describe removing six benign samples and report sensitivity with them included. The later paper's rules remain unclear. |
| Survival fields | Of 102 linked records, 92 have time and 92 have event status, 90 have both and 89 also have a grade label. Only 82 have both fields in the original workbook. All 82 shared event flags agree. The workbook times are fractional and the deposit times whole months. |
| Huang Fig 3B–C, p 7 | Starting numbers at risk sum to 86 by grade and by expression. The text describes 97. Omitting three zero-time censors from 89 would give 86, but the candidate groups would then be 21, 35, 30 versus the plotted 22, 33, 31. |
| Attempt to explain the mismatch | Even before removing any of those 89, only 19 in the proposed G1 group reach one year, versus 20 shown. The workbook alternative gives 18. Merely removing rows from these groups cannot explain this point. |

These comparisons neither identify 11 specific omissions nor establish the authors' actual analytic file. Section 3.3 describes both directions of survival for lower PITX1. In Fig 3C the high curve lies above the low curve earlier, then crosses late with few still at risk. The adjusted interval in Fig 3E includes one. Do not infer an EMC prognosis or treatment effect. Reopen if a histology crosswalk identifies EMC specimens, a separate EMC analysis or a revised substantive disease attribution.

## Verification and next step

The [coverage log](coverage.csv) records the scope decisions. [Checks](checks.csv) preserve agreements, disagreements and possible alternative readings. The [receipts](sources.json) include PMC files and asset lists, PubMed, Crossref updates, OpenAlex, Semantic Scholar and OpenCitations. No public correction linked to either paper surfaced in these checks. This is bounded by indexing and time.

[Three later reports](passages.csv) were linked in the forward search. A Ukrainian report lists the same veterinary DOI twice with differing issue numbers. Its publisher returned HTTP 403. The two passages accessible for Huang concern gene ontology and PITX1 signaling. Neither repeats the disputed survival numbers. Indexing alone cannot establish use.

Run `python -B check.py` here for the recorded comparisons. Add a receipt directory argument to verify file hashes, parse tables and the supporting document, and repeat the sample joins and sensitivity tests with openpyxl. Visual readings of curves and captions need independent review. Next verify the 2023 scoring bins on full text and compare the plotted grade groups with any public analytic mapping. Preserve the contextual exclusions unless new evidence changes disease attribution.
