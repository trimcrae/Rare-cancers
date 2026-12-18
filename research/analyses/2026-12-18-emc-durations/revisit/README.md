---
id: DOC-EMC-REVISITSURG-20261218
title: Which operations and scans can be attributed to EMC?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Resolve clinical attribution in five reports with prior checks.
scope: Surgery, surveillance, navigation, pathology and radiation planning.
audience: [maintainers, external reviewers]
---

# Which operations and scans can be attributed to EMC?

**Three reports explicitly name extraskeletal myxoid chondrosarcoma (EMC). Two name only extraskeletal chondrosarcoma.** AI review under the [amended protocol](../../2026-12-16-emc-systematic/protocol.md), with independent human adjudication pending for all five. None of these index observations has demonstrated molecular confirmation in the reviewed material.

## Recommend full Tier 1 audit credit for three reports

- [Arterial rescue](https://pmc.ncbi.nlm.nih.gov/articles/PMC13049615/), primary case and secondary context. Preserve [bleed](../../2026-12-16-emc-safety/bleed/README.md) including the wound endpoint and center count conflicts. Patency without reported reinfection at twelve months follows rescue. The artery was initially preserved. Infection, thrombosis and recurrent hemorrhage preceded definitive bypass. The two reconstructions cannot establish a comparative advantage. A complete hardware inventory and conduit-specific comparison remain unavailable.
- [MRI after reconstruction](https://pmc.ncbi.nlm.nih.gov/articles/PMC10342739/), primary mixed study. Retain [reconstruction](../../2026-12-16-emc-recurrence/reconstruction/README.md) including figure swaps and the accuracy disclaimer. The EMC contribution is two postoperative findings from one person. Removing them can at most bring nodularity into a tie with border accuracy. No EMC recurrence risk, diagnostic specificity or verification method can be recovered for this person.
- [Lumbar surgery](https://pmc.ncbi.nlm.nih.gov/articles/PMC13548305/), one primary illustration embedded in a review. Preserve [spine](../../2026-12-16-emc-safety/spine/README.md). Figure 6 supports navigation and a three-year film. Robotic intervention, successful wide margins and freedom from disease remain unestablished. Keep possible reuse open.

These recommendations cover all applicable public observations in the three index reports together with their prior checks. They do not close independent citation records, missing source data or unanswered questions about patient linkage.

## Keep two partial and unassigned

- [Trapezius excision](https://pmc.ncbi.nlm.nih.gov/articles/PMC11666071/). Both pathology descriptions stop at the broad label. The IDH1 and IDH2 assertion lacks a laboratory record. The report uses a [mesenchymal review](https://pubmed.ncbi.nlm.nih.gov/30407856/) alongside myxoid studies. Keep secondary citation checks, including [Brown](https://pubmed.ncbi.nlm.nih.gov/35144048/) on recurrence and metastasis, apart from the patient's unknown subtype. Retain [the previous threshold check](../../2026-12-16-emc-systematic/surgicalseries/README.md) and [pathology assessment](../../2026-12-14-emc-japan/pathology/README.md) of reference 7. Its cartilage caption cannot adjudicate this case. Verify diagnostic slides, variant data, relevant fusion tests and final margins before assigning.
- [Leg plan](https://pmc.ncbi.nlm.nih.gov/articles/PMC5726022/). The [previous audit](../../2026-12-17-emc-transfer/leg/README.md) and [citation inventory](../../2026-12-17-emc-transfer/leg/passages.csv) remain applicable, including the byline and unit issues. Figure 5 adds a qualification. The IMRT maximum is lower while the plotted dose to half the bone is higher. On the original 284-pixel-wide JPEG, the dashed or dotted line is faint near the midpoint. Even allowing three pixels horizontally either way changes each read by only about one Gy on the assumed 59.4 Gy scale. Confirm against raw curves and cortical contours. IMRT was explicitly undelivered. The meeting abstract adds no subtype. Several citing passages remain unavailable.

[Coverage](coverage.csv) incorporates the previous leg inventory. [New checks](checks.csv) extend the linked packets without duplicating their counts. [Source receipts](sources.json) cover the XML, figure files and reference extracts used here. Earlier packets retain their own version, notice and citation receipts. No new broad search was performed. The trapezius source comparison used full texts for references 1 and 7 and Europe PMC abstracts for 2–6 after PubMed page challenges. Unconfirmed support at abstract level leaves the full passage open. No newly identified independent EMC patient series or reversal. Run `python -B check.py` offline or append the receipt-keyed private raw directory for hash and object checks. Figure readings are visual approximations requiring human verification.
