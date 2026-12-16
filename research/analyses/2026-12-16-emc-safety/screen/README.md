---
id: DOC-EMC-SAFETY-SCREEN-20261216
title: Which patients appear only in the tables?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Extend paired screening and recover reports with tables or figures stored separately from their main text.
scope: The last 19 additions, 22 further citing records and the next 360 linked PubMed records.
audience: [external reviewers, maintainers]
---

# Tables outside the article body changed what we found

The archived XML for [a lung nodule study](https://pmc.ncbi.nlm.nih.gov/articles/PMC7230600/) puts Table 1 outside the main body. Searching the main body alone missed **five people with EMC among 71 patients** at rank 80. The diagnosis table alone cannot tell us which nodules proved malignant. At [rank 70, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC7349923/), patient 3 has the ExMC label, adjuvant radiation, no recorded recurrence and no evidence of disease. Verify the dates before inferring duration of control.

Of 305 archived articles, 138 stored some tables or figures outside the body. The [earlier pattern](../../2026-12-16-emc-diagnosis/screen/check.py) matched the body of 225 articles, including 105 with two other-context votes. The extra pass matched separately stored tables or figures in 39 articles. **23 of those had no body match**, bringing the total to 248, including 113 with two other-context votes. These are text matches. They can include other diseases, shared abbreviations, reference statements and unrelated gene mentions. Future runs should repeat this extra pass over earlier screens.

## One trial shows why both arms need checking

At [144, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC6126546/), the first passage check found one person with EMC in the nivolumab group. Reading both footnotes restored the [prior finding](../../2026-12-13-emc-trials/extension/README.md) of **one randomized in each arm**. Keep the [appendix limits](../../2026-12-13-emc-validation/supplements/README.md) on individual response.

A separate count needs verification in the [publisher version](https://doi.org/10.1016/S1470-2045(18)30006-8). In the archived author manuscript, footnote b totals 11, matching 5 bone plus 6 other. In c, the named entries sum to 8, matching 4 plus 4. An extra unlabeled “(1)” after ASPS brings the literal sum to 9. Check for conversion or editing artifacts. Neither the identity nor even the existence of another participant follows from this fragment.

## Other full-text routes

- [93](https://pmc.ncbi.nlm.nih.gov/articles/PMC7062725/) had discordant clinical votes. The maxilla section describes surgery for an adolescent reported to have EMC. [316, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4369357/) lists two cases with negative margins. Blank necrosis entries cannot establish a lack of effect.
- [211](https://pmc.ncbi.nlm.nih.gov/articles/PMC5622179/) excluded EMC by protocol. Check the trial profile and opening Results for the treated patient reclassified after randomization. [264](https://pmc.ncbi.nlm.nih.gov/articles/PMC4978949/) reports 15 months of stable disease with two drugs. Confirm duration and overlap before using this observation.
- At [401](https://pmc.ncbi.nlm.nih.gov/articles/PMC3306458/), compare Results with Table 1 patient 2 and Table 2 patient 11. The second table includes lung spread. Check the six control diagnoses against the five listed in Results and verify which table describes nodal staining.
- [163](https://pmc.ncbi.nlm.nih.gov/articles/PMC6125457/) and [227](https://pmc.ncbi.nlm.nih.gov/articles/PMC5538848/) both received two other-context votes. Check the former's human sample figure and the latter's row 13 fusion against pathology. A single gene finding or model label needs independent verification.

## Selection and replay

The [roster](roster.csv) begins with the prior [19 additions](../../2026-12-16-emc-diagnosis/additions/records.csv). The [26 citing reports](../../2026-12-16-emc-diagnosis/additions/liu.csv) include three of those and one prior record, leaving 22. Ranks 42–401 follow [the frozen list](../../2026-12-16-emc-systematic/metadata/linked.csv) in order after removing previous selections. Of 1,850 linked requests, paired coverage is now 1,041. This includes 1,040 of the 1,849 returned records and PMID 34700853, already recovered at [survival rank 67](../../2026-12-16-emc-survival/screen/roster.csv). This clarifies the previous handoff. The remaining 809 are in the returned list. The original 681 search hits are a separate group.

Six AI readers saw titles and 385 available abstracts in nine batches each. Sixteen records had titles alone. Pairs repeated every three ranks starting with bleed and phase, spine and trab, smart and lung. Paired votes were withheld. Shared context, model limitations and prior familiarity can correlate judgments. Prior familiarity was flagged at 2, 3, 5, 6, 7, 9, 11, 12, 18, 21, 27, 30, 33, 36, 167, 241 and 365. Human review remains pending.

[Votes](votes.csv) preserve each reading. On clinical context 201 were DD (other or incidental), 175 UU (uncertain), and 25 differed. On research materials 305 paired N (no signal), 71 paired ? (possible), and 25 differed. Three records differed in both fields. Keep all 47 disagreements open. [Decisions](decisions.csv) assigns next checks, without final exclusions or eligibility counts. The 23 primary, 16 secondary and 14 research routes are priorities. Inspect other matches, disagreements and negatives, including images, appendices, variant names and reports outside this archive.

Run `python -B check.py` for the frozen selection and vote counts. Add a directory containing the [input files](sources.json) by key and the 305 XML files by PMCID to check digests, selected passages and the extra table pass with lxml. Source receipts cover [286 archived articles](../../2026-12-16-emc-systematic/bodies/sources.csv) and [19 additions](../../2026-12-16-emc-diagnosis/additions/sources.json). In the routing file, hits count pattern matches in body text plus separately stored tables and figures. A blank means no article in these two archives. Zero means the pattern did not match. The code cannot reproduce a reader's judgment.
