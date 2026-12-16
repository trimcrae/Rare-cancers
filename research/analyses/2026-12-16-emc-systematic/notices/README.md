---
id: DOC-EMC-SYSTEMATIC-CORRECTION-NOTICES-20261216
title: What do the linked EMC corrections actually change?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Distinguish changes to published results from corrections to other information.
scope: Six PubMed links plus one additional title match in the December 2026 search.
audience: [external reviewers, maintainers]
---

# What do the linked EMC corrections actually change?

A correction to a case involving multiple lung metastases **leaves two conflicting statements about consent**. The [original report](https://pmc.ncbi.nlm.nih.gov/articles/PMC10726336/) says written consent was obtained. The [notice](https://pmc.ncbi.nlm.nih.gov/articles/PMC10801126/) prints “No.” beneath the same heading. Both PDFs and both XML texts agree about the difference. See [original p. 690](https://pmc-oa-opendata.s3.amazonaws.com/PMC10726336.1/PMC10726336.1.pdf) and [notice p. 1233](https://pmc-oa-opendata.s3.amazonaws.com/PMC10801126.1/PMC10801126.1.pdf).

The notice presents additions, including funding and data availability, without saying which original statement, if any, it supersedes. A separate competing interests footnote also says “No.” The new field could reflect a publication form or a different question. **Actual consent is unknown from this comparison.** Make no allegation and do not reuse patient details to illustrate the discrepancy. The notice states no change to lung findings.

## Why a list of notices cannot measure clinical errors

We followed all six PubMed ErratumIn links in the search batches and checked a seventh parent identified by the [title search](../supplement/README.md). The following findings include negative controls and unresolved links. None establishes a numerical change in treatment response. Several correction texts remain missing.

|Parent and notice|Evidence and limits|
|---|---|
|[Cerebellar case](https://pubmed.ncbi.nlm.nih.gov/29381948/) and [erratum](https://pmc.ncbi.nlm.nih.gov/articles/PMC5815816/)|The notice specifies affiliation a and puts Zhang first. The original PMC XML and PubMed byline still put Qin first. Use the corrected attribution and link both records to one report.|
|[NR4A3 paper](https://pubmed.ncbi.nlm.nih.gov/31020999/) and [correction](https://pmc.ncbi.nlm.nih.gov/articles/PMC8451045/)|The methods linked to an earlier repository. The notice redirects readers to [PRJNA692081](https://www.ncbi.nlm.nih.gov/bioproject/692081). NCBI confirms an EMC raw-read project. Availability of the formerly mentioned processed files remains unverified.|
|[TCF12 case](https://pubmed.ncbi.nlm.nih.gov/11156374/), Cancer Research 61 p. 2339|The PubMed correction note and current third author agree on Meis-Kindblom JM. The full notice was unavailable, so this verifies only the name change.|
|[Pazopanib trial](https://pubmed.ncbi.nlm.nih.gov/31331701/) and [erratum](https://pubmed.ncbi.nlm.nih.gov/31579002/)|PubMed and Crossref identify the same parent. The generic notice title omits EMC. Prior [notice retrieval](../../2026-12-13-emc-pazopanib-stability/paper/README.md) found other corrections on the same page. The public records checked here add no wording. Keep its effect unresolved.|
|[Chondroid lipoma report](https://pubmed.ncbi.nlm.nih.gov/10524534/), American Journal of Surgical Pathology 24 p. 165|The abstract describes a different disease, mentioning myxoid chondrosarcoma as a mimic. The correction text remains missing. Preserve the search hit without adding an EMC case.|
|[Neck case](https://pubmed.ncbi.nlm.nih.gov/23230139/) and [correction](https://pmc.ncbi.nlm.nih.gov/articles/PMC3578238/)|The notice heading cites [one DOI](https://doi.org/10.1259/dmfr.20100355). Linked metadata give [another](https://doi.org/10.1259/dmfr/31808012). Crossref has matching titles and [PMC front matter](https://pmc.ncbi.nlm.nih.gov/api/oai/v1/mh/?verb=GetRecord&identifier=oai:pubmedcentral.nih.gov:5083120&metadataPrefix=pmc_fm) explicitly connects the two. Treat these as one parent. The correction body was unavailable. Its content cannot be inferred from the DOI difference.|

## Coverage and verification

The [plan](plan.txt) follows discovery of the title matches. We evaluated three complete notice bodies and one specific indexed author change. For the other three parents only the linkage and available metadata support these checks. Clinical eligibility still requires independent assessment, particularly for laboratory work and incidental diagnoses. This search can miss generic notices, unindexed changes and replacements. No rate or estimate of impact is supported.

The [nine checks](checks.csv) include separate fields on the same notice. The [source log](sources.json) lists public input URLs, hashes, dates and unavailable routes. Run `python -B check.py` here for offline verification. Run `python -B check.py ../raw` with both this packet's raw files and the sibling search/raw cache plus pdftotext to recheck original records, links and supporting text. These are automated checks. Human review is pending.

Prioritize the pazopanib notice and its corrected article side by side. Next recover the full neck and remaining journal notice texts, verify both versions of the consent field with a human reader and recheck for superseding notices before use.
