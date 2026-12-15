---
id: DOC-EMC-PLOT-SUPPORT-20261215
title: How much follow-up could support the late part of the sunitinib curve?
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Distinguish selected scans, time under observation and whole-cohort outcomes.
scope: Conditional reconstruction of the publisher's plot and an exploratory image reuse check.
audience: [external reviewers, maintainers]
---

# How much follow-up could support the late part of the curve?

A selected scan in [Figure 2](https://ars.els-cdn.com/content/image/1-s2.0-S0959804914002561-gr2_lrg.jpg) reaches month 24. The [2014 abstract](https://pubmed.ncbi.nlm.nih.gov/24703573/) reports eight of ten still receiving sunitinib at analysis, with median follow-up 8.5 months and a range of 2–28 months. **Neither tells us that eight people were still being treated at two years.**

The publisher's [Figure 4](https://ars.els-cdn.com/content/image/1-s2.0-S0959804914002561-gr4_lrg.jpg) labels the axes “Time” and “Survival probability (%)”. It has no embedded endpoint, units or risk table. It resembles a Kaplan–Meier curve, which updates the estimated event-free fraction when events occur. People who stop being observed without an event leave the group at risk. They do not lower the line.

## A conditional check, pending the caption

Assume all ten started at time zero, the scale is months, the single visible drop represents one event time, and each small vertical mark after it denotes at least one person leaving observation without the plotted event. The step is at approximately 2 from 100% to 80%. The seven distinct later marks are near 3, 4, 6, 9, 12, 25 and 28.

- Only two events among ten at the step leave room for seven later marks and match that height. This leaves eight subsequent exits. At least one mark must be shared or one exit is unseen.
- Count one person for each distinct mark. Allow the eighth exit anywhere from 2 through 28. **At 24, two or three people could still contribute follow-up** under this model. The number just before the mark near 6 is five or six and just before the mark near 12 it is three or four. The latter counts use positions rounded to whole units. These are bounds, not recovered trial data.
- If all exits are marked, duplicating each possible mark gives ordinary median exit times of 5, 6 or 7.5. Even one unmarked exit cannot raise that median above about 7.5 since at least five exits occur by 6 and six by 9. That does not reproduce the reported 8.5. Follow-up can continue after a progression event, use a different estimator, or refer to another clock. This is a reason to obtain the methods, not evidence of an error.

The reconstruction fails if the plot uses a different group, time scale, marking convention or estimator. No link from these marks to any individual scan, exact time on drug, progression-free endpoint or lung response is assumed. A late flat line provides little evidence about how typical the selected image is.

## Can a shared published image settle overlap?

The displayed [2012 Figure 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC3534218.1/2045-3329-2-22-3.jpg), [2014 Figure 3](https://ars.els-cdn.com/content/image/1-s2.0-S0959804914002561-gr3_lrg.jpg) and [2020 Figure 1C–F](https://pmc-oa-opendata.s3.amazonaws.com/PMC7563993.1/cancers-12-02703-g001b.jpg) contain five, two and four axial abdominal CT panels. Visual inspection and a comparison of all 38 cross-publication pairs did not identify a clear copy of the same slice. No comparable paired chest sequence appears in the figures of the [earlier cases](https://pmc.ncbi.nlm.nih.gov/articles/PMC3534218/) or [later review](https://pmc.ncbi.nlm.nih.gov/articles/PMC7563993/).

[Code](panels.py) uses OpenCV SIFT landmarks and an affine alignment with outlier rejection. [Results](extract.json) give matching inliers, intensity correlation and correlation of fine detail, with zeros for unsuccessful alignments. The largest cross-publication inlier count was 29. Eleven synthetic copies with mild cropping, resizing and JPEG compression each gave at least 259. Other within-paper comparisons include different time points. These are exploratory controls without a validated cutoff. Different slices or time points in the same person can readily fail this check. **Do not use these results to infer individual identity or to add cohorts.**

Run `python -B check.py` on the extract. Adding `../raw` checks [source hashes](sources.json), red axis ticks and blue curve coordinates in the original JPEG, then repeats the image comparison with NumPy, Pillow and OpenCV 5.1.0. Control tests allow small software variation. [Plan](plan.txt) written after viewing the 2014 images. Clinical interpretation and legend verification remain pending.
