---
id: DOC-EMC-ANTIGENS-LINEAGES-20261218
title: When does a molecular comparison identify an EMC tumor?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Separate observed EMC samples, revised diagnoses, diagnostic comparisons and educational statements.
scope: Twelve reports from the original inventory and linked evidence for their EMC claims.
audience: [external reviewers, maintainers]
---

# Which diagnoses survived review?

One surgical specimen in a methylation pilot had matching pathology and classifier calls for extraskeletal myxoid chondrosarcoma (EMC). A separate diagnostic series reports 125 suspected cases. Another group screened 31 historical diagnoses and revised one. **These numbers answer different questions.** There is no pooled case count, sensitivity estimate or treatment inference here.

AI review only. Human verification is pending for every decision. [Checks](checks.csv) include the main reports, [coverage](coverage.csv) locates the evidence and [passages](passages.csv) records selected downstream uses. P numbers count body paragraphs in archived XML starting at one, including nested paragraphs. Supplement page numbers count from the first PDF page.

## A classification survives discrepancies in the attached files

[Iluz et al., sections 2.3.1 and 3.1–3.3, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC10453223/) and the [publisher supplement](https://www.mdpi.com/article/10.3390/cancers15164168/s1) give one EMCS row. The main Figure 1 illustrates liposarcoma. For EMC see **File S1 pp 13–15**. The leading vote share was 22.85%. The calibrated confidence was 0.8756366. The report shows the sample near a cluster and both tables record agreement. The pathology excerpt describes lower leg disease and free soft tissue margins. These materials establish one concordant tumor classification. They supply no individual NR4A3 result.

- Supporting Materials describes 23 reports. File S1 contains 20, matching successful sequencing. Table S1 has only the 18 tumors. Sections 3.1 and 3.2 point to this table for two samples without tumor. Their metrics instead appear on PDF pp 40–41 and 58–59. The reported 14 concordant tumors among 18 still reconcile.
- Section 3.2 calls half of 14 concordant classifications above 0.15. Seven exceed it at Table 1 precision. Eight exceed it in Table S1 because one score rounds down to 0.15. The EMC maximum rounds to 0.88 in Results and truncates to 0.87 in Discussion. The median rounds to 0.18. The authors acknowledge that this threshold came from brain tumors.
- The 78,072 reads agree between sources. File S1 p 13 gives 354,211,164 bases, consistent with a mean read length of 4,537. The aligned count is 340,155,607. Table S1 column M gives 343,810,248. All 18 totals in that column are lower than the corresponding PDF totals. A different processing stage might explain the pattern. Confirm the definition before reuse.
- [Makise et al., Discussion ref 46](https://pmc.ncbi.nlm.nih.gov/articles/PMC13584664/) calls the pilot classification deep learning. Section 2.3.1 specifies a random forest. Keep this change in terminology in the downstream ledger. The passage supplies no second EMC observation.

## Two labels warrant checking against the originals

[Benini et al., Tables 1 and 2, Figure 1 and sections 2–4](https://pmc.ncbi.nlm.nih.gov/articles/PMC9820733/) count requests for diagnostic confirmation. Of 125 suspected cases, PCR and FISH columns list 95 and 78 tested, 58 and 17 positive, 13 and nine failed. The rows do not identify who had both tests or the reference diagnosis. If every positive were true, 58/66 and 17/18 round to the reported 88% and 94% sensitivities. These are possible reconstructions only. The two methods together are listed at 97% sensitivity. All three specificities are 100%. Individual cross-tabulations are unavailable.

**Table 2 substitutes chromosome 22 for 9 in both variant pairs** relative to [Supplementary Table S1](https://www.mdpi.com/article/10.3390/ijms24010632/s1). Table S3 row 8 and [Sjögren et al.](https://pubmed.ncbi.nlm.nih.gov/12598313/) also support pairing 9 with 17 or 15. The usual 9 and 22 entry agrees. Removing the duplicated letter in the first variant leaves both numerical differences. The printed labels cannot establish which tests individual patients received. The supplement and archive copies match exactly here and for Iluz.

[Huang et al., Table 1 fourth row](https://pmc.ncbi.nlm.nih.gov/articles/PMC5006943/) prints NR4A5. Methods and the fourth case identify NR4A3. Figure 2E–F shows the myxoid tumor and the regional deletion comparison. The authors revised suspected EMC to proximal-type epithelioid sarcoma. The missing supporting table limits confirmation. This is a discrepancy in a **reclassified case**.

The same Discussion attributes two deletions to [Kohashi et al.](https://pubmed.ncbi.nlm.nih.gov/18580682/). Their abstract reports one homozygous deletion and one frameshift. A small deletion could underlie the frameshift. Retain two alterations pending the variant description. [Le Loarer et al., Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC4226650/) separates one diffuse loss from six mosaic losses among ten EMC. No SMARCB1 gene abnormalities were reported for either staining pattern. Distinguish protein loss from deletion when reading the proposed exclusivity.

## A mimic, a negative comparator and a different disease

- [Stevens et al., Table 1 and Figures 2–4](https://pmc.ncbi.nlm.nih.gov/articles/PMC8194366/) separates the MGA-associated mimic that prompted screening from the single strongly stained tumor among 31 historical EMC diagnoses. Only the latter had evidence of NUTM1 rearrangement in the array. Its partner was unknown. One weak and 29 unstained cases lacked such evidence. No independent confirmation of EMC for all 30 follows. The lung metastasis described four years later belongs to the revised diagnosis.
- [Yoshida et al., Methods and Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC8097869/) used a 5% nuclear staining threshold. The eight rearranged EMC controls already checked in methyl-32 belong to the 155 negative mimics. The 12 positive mesenchymal chondrosarcomas are separate. Figure 6 illustrates other mimics. A linked [comment](https://pubmed.ncbi.nlm.nih.gov/33443863/) had no retrievable comparator details.
- [Myoepithelioma with an LPP alteration, sections 2.1–2.2 and Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC5848058/) explicitly rules out EMC. The report provides no separate EMC observations or general EMC claim. Proposed exclusion as another disease under the expanded scope. Retain the documented differential in the contextual record.

## Clinical teaching and remaining limits

| Source | What the evidence supports |
|---|---|
| [Ewing review, Table 1 and differential diagnosis](https://pmc.ncbi.nlm.nih.gov/articles/PMC6993191/) | [Cellular foci can resemble Ewing sarcoma](https://pubmed.ncbi.nlm.nih.gov/10366145/). The figure below 20% for S100 fits [one series](https://pubmed.ncbi.nlm.nih.gov/10955458/). [Another reports 50%](https://pubmed.ncbi.nlm.nih.gov/11679947/). |
| [Non-ETS fusion review, Table 4 and refs 55–59, 72–75](https://pmc.ncbi.nlm.nih.gov/articles/PMC12439224/) | [INSM1 positivity in 28 of 31](https://pubmed.ncbi.nlm.nih.gov/29327709/) supports neuroendocrine staining in a selected series. The NKX3.1 comparison is supported. EMC denominators for the other negative markers remain uncertain. |
| [Immunohistochemistry review, Tables 1 and 5, Figure 11](https://pmc.ncbi.nlm.nih.gov/articles/PMC7864385/) | Occasional keratin staining agrees with [selected keratin-positive tumors](https://pubmed.ncbi.nlm.nih.gov/36754860/). The exact source of the CD117 frequency remains open. Ref 64 is a book chapter. |
| [Hand myoepithelioma, Tables 1–2](https://pmc.ncbi.nlm.nih.gov/articles/PMC7313169/) | A [later atypical cutaneous example](https://pubmed.ncbi.nlm.nih.gov/37057374/) cannot settle the basis of the earlier variant list. Age and growth claims remain unverified. |
| [Chordoma differential, Table II](https://pmc.ncbi.nlm.nih.gov/articles/PMC12059618/) | The combined skeletal and extraskeletal row obscures different profiles in [ref 13 Tables 2–3](https://pmc.ncbi.nlm.nih.gov/articles/PMC4847145/). [Ref 40 Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC3371325/) does not establish both population thresholds and [ref 39](https://pubmed.ncbi.nlm.nih.gov/22678528/) remained abstract only. |
| [PPARG, Introduction refs 23–32](https://pmc.ncbi.nlm.nih.gov/articles/PMC4429309/) | The two expression profiles in ref 32 reconcile. The basis for at least 95% fusion prevalence remains uncertain. Prior [marker checks](../../2026-12-17-emc-intervals/markers/coverage.csv) stand. Missing lists still prevent resolution of the probe count. |

## Review decisions and replay

Recommend full AI review status for Stevens, Yoshida, the Ewing review, Benini and Iluz. The claims with missing underlying individual data remain qualified. Keep the other five teaching or molecular reports in the table and Huang partial for the specified source gaps. Next seek the PPARG probe lists, Huang supporting table, original Kohashi variant description and marker denominators.

No linked correction was found in the 12 PubMed records examined. Crossref update queries for PPARG, Huang, Benini and Iluz returned zero at retrieval. Forward searching used PubMed citation links with selected available public passages. No reproduction of the two anomalous molecular labels was identified in the passages inspected. Unavailable or unlinked citations remain possible. The [source ledger](sources.json) records failed requests and HTML interstitials as well as usable objects. An HTTP success alone is insufficient. PMC, publisher and Europe PMC attempts left the PPARG and Huang supplements unavailable.

Run `python -B check.py` here for the tables and arithmetic. With the separately retained public cache, run `python -B check.py PATH_TO_CACHE/lineages/raw` for hashes, XML, workbook and PDF comparisons. The second mode also requires Poppler's `pdftotext`. Images were reviewed visually. Hash verification preserves their identity only.
