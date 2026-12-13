---
id: DOC-EMC-LUNG-TARGET-REVIEW
title: Which EMC treatment studies show a change in lung tumors?
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Identify which published scan results can be tied to measured lung tumors in people with EMC.
scope: Five trial groups with definite overall outcomes and two qualified reports in the existing review.
audience: [external reviewers, maintainers]
---

**One patient had a documented 27% decrease in the combined diameters of lung tumors while taking trabectedin. The trial classified that outcome as stable disease.** Another patient had a confirmed partial response on cabozantinib and clear evidence of disease in the lungs and their lining. The paper does not say how much the tumors in the lungs shrank.

These cases come from [seven selected groups](evidence.csv) in the [previous review](../../2026-12-13-emc-validation/README.md) of extraskeletal myxoid chondrosarcoma (EMC). They show why a search for partial responses can miss useful lung measurements. We cannot calculate the chance of lung shrinkage or compare treatments from two illustrated cases.

## The measurement hiding inside stable disease

[Morioka, Tables 1–2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4946242/) identify subject 2 as having EMC. The header in [Figure 2](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/fe1b/4946242/7b4472934ae9/12885_2016_2511_Fig2_HTML.jpg) lists **Lung** under **Target lesions at enrollment**. The authors show paired CT views at each of three visits. They report a 27% decrease in the sum of diameters at four months, just short of the 30% threshold for partial response. The sum later rose above baseline by the 9.2-month scan. Table 2 gives 7.4 months before progression and 8.9 months on treatment.

The change describes selected lung tumors together. It does not tell us the change in each nodule, tumor volume or whether there were tumors elsewhere. The other EMC case had a 1% decrease with no site specified. The striking 58% decrease in [Figure 3](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/fe1b/4946242/7af772dd5eb4/12885_2016_2511_Fig3_HTML.jpg) belongs to subject 3 with a different disease, mesenchymal chondrosarcoma. Related [pathology and trial reports](../../2026-12-13-emc-audit/overlap/README.md) cover the same two EMC cases. Only one tested positive for an NR4A3 rearrangement. We cannot identify which one from those reports.

## A compelling chest scan with a different question left open

[Cabozantinib results](https://pmc.ncbi.nlm.nih.gov/articles/PMC8776602/) describe lung nodules observed for two years before treatment. The patient achieved a partial response after ten cycles. [Figure 2C](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0d53/9401499/01a05cfbde04/279fig2.jpg) shows baseline and cycle 98. The authors describe improvement in a chest containing both nodules in lung tissue and masses on the pleura, the lining around the lungs. These images support the authors' account of lasting improvement. They do not supply separate measurements for the two sites. The 42% decrease described just before this case belongs to another cancer in panel B.

The most useful additional information would be the baseline and follow-up sums for lung nodules alone, with pleural lesions reported separately. The two years of observation alone give no pretreatment growth rate.

## Where the link ends

- [IMMUNOSARC I](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/) gives an EMC partial response. Its [supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC7674086.1/jitc-2020-001561supp001.pdf) includes a bleeding event in a safety table. [Sorafenib](https://pmc.ncbi.nlm.nih.gov/articles/PMC2716936/) also mentions lung disease in safety reporting. Neither links those findings to the EMC scan outcome.
- [Anlotinib Figure 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC11443219/) identifies the stable case without naming a target site. [Pollack's chondrosarcoma panel](../../2026-12-13-emc-validation/adjudication/README.md) gives no way to assign the example CT to the EMC participant. [Gounder Figure 5A](https://pmc.ncbi.nlm.nih.gov/articles/PMC9187109/) labels stable targets without specifying the organ or overall response. Its supplementary table remained unavailable.

We required a direct link between the same person's diagnosis, measured tumors and location. We checked the report text, figures, tables and available supplements listed in [source records](sources.json). This was an AI-assisted reading of published labels and descriptions. We made no measurements from the images. Unresolved means a missing link in the material reviewed. It leaves open whether these patients had lung disease.

Run `python3 check.py` to verify the seven rows. Pass a directory containing files named by the source records to verify their hashes and check the two main reports with lxml. The image readings require visual review.
