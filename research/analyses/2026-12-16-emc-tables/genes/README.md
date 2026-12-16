---
id: DOC-EMC-TABLE-GENES-20261216
title: Which gene does CHN identify in the sarcoma tables?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Distinguish gene aliases from measured targets in papers mentioning extraskeletal myxoid chondrosarcoma.
scope: Nine table-screen reports, targeted citation checks and a probe-level verification.
audience: [maintainers, external reviewers]
---

# Which gene does CHN identify?

**Keep the CHN1–MEG3 correlation attached to CHN1.** The published array probe maps to a different gene from the chromosome 9 receptor in the classic extraskeletal myxoid chondrosarcoma (EMC) translocation. Relabeling the coefficient as an NR4A3 measurement would create a second error. The study describes coexpression in noncancerous tissues and supplies no evidence of that relationship in EMC tumors.

This AI follow-up began after the table screen exposed several suspect names. It checks selected statements, without adjudicating whole reports, estimating prevalence or inferring a common origin for similar mistakes. The [plan](plan.txt) fixes the question. The [check ledger](checks.csv) distinguishes a direct conflict with a cited source from unclear provenance, conditional interpretations and results that agree. Row numbers count all XML table rows from one, including headings.

## A genuine ambiguity in historical names

The HGNC records retrieved on 16 December 2026 give **CHN** as a previous symbol of CHN1 (HGNC:1943, chimerin 1, 2q31.1) and an alias of NR4A3 (HGNC:7982, nuclear receptor, 9q31.1). The names therefore require locus and protein context. Earlier cytogenetic bands differ in resolution. The decisive distinction here is chromosome 2 versus 9. The official records and dates of retrieval are in [sources.json](sources.json).

* Bridge (rank 67, 10.1007/s00776-007-1215-1), Table 3 rows 23–26 and notes c–d, explicitly links CHN, NOR-1 and TEC to NR4A3. Brody (PMID 9060841) describes the chromosome 9 receptor as CHN or TEC. Six of eight EMCs tested positive for EWS/CHN and two lacked the fusion. Labelle (10.1093/hmg/4.12.2219) reports EWS/TEC in six of eight. Do not pool these series. Panagopoulos (10.1002/gcc.10127) reports 15 EWS/CHN and three RBP56/CHN transcripts among 18 tumors. The test here is partner identity, independent of cohort overlap.
* Neilsen (10.1155/2011/746939), found through a separate search, supplies the sharpest contradiction. Table 4 rows 18–19 split a disease label across two rows. Both PDF and XML attach EWS-CHN1 to t(9;22) and reference 91. Clark (PMID 8570200), the cited primary abstract, describes a **chromosome 9 receptor CHN**. It calls the index tumor skeletal, so this comparison establishes gene identity only. Reference 92 (10.1111/j.1365-2303.1991.tb00497.x) describes another tumor with both t(9;22) and t(2;11). That second rearrangement warrants attention given CHN1's location, but the abstract reports cytogenetics without a CHN1 fusion assignment. It cannot repair reference 91.
* Subbiah (rank 78, PMID 22742646), Table 1 rows 13 and 17, separately lists EWSR1-CHN1 and EWSR1-NR4A3. Its author manuscript supplies no molecular case supporting a second partner here. The cited Ordóñez review (10.1158/0008-5472.CAN-08-4041) was available at abstract level only. A distinct sequence-level result, historical convention or changed journal version could resolve this entry. Do not infer a second fusion from the two rows.

## What the correlation workbook actually contains

Cogill and Wang (rank 84, 10.4137/CIN.S14070), Table 1 row 12, explicitly place a neuronal GTPase regulator beside EMC. The PDF agrees. The supplement resolves a key alternative explanation. CHN1 is present in S1 Sheet1 A86 and C159, with module 5 in D159. S2 Sheet1 ARG2:ARJ4 identifies probe 212624_s_at and MEG3 probe 235077_at. GEO GPL570 annotation of 9 August 2016 maps these to CHN1 (1123) and MEG3 (55384). The platform also has three NR4A3 probes (207978_s_at, 209959_at and 216979_at). None is a cancer-gene probe in S2. These are annotations, without revalidation of probe specificity.

The S2 Pearson coefficient 0.8107926924591591 rounds to the printed 0.81079. The Discussion describes CHN1 as highest. Ranking each cancer-gene label by its largest absolute correlation across all 1,489 probe blocks and ten reported values per block puts **PTPRC first and CHN1 ninth**. Counting only the cancer-gene labels assigned to the brain-associated module 5 in S1 puts CHN1 first. The surrounding discussion of brain expression makes this a plausible interpretation, although the sentence gives no restriction. Retain the coefficient and qualify the ranking.

The methods give 472 core genes. The supplement has 474 distinct literal labels in S1 column A and 475 in S2. S1 alone has SEPT5, SEPT6 and SEPT9. S2 alone has IGHA1, KMT2B, SEC31A and TOPORS. The overlap gives the same ten leading labels. This comparison does not reconcile gene versions, aliases or different eligibility filters. The ten maxima in [peaks.csv](peaks.csv) agree with Table 1 at five decimals. No expression matrix was reprocessed.

