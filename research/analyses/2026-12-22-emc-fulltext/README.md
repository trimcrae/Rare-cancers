---
id: DOC-EMC-FULLTEXT-20261222
title: What did a search for every missing priority EMC paper recover?
kind: memo
status: live
date: 2026-12-22
last_verified: 2026-12-22
purpose: Reconcile all missing priority reports with new public searches and distinguish a recovered version from a new clinical observation.
scope: Packet 81. Existing Tier 1 and 2 reports only. AI-only review under amendment 8.
audience: [maintainers, external reviewers]
---

# What did a search for every missing priority EMC paper recover?

All **270** priority entries missing a verified full text at [18d0f0971](https://github.com/trimcrae/Rare-cancers/commit/18d0f0971bf4854acd804babf118ef8ab33103de) received another search. One author upload supplied the original figures for an existing case. Three Chinese reports have a free-download listing that warrants another look. **No new Major finding** emerged from the comparisons. No independent clinical or laboratory verification is implied.

[Search by paper](routes.csv) · [Lookups and digests](sources.json) · [Other catalogues](catalogues.csv) · [Chinese sources](native.csv) · [Claim comparisons](evidence.csv) · [Audit coverage](coverage.csv) · [Independent AI checks](challenge.csv) · [Run](run.csv)

## One report, two identifiers

The [author upload](https://www.researchgate.net/publication/360603726_Extraskeletal_myxoid_chondrosarcoma_involving_the_jugular_foramen_and_cerebellopontine_angle_a_case_report_Case_Report) under 10.13140/RG.2.2.12815.25769 contains the three typeset pages of [Yapicier et al.](https://doi.org/10.55920/2771-019x/1036). The byline, publication date of 8 December 2021 and citation on p 2 establish article 1036. The [alias decision](../../emc-review-progress/deposit_aliases.csv) transfers the deposit's earlier checks. The canonical record already had text. This explains why one recovered file and one new full audit leave the count with text unchanged at 522.

* **Treatment.** The Clinical Summary on pp 1–2 specifies subtotal resection followed by Gamma Knife. Record postoperative facial paralysis and reported remission 15 months after the operation. Neither duration from radiosurgery nor a treatment-specific response estimate can be reconstructed. Follow-up imaging, residual measurements and prespecified response criteria are unavailable.
* **Figures.** All twelve panels of Figures 1 and 2 are present. The article contains the expected cranial and pathology images. Earlier archived enlargement links to leg images give no basis for an allegation about the journal figures. The color of 2C does not establish which stain was applied. Keep the diagnosis as morphologic and immunohistochemical. No patient-specific fusion result is reported.
* **Independence.** Compare Figure 1d with [Figure 8B in the later review](https://pmc.ncbi.nlm.nih.gov/articles/PMC9200490/#FI2180862-8). The common axial anatomy extends beyond the lesion. The review describes a man of the same age with similar symptoms and site. Treat the illustration as likely shared and avoid pooling these as independent observations. Patient identity cannot be established from this match alone.

The audit is **Complete with limitations** after two independent readings, including a blinded reading, and lead adjudication. [Earlier checks](../2026-12-18-emc-precision/anatomy/coverage.csv) of the 17 references remain applicable. The limited historical sources do not change the reported clinical sequence. Reopen if a different original figure set, corrected clinical sequence, or evidence linking the cases changes a material inference.

## Clinical and pathology evidence from seven original-language records

| Evidence | Defensible use | Limit and next test |
|---|---|---|
| [Liu et al., 2019](https://www.cqvip.com/doc/journal/7002822959), Methods and Results | The two years describe the history of a lung mass in a 66-year-old man. The authors report a resected pulmonary primary. This settles relevance for review. | Do not count a lung metastasis, two years of postoperative follow-up or benefit from an adjunct. The origin, fusion status and clinical course need the full case. |
| [Lin and Wang, 2004](https://www.cqvip.com/doc/journal/15300871), Conclusion and [English index](https://openalex.org/W2360087914), words 136–145 | The Chinese extract says biological behavior differs from classic EMC. The English summary says the cellular variant is biologically similar. The comparison includes one cellular and one classic case, plus three skeletal comparators. | Neither summary quantifies prognosis. The excerpt cuts off, and a specific difference could coexist with wider similarities. Compare both printed abstracts before attributing the divergence to translation. |
| [Yue et al., 2018](https://www.cqvip.com/doc/journal/675432653) and [2019 report](https://www.cqvip.com/doc/journal/7002206701) | Similar presentation, age, sex, callosal site and overlapping authors support possible overlap. Preserve both publications. | Check encounter dates before pooling or transferring the later fusion result. The separate [Wang report](https://www.cqvip.com/doc/journal/47837073) supplies a presentation only. |
| [2007 two cases](https://www.cqvip.com/doc/journal/24558366), [2008 four cases](https://www.cqvip.com/doc/journal/28667165), [2011 maxillofacial case](https://www.cqvip.com/doc/journal/39694037) | The catalogue lists 免费下载 for each. The last abstract confirms a recommendation for combined management. | The authors specify no adjunct or comparative treatment result there. Review the full rationale and case treatment before using that recommendation. |

These are partial checks. Four conditional comparisons retain **Not major** decisions. The 2011 paper's prior disagreement is preserved in the preceding checkpoint. No comparison establishes a prognostic reversal, proven diagnostic error or public correction. **Next**, use the [native titles, issue details, and stable VIP numbers](native.csv) to check the three listed downloads when the public interface works. Browser access returned HTTP 412. No complete file was obtained.

## What the search establishes

The starting set included 208 Tier 1 and 62 Tier 2 entries, including all 33 and 32 missing top-100 texts respectively. The starting order preserves priority and citation rank. Each row links an OpenAIRE lookup and at least one other structured result. The 266 distinct OpenAIRE lookups include shared title searches. Complementary routes included PubMed LinkOut, Europe PMC, archived volumes, DataCite relations, OpenAlex title variants, CiNii, authors' deposits and native catalogues. Match title, byline, journal, year, pages and version before using a result. Counts in these services can include unrelated publications. A query returning no relevant copy does not establish that no copy exists.

The 782 source receipts represent 773 distinct public URLs after stripping transient parameters. Nine VIP item routes appear both as canonical links and as catalogue referrals. The 32 supplemental public catalogue lookups have a separate log. No paper bodies are redistributed. Rate limits, sign-in pages and verification screens are access barriers. Queued Wanfang requests encountered an unfamiliar HTTP 262 challenge. That host was stopped and the retrieval check now recognizes this response. For high-ranked reports, the author index identifiers in rows 1–8, 15 and 19 are leads for article-specific pages after the host limit clears. Check the deposit itself before counting a copy.

**Accounting.** One new limited completion, one merged deposit, three reopened access decisions, one resolved clinical eligibility, zero new screens, exclusions, tier moves, newly exhausted access or new available-only closures. The count exhausted fell from 772/792 to 768/791. Of 269 without verified text, 246 retain prior access decisions. Three have the free-download leads above and 20 require different evidence. None has an actionable verified text. The top 100 still have 28/61 Tier 1 and 7/39 Tier 2 texts. No inference about prevalence of errors follows.

**Checks.** The initial and refreshed challenge lists were reconciled by record. The final 12 tasks across six records cover eight claim checks and four report decisions. Additional review covered the remaining two reopened downloads and the MRI comparison. No screening or paired decisions changed. The five preceding checkpoints yielded 0, 0, 0, 0 and 3 net full audits. This search yielded one. Attribution of usage is unavailable.

Run `python -B research/analyses/2026-12-22-emc-fulltext/verify.py --tracker` at this checkpoint with Git history, or omit the option for the packet alone. To repeat the exploratory image comparison, run `python -B research/analyses/2026-12-22-emc-fulltext/compare_panels.py ARTICLE.pdf FIGURE8.jpg` with the exact upload (key doc191) and [review JPEG](https://pmc-oa-opendata.s3.amazonaws.com/PMC9200490.1/10-1055-s-0042-1743113-i2180862-8.jpg), Poppler, Pillow, NumPy and SciPy. The script verifies hashes, reverses the embedded page orientation and adjusts translation and scale. Grayscale correlations for 1a/A, 1b/A, 1d/B and 1e/C were 0.708, 0.479, 0.950 and 0.284. These are exploratory fits to selected views. They supply no probability of a patient match.
