---
id: DOC-EMC-SYNTHESIS-REFRESH-20261220
title: EMC synthesis refresh, first database pass
kind: memo
status: live
date: 2026-12-20
last_verified: 2026-12-20
purpose: Reconcile the December 20 retrieval with the frozen review inventory and identify searches still open.
scope: Priority reports through December 15, 2026, with later work and notices kept separate.
audience: [maintainers, external reviewers]
---

# EMC synthesis refresh is underway

After [packet 77](../2026-12-20-emc-mr-differential/README.md), the [tracker](../../emc-review-progress/README.md) had no actionable priority papers. Of 792 assigned records, 405 had full audits, 112 had all available evidence reviewed and 253 had independently checked access closures. Keep the remaining 17 Tier 1 and five Tier 2 reports open for new evidence. Their gaps do not prevent the search update.

The [protocol](../2026-12-16-emc-systematic/protocol.md) retains the earliest public publication cutoff of December 15, 2026. Check late indexing and online dates, keep later publications separate and check for later notices affecting earlier reports. Preserve the original search, assignments and citation snapshot while reconciling the update.

## First pass on December 20 UTC

[Route counts](summary.csv) compare identifiers within each source. A paper can appear in several routes. [Source receipts](sources.json) give the requests, capture times, hashes and two pending queries.

- PubMed, PMC and both Europe PMC searches returned 4,196 occurrences. All 4,191 original route keys recurred. Each of five additional PMC entries matched a single existing inventory record by identifier. Both priority matches already had full audits using those copies. An independent AI check confirmed the matches and the online publication dates for two records bearing 2027 issue years.
- All 27 PubMed editorial links were identical to the frozen extract. Separate notice and publisher checks remain necessary.
- Crossref returned 3,403 rows from 18 title queries. The original bounded retrieval left 11 queries truncated. The same 574 DOI keys passed the original metadata filter.
- OpenAlex returned 2,259 rows across 12 of 14 query groups. All 723 observed work IDs matched the baseline. Three titles changed only in spacing. Four additional baseline IDs came solely from the first outstanding group. Retain them. Both supplementary sources recovered all five controls.

No new priority candidate or changed scientific judgment arose in this pass. No screen, full audit, closure, grade or rank change is credited. These AI-only checks concern the search results. Coverage remains incomplete and cannot establish an error rate.

## Continue from here

1. After the OpenAlex rate limit clears, resume the two requests in `pending` in [sources.json](sources.json), including any further pages. Group 12 (Chinese, Japanese and Korean terms) returned HTTP 429. Group 13 (spelling variants) was deferred when the host stopped. Keep new responses in a separate capture. Reconcile identifiers before updating the focused citation ranking and recording changes to the top 100.
2. In parallel, revisit priority trial registries, meeting archives, versions, supplements, linked notices and deferred clinical citation leads. Start with Tier 1. Check original passages and cohort overlap. Preserve the distinction between eligibility and actual enrollment. Avoid repeating unchanged failed access routes.
3. Route genuine new priority reports for independent paired screening, source checks and challenge under amendment 8. Reopen waiting reports when there is new evidence. Document unresolved gaps before freezing the synthesis inventory.

## Reproduce

The original [core](../2026-12-16-emc-systematic/search/) and [supplementary](../2026-12-16-emc-systematic/supplement/) parsers read separate December 20 captures. The core search used the original queries. Automatic retries were disabled and the affected host stopped on rate limiting. The raw captures stay outside version control.

Run `python -B research/analyses/2026-12-20-emc-synthesis-refresh/replay.py /workspace/scratch/emc-1220-0043` from the repository root with the saved `search/raw`, `supplement/raw`, `search.jsonl` and `supp.jsonl` inputs. This verifies 79 successful responses, the failed and deferred requests, the control matches, all link rows and the identifier comparison offline. A fresh retrieval can differ as indexes change.
