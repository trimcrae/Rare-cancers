---
id: DOC-EMC-CHECKPOINT-ADDITIONS-20261217
title: Additional records and linkage
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Account for new identifiers and repeated sightings.
scope: Public case comparisons, forward links and trial literature.
audience: [external reviewers, maintainers]
---

# Additional records and linkage

[Discovery](discovery.csv) has 415 incoming links, 323 new records and 92 links to registered records. Each file points to its lane and the key in that lane’s source manifest. One paper can supply multiple references. The broad net includes other diagnoses and other topics. [Records](records.csv) are candidates only. WebmedCentral at rank 321 remains a provisional link. Crossref type journal points to article_view/553 and the separate cited record has MC00553. Verify against the original before treating the DOI match as final. The [38 year-boundary checks](dates.csv) use the electronic publication date where possible. PubMed posting and DOI creation are provisional signals. None of these dates is after 15 December 2026. Recheck actual publication dates before inclusion, preserve later releases separately and refresh citations at synthesis.

Run check.py against the additions raw directory to verify each discovery key, publication metadata dates and file hashes.