## Other partner names

* Sjögren (PMID 11156374) identifies TCF12 with TEC on t(9;15). PubMed links a correction concerning an author name, without identifying a molecular change. Hisaoka (10.1002/gcc.20044) reports TFG/NOR1. Benini (10.1016/j.jmoldx.2013.12.002) assigns TFG and NR4A3 to chromosomes 3 and 9 and finds TCF12 once, with no positive TFG transcript among 34 evaluable samples. Paioli (10.1245/s10434-020-08737-7) reports one of each. HGNC places TCF12 at 15q21.3 and TFG at 3q12.2.
* Anderson (rank 85, 10.1038/pr.2012.54) lists TCFI2 and assigns TFG to t(9;22) in Table 1. A complex rearrangement could involve more chromosomes, but that row presents a simple pair. The final typeset version remains unchecked. Parham (rank 91, 10.4137/ACI.S32730) uses TKF12 and TGF, Recine (rank 97, 10.2147/OTT.S127955) uses TFC12, and Lester (rank 117, 10.1016/B978-0-323-06516-0.10007-4) uses TGF. The archived PDFs preserve those spellings. Recine's reference 54 (10.1016/s0046-8177(99)90045-x) describes comparative genomic hybridization in chondrosarcoma. Its abstract cannot establish the fusion label or the EMC incidence. Ngo (10.1002/gcc.23090) uses TGF in abstract background, separate from the LSM14A case. Similar wording alone cannot establish a citation path.
* Schaefer (rank 131, 10.1200/EDBK_280729) and Trubicka (rank 141, 10.3390/cells11071238) each show TCF12 and TFG with the expected chromosomes. HGNC:11547 gives TAF2N as a prior symbol and RBP56 as an alias of TAF15. Attwooll (10.1038/sj.onc.1203156) and Hisaoka support this interpretation. Multiple labels are compatible with one locus. No claim about identical transcripts follows.

## Coverage and remaining questions

On 16 December 2026 the targeted search used the parent publication cutoff of 15 December, plus later notice checks. The manifest records exact query URLs, date, hash or route failure. PMC XML version 1 was read for all nine assigned articles. Six of these and the additional Neilsen report had PDF text layers checked with `pdftotext -layout`. Ranks 78, 85 and 131 remain author-manuscript readings. PMC and Europe PMC PDF requests returned absent objects, interstitial pages or failed requests. The PDF comparisons test text-layer agreement and cannot exclude every typesetting issue.

* Europe PMC searches for EWS-CHN1 or EWSR1-CHN1 returned Neilsen and Subbiah. Of eight CHN1 plus chondrosarcoma hits, the two fusion tables and Cogill warrant review here. The remaining records include separate disease/gene lists (PMC4342183, PMC10203365), unrelated neurodegeneration text (PMC11678588), an ARHGAP10 abstract (PMID 15375573), and a poster collection still unavailable (PMC10722577). That collection remains pending. PubMed did not recognize the two exact fusion phrases in the expanded query. Its negative search cannot exclude separate CHN1 evidence.
* We read PubMed summaries for all results of the historical 1994–1996 CHN/TEC/NOR1 query and the targeted TFG/TCF12 variant query. Records are keyed by PMID in the manifest. Abstracts can verify the names authors used, with individual specimen review pending. The separate broad Europe PMC query returned 143 results. It supplied leads and remains an incomplete screen. Citation tracing, including later uses of these tables and the origin of CHN1 in the gene census, remains open. Cogill cites Futreal (10.1038/nrc1299). Its archived text describes the census and refers to a separate list. We lack the exact historical release used by Cogill. These checks cannot establish who first attached the disease label to CHN1.
* The PubMed records, XML related-article fields and available Crossref relations showed no linked correction to these table entries. The additional PubMed title search returned unrelated notices (PMIDs 38259711 and 29390404). The broader Europe PMC correction query failed. These searches cannot exclude a later version or unlinked notice.

**Decision.** Keep a source-linked annotation warning in the systematic audit. Shelve a separate paper on these examples. Establishing a consequential propagated gene substitution would require historical release and citation tracing, original diagnostic or assay evidence and complete public coverage. Human verification remains pending. These results supply no clinical outcome inference.

## Reproduce the checks

From this directory run `python -B check.py` for the ledger, alias distinctions and ten rounded maxima. With the retained raw directory run `python -B check.py ../raw`. The second mode verifies archive hashes and re-extracts the relevant XML rows, HGNC records, linked notices, both spreadsheets inside the supplement ZIP and GPL570 mappings. It scans all reported S2 coefficients and checks the module and common-list alternatives. The raw files are outside Git. To reconstruct them, save each hashed response under its manifest key and compare SHA-256 before use. Dynamic metadata may change. Narrative judgments and PDF comparisons were manual AI checks.
