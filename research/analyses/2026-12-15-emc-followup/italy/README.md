---
id: DOC-EMC-ITALIAN-SUNITINIB-20261215
title: Chest scans and reporting discrepancies in Italian sunitinib studies
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Check chest findings, published dose units and treatment timing against the original reports.
scope: Italian sunitinib reports from 2012 to 2016 and a targeted search of later citations.
audience: [external reviewers, maintainers]
---

# Chest scans and reporting discrepancies in Italian sunitinib studies

**The publisher's [2014 Figure 2](https://ars.els-cdn.com/content/image/1-s2.0-S0959804914002561-gr2_lrg.jpg) shows two series of chest scans.** In each series, the arrow marks a finding that looks smaller on the last image than at baseline. This adds visual evidence beyond the [previous abstract check](../../2026-12-13-emc-lung-outcomes/history/README.md). The image lacks a legend identifying the exact site, patients, treatment history or measurements.

| Image labels | Time from baseline | What remains unknown |
|---|---|---|
| A1–A4 | Baseline, 2, 7 and 24 months | Continuous drug exposure and whether other tumors responded over the same period |
| B1–B2 | Baseline and 6 months | Whether this was the second person in the 2012 report or involved a dose change |

Two AI readers inspected the image, the second with knowledge of the first reading. Neither supplied a clinical interpretation. Differences in slice selection and display scale preclude reliable measurements here. Do not count two confirmed lung responses or infer a 24-month response duration. Figures 1 and 3–5 add no other paired chest scans. [Crossref](https://api.crossref.org/works/10.1016/j.ejca.2014.03.013) links the publisher's article identifier to this paper and lists the earlier report as a reference. The full text remained inaccessible. Guessed supplement paths returned 404, which cannot exclude a supplement.

## What conflicts within the original case report?

- **Dose units, case 2.** The [publisher PDF](https://link.springer.com/content/pdf/10.1186/2045-3329-2-22.pdf) uses milligrams per day on page 1 and grams per day on page 3 for the same numeral at the same dose increase. Those units differ by a factor of 1,000. [Publisher HTML](https://link.springer.com/article/10.1186/2045-3329-2-22) and [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3534218/) preserve the conflict. [PubMed](https://pubmed.ncbi.nlm.nih.gov/23058004/) matches the abstract. This is a reporting discrepancy. There is no evidence here of an administration error. Do not use the conflicting text for dosing.
- **Time off treatment, case 1.** The narrative reports interruption after five weeks and progression five months after interruption. Figures 2 and 3 say two months after interruption. The discussion says four months. The case narrative and figure captions agree on progression six months from baseline. Retain that common time point and the reported response after restarting. Leave the interruption duration unresolved.
- **Age, case 2.** The abstract gives 63 years and the case narrative gives 67. Age cannot reliably link this case across papers.

A [Crossref update check](https://api.crossref.org/works?filter=updates%3A10.1186%2F2045-3329-2-22&rows=100), PubMed record and targeted erratum search found no indexed correction. After spotting the discrepancy, we screened [27 Europe PMC citations](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/23058004/citations?format=json&pageSize=150). All had abstracts and 15 had retrievable PMC texts. Ten of those texts mentioned sunitinib. None of the scanned strings repeated the numeral with either unit. [Coverage](citing.csv) excludes other databases, 12 article bodies, supplements and text inside images. This literal search cannot rule out paraphrase or propagation.

## Why the six responses need context

The [2014 abstract](https://pubmed.ncbi.nlm.nih.gov/24703573/) reports six partial responses in ten. The [2016 conference update](https://doi.org/10.1200/JCO.2016.34.15_suppl.11059), checked through its [OpenAlex abstract](https://api.openalex.org/works/https://doi.org/10.1200/JCO.2016.34.15_suppl.11059), explicitly revisits that series. It reports six partial responses among eleven people, four at the starting dose and two at the higher dose. It also describes four responses restored on restarting and one response after progression on pazopanib. The groups may overlap. These observations do not establish the benefit of increasing the dose, a treatment sequence or which lesions changed.

The update considers treatment since July 2007, while the 2014 abstract starts in July 2011. These windows cannot establish who carried over. The 2012 second case had lung and lymph node disease, stable at three months with a size response at six months. Timing alone cannot link it to panel B. Keep the reports together without adding patients or responses.

## How could the median be 34 months if only three stopped for progression?

The same update reports three stops for progression, three for toxicity and five still treated. It gives median follow-up of 32 months and median progression-free survival of 34 months. Treatment failure was defined with dose escalation in mind. The abstract does not give a complete event table or explain the handling of interval progression, off-treatment events or deaths. The median is not a count of observed responses lasting 34 months.

**A possible explanation, not a reconstruction.** Suppose only three stops for progression counted as events. With one early withdrawal, two events among ten would bring a Kaplan–Meier curve down to 80%. If six more left observation without an event before month 34, a single event among the two remaining would lower it to 40%. That would set the median at 34. [A hypothetical timeline](durability.py) reproduces that crossing and an ordinary median of 32 for the eleven exit times. The months are illustrative and give no evidence of the actual estimator of follow-up.

For three events, 100 of the 165 possible event orders among eleven distinct exit times reach 50% or lower. At most four people remain at risk immediately before the crossing in those orders. If the first two exits are events, at most two remain when the line crosses. The maximum with four, five or six events instead becomes five, six or six. This calculation assumes standard Kaplan–Meier estimation, all participants entering at zero and no ties. The tied example above is checked separately. Orders are not equally likely. [Analysis question](update-plan.txt) · [Earlier curve and limits of the two-year image](../panels/README.md).

**Next step.** Verify the 2014 legend and case table against the scan labels. Have a human check the 2012 page pair and captions before any separate journal inquiry. Keep the newly found discrepancies separate from the paper's original sample.

Run `python -B check.py` for the offline audit. With cached successful [source receipts](sources.json) saved by key, `python -B check.py ../raw` checks hashes, source text, image timing labels and [citation counts](citing.csv) using lxml, pdftotext and Tesseract. OCR checks labels only. The [plan](plan.txt) predates the searches. The reporting discrepancies were incidental findings.
