---
id: DOC-EMC-HAND-20261218
title: What did the elbow and finger excisions establish?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Distinguish the diagnostic evidence in two case reports from general treatment and risk claims.
scope: Full AI reading of two journal reports, with source and clinical limits.
audience: [external reviewers, maintainers]
---

# What did the elbow and finger excisions establish?

[Janaki et al., 2019](https://doi.org/10.18231/j.ijpo.2019.136) ([issue PDF](https://ijpo.co.in/archive/volume/6/issue/4/article/17913/pdf), pp 717–719) describe a painful elbow swelling initially thought to be a ganglion or bursitis. Microscopy and vimentin staining supported the authors’ diagnosis. Keep this historical diagnosis outside a molecular sensitivity analysis. Excision is the last reported intervention.

[Tripathi et al., 2025](https://doi.org/10.18231/pjms.v.15.i.2.488-490) ([issue PDF](https://pjms.in/archive/volume/15/issue/2/article/24758/pdf), pp 488–490) report a painful right ring finger lesion initially thought to be a glomus tumor. Page 490 specifies positive FISH for EWSR1–NR4A3. Count explicit author-reported molecular support. Probe design and primary data remain unavailable. The authors report no adjuvant treatment and regular follow-up without a duration or outcome. Neither case establishes recurrence risk or treatment benefit.

**Check the finger report before extracting stains.** Page 489 cites Figure 1A–E. The printed figure and legend end at D. Cite the four available panels and check whether E was omitted. S100 is focally positive in the text and negative in the Figure 2D caption. A negative field could coexist with focal staining elsewhere. Leave binary status open for pathology review. The slides and assay report could clarify this without inferring a diagnostic reversal.

## Source trail

These readings extend the earlier cases 21 access record and cases32-14 through 17. Crossref metadata match the two journal articles. Both records have empty relations and zero indexed citations in this snapshot. Crossref update queries and Europe PMC DOI search yielded no records. The PDFs call out no supplements. Unlinked notices, citations and separate files remain possible. No independent clinical verification or slide scoring was performed.

- Janaki references 1 and 11 both match [Kawaguchi](https://pubmed.ncbi.nlm.nih.gov/12599237/). References 2, 7 and 9 were checked in full article text from PMC6011095, PMC3961448 and PMC4015728 respectively. References 3–5, 8 and 10 were checked at abstract level. The WHO 2002 chapter in 6 remains unavailable. For synthesis recheck the CT identifiers in [Zhang](https://pmc.ncbi.nlm.nih.gov/articles/PMC6011095/) §3.2 versus limitations, hand36-07. The qualitative downstream statement survives either list. Reuse scans-01 and scans-13 for potential repeated patients and paired modalities.
- Tripathi reference 1 has bibliographic support only. References 2, 7, 8 and 11 were checked at abstract level. The listed review 3 (PMC7563993) provides context without a clear numbered callout. WHO 2020 and the textbook in 4–5 remain unavailable at chapter level. Full article text was checked for 6, 9 and 10 (PMC4274445, PMC7771031 and PMC2779719). The glomus passage points to spinal EMC, the ossifying fibromyxoid passage to glomus and the excision passage partly to ossifying fibromyxoid tumor. Check source numbering. [Bishop](https://pmc.ncbi.nlm.nih.gov/articles/PMC7771031/) supports an association with local control. The separate [SEER study](https://pubmed.ncbi.nlm.nih.gov/27819877/) reports cancer-specific survival. Brown's overall survival cohort could overlap the latter in 2004–2012. Keep those endpoints distinct.
- The two index reports differ in age, sex, site and institution. The [earlier finger case](https://pubmed.ncbi.nlm.nih.gov/11981607/) and [series containing a finger lesion](https://pubmed.ncbi.nlm.nih.gov/11679947/) cannot be counted independently on site alone. No affirmative patient link found. The separately queued [hand report](https://doi.org/10.56501/intjhistopatholinterpret.v11i2.521) needs an original and matching history before any linkage.

Recheck production files, unavailable source passages and clinical interpretations with independent readers before synthesis. The panel issue alone would change navigation only. No supported change in care or standalone paper follows. Public EMC coverage remains incomplete. Run `python check.py` offline or supply the raw directory to verify hashes and PDF passages with PyMuPDF.
