---
id: DOC-EMC-MIE-RFA-CHECK
title: What can the Mie lung ablation reports establish?
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Test the subtype link and reconcile baseline and safety denominators.
scope: Selected English reports and records related to Mie lung radiofrequency ablation.
audience: [external reviewers, maintainers]
---

# What can the Mie lung ablation reports establish?

**No additional confirmed EMC outcome after radiofrequency ablation (RFA).** The strongest English lead establishes that two patients with extraskeletal myxoid chondrosarcoma (EMC) were in a Mie series selected for metastatic deaths. The publication does not assign specific treatment to those two patients. The later ablation paper has baseline discrepancies relevant to assessments of how patients were selected.

## A related English report gives a reason for caution

The [2011 full report](https://www.spandidos-publications.com/10.3892/ol.2011.238) covers Mie referrals in 1999–2008. Results, patient characteristics, explicitly list two soft tissue EMCs and separately two bone chondrosarcomas among 63 deaths due to metastases. Table I gives one ESCS row with lung as the initial metastatic site, a lymph node as an additional site, lung as cause of death and 59 months of follow-up. The footnote expands ESCS to extraskeletal chondrosarcoma, omitting “myxoid”. The mapping to the two named cases is plausible. There is also an “others” category. Keep the mapping uncertain and do not recode the separate “myxoid sarcoma” row as EMC.

The Methods define post-metastatic survival from first detection of distant metastasis and distinguish survival after final treatment. Table I labels the column as follow-up and selects people surviving over two years after initial metastasis. There is no assigned procedure, start date of treatment or lesion response in this row. Of 52 deaths attributed to lung metastases, 20 had treatment and 12 had RFA alone or combined (5 + 6 + 1). Those group totals permit **zero** RFA assignments to EMC. This death-selected series cannot estimate a mortality risk. The same institution and referral years as the [Japanese series](https://doi.org/10.15106/j00764.2011288556) make cohort overlap possible. Do not add these as independent cases.

## Checking the 2026 study against its own tables

[Full article](https://pmc.ncbi.nlm.nih.gov/articles/PMC13017976/) and [typeset PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC13017976.1/PMC13017976.1.pdf), pp. 641–645. Three soft tissue cases have a broad extraskeletal chondrosarcoma diagnosis (p. 642). The slow-growth narrative on p. 644 gives 65 months from initial RFA to death in one case but lacks an explicit myxoid diagnosis or lesion growth measurements. A survival interval is insufficient to measure growth or benefit.

On p. 641, 49 patients were scheduled for complete ablation and three for incomplete ablation. **Achieved** tumor-free status after the initial procedure defines the comparison. Pages 642–643 divide the same 52 patients into 27 complete and 25 incomplete. Table 2 uses the same variable labels as Table 1. Neither table describes a different time point or missing cases.

| Measure | Table 1 and accompanying Results | Table 2 complete and incomplete groups | Check |
|---|---|---|---|
| Chemotherapy before initial RFA | 18 yes, 34 no in Table 1, prose confirms 18 | 16 and 16 yes, 11 and 9 no | 32 yes and 20 no. Reversing the labels fails to reconcile the totals. |
| Metastases at initial RFA | Mean 5, range 1–20 | Means 2 and 6, ranges 1–7 and 1–17 | Pooled maximum 17. Weighted mean 204/52 or 3.92. |
| Maximum diameter at initial treatment | 3–40 mm | 3–35 and 5–33 mm | Pooled maximum 35 mm. |

Even rounding each group mean to the nearest whole lesion permits a pooled mean of at most 4.43, below 4.5 needed to round to 5. The other five categorical variables reconcile. Age and disease-free interval ranges reconcile and the remaining three means are compatible with whole-unit rounding. Changing the analyzed set or the definitions could explain the differences but would require clarification. Because lung burden may affect the ability to achieve complete treatment, do not reconstruct subgroup adjustment or attribute the survival gap to treatment from these tables. See the [main analysis](../README.md) for the Table 3 interval check, treatment comparison and lesion progression calculations.

**Safety units on p. 645.** Complications reports 137 pneumothoraces in 209 sessions as 64%. The printed counts give 65.55% (65.6% to one decimal). Drainage for 75 of those 137 sessions gives 54.7%, consistent. For pneumothorax or hemothorax combined, class IIIa drainage is recorded in 76 sessions. The Discussion calls this 76 patients, exceeding enrollment. The 76 sessions plus one class IIIb and one class IVb account numerically for 78 major complications. Repeated sessions preclude converting the session count directly into an individual risk. Preserve both printed counts and units until clarified.

## Earlier reports, overlap and stopping rule

- [2009 PubMed record](https://pubmed.ncbi.nlm.nih.gov/19514086/) gives 20 patients at two institutions and 63 sessions. The 2026 Methods p. 641 attribute 18 of 52 patients and 59 of 209 sessions to this earlier paper (reference 21). The overlap is explicit for the whole cohorts only.
- PubMed marks the title corrected and points to Cancer 115(17), p. 4041. [Crossref](https://api.crossref.org/works/10.1002/cncr.24640) identifies that [erratum](https://doi.org/10.1002/cncr.24640). [OpenAlex indexed text](https://api.openalex.org/works/https://doi.org/10.1002/cncr.24640) mentions reversed Figures 1 and 2 and stray review markers. A marker survives in the PubMed abstract. Wiley access failed for both article and notice, so the complete correction and original histology table remain unverified. No correction link appeared in the 2026 PubMed XML.
- The [2013 age comparison](https://pubmed.ncbi.nlm.nih.gov/23771362/) abstract combines surgery and RFA in 32 of 66 adults. Subtype assignment remains open. The [2016 Tokai study](https://pmc.ncbi.nlm.nih.gov/articles/PMC4973757/), patient description around Table 1, accounts for all 20 as conventional (14), dedifferentiated (5) or mesenchymal (1).
- [Receipts](sources.json) record dated links, hashes of retrieved files and selected access failures. Targeted leads came from citing records, PubMed abstracts, Crossref conference queries, DataCite and Mie repository records. This was a bounded AI-assisted screen. Searches cannot exclude unindexed reports. The 2026 XML contains no supplementary-material element and the paper offers data by reasonable request.

Reopen on access to the corrected 2009 tables, a source explicitly linking histology to RFA and scans, or a corrected 2026 baseline table. Require an aggregate overlap assessment before pooling. No private evidence was used. Human source review remains outstanding.

Run `python check.py` offline here. Pass the [archived XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC13017976.1/PMC13017976.1.xml) as a local file argument to check its SHA-256, both tables and the key safety passages against the transcribed inputs.
Append the local 2011 publisher HTML (ol2011) and 2016 archive XML (tokais3), in that order, for the related-report checks. Exact copies and stable source versions matter because publisher web pages may change.
