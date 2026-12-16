---
id: DOC-EMC-CABO-PRIOR-20261216
title: Which EMC treatment histories can the cabozantinib and fruquintinib studies establish?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Test whether the prolonged response with chest improvement followed earlier VEGF-targeting therapy.
scope: Cabozantinib, fruquintinib and selected mixed-sarcoma reports outside IMMUNOSARC.
audience: [external reviewers, maintainers]
---

# The long cabozantinib responder had no recorded prior VEGF-targeting therapy

**The top bar of [Supplementary Figure S1B](https://ndownloader.figshare.com/files/39935460) is red. In that panel red means no prior VEGF-targeting therapy.** The same published row label identifies the participant with extraskeletal myxoid chondrosarcoma (EMC) whose chest scans improved in [O’Sullivan Coyne et al., Figure 2C and Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC8776602/#fig2). **Panel A of the supplement uses red for the opposite group.** Use the key beside the patient bars.

## Check the linkage

1. [Figure 1A and C](https://pmc-oa-opendata.s3.amazonaws.com/PMC8776602.2/279fig1.jpg) show the only ongoing course at the cutoff. The first row is a confirmed partial response, labeled EMC in C. In [the published PDF, pp. 4–6](https://pmc-oa-opendata.s3.amazonaws.com/PMC8776602.2/PMC8776602.2.pdf#page=4), the same printed label is used in the lung window image caption and the clinical history. The response was reported after ten cycles, the image after 98 and continued participation after 99. The comparison shows improvement in chest disease without a separate lung response classification or pretreatment growth rate.
2. Compare the row labels in Figure 1A and [S1B in the archived supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC8776602.2/ccr-21-2480_supps1.pdf). We read all 54 in the same order. The two partial responders with alveolar soft part sarcoma are both coded as having prior VEGF exposure. The text says that both had already progressed on cediranib. This cross-check would fail if the panel A color key were used.
3. The [paired readings](pairs.csv) recover the published denominators and response percentages. We kept the six bars labeled as lacking scans separate. The article also reports prior immunotherapy in two of the six responders. Its descriptions of a responding participant with undifferentiated pleomorphic sarcoma and one with alveolar soft part sarcoma account for both. Prior immunotherapy for the EMC responder is therefore also unsupported.

| Previous VEGF-targeting therapy | Partial response | Stable | Progression | No scan | Total | Partial response fraction |
|---|---:|---:|---:|---:|---:|---:|
| Yes | 3 | 11 | 2 | 3 | 19 | 15.8% |
| No | 3 | 22 | 7 | 3 | 35 | 8.6% |

**A second statement cannot be linked automatically.** Three EMC cases were enrolled. The authors report that one EMC participant received a single tyrosine kinase inhibitor (TKI) as the only prior line of palliative treatment. They give neither the person's row nor the drug name there. The [protocol, sections 3 and 13.3](https://cdn.clinicaltrials.gov/large-docs/95/NCT01755195/Prot_SAP_002.pdf) allows previous VEGFR inhibitors. It does not say that every prior TKI must have targeted VEGFR. If the unnamed drug was VEGF-targeting and the classifications agree, this would be a **different EMC participant** from the responder. Figure 1C places only the responder among the 21 completing at least six cycles. Neither treatment failure on a specific TKI nor a subsequent response overcoming resistance can be claimed.

**Duration caveat.** The [registry](https://clinicaltrials.gov/study/NCT01755195?tab=results) gives approximately 86 months and three days from consent to leaving study in the response time frame. The article's 99 nominal 28-day cycles span 2,772 days, more than even 86 months of 31 days each plus three days. The interval from the end of cycle 10 to the end of cycle 99 would also exceed the printed maximum response duration of 78 months. These are different records and possible assessment windows. The protocol permits treatment interruptions and describes response duration from first meeting response criteria. Exact scan dates, censoring and the populations used for these durations are unresolved. Do not convert the cycles into an observed duration of response.

## Another documented sequence with an unknown earlier drug

[Yang et al., Table 1 footnote and Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC11456709/#os14163-tbl-0001) list EMC among nine other soft tissue sarcomas. All 124 people had received a TKI before fruquintinib-based treatment. This verifies prior TKI exposure beyond the [entry rule](https://clinicaltrials.gov/study/NCT06202599). The seven chondrosarcomas in Table 3 belong to a different group. Do not assign their outcomes to EMC. [Supplementary Table S2](https://pmc-oa-opendata.s3.amazonaws.com/PMC11456709.1/OS-16-2380-s001.docx) reports average durations for prior agents without a subtype key. We cannot name the prior TKI, infer a specific VEGF-targeted sequence or link lung outcomes.

- [Table 1, PDF p. 4](https://pmc-oa-opendata.s3.amazonaws.com/PMC11456709.1/PMC11456709.1.pdf#page=4) prints counts of 51, 54, 17 and 2 people with resistance to one through four TKIs. They total 124. The percentages are 34.7%, 40.3%, 9.7% and 1.6%. The counts divided by 124 give **41.1%, 43.5%, 13.7% and 1.6%**. The text and supplemental Table S3 support the combined count of 19 above two.
- Tables 1 and 4 classify 18 as receiving treatment alone and 106 in combination. Supplemental Tables S1 and S3 give 17 and 107. The records do not identify the discrepant person. These differences merit independent verification. Neither discrepancy establishes a treatment effect.

## Coverage and decision

The [previous Ohio State sequence](../../2026-12-15-emc-followup/switch/README.md) remains distinct. Reused checks include [REGOSARC](../../2026-12-15-emc-drug/regparent/README.md), [other regorafenib leads](../../2026-12-15-emc-drug/regcases/README.md), [first-line anlotinib](../../2026-12-15-emc-linkage/formats/README.md) and the [Liu plots](../../2026-12-13-emc-trials/retrospective/README.md). The [2026 ASCO abstract](https://doi.org/10.1200/jco.2026.44.16_suppl.11551) mentions stable disease in chondrosarcoma without specifying EMC. A [thyroid report](https://europepmc.org/articles/PMC4106376?pdf=render) includes the cabozantinib trial without a specific EMC history.

On 16 December three Europe PMC searches by trial number, disease aliases and drug combinations returned 10, 57 and 93 records. The [screen](screen.csv) covers 124 unique PMC records, 110 in XML and 14 as PDFs. Two non-PMC records were outside this text screen. Diagnosis and drug cues co-occurred in 39 papers and multiple drug cues in 23, using one paragraph, table row or PDF page. The broad cues include gene mentions and unrelated uses of EMC. This does not exclude reports with separated text, alternative labels or supplements. [Other source checks](sources.json) include both article versions, all three supplements in PMC and Figshare with identical paired hashes, protocol, registry records, OpenAlex, PubMed and Crossref. No linked correction surfaced in the checked PubMed or Crossref records. Some searches timed out and the registry history endpoint was unavailable.

[Plan](plan.txt). Run `python -B check.py` for counts or add a raw directory for source validation, search replay and all 54 bar pairs. The script compares adjacent columns of each image at three color thresholds. It uses row order verified visually by AI. Independent human confirmation of labels and order remains necessary. A table linking the initial TKI to diagnosis, VEGF exposure and response would settle the remaining ambiguity. Keep the cabozantinib observation in the same existing trial group.
