---
id: DOC-EMC-UNCLEAR-RESPONSE-AUDIT
title: Recovering EMC response observations from previously unclear studies
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Check treatment response labels, eligibility and subgroup denominators.
scope: Twelve records classified as unclear in the 59-record screen.
audience: [maintainers, external reviewers]
---

# Five studies constrain response

**Follow-up.** [Overall response review](../../2026-12-13-emc-validation/reread/README.md) separates Gounder’s target lesions from overall stability. The [Pollack graph](../../2026-12-13-emc-validation/adjudication/README.md) gives a conditional result. See the [recovered supplements](../../2026-12-13-emc-validation/supplements/README.md) and [ALTER-S007 exclusion](../../2026-12-13-emc-validation/updates/README.md) before using the original access notes below.

**A color key identifies a first-line anlotinib case. Two figures disagree about a different combination treatment.** Rechecking all 12 unclear papers yielded usable information from five prospective studies. In three, complete lists of responders and explicit assessment denominators tell us which outcomes are excluded. None supplies a reliable estimate of treatment benefit for EMC.

[The observations](observations.csv) separate enrollment, evidence of assessment and reported outcomes. Stable disease means the scans did not meet criteria for response or progression during the relevant assessment. EMC can grow slowly without treatment. Study duration and time without progression are different measurements.

## Cases identifiable in figures

[Li et al., Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC11443219/) list two “Others” among 40 participants, one each with myofibroblastic sarcoma and EMC. [Figure 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC11443219.1/ccr-23-3983_f3.jpg) assigns each a separate color. Panel A gives the EMC bar a stable disease label and roughly 12–13 months on treatment. Panel B also labels it stable, with a small decrease in measured tumor size. This is first-line anlotinib in people considered ineligible for chemotherapy. A separate trial used anlotinib after chemotherapy.

[Gounder et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC9187109/) studied RO4929097 alone or with vismodegib. [Supplementary Table 1](https://ndownloader.figshare.com/files/39939546) adds up to 34 and 33 randomized participants. Each arm includes exactly one EMC. Both phase II EMC labels appear with measurements, and the authors report no complete or partial response in either arm. Results link Figure 5A to phase Ib. Nine were treated in that phase, although the biopsy paragraph uses a denominator of ten. No complete phase Ib EMC denominator is established. The figure legend describes best response of target lesions. A change in those lesions alone cannot establish the overall category because other lesions can behave differently.

| Study segment | [Figure 3](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c5e3/9187109/8797cb831f20/nihms-1813171-f0003.jpg) | [Figure 5](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c5e3/9187109/f5be1f166ecf/nihms-1813171-f0005.jpg) |
| --- | --- | --- |
| Phase Ib combination | Outside this plot | A, EMC labeled stable, 51 weeks on study |
| Phase II alone | A, about +5%, 18 weeks of treatment | C, +5%, 18 weeks on study |
| Phase II combination | B, about +26%, 6 weeks of treatment | D, −1%, 18 weeks on study |

**Withhold the phase II combination case's magnitude, duration and response category.** Treatment and study duration could differ. A separate row labeled chondrosarcoma in panel 3B resembles panel 5D, but the supplement distinguishes multiple diagnoses. A label swap is possible and cannot be assumed. [The registry](https://clinicaltrials.gov/study/NCT01154452) summarizes outcomes without a subtype link. PubMed, Crossref updates and targeted correction searches did not resolve the discrepancy. The publisher PDF was inaccessible. These readings use the public author manuscript and publisher supplement.

## Three constraints from complete responder lists

- [Kelly et al., T-VEC plus pembrolizumab](https://pmc.ncbi.nlm.nih.gov/articles/PMC6990941/). All 20 were evaluable. Table 1 names seven different diagnoses among seven “Other” cases. The seven partial responses in Results cover two angiosarcoma, two undifferentiated pleomorphic sarcoma and one each of myxofibrosarcoma, epithelioid sarcoma and unclassified sarcoma. Table 2 has no complete response. This leaves stable or progressive disease for the EMC under standard RECIST. Use this report's 20 participants separately from [the larger registry population](https://clinicaltrials.gov/study/NCT03069378).
- [George et al., sunitinib](https://pmc.ncbi.nlm.nih.gov/articles/PMC2716937/). Table 1 explicitly places one EMC among 21 assessable in group B. Tables 2–3 assign the sole objective response and all four group B cases of stability at 16 weeks to other diagnoses. Earlier stability remains possible. [Registry results](https://clinicaltrials.gov/study/NCT00474994) count 21 stable across all groups without specifying a 16-week minimum in that category.
- [Dickson et al., alisertib](https://pmc.ncbi.nlm.nih.gov/articles/PMC5035789/). All were reported evaluable. Both confirmed responses were angiosarcoma. One listed EMC also underwent paired PET imaging. The PET measurement cannot determine RECIST status. Cohort 5 has 29 participants in Table 1 and [the registry](https://clinicaltrials.gov/study/NCT01653028), although the footnote lists 28 by diagnosis and 2/29 is 6.9%, versus 7.4% in Results. Use only the named case and the exclusion of a confirmed response. Do not assume complete subtype accounting.

## Limits and replay

The remaining seven records have specific gaps in the CSV. For instance, the [UK retrospective series](https://pmc.ncbi.nlm.nih.gov/articles/PMC7203838/) lists three EMC. Named partial responses sum to 33 of a stated 34, outcome categories total 173 instead of 172 and histologies total 162. An unassigned response cannot be attributed to EMC. Across these studies, diagnosis labels do not guarantee molecular confirmation. Avoid pooled percentages or assumptions that participants are unique across studies.

[Retrieval records](sources.json) include trial registries, citation and correction checks, alternate article routes, figures and supplements. Some PMC attachments returned interstitials. Detailed supplements for Kelly, Dickson and the original Alliance study remain unverified. The separate [ALTER-S007 report](https://doi.org/10.1038/s41467-026-80159-7) appeared in OpenAlex search but the abstract does not establish EMC enrollment. Full-text and supplement access failed, with no matching article ID found in the PubMed or PMC lookups. It is outside the 12 and remains pending. This is a bounded audit with incomplete coverage.

Run `python3 replay.py` for manifest and arithmetic checks. For optional pixel checks install Pillow, save the linked Li and Gounder Figure 3 originals as `11443219-ccr-23-3983_f3.jpg` and `9187109img128` respectively in a separate folder, then run `python3 replay.py --figures PATH`. The script checks both hashes and measures selected bars. Visual identification and the manually extracted clinical labels require source review.
