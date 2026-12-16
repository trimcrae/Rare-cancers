---
id: DOC-EMC-LANDMARKS-ARRAYS-20261216
title: Can the 2005 EMC expression data be reanalyzed?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Verify access to the original array results and check what later papers inferred about treatment.
scope: Nishida review, Subramanian expression profiles and selected linked claims in Chaiboonchoe and Drilon.
audience: [external reviewers, maintainers]
---

# Ten EMC expression profiles are public

**An older study can be reexamined.** [Chaiboonchoe et al., Methods p. 9](https://pmc-oa-opendata.s3.amazonaws.com/PMC13374579.1/PMC13374579.1.pdf#page=9) say that the early arrays from Sjögren and Subramanian “are unavailable for reanalysis.” The statement needs narrowing for **Subramanian**. [GSE4303](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE4303) has been public since March 15, 2006 according to its record. PubMed links [the 2005 paper](https://pubmed.ncbi.nlm.nih.gov/15920699/) to this series and GEO links back. The paper title, profile counts and abstract match. We read all 36 deposited sample tables.

A suitable replacement would say that expression measurements from Subramanian are available across seven array platforms. Whether they can test this specific prognostic model remains uncertain. The deposit alone does not establish coverage of the three genes, comparability of measurements, matched survival records or independence from other cohorts. This comparison leaves the Sjögren dataset open. It makes no claim about access during a particular search or about the authors' reasons. It changes no survival estimate in the [earlier analysis](../../2026-12-16-emc-systematic/biomarkers/README.md).

## What can be recovered

The [family SOFT file](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE4nnn/GSE4303/soft/GSE4303_family.soft.gz) contains the measurements even if the individual [matrix files](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE4nnn/GSE4303/matrix/) fail. The repository previously used the ten profiles on GPL3290 in its fusion-output work. This check connects the article's availability claim to the files and tests the complete deposit.

- **Counts.** The [profile ledger](profiles.csv) groups samples by title. Ten have a myxoid chondrosarcoma label. The series and linked publication supply the extraskeletal designation. Patient identity, diagnostic confirmation and uniqueness remain open. The other titles give eight DFSP, five GIST, five SS, four MFH and four LEIO. The article separately reports high NMB expression in 17 of 22 EMCs in tissue arrays containing 1,164 specimens overall. That 77.3% proportion gives no specificity estimate.
- **Observed values.** Every sample had unique spot IDs matching its platform. Across all tables 206,134 of 1,556,736 rows lacked a numeric VALUE. Of the ten target profiles' 430,080 entries, 332,779 contained finite log base two ratios of channel two to channel one. Of 43,008 platform spots, 42,856 had a value in at least one target profile and 18,203 in all ten. Spots include controls. Missing values cannot stand for absent expression. Six other platform matrices matched the family values for all 20 samples outside GPL3290. The separate GPL3290 matrix returned HTTP 503.
- **Design.** All ten target profiles share [GPL3290](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL3290) with three DFSP and three GIST profiles. Even here the first channel label differs between the EMC group (CRH) and GIST group (UHR). Channel labels alone cannot establish reference compatibility. The GEO all-pairs description may concern computation. The deposited channels support 36 arrays. There is no direct hybridization for each of 630 possible tumor pairs.
- **Overlap.** Matching accessions in both directions gave four links to [GSE3443](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE3443), eleven to [GSE3930](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE3930), five to [GSE4001](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE4001) and sixteen to [GSE4305](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE4305). Those 36 links represent **24 of the 26 comparison profiles**. None of the ten target accessions recur there. Check overlaps before claiming independent controls.

## A drug direction changes in the citation chain

[Drilon et al., Discussion, paragraph beginning “Gene profiling studies”](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/) add examples of small molecule PPARG inhibitors. Their reference 36 mentions inhibitors in the abstract. Reference 37 [explicitly tests selected thiazolidinedione derivatives as agonists](https://pubmed.ncbi.nlm.nih.gov/12729668/). Those examples activate the receptor. Inhibiting growth of cells would be a different effect. Verify the wording against the final journal version and keep the other chemical example unresolved. This is one candidate discrepancy about the cited examples. Whether either direction benefits patients remains unknown.

Among [68 retrieved files](drilon.csv) from 75 PubMed links to Drilon, a case-insensitive search for thiazolidin, arylmandelic or pioglitazone identified [Davis et al., Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC5400622/). They correctly describe pioglitazone as an agonist. One person taking it for diabetes had stable metastatic EMC for 13 months before progression. The authors explicitly leave its contribution unknown. Their Drilon citation elsewhere gives no evidence of repeating the drug claim. Different spellings, images and unretrieved papers could escape this screen.

## Where the review holds up

The starting point was [rank 119 in the combination screen](../../2026-12-16-emc-combination/screen/decisions.csv). [Nishida et al., section 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC2517661/) correctly reproduce ten tumors, the nominal array size, 86 genes and the reported 0.25% statistic. Keep the primary abstract's qualifier that expression was high in **most** EMCs. [An independent report, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4429309/) lists PPARG among 20 overlapping genes. It cannot settle whether both highlighted genes were in the 86. The 0.25% statistic provides no patient-level misdiagnosis rate.

The review switches to conventional tumors. [Reference 36, Table 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC2375347.1/86-6600241t1.jpg) gives 13, five and one positive specimens across grades. Thus 67.9% means **19 of 28 specimens** reaching the 10% threshold. Pooled cell counts are unavailable. [Reference 36, Figure 5](https://pmc-oa-opendata.s3.amazonaws.com/PMC2375347.1/PMC2375347.1.pdf#page=5) prints an inverse square on the volume unit. Its electron microscopy methods and review Figure 1 agree on the ordinary concentration unit. Both observations concern non-EMC context. [OUMS-27](https://www.cellosaurus.org/CVCL_3090) is a central chondrosarcoma line. The [phase I abstract](https://pubmed.ncbi.nlm.nih.gov/15939925/) supports 336 days of stability in chondrosarcoma without identifying an EMC subtype.

## Scope and replay

[Checks](checks.csv) and [coverage](coverage.csv) separate the full review reading from partial primary and linked report checks. [Selected passages](passages.csv) follow 31 PubMed links to Subramanian and eleven to Nishida. The availability paper had no returned citing links. Crossref update filters and PubMed showed no linked erratum for the four reports checked. This cannot exclude later notices. The [receipt](sources.json) includes failed retrievals. Wiley access failed and OpenAlex listed no open primary copy. Europe PMC indicated no supplement but the publisher inventory remains unverified.

Run `python -B check.py` here for internal checks. Supply the directory of files saved under receipt keys as the first argument for hash, source and measurement replay. The source table image was transcribed by AI. Human review is pending. Next obtain the original signature and probe annotations, check the cross-platform processing and establish whether linked clinical follow-up exists before considering any prognosis analysis.
