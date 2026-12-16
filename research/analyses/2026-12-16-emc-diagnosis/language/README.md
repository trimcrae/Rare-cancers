---
id: DOC-EMC-DIAGNOSIS-LANGUAGE-20261216
title: Which historical cases and frequency estimates can be attributed to EMC?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Test historical diagnoses, follow-up times and denominators through original language retrieval and linked reports.
scope: Five unresolved records and selected claims reached through Japanese and English sources.
audience: [external reviewers, maintainers]
---

# Which historical cases can we count?

**All five original reports remain pending.** Their titles alone cannot identify extraskeletal myxoid chondrosarcoma (EMC). [Routing](routing.csv) maps the previous [screen](../../2026-12-16-emc-survival/screen/README.md) to the [inventory](../../2026-12-16-emc-systematic/inventory.csv). A secondary account supplied a clinical lead and a separate Japanese case report supplied checkable information on surgery, metastases and follow-up. Neither establishes a new treatment response.

## A diagnosis that becomes more definite in retelling

The [1979 English index title](https://pubmed.ncbi.nlm.nih.gov/470177/) specifies extraskeletal chondrosarcoma. The [Japanese record](https://cir.nii.ac.jp/crid/1520853835487439872) and [Ichushi entry](https://search.jamas.or.jp/link/ui/1982147141) describe a resected chondrosarcoma arising outside the peritoneum of the lesser pelvis. Location alone settles neither bone origin nor myxoid subtype. The [1983 paper](https://doi.org/10.2169/naika.72.339) matches the title and authors in reference 8. It describes that patient on [p342](https://www.jstage.jst.go.jp/article/naika1913/72/3/72_3_339/_pdf/-char/ja#page=4). Keep the 51-year-old separate from its own 66-year-old patient. For the latter, a previous rib operation makes recurrence possible.

The [2008 report](https://hdl.handle.net/2433/71789) cites that 1983 article and a [2001 case](https://cir.nii.ac.jp/crid/1520572358669163392) when describing four earlier retroperitoneal extraskeletal chondrosarcomas. Three accounts plus one could explain the count. Origin remains uncertain in at least one, and the introduction uses a broader label than EMC. Verify the 2001 title against the body before deciding overlap. In the 2008 index patient the prior lung operation was for lung cancer. At discharge the patient could walk with a brace. Those details matter when coding lung spread and surgical morbidity.

The [Italian archive](https://hdl.handle.net/11570/2172435) supplies a matching record for rank 73. For rank 72 [Ennouri et al.](https://doi.org/10.1016/j.main.2005.12.005) list Vichard as reference 42. The citing passage remains unavailable. The Polish and Russian title forms in the table follow PubMed indexing. No independent confirmation of print spellings or diagnosis was possible.

## What the ten-patient study supports

Compare [p773, right column](https://repository.kulib.kyoto-u.ac.jp/server/api/core/bitstreams/a875213b-66fb-40ea-814b-78db1018181d/content#page=3) with [Saleh et al.](https://pubmed.ncbi.nlm.nih.gov/1451062/) and the [earlier reconstruction](../../2026-12-14-emc-interferon/saleh/README.md). The 90% figure fits nine lung metastases among ten patients. The 14-year mean has an explicit reference 11, confirmed by the later sentence naming Saleh and the matching outcomes. The seven deaths at 4, 5, 8, 10, 15, 16 and 17 years and three observations at 13, 14 and 16 sum to 118 years. Assuming a common start and end definition gives **11.8 years per patient** even though the median of 13.5 and survivor mean of 14.33 could each round to 14. Even adding six months to each reported interval leaves the mean below 13.5. Confirm time origins and the population averaged before calling an error. These numbers cannot estimate survival after lung spread.

## How common is EMC?

Three papers ([2011](https://pmc.ncbi.nlm.nih.gov/articles/PMC3177793/), [2012](https://pmc.ncbi.nlm.nih.gov/articles/PMC3506900/), [2016](https://pmc.ncbi.nlm.nih.gov/articles/PMC4845627/)) explicitly cite the [1981 series](https://pubmed.ncbi.nlm.nih.gov/7270148/) for about 2.5% of soft tissue sarcomas. The source abstract gives **14 of 603**, or 2.32%. Treat the published number as an approximation and flag generalization from that series. The Japanese paper on p773 instead uses all chondrosarcomas. We found no basis to join that wording to this specific citation trail.

As a check on portability, [French data from 2013–2016](https://doi.org/10.1371/journal.pone.0246958) support about 0.22 cases per million people per year. This population incidence differs from a share of sarcoma diagnoses. Table 1 gives 58 EMC plus 1,345 dedifferentiated liposarcomas, 630 myxofibrosarcomas, 1,556 undifferentiated pleomorphic sarcomas, 442 synovial sarcomas and 173 malignant peripheral nerve sheath tumours. The six categories total 4,204. Table 3 explicitly extracts bone cases from Table 1. Subtracting even **all 395** listed rare bone cases once, including those from other histologies, leaves at least 3,809 under a broad definition including visceral sites. Thus 58/3,809 gives a conservative upper bound of 1.53% if these categories are disjoint, the bone list covers their bone cases and the remainder qualify. A narrower definition, incomplete ascertainment or overlapping categories could invalidate the comparison. This stress test cannot correct a different country, period or referral population. See [S2 codes](https://doi.org/10.1371/journal.pone.0246958.s002) and [S3 groupings](https://doi.org/10.1371/journal.pone.0246958.s003).

## Verification and next steps

[Checks](checks.csv) separate compatible statements, conditional readings and unresolved claims. Two printed discrepancies concern source location only, the 2008 reference 12 [journal volume](https://pubmed.ncbi.nlm.nih.gov/9781944/) and the French supplement pointer. No public correction inferred. Crossref updates queries returned zero records for the 1983, Ennouri and French DOIs. Coverage is incomplete.

This targeted extension follows the [prior plan](plan.txt) and [protocol](../../2026-12-16-emc-systematic/protocol.md). AI review included page images and Japanese text with OCR for navigation. No independent human reading yet. These are selected checks, with the 1983 lead outside the frozen inventory. Full extraction, overlap assessment and screening remain open. First obtain the Saleh patient table and definitions and have a Japanese reader check pp771–774 against the [1983 PDF](https://www.jstage.jst.go.jp/article/naika1913/72/3/72_3_339/_pdf/-char/ja), especially the attribution on p773. Then check the full 1981 report for the denominator and ten-year survival before revising either.

Run `python check.py` offline or `python check.py /path/to/raw` for receipt hashes and selected XML checks. [Receipts](sources.json) map raw names to requests, including unsuccessful or metadata-only routes. The five index records use `pm.xml`, the clinical comparators use `refs.xml`, Japanese pages use `j83.pdf` and `j08.pdf`, French tables use `fx`, `fpdf`, `f2` and `f3`, and the three PMC files use their accession names. HTTP success alone does not imply article access. Mutable endpoints may require checking updated content manually.
