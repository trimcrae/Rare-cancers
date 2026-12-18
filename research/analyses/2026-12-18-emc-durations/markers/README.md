---
id: DOC-EMC-DURMARKERS-20261218
title: How many cases support the early fusion results?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Reconcile diagnostic assays and clinical histories with the primary reports.
scope: Two full AI audits and three partial original reports.
audience: [external reviewers, maintainers]
---

# Six fusion-positive cases by combined testing

**[Brody, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC1857890/?page=2) supports six of eight extraskeletal myxoid chondrosarcomas (EMC) with EWS/CHN evidence.** Four of seven had a detected transcript. Three had genomic type 1 evidence, including one already in the four. The two cases negative across tests could have other partners. The tested panel cannot resolve that possibility.

- [Results and Figure 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC1857890/?page=5) describe two genomic positives as transcript-negative. CS38 fits. CS6 is marked ND, defined as testing not done. [Page 1056](https://pmc.ncbi.nlm.nih.gov/articles/PMC1857890/?page=8) instead pairs CS40 with CS38 as genomic positives. CS40 was the cell line with type 2 RNA, negative in the type 1 genomic column.
- Verify CS49 before assigning the reported extra chromosome 7 to skeletal disease. Page 1053 calls it skeletal and Table 1 lists an extraskeletal knee primary. The table supports two skeletal myxoid controls tested by Southern blot for CHN where the text describes three. Confirm the [Figure 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC1857890/?page=4) probe span against the methods.
- The [earlier skeletal report](https://pubmed.ncbi.nlm.nih.gov/8570200/) is a real qualification. [Bone destruction in soft tissue tumors](https://pubmed.ncbi.nlm.nih.gov/7590695/) complicates assigning origin. No patient-level reclassification follows.

## Nine people, ten tumors and two expression profiles

[Sjögren, Tables 1 and 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC1868116/) warrants Tier 1. Five people had recorded local recurrence and five distant disease, with three in both groups. Two died of tumor. The observation windows range from six months to 15 years. The reported absence of apparent associations cannot exclude prognostic differences.

The three regions in case 4 belong to one tumor. The two metastases in case 6 account for the difference between three people and four specimens with TAF2N-TEC. They also offer a possible explanation for two positive chromogranin and synaptophysin rows but three positive tumors. Case 8, age 71, links by the SKY methods to [the previously reported TCF12 case](https://pubmed.ncbi.nlm.nih.gov/11156374/). Use one history. The later series reports local and bone disease at one year and death at two.

| Verify with the authors’ records or a second reader | Evidence to compare |
|---|---|
| Which bands were assigned? | Case 4 has 7q23 in Results and q32 in the abstract and Table 3. Case 1 has 1q12 in Table 3 and Results versus q21 in Discussion. Check the XX and XY clone labels in case 7. |
| Does case 5 meet the gain rule? | A displayed 10% for chromosome 7 sits at the strict greater-than-10% boundary. Rounding could explain it. Removing this call leaves nine tumors with any gain but reduces multiple gains from five to four. |
| Which exon label applies? | [Figure 3B](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/cafa/1868116/2151fb475191/jh0333524003.jpg) shows 2a. The legend, Results and [AF524261.1](https://www.ncbi.nlm.nih.gov/nuccore/AF524261.1) say 2b. |
| What evidence supports the marker claims? | Cases 7 and 8 share a single liposarcoma reference. Figure 5 shows only four tumors per group. The extended expression list was offered on request and is absent from the public report. No serum endpoint was studied. |

## Proposed decisions and open routes

Full AI review of available originals for Sjögren (Tier 1) and Brody (Tier 1). Both eligible. Brody Table 1 defines M as lung metastasis for CS1 and CS19. This takes priority over the diagnostic study designation, even without a treatment outcome. All three remaining originals are eligible partial Tier 2. Recover the TCF12 original from Cancer Research **60**, 6832–6835 despite volume 6 in Sjögren reference 15. [CHRNA6](https://pubmed.ncbi.nlm.nih.gov/38447752/) gives 69/685 mimics with limited signal below threshold. [Native NOR1 and SIX3](https://pubmed.ncbi.nlm.nih.gov/15262426/) leaves three specimens unallocated by abstract. Seek exact positivity rules, tissue overlap, antibodies, negative cases and full panels. Do not infer later assay sensitivity from native protein results.

No new disposition for the following leads.

- [Hemminger](https://doi.org/10.1038/modpathol.2013.65) had only the prior Nature location in OpenAlex. Springer article and PDF alternatives returned 404. Seek scored slides or case provenance from an institutional copy before combining with Endo.
- [AYA Table 1 and ref 48](https://pmc.ncbi.nlm.nih.gov/articles/PMC4803597/) retain the transposed partner. Book preview and title lookup failed. Check the Aplan and Khan chapter against the printed edition, including whether the table was modified. No adolescent frequency follows from case 8.
- [NOR1 abstract 66](https://doi.org/10.1016/j.labinv.2024.102289) and [earlier sensitivity letter](https://pubmed.ncbi.nlm.nih.gov/31414988/) require actual methods and counts. Publisher routes for abstract 66 and CHRNA6 returned blocks or no response. Retrieve the USCAP abstract volume and journal copies. Titles alone cannot resolve sensitivity.
- [PMID 241481](https://pubmed.ncbi.nlm.nih.gov/241481/) is a new screening lead from Sjögren ref 3. The broader extra-skeletal label requires a subtype check.

[Checks](checks.csv) · [Section coverage](coverage.csv) · [Public receipts](sources.json) · [Search record](plan.txt). Run `python -B check.py` with an optional raw directory for digest verification. The PMC page scans and original figures require visual review. Citation tests use available original text or abstracts as specified. Historical patient overlap, unpublished measurements and unresolved assignments require independent human review.

### Additional source challenge

The two Brody checks involving absent CS6 testing share one root. Sjögren’s abstract mentions seven tumors with recurrent secondary changes. Seven matches the FISH method alone. The union with conventional chromosome analyses gives nine tumors with at least one of the listed repeated gains. The blinded control reading raised this distinction. Keep the abstract scope open pending clarification of the definition.
