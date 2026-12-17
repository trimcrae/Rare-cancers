---
id: DOC-EMC-ERIBULIN-EARLY-20261217
title: Interpreting a Japanese eribulin survey and linked treatment tables
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Verify the interim study, check the basis of later recommendations and prevent attribution of pooled outcomes to EMC.
scope: Complete AI review of the interim report, partial C-CAT review and two eligibility exclusions. Independent human verification pending.
audience: [external reviewers, maintainers]
---

# What the Japanese studies tell us about EMC

The [2019 interim survey](https://pmc.ncbi.nlm.nih.gov/articles/PMC6886464/) supports **one stable best response** in extraskeletal myxoid chondrosarcoma (EMC). It cannot establish that eribulin slowed that person's disease. A separate Japanese database study recorded **four EMC diagnoses**. The reports give no basis for adding them as new eribulin outcomes, inferring a response in the lungs or assuming the studies include entirely different people.

[Comparisons and proposed wording](checks.csv) · [Coverage and remaining work](coverage.csv) · [Citation use](passages.csv) · [Eligibility exclusions](exclusions.csv) · [Receipts](sources.json)

## Who appears in the treatment plot?

Kobayashi and colleagues report 97 imaged people with sarcomas outside the liposarcoma and leiomyosarcoma groups. [Figure 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC6886464.1/hyz096f01.jpg) shows 31 horizontal bars. The labels match all ten partial responses and 21 stable results in Table 2. The other 66 imaging assessments comprise 62 progressions and four unevaluable outcomes. **The plot shows a selected subset.** The EMC row shows continued treatment. The text listing subtypes with more than three cycles omits EMC, but elapsed weeks cannot establish completed cycles.

Across the 226 with imaging, objective response was 17/226, disease control was 95/226 and the study's narrower clinical benefit measure was 40/226. A similar distinction resolves the Introduction's nine synovial and 12 other sarcoma responses in an earlier trial. [EORTC results](https://clinicaltrials.gov/study/NCT00413192) show only one objective response in each group. The larger counts include stable disease.

The neighboring myxoid **liposarcoma** result concerns another cancer. Two partial responses plus two longer stable results among 11 give 36.4% clinical benefit as in Table 2. The prose gives 34.6%. The [later review](https://pmc.ncbi.nlm.nih.gov/articles/PMC9014307/) separately gives different denominators for two other subtypes. These are contextual findings in the linked literature.

## What can be checked about safety?

Table 3 reports four severe peripheral neuropathy reactions among 255 people, or 1.6%. The Discussion gives 1.8% for grade 3–4 neuropathy. A broader adverse event definition remains possible but no integer count over 255 rounds to 1.8%. Keep the table's specific count and population. An unrelated denominator issue also remains open. The [earlier comparison](../../2026-12-17-emc-registry/eribulin/README.md) found that 104 completions at 60.8% would require 171 people. The interim median duration includes possible ongoing treatment and cannot identify that subset.

The Discussion says previous trials had no reported occurrence of heart failure. The [earlier Japanese trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC5943671/) cited as reference 14 records a fatal cardiac failure in its safety section. The [trial results](https://clinicaltrials.gov/study/NCT01458249) also record one serious cardiac failure. **The investigators attributed the event to prior doxorubicin and judged it unrelated to eribulin.** Distinguish the event from its cause. This trial excluded chondrosarcoma and supplies no EMC safety estimate.

The Discussion also links a vaccine combination to [NCT02387125](https://clinicaltrials.gov/study/NCT02387125). [Reference 41, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC5941317/) and the public registration identify [NCT02609984](https://clinicaltrials.gov/study/NCT02609984) for CMB305 plus atezolizumab. Neither record establishes enrollment of a person with EMC.

## Can the later treatment summary be followed back to its numbers?

[Mochizuki and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC10859616/) cite the interim report as reference 16. Their [Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC10859616.1/CAS-115-575-s001.xlsx) lists four EMC diagnoses at A20:B20 among 1,761 patients after 23 exclusions. Figure 4 labels a cluster EWSR1::NR4A3. Supplementary Figure S3 combines rare histologies. The individual drug assignments, molecular diagnoses and outcomes of the four cannot be recovered from these summaries. No inference of overlap follows from sharing a country or drug.

Three new checks complement the [previous response-table analysis](../../2026-12-14-emc-nagoya/controls/README.md) and [reuse search](../../2026-12-14-emc-nagoya/reuse/README.md). All concern mixed sarcomas.

1. **Pazopanib and the pathway percentage.** Section 3.4 on page 582 gives 7% disease control for patients with mutations affecting the PI3K/Akt/mTOR pathway. [Table S2](https://pmc-oa-opendata.s3.amazonaws.com/PMC10859616.1/CAS-115-575-s003.xlsx), row 31, gives 3 with control and 28 without. That yields 3/31 or 9.7%. The comparator has 51/188. Although the abstract calls this a response rate, the attachment includes long stable disease. Their odds ratio of about 0.29 and two-sided Fisher result of 0.0423 support the reported association using the printed counts. Verify whether the text applied an additional restriction.
2. **Which profile was recommended?** [Table 4, page 585](https://pmc-oa-opendata.s3.amazonaws.com/PMC10859616.1/PMC10859616.1.pdf) marks pazopanib with an odds ratio of 2.1 under an MDM2-amplified profile. The abstract and section 3.4 associate that number with cluster 2, characterized by wild-type PIK3CA and PTEN. The MDM2 description elsewhere refers to cluster 6. Figure 4, page 584, and Figure S3 highlight CDK4 amplification in that cluster. Both amplifications can coexist. Another analysis could have produced the same odds ratio. Withhold a profile-specific conclusion until the underlying counts and mapping are available.
3. **How long is long stability?** Methods, table notes and limitation 4 use treatment duration of at least 180 days. The [public analysis code](https://github.com/MANO-B/C-CAT_Soft_Tissue_Sarcoma/blob/9e5488ab06fdf68f6e32f22f13223b1df85e10d3/ccat_survival_20230828.Rmd) sets 180 at line 304 but uses a strict greater-than comparison at lines 5943 and 27816. Exactly 180 elapsed days separates the rules. The archived settings name docetaxel at line 163. They cannot establish which settings produced each publication table or whether any patient was affected. The study used drug duration as a proxy because actual duration of stability was unavailable.

All [40 pathway tests](pathways.csv) reproduce to the printed precision or within 0.005 by two-sided Fisher testing. Six have nominal P below 0.05. None of the 30 tests for the three later-line drugs meet a conservative 0.05/30 threshold. This sensitivity analysis is exploratory. These observational comparisons do not support selecting therapy for an individual.

## Verification and next step

Run `python -B check.py` here. Supply the directory of files named by receipt key to repeat the source checks using PyMuPDF and openpyxl. Raw publications, images and third-party files stay outside the repository. The replay checks hashes, arithmetic, registry and source tables, archived code conditions and supplementary spreadsheet cells. Figure labels, interpretation and completeness need separate human reading. No patient records were linked or analysis code from outside the repository executed. The C-CAT summary data are derived from [Mochizuki et al., Cancer Science](https://doi.org/10.1111/cas.16050), [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/).

Complete the remaining C-CAT analyses, particularly survival, cluster-specific tests, reproducibility and citation use. Check both profile definitions against the original statistical outputs if released. Keep the interim and [final surveillance report](https://pmc.ncbi.nlm.nih.gov/articles/PMC9092704/) linked to [HAL03T](https://clinicaltrials.gov/study/NCT03058406). One citing review's body remains unavailable. No indexed correction was located in the checked update records. These are AI comparisons with no independent human verification.
