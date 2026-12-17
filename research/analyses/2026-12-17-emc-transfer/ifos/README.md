---
id: DOC-EMC-TRANSFER-IFOS-20261217
title: Does the reported myxoid response belong to EMC and how many people were treated?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Verify the drug, diagnosis, overlap and trial denominators behind a case citation.
scope: A case, a later series, an animal paper, a linked review and selected subsequent mentions.
audience: [external reviewers, maintainers]
---

## What changed

**Withhold the case from EMC response estimates.** The source names two drugs and describes a striking response. The accessible original evidence does not establish extraskeletal myxoid chondrosarcoma (EMC), a lung response, or two independent responders. An apparent sample of 49 in a later review resolves to ten in the specific study it cites. This finding belongs to the broader chondrosarcoma context until histology is verified.

All four reports remain partial, with eligibility and human review pending. [Checks](checks.csv) give the evidence for and against each interpretation. [Coverage](coverage.csv) lists open items. The case prompted a search for overlap. The later series, review, registries and subsequent citations were follow-up discoveries. The original [plan](plan.txt) retains the mistaken drug lead.

## Trace the response

1. Reverse our own [rank 105 reading](../../2026-12-16-emc-landmarks/screen/decisions.csv). [Perez et al., Introduction p. 2, ref 17](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0032458) names rapamycin and **cyclophosphamide**. The earlier internal instruction to look for ifosfamide was wrong. The paper cited the combination correctly.
2. [Merimsky et al., 2008, pp. 1019–1021](https://pubmed.ncbi.nlm.nih.gov/18827568/) describe the response as extraordinary. PubMed indexes bone neoplasms. The abstract gives no primary site, diagnostic rearrangement, dimensions, response criteria, organ or duration. Neither indexing nor the word *myxoid* establishes the disease. [A later review, ref 87](https://pmc.ncbi.nlm.nih.gov/articles/PMC3412982/) specifies a metastatic partial response. [Another, refs 135–136](https://pmc.ncbi.nlm.nih.gov/articles/PMC8001927/), describes inoperable metastatic disease and elsewhere explicitly sets EMC aside. [A discussion at ref 48](https://pmc.ncbi.nlm.nih.gov/articles/PMC4040663/) omits the companion drug. None of this isolates the effect of rapamycin.
3. [Bernstein-Molho et al., 2012, abstract and ref 5](https://doi.org/10.1007/s00280-012-1968-x) includes all three earlier authors and covers 2007–2012. An [indexed passage](https://api.semanticscholar.org/graph/v1/paper/DOI:10.1097/CAD.0b013e328312c0e5/citations?fields=contexts,intents,title,externalIds,isInfluential) from that article links “partial response for 25 months” to a previous report at [5]. The publisher lists Merimsky there. This is a **possible overlap**. The extract cannot independently identify the responder in the ten-person series. Keep 25 months as a lead pending the full passage and clinical table. A duration of response and progression-free time start at different points.

## A demonstrable discrepancy and a useful control

[Brown et al., p. 188, Novelties in Chondrosarcoma, ref 136](https://doi.org/10.1007/s00223-017-0372-2) reports 49 recurrent unresectable chondrosarcomas. [The same text in PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC5805807/#CR136) links to [the ten-person study](https://pubmed.ncbi.nlm.nih.gov/23053256/). Its median age was 49. A [different phase II trial](https://pubmed.ncbi.nlm.nih.gov/22525224/) enrolled 49 across sarcomas. Both are plausible sources of confusion. Neither explanation can be established.

Retain Brown's proportions for the cited series. **One of ten** had an objective response, six had stable disease for at least six months and three progressed. Seven of ten had disease control. The discrepancy changes the apparent size of the evidence base. The retrospective report also gives a median 21.7 months between recurrence and starting therapy, reflecting local treatment or slow progression in some cases. The median 13.4 months without progression on treatment cannot establish the benefit attributable to the combination.

- [A 2014 review, Methods and Tables 2–3](https://pmc.ncbi.nlm.nih.gov/articles/PMC4131227/) distinguishes the 49-person trial from the series but uses nine advanced cases and 11% response for the latter. One of nine fits. Its exclusion of studies on EMC does not explain which patient, if any, was omitted. [A guideline, ref 52](https://pmc.ncbi.nlm.nih.gov/articles/PMC5686259/) describes ten conventional cases. Compare a [10% dedifferentiated share, ref 179](https://pmc.ncbi.nlm.nih.gov/articles/PMC10417069/) and a [single dedifferentiated case, ref 69](https://pmc.ncbi.nlm.nih.gov/articles/PMC10813944/). Do not infer a subtype for the responder by subtraction.
- [Table 3 and ref 60 in a later review](https://pmc.ncbi.nlm.nih.gov/articles/PMC9139258/) describe lymphopenia in 50% and severe adverse events in almost half. The original abstract says no significant adverse events. Check laboratory grades, symptoms and denominators before resolving the apparent tension.
- [Walter et al., refs 43–44 and 74](https://pmc.ncbi.nlm.nih.gov/articles/PMC10177611/) cite Brown on the tumor microenvironment and separately use the correct ten when citing Bernstein-Molho. A search for the treatment names, Bernstein or “49 recurrent” in 153 Semantic Scholar citing records for Brown found no match in the supplied contexts. Many records lack passages. This is limited evidence about transmission. [Passages](passages.csv) records selected comparisons and every direct OpenAlex edge for the 2008 case, including unavailable text. An additional Semantic Scholar edge for a herpesvirus thesis had no verified relevant passage.

## The number 70 has several meanings

[Brown Table 3, PDF p. 11](https://doi.org/10.1007/s00223-017-0372-2) includes the pazopanib trial [NCT02066285](https://clinicaltrials.gov/study/NCT02066285). Its 70 is compatible with the planned combined enrollment in Detailed Description. The solitary fibrous tumor design uses 18 + 28 = 46 and Choi criteria. EMC uses 9 + 15 = 24 and RECIST. The completed registry lists 96 actual across groups. Three reports under this number reconcile that total.

| Population | Entered or enrolled | Response analysis |
| --- | ---: | ---: |
| [Typical solitary fibrous tumor](https://pubmed.ncbi.nlm.nih.gov/32066540/) | 34 | 31 |
| [Malignant or dedifferentiated solitary fibrous tumor](https://pubmed.ncbi.nlm.nih.gov/30578023/) | 36 | 35 |
| [EMC](https://pubmed.ncbi.nlm.nih.gov/31331701/) | 26 started | 23 in modified analysis, 22 evaluable |

The solitary fibrous tumor groups also sum to 70. The reconciliation uses aggregate counts, without individual linkage. The 2017 review predates completion and the historical registry list could not be retrieved here. Read 70 as consistent with planning. Never assign it to treated EMC patients.

Two distinct entries in the same table follow Brown's p. 188 discussion. The [sirolimus combination study](https://clinicaltrials.gov/study/NCT02821507) lists conventional, dedifferentiated or mesenchymal chondrosarcoma and selected myxoid **liposarcoma**. The review lists 105 and the later registry lists 70 actual. [CHONRAD](https://clinicaltrials.gov/study/NCT02008019) cites Merimsky as background, requires conventional bone disease and lists 57 estimated with status suspended at the 2017 update. These criteria cannot establish actual EMC enrollment.

## Why the model stays separate

The rat paper has one human myxoid reference in the body. The [five figures, Table 1 and two supplements](https://pmc.ncbi.nlm.nih.gov/articles/PMC3384598/) do not identify the study material as EMC. Table 1 and Figure 1A support smaller increases in volume, with all final means above baseline. The inhibition percentages can be reconciled with plausible rounding. The text directs readers to Figure 5B for the postoperative curve. **Panel C** contains it. The outcome is time to a size limit after surgery, with regrowth described. Exact event days and the day 40 proportion cannot be reconstructed reliably from the figure and S2. These are separate model-reporting checks outside any EMC error count.

## Reproduction and next review

Run `python -B check.py` here, optionally passing the source cache directory as the first argument. [Receipts](sources.json) record queries, URLs, failed routes and hashes. The extended run verifies cached files, selected source passages, table arithmetic, index searches and registry counts. Publisher and archive PDFs for Perez match byte for byte. Image interpretations require visual review. The 2008 publisher routes returned HTTP 402. The 2012 publisher PDF route yielded an access page. No open full report for either surfaced in the checked metadata. PubMed ErratumIn and Crossref update searches identified no notice for the four main reports. Index coverage is incomplete.

Two independent human checks take priority.

1. In the original case and 2012 series, do the pathology, sites, timeline and text around ref 5 identify the same patient and establish EMC? Check the individual outcome rows, toxicity grades and the basis for any nine-person subset.
2. Compare Brown p. 188 and ref 136 with the original series. Separately check the Table 3 entry against the archived registry at publication and the three later cohort reports. Which denominator belongs to each statement?

Keep all four reports open until applicable claims and sources are covered. Revisit the source articles through a new public copy or lawful library access.
