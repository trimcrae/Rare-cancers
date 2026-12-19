---
id: DOC-EMC-TEXT-ACCESS-20261219
title: Which highly cited EMC reports still need a full text?
kind: memo
status: live
date: 2026-12-19
last_verified: 2026-12-19
purpose: Record the targeted public source checks and prevent repeated downloads.
scope: Access snapshot at b0a44faa9 for the 65 unconfirmed texts among the 100 ranked reports.
audience: [maintainers, external reviewers]
---

# Which highly cited EMC reports still need a full text?

The [65 missing texts](gaps.csv) include 36 Tier 1 and 29 Tier 2 records. Each has a stable identifier, citation rank, public link and request IDs. Of the 35 reports with documented access, 29 have a full AI audit and six have been reviewed through the available evidence. The ranking uses the existing [OpenAlex snapshot](../../emc-review-progress/citation_counts.csv). The live workbook and [tracker](../../emc-review-progress/README.md) take precedence over this dated list.

**No new full text was verified.** No change to eligibility, scientific findings, audit status, access closure or human verification follows. This was a source check outside the audit runs.

## Evidence and limits

- [Request log](sources.json) covers all 65 gaps, with 132 distinct public requests. Some queries concern multiple records. For each request retain the URL, identifiers, time, status, result and, for 95 saved responses, SHA-256 and byte count. These responses contain metadata, search results, landing pages or previews. The remaining 37 requests yielded no usable response body. A failed request cannot establish unavailability.
- The [1972 report](https://pubmed.ncbi.nlm.nih.gov/4261659/) and the [1999 prognostic study](https://pubmed.ncbi.nlm.nih.gov/10366145/) ranked first and second. The public archive searches returned a [volume index for 1972](https://archive.org/details/sim_human-pathology_1972_3_index) and a [volume index for 1999](https://archive.org/details/sim_american-journal-of-surgical-pathology_1999_23_index). Neither establishes access to the article pages. Retain the existing evidence gaps.
- Checked the previously deferred Semantic Scholar lookups in priority order. Fourteen matched identifiers without a PDF URL. Stopped at the next rate limit. Nine publisher PDF routes delivered subscription previews. CiNii links included publisher endpoints. The Institute of Cancer Research result for rank 5 was a different article from 2017. No author manuscript could be verified from these leads.
- DataCite queries cover related identifiers for 61 reports with DOIs and selected title searches. Other sources include publisher records, public journal archives, institutional repositories, DiVA and HAL. The record of a search describes the returned page only. Only part of the available routes could be checked for any one report. No paywall, service limit or failed lookup qualifies as an access decision.

## Next retrieval pass

Use the [two live lists](../../emc-review-progress/README.md#retrieve-missing-priority-texts-first). Review independent repository, author and issue leads for the clinical reports first. For the first two reports, prioritize evidence of the exact article pages, 421–435 and 636–650 respectively. The phase 2 report at rank 27 still needs a genuine main-text lead before scientific reassignment.

After service recovery, [23 unsent queries](deferred.csv) remain from the earlier Semantic Scholar queue, six Tier 1 and 17 Tier 2. Check the latest ledger, prior URL receipts and host limits first. Skip already attempted requests, closed records and unchanged holds. Save newly identified public files once. Verify identity and coverage before recording access.

The [tracker command](../../emc-review-progress/available_queue.py) regenerates the gap list from current decisions. For this snapshot, filter the ledger at b0a44faa9 to citation ranks 1 through 100 with unconfirmed text. Match each record to the requests in gaps.csv. The public copy helper includes the dated request URLs in its duplicate check. Keep the response bytes in scratch.
