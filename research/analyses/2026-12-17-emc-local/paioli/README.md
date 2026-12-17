---
id: DOC-EMC-LOCAL-PAIOLI-20261217
title: Which Italian survival and relapse estimates can be reconciled?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Check surgical outcomes, patient overlap and the distinct named-use treatment series.
scope: Two conference abstracts and public portions of the Italian Sarcoma Group surgical study.
audience: [external reviewers, maintainers]
---

# A reported median of 47 months needs verification

In [ASCO 2014 abstract 10589](https://doi.org/10.1200/jco.2014.32.15_suppl.10589), the [OpenAlex text](https://api.openalex.org/works/W2893187440) labels 47 months as median overall survival. **The same Results passage puts survival at 88% at five years and 82% at ten years.** On a common survival curve, once half have died the curve cannot later rise above half. Rounding cannot explain this difference.

The safe reading is to withhold that median. The median of observed durations could be much shorter than the survival median with censoring. The phrase could also reflect an indexing error, a different time origin or an unstated subgroup. The reported maximum of 284 months is longer than the entire span between January 1994 and publication on 20 May 2014. Thirteen cases were recurrent at entry, so an earlier diagnosis date is possible. Neither the alternative label nor the dates can be restored by calculation. Verify the printed abstract before attributing the discrepancy to the authors.

The indexed text fills a [previous access gap](../../2026-12-15-emc-profiling/firstline/README.md). All 331 indexed positions are contiguous from the meeting number to the final sentence. The [Bologna conference record](https://hdl.handle.net/11585/594162) and [Crossref entry](https://api.crossref.org/works/10.1200/jco.2014.32.15_suppl.10589) agree on the report identity. Neither independently verifies the survival sentence. The publisher page was unavailable. The OpenAlex work and author queries are the same index.

## The later surgical cohort cannot replace the earlier one

The [Italian Sarcoma Group paper](https://pubmed.ncbi.nlm.nih.gov/32572850/) appeared online in 2020 and in print in 2021. Its [Table 1](https://link.springer.com/article/10.1245/s10434-020-08737-7/tables/1) includes the same Milan and Bologna centers and adds Careggi. Both studies concern localized disease treated surgically.

| Source | Window | Female and male | First relapses | Distant with concurrent local | Five and ten year overall survival |
|---|---|---|---|---|---|
| 2014 abstract | 1994–2012 | 22 and 47 | 35 of 69 | 3 of 26 | 88% and 82% |
| Later article | 1989–2016 | 13 and 54 | 35 of 67 | 5 of 26 | 94% and 84% |

Under stable sex recording, no more than 13 female and 47 male participants could be shared. At least nine earlier and seven later observations therefore differ. These data allow zero overlap as well. Repeated totals do not justify pooling or identifying patients. The earlier Results give 20 lung and six nodal recurrences. Carrying the three-case difference into the later [Figure 3](https://link.springer.com/article/10.1245/s10434-020-08737-7/figures/3) would assume identical case membership and definitions. The later lung branch already labels three lost to follow-up within its 17.

**Does over 80% relapse after complete surgery?** The diagram gives six second relapses among seven with a second complete surgical remission after lung recurrence and three among four after nodal recurrence. With separate groups that would give 9/11. If some people appear twice with the same outcome in each branch, between zero and three relapses and at most one nonrelapse could be shared. The possible fraction among distinct people then spans 6/8 to 9/10. These are assumptions about membership, with no probability attached. If the diagram counts episodes or uses different follow-up windows the calculation need not apply. A later relapse might be local. None of these scenarios gives the risk of a first distant metastasis after primary surgery.

## Rechecking the survival plots

The [risk rows](risk.csv) are a visual transcription of all 50 nonbaseline columns across the eight curves in [Figure 2](https://link.springer.com/article/10.1245/s10434-020-08737-7/figures/2). The [high-resolution image](https://media.springernature.com/full/springer-static/image/art%3A10.1245%2Fs10434-020-08737-7/MediaObjects/10434_2020_8737_Fig2_HTML.png) is essential. Panel A uses 50-month ticks. The others use 20 months.

- **Panel D at 100 months** shows six at risk and 26 events with 36 censored. That adds to 68 in a cohort of 67. All 49 other columns balance. A person removed exactly at the boundary could be included in both a starting count and a cumulative removal count. The identical risk rows in B and C balance at that same time, which weakens a common boundary explanation if all three use identical exit dates. Without the convention and dates we cannot decide which number to change or infer an effect on survival.
- The three panels B–D have identical risk counts. Subtracting local and distant events from disease-free survival events leaves 0, 1, 2, 2, 3, 3 and 3 across successive ticks. If first events are mutually exclusive, the final 38 events could reflect 35 relapses and three other events such as deaths before relapse. That interpretation requires the five simultaneous relapses to count only as distant and needs the methods for confirmation.
- In E and F, at five years only one participant with the less frequent TAF15 partner remains at risk. The subgroup curves and unadjusted comparisons cannot establish individual prognosis. The [checks](checks.csv) document agreements as well.

## A possible decimal shift in Table 2

The [prior audit](../../2026-12-17-emc-eribulin/gluteal/README.md) found that [Table 2](https://link.springer.com/article/10.1245/s10434-020-08737-7/tables/2) gives 50% local recurrence-free survival at ten years for those aged 50 or younger, outside 76–93%. Even replacing the 50 alone fails. The five-year estimate is 75%, so a consistently rounded nonincreasing curve cannot reach even the lower limit at ten years.

We tested one possible explanation. Assume 22 people enter at zero, ordinary unweighted Kaplan–Meier survival and a symmetric normal interval using Greenwood variance. At each event among k at risk the survival multiplier is (k−1)/k and the term added to the relative variance is 1/[k(k−1)]. Expanding tied events into consecutive risk counts preserves both quantities. Six events could leave at most 16/22 event-free at five years. Panel C allows at most two additional local events by ten years.

[The enumeration](check.py) finds 30 subgroup risk sequences matching rounded five-year 75% (54–97%), ten-year 50% and its upper limit of 93%. Each uses four early events and one later event with three at risk. The implied lower limits range from **7.48% to 7.69%** to two decimal places. A lost decimal in 7.6 is plausible under those assumptions. **Do not replace 76% with 7.6%.** These are possible subgroup sequences, without joint reconstruction of every curve. No interval method was recovered. Nine of 55 intervals have both limits inside 0–100 yet their midpoint differs from the printed estimate by more than one percentage point, beyond simple symmetric rounding. That includes the known conflict. Transformed intervals or other reporting decisions might explain some of the others. [Limits](limits.csv) repeat the prior transcription for independent replay against publisher HTML. This sensitivity check belongs to the existing interval question.

## Systemic treatment and citation checks

The 2014 surgical abstract reports three partial responses among 13 people given systemic treatment for metastatic disease. It supplies no drug-specific denominator, lung-specific measurements or response criteria. The [2016 sunitinib update](https://doi.org/10.1200/jco.2016.34.15_suppl.11059) explicitly updates a [different treatment series](https://pubmed.ncbi.nlm.nih.gov/24703573/). Individual overlap with surgical patients is unknown. The [earlier treatment audit](../../2026-12-15-emc-followup/italy/README.md) already checked the response count and showed why median progression-free survival can exceed median follow-up. We retained those checks and examined disposition, biomarker denominators, interruptions and the [citing review](https://pmc.ncbi.nlm.nih.gov/articles/PMC5455204/#CR57).

The [379 indexed positions](https://api.openalex.org/works/https://doi.org/10.1200/jco.2016.34.15_suppl.11059) include six partial responses, three stable cases and two with progression as best response. Three progression stops are compatible with that split if one additional person progressed after initial stability. Three others stopped for toxicity. Only six patients were profiled in the exploratory comparison. The material provides no independent validation of a predictive test. Historical trial context is in the [meeting audit](../../2026-12-17-emc-transfer/meeting/README.md).

[Passages](passages.csv) separate confirmed references from unconfirmed links. For 10589, one forward link is [Crossref reference 52](https://api.crossref.org/works/10.14694/edbook_am.2015.35.e648). A [second OpenAlex lead](https://pubmed.ncbi.nlm.nih.gov/27249769/) lacks a matching Crossref entry in its deposited bibliography. No accessible passage established repetition of the median. The [Author Reflections](https://pubmed.ncbi.nlm.nih.gov/32607606/) preview lists the surgical paper in reference 3. Its [downstream citation](https://pmc.ncbi.nlm.nih.gov/articles/PMC12504171/#CR87) does not recover the missing text. Neither the [Bologna](https://hdl.handle.net/11585/778841) nor [Florence](https://hdl.handle.net/2158/1215233) metadata feeds exposed an open article file. Crossref update searches returned zero for the four reports, and the repaired PubMed notice query returned zero. These checks cannot rule out a correction.

## Replay and next steps

All three substantive audits remain partial. The [coverage file](coverage.csv) records access gaps. The companion reflection remains inaccessible. AI reading and numerical checks await independent human verification. This exploratory extension of the [plan](plan.txt) leaves the protocol cutoff unchanged.

Run `python -B check.py` for arithmetic and file checks. Run `python -B check.py /path/to/paioli/raw` with keyed [source receipts](sources.json) and lxml for hashes, table cells, indexed wording and metadata. Figure transcription needs visual verification. Retrieve the original 10589 supplement page first, then the complete Italian paper including any attachments and the age-specific interval method. Check whether the article identifies unique people after metastatic surgery and whether the second events were distant.
