---
id: DOC-EMC-DIAGNOSIS-SCREEN-20261216
title: What broad title screening can miss in EMC
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Extend the paired screen in source order and route claims and research materials for full review.
scope: Eight additions from the previous packet and the next 360 unscreened linked records.
audience: [external reviewers, maintainers]
---

# Abstracts can miss the only mention of EMC

At [rank 18](https://pmc.ncbi.nlm.nih.gov/articles/PMC13548305/), the two readers returned uncertain and other context. Figure 6 identifies a patient with spinal EMC. At [37](https://pmc.ncbi.nlm.nih.gov/articles/PMC13049615/), both were uncertain. Case 1 describes hemorrhage after radiation and surgery. Check chronology, anatomy and alternative explanations before assigning causation. Both belong in the full-text queue.

## How these records were chosen

[The roster](roster.csv) starts with the eight non-alias entries in the [last additions](../../2026-12-16-emc-survival/additions/records.csv). This includes a journal report and its earlier version at 4 and 5, and an editorial at 6. Preserve the prior report-family links. Ranks 9–368 follow [the source list](../../2026-12-16-emc-systematic/metadata/linked.csv) after removing the 321 already paired by the previous two packets. That brings coverage of the **1,850 linked requests to 681**, leaving 1,169 including the identifier missing from the PubMed return. The original 681 PubMed hits are a separate group. No new eligibility totals are inferred.

Six AI readers saw titles and the available abstract text for 356 of 368 records. Twelve had titles alone. Pairs in rank order were eleven and methyl, language and model, maintenance and cranial, repeating every three ranks. Each reader received nine batches of up to 15 records with no paired vote supplied. These are separate AI readings. Shared context, prior article work and shared model limits can cause correlated errors. In particular, the methylation paper at 346 was already familiar. Human review is pending.

[Votes](votes.csv) use the same clinical codes as [the previous paired screen](../../2026-12-16-emc-survival/screen/README.md). U means uncertain, D other disease or incidental context, L laboratory work without obvious clinical observation. M, ? and N mean clear, possible and no signal of research material in the supplied text. There were 183 UU, 165 DD and one LL. The 19 clinical differences and 35 material differences overlap on three records. Retain all 51 for reconciliation. The [routing file](decisions.csv) preserves both judgments, the next question and any full-text lead.

For 308 records, [archived XML](../../2026-12-16-emc-systematic/bodies/sources.csv) permitted a second pass across body text. A broad pattern in [check.py](check.py) matched 224, including 94 DD. It includes ambiguous abbreviations and molecular terms. A match alone cannot establish relevance. Zero hits can miss an image, table, supplement or spelling variant. Blank means no matching body in this archive. No exclusions are final.

## Priority routes

- Confirm enrollment, repeated trial entries and any identifiable outcomes for [196](https://pmc.ncbi.nlm.nih.gov/articles/PMC9843435/) and [255](https://pmc.ncbi.nlm.nih.gov/articles/PMC9058915/). Their three and one reported EMC diagnoses do not confer the mixed outcomes on those people. [231](../sites/README.md) now has a separate diagnostic registry check.
- Verify model provenance for [199](https://pmc.ncbi.nlm.nih.gov/articles/PMC9793741/). Keep the [dog at 14](https://pmc.ncbi.nlm.nih.gov/articles/PMC13666548/) separate from human cases. See [methylation checks](../methyl/README.md) for 346.
- Check the disease labels against the original drug trial at [297](https://pmc.ncbi.nlm.nih.gov/articles/PMC8460345/) and the support for surgery for lung disease at [318](https://pmc.ncbi.nlm.nih.gov/articles/PMC8107546/).

Run `python -B check.py` to verify selection, paired votes and counts. Add a directory with the files named by [receipt keys](sources.json) and the 308 XML bodies named by PMCID for the input digest and body checks. This verifies inputs and routing counts. It does not reproduce a reader's judgment.
