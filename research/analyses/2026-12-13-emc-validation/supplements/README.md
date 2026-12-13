---
id: DOC-EMC-RECHECK-TRIAL-SUPPLEMENTS
title: Recovered supplements and their limits for EMC response
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Determine whether previously unavailable supplements assign individual response categories.
scope: Four systemic trials and a secondary check of the hyperthermia access gap.
audience: [external reviewers, maintainers]
---

# Six recovered files leave the clinical assignments unchanged

**Three trials yielded supplementary files. None establishes a new best response for an EMC participant.** The most informative finding concerns an apparent discrepancy in a fourth trial. A later protocol distinguishes the first 20 patients from subsequent expansion cohorts.

The [earlier assessment](../../2026-12-13-emc-trials/README.md) supplied the clinical cases and candidate files. This follow-up checked whether an explicit diagnosis and result, or an exhaustive breakdown, could resolve each case. A measurement of target lesions, trial eligibility or a pooled response rate cannot supply the missing link. Sources were checked on 13 December 2026.

## Recovered publication materials

| Report | Evidence checked | Consequence |
| --- | --- | --- |
| [Dickson, alisertib](https://pmc.ncbi.nlm.nih.gov/articles/PMC5035789/) | [Publisher appendix](https://ars.els-cdn.com/content/image/1-s2.0-S0923753419359101-mmc1.docx) lists participating institutions and support. | Unsuitable for assigning a response. Both confirmed partial responses in the main paper involved angiosarcoma. |
| [D’Angelo, Alliance A091401](https://pmc.ncbi.nlm.nih.gov/articles/PMC6126546/) | [Original appendix](https://ars.els-cdn.com/content/image/1-s2.0-S1470204518300068-mmc1.pdf), printed page 6, gives two confirmed responders with nivolumab and six with nivolumab plus ipilimumab. None is identified as EMC. The unconfirmed single-agent responder labeled “Other/recurrent sarcoma” first responded at 51.1 weeks. The article calls the late case sarcoma of unspecified type. The plots on printed pages 7 and 8 lack a diagnosis key. | Evaluated. The [posted protocol, section 13.3](https://cdn.clinicaltrials.gov/large-docs/97/NCT02500797/Prot_SAP_000.pdf#page=80) limits the primary analysis to eligible participants who began treatment. Neither the cancellation nor the ineligibility has an identified subtype. One EMC enrollment per arm cannot prove assessment. |
| [Trastuzumab deruxtecan](https://pmc.ncbi.nlm.nih.gov/articles/PMC8292921/) | All four [AACR deposits](https://api.figshare.com/v2/articles?resource_doi=10.1158/2159-8290.CD-19-1014) were evaluated. [Table 1](https://ndownloader.figshare.com/files/39998321) lists 19 mutation-positive tumors, two breast, six colorectal and 11 non-small-cell lung. [Table 2](https://ndownloader.figshare.com/files/39998318) summarizes toxicity, [Table 3](https://ndownloader.figshare.com/files/39998315) eligibility and [Appendix A](https://ndownloader.figshare.com/files/39998324) lung toxicity monitoring. | No individual EMC outcome in these files. Absence from the mutation table cannot establish the participant’s mutation status. |

Table 3 allows entry through documented HER2 expression or a mutation. It cannot identify which local test qualified this particular case or resolve whether the local and central specimens were the same. The [posted trastuzumab deruxtecan protocol, pages 119–120](https://cdn.clinicaltrials.gov/large-docs/00/NCT02564900/Prot_SAP_000.pdf#page=119) uses a six-week minimum from baseline with a one-week allowance for stable disease as best response. It also requires consideration of new lesions and disease outside the measured targets. The [plotted target measurements](../../2026-12-13-emc-trials/baskets/README.md) do not determine that full assessment. Later protocol versions clarify rules but cannot certify individual decisions at a prior cutoff.

## Kelly’s different denominators

[Kelly and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC6990941/) reported T-VEC plus pembrolizumab in 20 people. The [July 2024 protocol, PDF page 16](https://cdn.clinicaltrials.gov/large-docs/78/NCT03069378/Prot_SAP_000.pdf#page=16) explicitly distinguishes those first 20 from planned expansion. It recaps seven responses overall (35%) and six at 24 weeks (30%). Its five responding histologies do not include EMC. Thus the first report still supports only stable or progressive disease for its EMC case under conventional imaging criteria.

The [registry](https://clinicaltrials.gov/study/NCT03069378?tab=results) reports a 24-week outcome for 41 participants, with 13 objective responses, 13 stable cases, 14 progressions and one unevaluable case. No histology key links those results to the original EMC case. The [pooled study](https://pmc.ncbi.nlm.nih.gov/articles/PMC13283910/) and [Supplementary Table 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC13283910.1/CAM4-15-e72066-s001.docx) identify a 20-person contribution from the same trial with 35% response. Avoid counting the pooled analysis as an independent EMC observation. [Another PubMed hit](https://pmc.ncbi.nlm.nih.gov/articles/PMC9953754/) mentions the trial as an example.

## Remaining access limits and reproduction

Kelly’s exact journal supplements remain unavailable. The deposited protocol is a later document. It cannot stand in for the original supplement or resolve the nonresponder images. The later [hyperthermia report](https://pmc.ncbi.nlm.nih.gov/articles/PMC5885262/) also remains without verified supplements. Publisher access restrictions and archive errors leave their contents unknown. The public trial records reviewed did not supply the missing individual assessments.

[Retrieval receipts](sources.json) include the original publisher identifiers, Figshare metadata, protocol versions, supplementary searches and unsuccessful routes. The additional terms in PMC were the two candidate Kelly filenames and the combination of talimogene, myxoid chondrosarcoma and pembrolizumab. Search hits served to trace linked reports only. Publisher filenames inferred from article metadata are identified separately where access failed.

Run `python3 check.py` to verify the arithmetic. With PyMuPDF, `python3 check.py FOLDER` additionally verifies the archived inputs named by receipt keys, selected passages, attached tables and registry counts. The scripts do not rerun interpretation of images. Original documents are linked, with no copies redistributed.
