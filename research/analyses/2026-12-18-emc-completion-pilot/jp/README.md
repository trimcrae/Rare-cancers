---
id: DOC-EMC-JP35-20261218
title: What can four Japanese abstracts establish about recurrence and survival?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Reconstruct event order, measurements and historical diagnostic evidence.
scope: Four primary meeting reports with selected secondary claims. AI review only.
audience: [external reviewers, maintainers]
---

# What can four Japanese abstracts establish about recurrence and survival?

The [2002 Chiba meeting report](https://opac.ll.chiba-u.jp/da/curator/900032707/KJ00004240089.pdf) (p. 272, item 20) places multiple lung metastases “50 months later” in the unresectable case. **The starting event is missing.** Death follows without a date. Keep the sequence and leave survival intervals unknown. The three patients who underwent wide resection had favorable outcomes without a specified assessment time. Operability separates these groups and the abstract cannot estimate a treatment effect.

The [earlier linkage review](../../2026-12-14-emc-mie/variants/follow/README.md) tested the tempting match to one patient without primary surgery among 23 from the same center. It found no connection to the bone invasion or lung timeline. A separate imaging series grouped bone, vessel and compartment invasion together. The [42-case series](https://pubmed.ncbi.nlm.nih.gov/12599237/) shares authors but its abstract gives no patient mapping. Do not combine counts. An explicit dated course could resolve the interval.

## Three individual reports

- [1991, item 195](https://www.jstage.jst.go.jp/article/jjscc1962/30/5/30_5_841/_pdf/-char/ja#page=105), p. 945 left. After removal of a left lower leg mass in 1987, a 19-year-old woman presented with local recurrence in 1990. The nodule was about 3 cm across. The larger dimensions describe the entire muscle and tendon specimen.
- [1992, item 276](https://www.jstage.jst.go.jp/article/jjscc1962/31/2/31_2_151/_pdf/-char/ja#page=164), p. 314 right. A 64-year-old woman underwent two excisions near the left fifth toe followed by ankle-level amputation. Eight calendar months separate the July 1990 excision and March 1991 recurrence. Age, site and operation history distinguish this patient from item 195.
- [2005, P-1-243](https://www.jstage.jst.go.jp/article/jjgs1969/38/7/38_7_1123/_pdf/-char/ja#page=31), p. 1153 lower left. A 24-year-old woman had a 12 cm mass on imaging. Surgeons removed the tumor with part of the greater omentum. The account ends with uneventful discharge nine days later. The scan gives no separate operative dimension. This narrows the description of measurements in the [earlier recovery summary](../../2026-12-14-emc-japan/older/README.md).

The omental report describes cartilage formation as characteristic of EMC. A [later pathology review](https://pubmed.ncbi.nlm.nih.gov/32967265/) (introduction and diagnostic criteria) describes differentiation as uncertain and well-formed hyaline cartilage as exceptionally unusual. The case's reported cartilage matrix and chondroblast-like appearance warrant review, although these terms need not mean mature cartilage. The cords and myxoid stroma support the historical interpretation. Retain the reported diagnosis pending expert review and NR4A3 testing. None of these four reports supplies molecular confirmation.

The authors' single prior abdominal example plausibly corresponds to the [abdominal wall case](https://pubmed.ncbi.nlm.nih.gov/12946219/). They give no citation. The [1986 case](https://pubmed.ncbi.nlm.nih.gov/3953507/) arose in the retroperitoneum. Differences in anatomical boundaries prevent a firm priority claim.

## Scope and verification

On 18 December 2026 the AI review matched the Japanese titles and printed pages to CiNii and Ichushi, visually read every target item and checked adjacent item boundaries. [Ichushi 1991](https://search.jamas.or.jp/link/ui/1992134400), [1992](https://search.jamas.or.jp/link/ui/1993230031), [2002](https://search.jamas.or.jp/link/ui/2003151331) and [2005](https://search.jamas.or.jp/link/ui/2005262486) agree on first author and page. Use the printed coauthor order for 276. The three J-STAGE PDFs match the earlier full-file hashes. Their DOIs identify groups of abstracts. Crossref showed no update links and J-STAGE listed no electronic supplements. The [Chiba record](https://opac.ll.chiba-u.jp/da/curator/900032707/) supplies one scan. Unlinked notices could be missed.

Targeted Europe PMC queries by authors, sites and omentum yielded no persuasive patient match. The Iwate-associated [skeletal series](https://pubmed.ncbi.nlm.nih.gov/17437101/) described thigh and upper arm primaries. The Chiba abstract lacks individual details to exclude overlap with other foot cases. The [checks](checks.csv) identify no direct printed conflict or basis here for a separate correction paper. Obtain independent Japanese review before synthesis. Reopen linkage on patient-specific dates or pathology.

Four other records remain open with citation previews only. Retrieve the [post-transplant abstract](https://search.jamas.or.jp/link/ui/2004309092) at S709, [translocation abstract](https://search.jamas.or.jp/link/ui/2000253069) at S1134, [diagnostic pathology article](https://search.jamas.or.jp/link/ui/2007008119) at 199–203 and [combined treatment article](https://search.jamas.or.jp/link/ui/1997118990) at 55–59 before using their findings.

Run `python check.py` for ledger and interval checks. With PyMuPDF, append the receipt directory to verify local hashes and page text. In [sources.json](sources.json), original_sha256 covers each full J-STAGE download and sha256 covers the retained single page extracted with PyMuPDF. The Chiba scan requires visual reading.
