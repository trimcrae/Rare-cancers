---
id: DOC-EMC-LANDMARKS-KIT-20261216
title: What the KIT and PGR case reports show about treatment response
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Verify treatment, genomic evidence, reporting discrepancies and downstream use in two molecularly characterized reports.
scope: Two primary reports with clinical and molecular components plus selected passages in linked papers.
audience: [external reviewers, maintainers]
---

# Two different kinds of evidence for treatment benefit

[Wilbur and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC9489176/) show a lung nodule becoming less conspicuous after tamoxifen began. [Urbini and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC6073125/) describe a prolonged response on sunitinib without naming a responding site. **Neither observation establishes a treatment effect for patients carrying that genetic change.** These are different patients with different findings.

The [earlier lung timeline](../../2026-12-14-emc-lung-growth/series/README.md) and [KIT treatment comparison](../../2026-12-15-emc-profiling/kit/README.md) already separated the clinical outcomes. This audit additionally checks the figures against the text, reconstructs the expression estimate, tests reference identifiers, and tracks what other papers say about these reports.

## Corrections a reader can use

| Original claim and location | Best supported reading | Remaining uncertainty and consequence |
|---|---|---|
| Wilbur, last case paragraph points to Figure 1E for decrease | [Figure 1E is baseline and F is four months later](https://pmc-oa-opendata.s3.amazonaws.com/PMC9489176.1/PMC9489176.1.pdf#page=2). Compare both. | No paired measurements or lung biopsy reported. A single selected slice cannot establish whole-patient response. |
| Wilbur, same paragraph points to Figure 2B and Table 1 for outlier expression of ESR1, PGR and GREB1 | [Figure 2B](https://pmc-oa-opendata.s3.amazonaws.com/PMC9489176.1/PMC9489176.1.pdf#page=3) shows copy number. Panel C and [Table 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC9489176.1/PMC9489176.1.pdf#page=4) display ESR1, PGR and **NR4A3**. | GREB1 might also be high. It is mentioned in the text without a corresponding plot or table value. Do not infer an inactive estrogen pathway. |
| Wilbur, Figure 2B pairs −4 on the log base two scale with 0.625 | The corresponding coverage ratio is **0.0625**, one sixteenth. All four other tick pairs agree. | A tenfold label difference at the low end. No demonstrated change to the reported gains or treatment decision. |
| [Wang, Discussion, ref 20](https://pmc.ncbi.nlm.nih.gov/articles/PMC9052449/) describes no immunohistochemistry in the earlier KIT case | [Urbini, Figure 2D](https://pmc-oa-opendata.s3.amazonaws.com/PMC6073125.1/ijms-19-01855-g002.jpg), Results and §3.5 document positive KIT staining. | If the intended claim concerned testing everyone, coverage of all 20 is unclear. Preserve the positive individual observation. Staining alone does not establish drug sensitivity. |
| [Intracranial case discussion, ref 38](https://pmc.ncbi.nlm.nih.gov/articles/PMC12750061/) cites Wilbur about MRI appearance, approximately 10% minimal enhancement and ependymoma | Wilbur presents pelvic imaging of one person. No supporting frequency or ependymoma discussion appears. | Verify these claims elsewhere before using. Group the three references to this source together. They do not repeat the tamoxifen conclusion. |

[Jennings, Background and Investigations](https://pmc.ncbi.nlm.nih.gov/articles/PMC8395296/) use both NRA3 and the correct [NR4A3](https://www.ncbi.nlm.nih.gov/gene/8013). The background correctly separates the other exon 11 deletion from the case's missense change. Two book references also need edition checks. Urbini ref 1 combines the [2002](https://publications.iarc.who.int/Book-And-Report-Series/Who-Classification-Of-Tumours/Pathology-And-Genetics-Of-Tumours-Of-Soft-Tissue-And-Bone-2002) editors with 2013. Wilbur ref 2 gives edition 2 for [2013 volume 5, fourth edition](https://publications.iarc.who.int/Book-And-Report-Series/Who-Classification-Of-Tumours/WHO-Classification-Of-Tumours-Of-Soft-Tissue-And-Bone-2013). The cited chapter text remains unverified.

## The lung finding and the diagnostic question

Figure 1A adds pelvic radiation in November 2016, the same month as tamoxifen. Two local excisions preceded treatment. The first had clear margins, the second a positive margin and tumor rupture. Wound complications delayed treatment. Hormonal changes after pregnancy add uncertainty. Pelvic treatment complicates local attribution and there is no evidence that it targeted the lungs.

- January 2017 improvement could be **32–91 days** after a November start. The four-month image can be a later scan. No date contradiction is established.
- Nodules up to 7 mm were considered metastatic clinically. They fall below the usual 10 mm minimum for nonnodal CT targets in [RECIST 1.1, §3.1.1](https://recist.eortc.org/wp-content/uploads/sites/4/2015/03/RECISTGuidelines.pdf). This does not preclude real improvement.
- Figure 1A reports no evidence of disease in November 2017 and May 2021. The last illustrated month is 54 months after start. January 2022 submission is late enough for the narrative of over five years without progression. Retain the longer duration as reported.

Negative EWSR1 testing is compatible with the reported PGR partner. [Chiang et al., Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC6520111/) found the same gene pair in four uterine tumors, one by sequencing with three additional pairs by in situ testing. A [later vulval leiomyosarcoma](https://pubmed.ncbi.nlm.nih.gov/40072944/) also had an exon 2 to exon 2 junction but positive desmin and WT1, both reported negative in Wilbur. Keep the authors' diagnosis and flag the differential for expert review. The fusion alone cannot distinguish those entities.

Figure 2A labels the putative product 942. If the picture means 597 residues plus the entire 626-residue partner, those alone total 1,223. [PGR](https://www.uniprot.org/uniprotkb/P06401/entry) and [NR4A3](https://www.uniprot.org/uniprotkb/Q92570/entry) canonical lengths match the individual labels. [NM_000926.4](https://www.ncbi.nlm.nih.gov/nuccore/NM_000926.4) has 596 full coding triplets through exon 2 plus one base. [NM_006981.4](https://www.ncbi.nlm.nih.gov/nuccore/NM_006981.4) has 176 untranslated bases from the start of exon 2 to the coding region. The case lacks transcript identifiers and an independently verifiable translation. Treat the diagram as unresolved. Neither simple addition nor the reported RNA junction establishes the protein length.

## What checks out in the KIT report

[Supplementary Tables S1 and S2](https://pmc-oa-opendata.s3.amazonaws.com/PMC6073125.1/ijms-19-01855-s001.pdf) identify 20 cases with NR4A3 fusion. There were 16 males and four females aged 35–77 at primary diagnosis, median 55.5 years. Nine primary tumors were in the thigh, six in the leg, three in the groin and one each in the thoracic wall and lumbar region. Distant relapse affected 11 of 18 with known status, including nine involving lung. Two histories are unknown. The KIT case lists abdomen. No response site follows from that history.

One of five selected tumors had the deletion. No further case appeared among 15 additional specimens tested at selected exons. Under a hypothetical common binomial probability, 1/20 gives a 95% exact interval of **0.13%–24.87%**. Selection and different assay coverage limit generalization. [ClinVar 409725](https://www.ncbi.nlm.nih.gov/clinvar/variation/409725/) supports the deletion name. The alternative numbering in [ref 17](https://pubmed.ncbi.nlm.nih.gov/27687311/) gives the same sequence after deletion on [NM_000222.3](https://www.ncbi.nlm.nih.gov/nuccore/NM_000222.3). No discrepancy survives that test.

Figure 2E supports approximately 9.8 times higher KIT expression. The graph uses a logarithmic scale. Taking the arithmetic mean **after** converting the four comparison points back to counts per million gives a ratio near **9.87**. In the archived JPEG the six-unit vertical span runs from about pixel 362 to 497. Centers are about 386 versus 450, 456, 463 and 479 from the top. Allowing two pixels each way per center and for the total calibration span gives 8.46–11.57. This sensitivity range reflects chart reading only. No raw counts were recovered.

The patient never received imatinib. The [ten-person sunitinib series](https://pubmed.ncbi.nlm.nih.gov/24703573/) gives no secure case crosswalk here. Avoid adding an extra responder. Jennings reports three years of stable disease on imatinib with a different variant. The later [58-case series](https://pubmed.ncbi.nlm.nih.gov/36948401/) reports another variant in two of 48 tested. Keep these denominators separate.

## Review boundary and replay

The [coverage ledger](coverage.csv) addresses every section and display of both main reports in their PMC versions. [Checks](checks.csv) include agreements and open questions. Only selected downstream passages were audited. [Reference and citation comparisons](passages.csv) separate accessible text from metadata and version leads. No linked public correction for either main article appeared in PubMed or Crossref. A [notice](https://pubmed.ncbi.nlm.nih.gov/31579002/) belongs to the [pazopanib trial](https://pubmed.ncbi.nlm.nih.gov/31331701/) cited by Wilbur. Its scope could not be confirmed from metadata. [NCT02066285](https://clinicaltrials.gov/study/NCT02066285) spans two diseases. The published 26 starters, 23 in the modified analysis and 22 assessable for response remain distinct. See the [prior appendix comparison](../../2026-12-16-emc-sequence/pazosequence/README.md) and [median reconstruction](../../2026-12-13-emc-pazopanib-stability/overall/README.md). The appendix could not be fetched again here.

Run `python -B check.py` from this directory. With archived files named by [receipt](sources.json) key, `python -B check.py /path/to/raw` additionally checks hashes and public text, metadata, RefSeq annotations, table rows and PDF labels using Poppler pdftotext. Failed requests, including the journal page for Wilbur, are logged. Some transcript lookups succeeded in a later batch. Source access and arithmetic checks are AI-assisted. Independent human review remains pending.

**Next** compare the original slides and fusion annotation if released, check the journal version for additional supporting expression evidence, and obtain the Wang preprint to determine whether the immunostaining statement predates the final article. Before synthesis, have a human independently inspect the Wilbur imaging and scale, and the Urbini stain against Wang's paragraph.
