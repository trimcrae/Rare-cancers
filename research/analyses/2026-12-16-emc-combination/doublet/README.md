---
id: DOC-EMC-COMBINATION-DOUBLET-20261216
title: Which patients contributed to the drug measurements in the trabectedin and docetaxel trial?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Reconstruct parameter-specific sample sizes and check exposure, toxicity, figure interpretation, units and downstream references.
scope: Additional checks on the mixed phase I trial ET-743-USA-2 beyond the earlier boundaries audit.
audience: [external reviewers, maintainers]
---

# The number behind the drug measurements depends on the row

The [von Mehren trial](https://doi.org/10.1007/s00280-015-2705-z) reports drug concentrations for groups of patients with different cancers. **The figure labels add to 49. The table headers add to 43. Neither number applies to every calculation.** The notes and missing cells explain why a single denominator would mislead. None of these mixed results can be assigned to the patient described with extraskeletal myxoid chondrosarcoma (EMC).

This supplements the [previous analysis](../../2026-12-16-emc-systematic/boundaries/README.md) of the same trial. Preserve its assessment of the reported 15 months of stable disease and its uncertainty about the mixed response and toxicity counts. The added comparisons below concern distinct statements. There is no new estimate of response, duration or harm for EMC.

## Matching the figure and table

The [publisher's Figure 1](https://link.springer.com/article/10.1007/s00280-015-2705-z/figures/1) plots mean plasma concentrations of trabectedin over the first 12 hours. The [graphic](https://media.springernature.com/full/springer-static/image/art%3A10.1007%2Fs00280-015-2705-z/MediaObjects/280_2015_2705_Fig1_HTML.gif) repeats two drug combinations. At 1.1/60 mg/m² the groups of three and six match the columns labelled limited and unlimited prior therapy, respectively, in [Table 1](https://link.springer.com/article/10.1007/s00280-015-2705-z/tables/1). At 1.3/60 the groups of eight and two match in the same order. The legend omits treatment history. Matching uses dose and size together. The historical labels describe eligibility groupings and have a [known qualification at 0.6/60](../../2026-12-16-emc-systematic/boundaries/README.md).

In [Table 3](https://link.springer.com/article/10.1007/s00280-015-2705-z/tables/3), assume the header size applies unless a cell gives another number. Count a missing estimate as contributing zero to that printed row. These are nominal totals for each reported quantity. The paper gives no sample count for individual points on the plot.

|Quantity, in Table 3 order|Reconstruction|Total|
|---|---|---:|
|Time to peak, peak concentration, exposure to last measurement|43 less 6 and 6 for missing columns, plus 1 from note a|32 each|
|Exposure extrapolated to infinity, clearance, distribution volume|43 less 6 and 6, minus 1 from note b|30 each|
|Terminal half-life|43 plus 3 from note c and 1 each from two uses of note d|48|

The unrestricted 1.1/60 column and limited 1.3/75 column report half-life alone. The figure includes both groups. Some concentration observations can exist even if missing samples prevent calculation of a parameter. The gap between totals does not establish the number who withdrew or any improper exclusion.

### Which apparent contradictions survive?

* [P23](https://pmc.ncbi.nlm.nih.gov/articles/PMC4978949/#P23) warns that the lowest-dose half-life estimate is unreliable. Keeping that 14.7-hour value gives a range of 14.7–160 hours. Setting it aside reproduces **62.6–160 hours** exactly. The other 62.6 in the table measures exposure in ng h/mL. A 12-hour plot cannot check terminal half-life.
* At fixed docetaxel in the limited group, mean peak concentrations in ascending trabectedin dose order are 3.46, 5.78, 5.66 and 8.91 ng/mL. The authors say they generally increased. The small dip is compatible with that qualification. Distribution volume is less consistent. It rises across available unrestricted columns but goes from 5,737 to 1,741 to 4,011 to 2,805 litres across the limited columns. Different people and sample counts limit any comparison.
* The solid circles in Figure 1 are about 1.4 ng/mL at 2.83 hours and 0.064 at 11 hours. The first point is consistent with a tabulated mean individual peak of 1.54 ng/mL. Individual peaks need not coincide. Neither the error bars nor the rule for averaging values below quantification is defined here. [P24](https://pmc.ncbi.nlm.nih.gov/articles/PMC4978949/#P24) gives separate docetaxel summaries that cannot be verified with the trabectedin figure.
* [P11 and P12](https://pmc.ncbi.nlm.nih.gov/articles/PMC4978949/#P11) in the **author manuscript** print the same neutrophil and platelet cutoffs using /μL and μL respectively. A blood cell count here is per microlitre. A missing slash could be a conversion or production issue. Verify final journal wording before attributing the defect. There is no evidence that clinical decisions used the wrong unit.

## Treatment burden and deaths

The nominal four 21-day cycles equal 12 weeks, compatible with the reported median of 12.1 weeks. Delays and dose adjustments occurred. [P22](https://pmc.ncbi.nlm.nih.gov/articles/PMC4978949/#P22) reports 20 people with trabectedin adjustments, 19 with docetaxel reductions and 18 with at least one delay. Their percentages check against 49. One person can be in several groups. The share of delays lasting 6–12 days cannot be multiplied by 18 to count people.

[Table 2](https://link.springer.com/article/10.1007/s00280-015-2705-z/tables/2) gives one person with any severe drug-related event in the 0.9/60 group. The hemorrhage and gastric ulcer rows each show one there. Under those definitions both entries must belong to the same person. The line labelled duodenal ulcer is empty and may be part of the hemorrhage label. The two toxicity withdrawals marked unevaluable in [Table 4](https://link.springer.com/article/10.1007/s00280-015-2705-z/tables/4) are in another dose group. The two drug-related withdrawals mentioned in P22 cannot safely be equated with those two unevaluable cases.

[P21](https://pmc.ncbi.nlm.nih.gov/articles/PMC4978949/#P21) reports sepsis on day 38 and death on day 39 after a single dose. The disease was osteogenic sarcoma. The reported age fits just one of the two 1.1/60 columns. The investigators considered the death unrelated. The public summaries cannot independently settle causation or establish that person's response.

## A downstream reference can be corrected

[Reference 234 in an aptamer review](https://link.springer.com/article/10.1007/s11523-015-0371-z) and its [Crossref deposit](https://api.crossref.org/works/10.1007/s11523-015-0371-z) print volume 5 for the trial. The DOI, title, issue and pages identify [volume 75, issue 5, pp 1047–1055](https://pubmed.ncbi.nlm.nih.gov/25791363/). Treat the two copies as one bibliographic issue in the review. The citing sentence was unavailable. A bibliography alone cannot establish repetition of a clinical result.

## Coverage and replay

[Plan](plan.txt) · [Claim checks](checks.csv) · [Parameter table](pk.csv) · [Source register](sources.json) · [Coverage](coverage.csv) · [Incoming references](passages.csv)

AI review on 16 December 2026. Independent human verification pending. The [author manuscript](https://pmc.ncbi.nlm.nih.gov/articles/PMC4978949/) supplies P numbers. We compared all populated cells in the four table grids across XML, PMC HTML and publisher tables after stripping whitespace and ignoring blank padding. Notes, interpretation and legend order require separate review. The journal PDF request returned an HTML access page. No additional supplement or correction was identified in the checked routes. Five citing records recur across iCite, Semantic Scholar and OpenCitations. Four citing passages remain unavailable, including the aptamer review.

Run `python -B check.py` here for arithmetic, row totals and ledger checks. In [pk.csv](pk.csv) U and L denote the printed unlimited and limited columns. The letter suffixes retain Table 3 footnotes. To verify the archive, place each successful receipt under its exact key in a separate directory and run `python -B check.py /path/to/doublet/raw`. With `python -B check.py /path/to/doublet/raw /path/to/boundaries/raw` also compare the publisher copies of Tables 1 and 4. For this optional argument, place t1.html and springer.html from the [earlier receipt list](../../2026-12-16-emc-systematic/boundaries/sources.json) there, with that list at the sibling path `../packet/sources.json`. Online index results may change. These checks passed with 22 successful current receipts and the two earlier tables.

The figure calibration uses the archived 600 × 405 pixel rendering. With a top-left origin the 0 and 12 hour ticks are at x = 63 and 543. The 100 and 0.01 ng/mL ticks are at y = 21 and 357, or 84 pixels per decade. The two manually selected marker centers are approximately (176, 176) and (503, 289). The script checks the file and converts the coordinates. It cannot independently validate the visual choices.

**Keep this report partial.** Next check the published version and original protocol for the laboratory units, grade inequality and exact treatment-intensity definition. Trace the remaining comparative claims and trial references, especially P28–32. Check the four unavailable citing passages if full text opens.
