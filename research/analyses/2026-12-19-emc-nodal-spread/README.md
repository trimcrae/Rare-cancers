---
id: DOC-EMC-NODAL-SPREAD-20261219
title: Which survival comparisons hold in EMC?
kind: memo
status: live
date: 2026-12-19
last_verified: 2026-12-19
purpose: Compare reported survival claims against their actual time points, model intervals and patient groups.
scope: Packet 59. Eight existing Tier 1 records including two reopened comparisons. Literature through 15 December 2026.
audience: [maintainers, external reviewers]
---

# Which survival comparisons hold in EMC?

Two Major findings follow from the same recovered [Wagner study](https://doi.org/10.1158/1055-9965.EPI-20-0447). One concerns its own statistical interpretation. The second concerns what a later paper took from its survival table. These are independent AI assessments of the public reports. Neither represents a publisher correction.

## Chemotherapy and survival

[Wagner and colleagues](https://web.archive.org/web/20240919111518/https://aacrjournals.org/cebp/article/29/11/2351/72249/Long-term-Outcomes-for-Extraskeletal-Myxoid) say that chemotherapy was associated with worse overall survival in the whole locoregional group only when they used multiple imputation to address missing data. The Methods define intervals overlapping 1 as nonsignificant. Compare the Results paragraph citing S3 and the Discussion paragraph starting “In both complete case” with [supplementary Tables 3–4](https://web.archive.org/web/20221024113848if_/https://aacr.silverchair-cdn.com/aacr/content_public/journal/cebp/29/11/10.1158_1055-9965.epi-20-0447/4/10559965epi200447-sup-239746_2_supp_6443271_q9k199.docx).

| Chemotherapy vs no or unknown | Adjusted, complete cases | Adjusted, 50 imputations |
|---|---:|---:|
| All locoregional disease | 1.76 (0.75–4.15) | 1.72 (0.89–3.30) |
| Surgically treated locoregional disease | 2.54 (1.07–6.08) | 2.32 (1.16–4.61) |

The numbers are hazard ratios with 95% confidence intervals. Both adjusted estimates in the first row point in the same direction and both intervals include 1. The unadjusted association was already present before imputation. The narrower surgical comparison does survive adjustment. Selection for treatment may reflect disease severity. The study cannot establish that chemotherapy caused harm or that it had no effect.

The [flow diagram](https://web.archive.org/web/20221024115255if_/https://aacr.silverchair-cdn.com/aacr/content_public/journal/cebp/29/11/10.1158_1055-9965.epi-20-0447/4/10559965epi200447-sup-239746_2_supp_6443269_qtk19t.pdf) reconciles 791 entries to 439 patients. Of 373 with locoregional disease, 351 had surgery. Only 192 contributed to the adjusted complete-case analysis, including seven without surgery. S2 concerns receipt of surgery. We found no adjusted coefficients for metastasis at presentation. Do not extract an exclusive list of predictors from the speculative discussion. This separate limitation falls below the Major threshold.

## A one-year estimate used at five years

[Brown et al.](https://pubmed.ncbi.nlm.nih.gov/35144048/) cite Wagner in their discussion on page 5, reference 18. The cited 96% for localized and 71% for distant disease are the one-year entries in Table 2. Five-year survival was **82% localized and 39% distant**. Brown’s 43.8% for metastatic presentation in Table 1 and Figure 5 is 4.8 percentage points above 39%, reversing a comparison that put it 27.2 points below 71%. One wrong column accounts for both numbers.

This reverses the numerical ordering alone. SEER years overlap, selection differs and 43.8% lies within Wagner’s distant five-year interval of 26–52%. [Figure 1](https://web.archive.org/web/20221024113358if_/https://aacr.silverchair-cdn.com/aacr/content_public/journal/cebp/29/11/10.1158_1055-9965.epi-20-0447/4/m_2351fig1.jpeg) shows just two distant cases at risk at ten years. Neither a population difference nor improved survival follows. Brown’s own long-term curves remain unresolved. The prior open check rec37-12-31 is now decided, independently of the two prior findings on that record.

## Other checks and decisions

- [Claxton et al.](https://doi.org/10.1002/jso.26179) and CTOS 2020 poster 3413225 likely report the same 30 patients. Three presented with nodal disease and three developed it later. The 20% ever observed cannot stand in for baseline nodal involvement or a yield from systematic screening. Both reports preserve this distinction. No procedure benefit can be inferred.
- [Ye et al.](https://doi.org/10.1007/s11670-008-0230-x) had follow-up on seven of nine. Counts for immunostaining reconcile. We cannot establish whether the six tumors in [Mi](https://pubmed.ncbi.nlm.nih.gov/1725971/) are included. Separate [Huang](https://pubmed.ncbi.nlm.nih.gov/26791550/) and [Xu](https://pubmed.ncbi.nlm.nih.gov/24713246/) observations do not establish molecular confirmation or comparative treatment results. The three Chinese journal link checks remain open. The two access closures for Claxton and Ye required independent review of the actual public sources and all available results.
- [The cemiplimab trial](https://pubmed.ncbi.nlm.nih.gov/31796520/) now has both main figures. [Figure 2](https://web.archive.org/web/20220616163256if_/https://aacr.silverchair-cdn.com/aacr/content_public/journal/clincancerres/26/5/10.1158_1078-0432.ccr-19-2609/2/m_1025fig2.jpeg) accounts for nine responders among 60 participants, with 52 plotted changes. The responding sarcoma was myxofibrosarcoma. Neither panel identifies an EMC response or individual exposure. Both readings upheld the [existing dose conflict](../2026-12-19-emc-clinical-attribution/README.md). Alternative patient links cannot remove the conflicting published assignments. Actual infused dose, individual attribution of a stable bar and a common follow-up window remain withheld.

## Replication and handoff

Run `python -B research/analyses/2026-12-19-emc-nodal-spread/replay.py` from the repository. Append a local scratch root to check cached files using their digests and selected original passages with pdftotext installed. [Sources](sources.json) record the archive lookup, frame and embedded object separately. The effective route was to look up the exact public file paths from the publisher’s article markup individually. [Earlier receipts](versions.csv) and [reference passages](references.csv) preserve version links. No patient-level event times were reconstructed.

[Evidence](evidence.csv), [challenges](challenge.csv), [coverage](coverage.csv), [decisions](decisions.csv), [binary grades](impact.csv) and [corrections](corrections.csv) separate clinical use from access. We reused paired screens and ran both routing passes, including the later image recovery. The full trial was reassessed following fresh figure checks. Count that change in coverage separately from the new Wagner audit. Both completions have limitations. The first readings of the article alone could not decide the imputation issue. Both readers revised their interpretation using the recovered supplement before the checkpoint. No omission was carried into a released grade.

[Run log](run.csv) records 24 checks across eight reports. One new full audit and two access closures reduce unfinished work from 227 to 224. Prior five checkpoints averaged zero net new full audits. The historic 27.2 comparison covered a different mix and scope. No usage or cost was available. Continue with existing Tier 1 head and neck cases and version-specific [access leads](access_leads.csv). Keep the 15 December cutoff and leave exhausted searches closed unless a concrete new source appears.
