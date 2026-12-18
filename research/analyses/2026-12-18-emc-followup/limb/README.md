---
id: DOC-EMC-LIMB32-20261218
title: Which patients meet the reported prognostic cutoffs?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Check clinical histories and the transfer of prognostic thresholds to a mediastinal case report.
scope: Three eligible Tier 1 partial AI audits pending independent human review.
audience: [external reviewers, maintainers]
---

# Which patients meet the reported prognostic cutoffs?

[Bargotya et al., p4](https://ecronicon.net/assets/eccmc/pdf/ECCMC-03-00169.pdf) exclude equality at 10 cm and 10% MIB-1. [Oliveira et al., Tables 1, 2 and 4](https://www.nature.com/articles/3880161.pdf) include equality at both thresholds. The printed sizes put **ten patients at or above 10 cm and six above it**. Four change groups, including two disease deaths and three metastatic histories. The number affected by the proliferation cutoff is unknown. The 10% comparison concerns overall Ki-67 activity. Hot spots used 25%. These were exploratory comparisons. Neither threshold dictates treatment.

Visual review confirmed both operators in Table 4 and the size grouping in Figure 6A. The [prior sensitivity analysis](../../2026-12-16-emc-diagnosis/evidence.csv) also records uncertainty in the original size data and the strict wording in [Gupta](https://pmc.ncbi.nlm.nih.gov/articles/PMC5351361/), cited here for genetics. The shared wording cannot identify a transmission route. Keep the size issue linked across reports. The [earlier Mayo review](../../2026-12-18-emc-horizons/geis/checks.csv) separates overall activity from hot spots.

The mediastinal operation relieved compression. The patient declined more treatment. Seven uneventful months after debulking do not establish clearance. Withhold the claimed 50% local recurrence figure after thoracic or mediastinal wide excision. In [Suster's mixed series](https://pubmed.ncbi.nlm.nih.gov/9158707/) local failures in the abstract concern mesenchymal disease. The myxoid case developed lung metastases.

## Distinct thigh histories

The [Lausanne poster abstract](https://api.openalex.org/works/W3011255597) describes a 60-year-old man with lung disease and right thigh surgery. Functional improvement after three revisions coexisted with pulmonary progression. The [Mumbai report](https://www.ijrrjournal.com/IJRR_Vol.2_Issue1_Jan_2015/4.pdf) describes a 45-year-old man with left thigh excision and no follow-up reported. Neither matches the Delhi mediastinal case. Tracker title, site, procedure and cited-case comparisons revealed no definite duplicate. Anonymous series overlap remains possible. None documents molecular confirmation.

## Limits and next checks

All three OpenAlex records lacked a retraction flag. Forward searches returned zero, zero and one respectively in queue order. Both links for the last journal-index entry returned suspension pages. Limited Crossref title checks found no matching notice for the first two and hit a rate limit for the third. Recheck notices, supplements, conference proceedings and inaccessible passages in [coverage](coverage.csv). Lausanne repository links returned challenges. The [Atlas](https://atlasgeneticsoncology.org/Tumors/ExtraMyxChondroID5025.html) is a later review than the cited July 2000 text. Retrieve the earlier version before attributing changes in prevalence, size statistic or treatment advice. No independent site-specific management inference or literature frequency estimate follows. Retain the threshold corrections for the catalogue.

Run `python check.py` with the optional raw directory for receipt verification. The [source log](sources.json) records empty failed responses as zero bytes. The Mayo PDF was reused from its earlier receipt after a rate limit.
