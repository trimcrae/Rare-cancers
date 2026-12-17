---
id: DOC-EMC-DENOMINATORS-CHONDROID-20261217
title: Which chondrosarcoma results belong to EMC?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Separate extraskeletal myxoid disease from other diagnoses and verify cited results and denominators.
scope: Thirteen reports selected by title and prior keyword routing. Five complete AI passes and eight partial reviews.
audience: [external reviewers, maintainers]
---

# Which chondrosarcoma results belong to EMC?

**Human review Pending.** The review covers clinical and laboratory claims about extraskeletal myxoid chondrosarcoma (EMC). Each paper counts once. This selected set cannot estimate error frequency. Keep case labels, molecular findings, registry codes and cell models separate. An unresolved historical identity can remain after checking a review's statement against the source. A partial report has additional work outstanding.

## Findings that could change interpretation

- **Marker evidence.** The NY-ESO-1 paragraph in [Zając et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC8155983/) cites ref 55. In [Endo Table 1](https://www.nature.com/articles/modpathol2014155/tables/1), read the extraskeletal myxoid row under tumors of uncertain differentiation. The total is **0/5**. The other four chondrosarcoma categories agree with the review. The [source PDF](https://www.nature.com/articles/modpathol2014155.pdf) corroborates the table. Five negative tests cannot establish that expression never occurs.
- **Mutation class.** [Foot case Table 1 and conclusion](https://www.frontiersin.org/journals/genetics/articles/10.3389/fgene.2022.791675/full) call both FBXW7 observations missense. For the femoral observation the stated transcript [NM_033632.3](https://www.ncbi.nlm.nih.gov/sviewer/viewer.fcgi?id=NM_033632.3&db=nuccore&report=genbank&retmode=text) gives a predicted stop at residue 546. The pretherapy entry lies two bases before a coding exon under that version. Its actual effect is unknown. The workbook supports the stated gene count after trimming spaces. Neither a panel nor a list of potential agents proves sensitivity.
- **Treatment context.** [NCT02066285](https://clinicaltrials.gov/api/v2/studies/NCT02066285) pairs EMC with solitary fibrous tumor. In a different trial [Morioka Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4946242/) contains only two myxoid observations, both treated and stable. The three controls had mesenchymal disease. The two reviews citing these data contribute no additional patients. Keep the [earlier interval checks](../../2026-12-16-emc-safety/trab/checks.csv) 10–12 including the 7.4 versus 7.5 difference.
- **Survival.** [Gao Fig 4B and Table 5](https://pmc-oa-opendata.s3.amazonaws.com/PMC6894367.1/PMC6894367.1.pdf#page=13) disagree. On the [standalone graphic](https://pmc-oa-opendata.s3.amazonaws.com/PMC6894367.1/medscimonit-25-8952-g004.jpg), month 60 is near x 582. Vertical pixels 26 and 205 mark 100 and 0 percent. The red line near y 117 gives about 49 percent, well below 58 percent even allowing several pixels of uncertainty. The earlier step and the surgery-only series provide timing and legend checks. The plot offers no exact replacement. Code 9231 is too broad for an EMC-specific estimate. See also [earlier checks on ref 20](../../2026-12-16-emc-systematic/additional/checks.csv).
- **Cell adhesion.** The [Bui abstract](https://pubmed.ncbi.nlm.nih.gov/19812376/) gives the opposite direction to the later review. Retrieve full assay conditions before revising the mechanistic inference. [Cellosaurus](https://api.cellosaurus.org/search/cell-line?q=H-EMC-SS&format=txt) flags a model identity concern. Absence of EWSR1 alone leaves other possible partners.
- **Denominators.** [Drilon Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/) report five-year overall survival of 82 percent. [Brenca](https://pmc.ncbi.nlm.nih.gov/articles/PMC6766969/) describes a frequency below three percent. Neither provides clear support for an unqualified five-year survival of 50 percent in the 2025 molecular review. Do not substitute one cohort for an unspecified population.

## Report decisions

### [Foot recurrence and molecular profiling](https://pubmed.ncbi.nlm.nih.gov/35910216/) · [PMC9330136](https://pmc.ncbi.nlm.nih.gov/articles/PMC9330136/)

One NR4A3 break-apart positive case. Read the case, timeline, sequencing section, table and both supplements together. The femoral stop and the earlier splice-region notation cannot establish a pair of missense substitutions. Partial. Resolve source and treatment extrapolations, assay mapping and variant provenance.

### [Ovarian mesenchymal case](https://pubmed.ncbi.nlm.nih.gov/36482503/) · [PMC9732080](https://pmc.ncbi.nlm.nih.gov/articles/PMC9732080/)

The abbreviation EMC here means extraskeletal mesenchymal. The citation transfer from myxoid disease still warrants downstream review. Retain earlier growth checks 37–44 on wording and versions. Partial. Lucas full prognosis passage and grouped treatment citations remain incompletely checked.

### [Segmental spinal resection](https://pubmed.ncbi.nlm.nih.gov/40190554/) · [PMC11969337](https://pmc.ncbi.nlm.nih.gov/articles/PMC11969337/)

Atypical myxoid cartilage and well differentiated chondrosarcoma leave subtype uncertain. Retain earlier spinal audit of operative location, neurological status, follow-up and en bloc citation. Partial. Histotype, original comparative surgical evidence and imaging generalizations unresolved.

### [Mediastinal classification](https://pubmed.ncbi.nlm.nih.gov/35118292/) · [PMC8794459](https://pmc.ncbi.nlm.nih.gov/articles/PMC8794459/)

The review separates historical names from current diagnoses. An ERG count can be verified directly. The proposed site criteria alone do not establish a molecular subtype. Full AI pass on EMC content.

### [Conventional pediatric vulvar case](https://pubmed.ncbi.nlm.nih.gov/38237415/) · [PMC10828804](https://pmc.ncbi.nlm.nih.gov/articles/PMC10828804/)

The child is classified as conventional. Secondary statements about myxoid disease include an important qualification on differentiation. Partial. Depth distribution, original subtype ranking and ages in prior vulvar series need verification.

### [Cervicothoracic dumbbell tumor](https://pubmed.ncbi.nlm.nih.gov/38437684/) · [PMC10916849](https://pmc.ncbi.nlm.nih.gov/articles/PMC10916849/)

Earlier work checked the extradural description against Rao. The separate dumbbell classification and molecular basis require caution. Partial. Ricci case text unavailable. Check possible overlap with the earlier posterior mediastinal report.

### [Mesenchymal review and trial strata](https://pubmed.ncbi.nlm.nih.gov/37760551/) · [PMC10527018](https://pmc.ncbi.nlm.nih.gov/articles/PMC10527018/)

Early EMC denotes extraskeletal mesenchymal disease. EMCS later denotes myxoid disease. Keep prior checks on ref 55 and the lower confidence limit. The registry names a different companion histology. Full AI pass on EMC content.

### [Epigenetics review and H-EMC-SS](https://pubmed.ncbi.nlm.nih.gov/30519452/) · [PMC6248264](https://pmc.ncbi.nlm.nih.gov/articles/PMC6248264/)

Earlier checks cover introductory course and fusion spelling. Later model evidence remains in scope despite the stated focus on conventional tumors. Partial. Retrieve Bui full assay results and substrate or time contrasts before closing the model check.

### [High-grade review and pooled PFS](https://pubmed.ncbi.nlm.nih.gov/36674874/) · [PMC9862566](https://pmc.ncbi.nlm.nih.gov/articles/PMC9862566/)

Explicit scope exclusion coexists with a pooled estimate from a mixed trial. Earlier review checked the treated confidence limit. Here the controls and source population are checked separately. Full AI pass on EMC content.

### [Imaging and classification](https://pubmed.ncbi.nlm.nih.gov/36980590/) · [PMC10046282](https://pmc.ncbi.nlm.nih.gov/articles/PMC10046282/)

The right thigh illustration is distinct from conventional bone tumors. Ref 64 predates the edition cited in the text. Full AI pass on EMC content.

### [Molecular review and marker attribution](https://pubmed.ncbi.nlm.nih.gov/34069269/) · [PMC8155983](https://pmc.ncbi.nlm.nih.gov/articles/PMC8155983/)

The review says Endo observed NY-ESO-1 expression in EMC. The original total is zero positive among five tested. The common categories match. Compare the earlier exposure check on treatment interruption. Partial. Rare breakpoint sources, historical grade and survival strata and dose histories need follow-up.

### [Molecular and preclinical review](https://pubmed.ncbi.nlm.nih.gov/40004005/) · [PMC11855192](https://pmc.ncbi.nlm.nih.gov/articles/PMC11855192/)

Table 1 gives 50 percent five-year survival. Drilon reports 82 percent. The second cited paper is a fusion study. Withhold the table value without a defined population. Full AI pass on EMC content.

### [Registry grade and treatment groups](https://pubmed.ncbi.nlm.nih.gov/31765367/) · [PMC6894367](https://pmc.ncbi.nlm.nih.gov/articles/PMC6894367/)

SEER code 9231 combines possible diagnoses. Table 5 and Figure 4B disagree for combined treatment at five years. Retain prior additional checks on the distant recurrence citation. No EMC-specific benefit established. Partial. Subtype identity and exact survival outputs remain open. No verified EMC denominator.
## Verification and remaining work

Use [checks](checks.csv) for tests, [coverage](coverage.csv) for scope and [receipts](sources.json) for versions. Earlier focused checks retained separately include [ovarian discussion](../../2026-12-16-emc-landmarks/growth/checks.csv), [spinal cases](../../2026-12-16-emc-safety/spine/checks.csv), [introductory fusion names](../../2026-12-17-emc-transfer/leg/checks.csv) and [Jones treatment interruption](../../2026-12-16-emc-recurrence/exposure/checks.csv). These are previous readings of the same reports. Public PubMed relations and Crossref DOI update searches showed no correction to these thirteen in the snapshots. Indexing can lag. No attempt to infer patient identities, recalculate survival from censor marks or establish independent case counts.

Run `python -B check.py` here for the ledger, receipt and arithmetic tests. Supply a directory of receipt-keyed original files as the final argument for hash and source tests. Python standard library only. Image interpretation and article meaning require visual and textual review. Keep the original supplement files outside the repository.

Next verify the source rows and figure calibration independently. Seek public case clarifications, original assay results, cytogenetic reports and survival output for the open items. Preserve separate evidence streams and revisit the four new leads before synthesis.
