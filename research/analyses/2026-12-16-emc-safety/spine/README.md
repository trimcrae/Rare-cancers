---
id: DOC-EMC-SAFETY-SPINE-20261216
title: What can the spinal cases actually establish?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Separate spinal location, surgical intent, disease identity and clinical follow-up.
scope: One instructional figure, linked spinal reports, pathology series and selected citations.
audience: [external reviewers, maintainers]
---

# A three-year film does not establish cancer control

Rank 18 in the [prior screen](../../2026-12-16-emc-diagnosis/screen/decisions.csv) merits retention as an illustration inside a review. [Angelini and Ruggieri](https://pmc.ncbi.nlm.nih.gov/articles/PMC13548305/) show one 82-year-old woman with reported lumbar EMC. On [Figure 6](https://pmc-oa-opendata.s3.amazonaws.com/PMC13548305.1/EOR-2026-0089fig6.webp), compare A–B local extension, C–D blue planning planes, E–G surgery and H follow-up. The eight panels and caption on p924 establish neither clear margins nor absence of recurrence. Figure 5 concerns a different cancer. No EMC series or linked supplement resolving the history was identified there. [Amiot](https://pubmed.ncbi.nlm.nih.gov/10749638/) and [Fujishiro](https://pubmed.ncbi.nlm.nih.gov/26655804/) address instrumentation.

The matching search used the authors, spinal location, age and graft terms in PubMed and Europe PMC. The queries are stored under tech, pad2, pmspine, tibia and spine in [the receipts](sources.json). No exact case link established, including to [Chiusole](https://pmc.ncbi.nlm.nih.gov/articles/PMC7308468/). Possible reuse remains open. Do not add this patient to cohort totals.

## Where the reports disagree

* [Rao](https://pmc.ncbi.nlm.nih.gov/articles/PMC4274445/) calls the mass intradural in the title. The MRI descriptions place it outside the dura. The capsule adhered to the dura and pathology found involvement. Neither resolves whether it crossed that boundary. Compare [Kotil](https://pubmed.ncbi.nlm.nih.gov/16283441/) and [Shivapathasundram](https://pubmed.ncbi.nlm.nih.gov/22860877/) before accepting the abstract's two other dural origins. [Carr](https://pmc.ncbi.nlm.nih.gov/articles/PMC10916849/) follows the imaging. [Presutto](https://pmc.ncbi.nlm.nih.gov/articles/PMC5851319/) includes this myxoid case among references for a different tumor, mesenchymal chondrosarcoma.
* [Rao's reference 19](https://pubmed.ncbi.nlm.nih.gov/18973917/) studies epithelioid sarcoma. The [earlier Kohashi article](https://pubmed.ncbi.nlm.nih.gov/18580682/) matches the four historical EMC diagnoses with absent INI1 protein. Only two had reported gene alterations and the major fusion transcripts were absent. [Flucke](https://pmc.ncbi.nlm.nih.gov/articles/PMC3371325/) explicitly flags this uncertainty at reference 39. [Velz](https://pubmed.ncbi.nlm.nih.gov/29924341/) found no NR4A3 rearrangement in three intracranial mimics, one with EWSR1-CREB1. This warns against assigning a specific fusion to Rao on an EWSR1 test alone. No case is rediagnosed here.
* [Rekhi](https://doi.org/10.4172/2157-2518.1000280) reports three women. Table 2 lists four. The introduction also associates the chromosome 9 and 15 exchange with EWSR1, a gene on chromosome 22. Check [Benini](https://pubmed.ncbi.nlm.nih.gov/24508382/) for the TCF12 partner and [Sjögren](https://pubmed.ncbi.nlm.nih.gov/12598313/) for the variant chromosome pattern. These concern the general mapping. The paper's two starred tumors lack reported partners.
* [Farhane](https://pmc.ncbi.nlm.nih.gov/articles/PMC4587080/) gives contradictory keratin guidance. [Sugino](https://pubmed.ncbi.nlm.nih.gov/36754860/) documents four keratin-positive fusion-supported examples, two initially considered myoepithelial. This falsifies a blanket exclusion rule. Compare [Oliveira](https://www.nature.com/articles/3880161.pdf) and [the earlier cutoff check](../../2026-12-16-emc-diagnosis/eleven/README.md). For prognosis, preserve the denominators in [Meis-Kindblom](https://pubmed.ncbi.nlm.nih.gov/10366145/) and [McGrory](https://pubmed.ncbi.nlm.nih.gov/11153986/).
* [Liu](https://pmc.ncbi.nlm.nih.gov/articles/PMC11969337/) cites an EMC review at reference 3 but describes a well-differentiated chondrosarcoma with myxoid cartilage. Keep the five-year report outside confirmed EMC estimates. Its location discrepancy is independent of Rao.

## Reproduction and human review

[Checks](checks.csv) include positive checks and unresolved comparisons. In [Flucke Tables 2–4](flucke.csv), cases 1–10 are comparators. Focal staining counts as positive, nd means untested and × failed. Combining assays resolves the apparent three versus four EWSR1 discrepancy. [Rekhi Table 2](rekhi.csv) preserves the HTML marker strings. Asterisks mark the EWSR1 tests. The two HTML routes yield identical bytes and the PDF routes failed. As the next step, independently compare rows 8–16 against a print PDF, checking sex, missing INI1 and the merged EMA entry before proposing corrected patient counts. Recheck Rao's MRI captions and both Kohashi abstracts independently.

Run `python -B check.py` here or add the private source directory as one argument with lxml installed to verify hashes, table extractions and selected text anchors. AI review only. Targeted citation checks also include [Remiszewski](https://pmc.ncbi.nlm.nih.gov/articles/PMC12504171/), [Lubana](https://pmc.ncbi.nlm.nih.gov/articles/PMC4492482/) and [Arvind](https://pmc.ncbi.nlm.nih.gov/articles/PMC8740815/) against [Drilon](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/). PubMed cited-in and OpenCitations differ, including Carr visible through PubMed. Remaining leads require passage checks. Crossref update filters returned no records for the queried sets. This cannot exclude unindexed notices. Search receipts include failures. No assertion of publisher confirmation, independent patient totals or error prevalence.
