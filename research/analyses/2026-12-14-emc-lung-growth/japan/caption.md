---
id: DOC-EMC-MORIOKA-MCS-CAPTION
title: A direction check on the neighboring figure
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Prevent a neighboring series from being used as EMC evidence.
scope: Figure 3 in the Japanese mixed chondrosarcoma report.
audience: [external reviewers, maintainers]
---

# A direction check on the neighboring figure

**This concerns mesenchymal chondrosarcoma (MCS), a different diagnosis from EMC.** During the comparison of the two lung curves, we found a separate discrepancy worth flagging. In [Morioka et al., Figure 3](https://link.springer.com/article/10.1186/s12885-016-2511-y#Fig3), the caption describes a “46 % increase in sum of diameters” at month 22.5. The [PDF, p. 6](https://pmc-oa-opendata.s3.amazonaws.com/PMC4946242.1/PMC4946242.1.pdf#page=6) and journal HTML agree on those words.

Table 1 gives **11.3 mm at entry** for subject 3. The last point is near **6.1 mm**, about **46% below entry**. A 46% increase from entry would put it above 16 mm, outside the plotted range. There is a real rise from the smallest earlier point near 4.7 mm. Even using that point as the comparison yields at most about 39% growth under the plot-reading test. A different unpublished reference or a mismatch between figure and text could change the explanation.

For extraction, keep the caption and graph conflict visible. The most direct clarification is whether the authors intended a decrease relative to enrollment and which reference value they used. This check does not alter the Figure 2 EMC finding. No linked correction appeared in PubMed or Crossref metadata or the targeted Europe PMC query on 14 December 2026. This is a post hoc numerical observation, without human adjudication.

Run `python caption.py` or add the local [Figure 3 JPEG](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/fe1b/4946242/7af772dd5eb4/12885_2016_2511_Fig3_HTML.jpg) path to verify the source digest and marker centers. Rows 296 and 142 on the 775 × 546 image mark 0 and 14 mm. The entry, smallest and final markers are near rows 172, 244 and 229. Moving each marker by two pixels and each tick by one permits final values between 5.82 and 6.36 mm. This is a reading tolerance. It does not cover measurement error or missing observations.
