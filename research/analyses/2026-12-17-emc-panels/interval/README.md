---
id: DOC-EMC-PANELS-INTERVAL-20261217
title: Which cases belong in the head and neck series?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Test the case mix of overlapping EMC reviews, recover clinical outcomes and challenge treatment inferences.
scope: Four complete report readings, linked case and series comparisons, two partial mixed-study checks.
audience: [external reviewers, maintainers]
---

# Which cases belong in the head and neck series?

**One of the 16 earlier cases in a head and neck review was in the lower thoracic spine.** [Kaplan et al., Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC2923303/) give the author, journal, volume, pages, age, sex and intradural site. [Kotil et al., abstract](https://pubmed.ncbi.nlm.nih.gov/16283441/) locate that tumor at T12. The anatomical mismatch holds even if the historical diagnosis stands. Removing just that row leaves at most 15 relevant earlier entries, plus Kaplan’s case. The printed male to female count of 9 to 8 becomes 8 to 8. Seven of the remaining 16 have explicit outcome labels. The available short follow-up cannot establish low long-term risk.

The two later tables checked omit Kotil by name. They share a different issue. [Deik’s original abstract](https://pubmed.ncbi.nlm.nih.gov/19711588/) and Kaplan’s earlier table both give age **49**. [Romañach et al., Table 1, row 31](https://pmc-oa-opendata.s3.amazonaws.com/PMC5474342.1/jced-9-e825-t001.jpg) and [Fidele et al., Table 1, Deik row](https://pmc.ncbi.nlm.nih.gov/articles/PMC6933961/) both give **94**. Count this as one shared discrepancy. The direction of copying is unknown. Substituting 49 alone changes Fidele’s age 36–66 count from 19 to 20 of 42 entries. Fidele also explicitly includes [a jaw metastasis from a foot primary](https://pubmed.ncbi.nlm.nih.gov/273676/). The table concerns regional involvement and cannot be pooled as independent head and neck primaries. Retain the [prior checks of sex and possible overlap](../../2026-12-14-emc-series/follow/README.md).

## Two distinctions that matter for interpretation

* **Cell division.** Kaplan’s Diagnosis and Discussion, reference 3, correctly preserves 70% low cellularity and 61% with fewer than one mitosis per ten high-power fields. It puts the remainder below two. [Oliveira et al., Pathologic Findings](https://www.nature.com/articles/3880161) explicitly report **eight of 23 above two**, with a potential adverse prognostic association. A low count cannot serve as a universal diagnostic requirement. This check concerns a downstream sentence, separate from the [prior curve analysis](../../2026-12-16-emc-diagnosis/figures/README.md).
* **Radiation.** Kaplan’s final paragraph reports involved final margins despite negative frozen samples, then postoperative radiation printed as 70 cGy. This equals 0.7 Gy. The article supplies no fraction count. The two later case tables record radiation without a dose. A unit error is possible but the actual prescription remains unknown. Recurrent infections required antibiotics despite no reported tumor recurrence at 18 months.

## Response and lung spread

[Zaki et al., Figures 1–5](https://pmc.ncbi.nlm.nih.gov/articles/PMC4727951/) document a large neck mass treated with concurrent radiation and doxorubicin. The longest reported span fell from 21 to 14 cm by day 30. Both severe mucositis and severe radiation dermatitis occurred. The one-month post-treatment response was clinically complete. The CT caption describes shrinkage. Further drugs were planned. A [later pediatric review](https://pubmed.ncbi.nlm.nih.gov/30776935/) has an indexed excerpt attributing complete responses in children and adults to ifosfamide with doxorubicin. References 21–22 match Han and Zaki. Han used both drugs, Zaki reports doxorubicin with radiation. Keep this as a lead until the actual citing page is accessible.

[Improta et al., Background paragraph 1, reference 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC7731621/) cite Zaki after a claim of lung spread in over half of all patients. The cited neck report supplies no such rate. The preceding [reference 2](https://pubmed.ncbi.nlm.nih.gov/1451062/) reports lung spread in nine of ten in a selected long-follow-up series. This could explain the statement, but gives no population estimate. In Improta’s own case, Figures 1–2 support a decrease from 35 to 16 mm in the longer dimension after radiation. Surgery found scar without viable tumor. The original pathology was reviewed. Separate biopsy confirmation of the suspected recurrence before radiation remains unclear. Two years of control followed combined treatment.

## What the mixed series can tell us

The [treatment paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC13158947/) still lacks accessible Appendices 1–2 here. The public manuscript object list, file metadata, Figshare and DataCite supplied no usable supplement. Publisher access failed. Under the [earlier Figure 1D fit](../../2026-12-17-emc-treatment/compare/check.py), removing four of 19 marks in every possible way produces first crossings of 50% at roughly 9, 11, 15 or 25 months, or no crossing. This tests sensitivity to unknown membership. The 3,876 combinations are neither likely scenarios nor patient reconstructions. The tick at the same horizontal position as a drop is ordered first as in the earlier fit. Planned and received treatment may differ. No unique estimate follows for patients without planned adjuvant drugs or for the two EMC cases. The baseline and treatment paragraphs additionally imply a strong imbalance by prior therapy if they use one definition of recurrence.

The [margin analysis abstract](https://pubmed.ncbi.nlm.nih.gov/23110811/) supports a five-year local recurrence difference of 14 percentage points in a selected mixed cohort. Standalone distant recurrence by margin remains unresolved for the claim in [Chiusole et al., Discussion references 16–17](https://pmc.ncbi.nlm.nih.gov/articles/PMC7308468/). Publisher and alternate repository routes did not provide full results. EMC enrollment is unknown.

## Limits and replay

[Checks](checks.csv), [coverage](coverage.csv), [source comparisons](passages.csv) and [retrieval records](sources.json) separate report findings from linked evidence. The four complete readings cover the published reports and available figures. Unresolved claims remain visible, including underlying cited texts and diagnoses that need independent checks. Full reading of one report does not complete its references. No linked public correction appeared in the six Crossref update queries. Index coverage is incomplete. All review here is by AI, with human verification pending.

Run `python -B check.py` here for arithmetic and table checks. Supply a directory of original files keyed as in sources.json to verify hashes, text, reference anchors, membership and package contents. Verify image-only Romañach row 31 visually. Kaplan images 1–4 correspond to kapfig23–26. The Springer PDF route returned HTML. Next, compare the journal page image and any later public clarification for Kaplan’s radiation unit, then check the adult treatment citation on the original pediatric review page.
