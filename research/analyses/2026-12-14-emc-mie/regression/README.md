---
id: DOC-EMC-PULMONARY-REGRESSION
title: Timing of reported spontaneous pulmonary regression in EMC
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Test whether reports of lung regression can supply a comparison for drug response.
scope: Two reported courses, the Kinoshita citation network and Japanese retrieval leads.
audience: [maintainers, external reviewers]
---

# Can we tell when lung nodules began shrinking?

**Neither report establishes when the change began.** One describes regression after a biopsy. The other documents improvement after surgery elsewhere in the body, with a gap in scans spanning the operation. These are reasons for caution when interpreting an apparent drug response in extraskeletal myxoid chondrosarcoma (EMC). Neither estimates how often nodules shrink without treatment.

## What the original images show

[Kinoshita and colleagues](https://pubmed.ncbi.nlm.nih.gov/26434451/) describe regression of the groin mass and bilateral lung nodules after biopsy without treatment. The one-year follow-up is measured **from the operation**. It cannot tell us how quickly nodules regressed.

Two publisher images were accessible separately from the article. [Figure 1](https://ars.els-cdn.com/content/image/1-s2.0-S0003497515004506-gr1.jpg) contains three chest CT panels A–C with an arrow in B. [Figure 2](https://ars.els-cdn.com/content/image/1-s2.0-S0003497515004506-gr2.jpg) has two microscopy panels. Both were inspected directly. Neither file supplies a caption, date or paired lung measurements. Without the legend, slice positions and a lesion key, differences between panels cannot date or quantify shrinkage. The abstract gives a diagnosis for the groin mass. We could not verify which tissue each image shows or whether lung tissue independently confirmed EMC. Retain the authors’ metastatic interpretation with this qualification.

## A gap that crosses surgery

In [Carroll and colleagues, Case description and Image 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC12660641/), the dated comparisons are more informative.

| Reported milestones | Possible elapsed days |
|---|---:|
| Enlarging bilateral lung lesions in August 2019 to pelvic surgery in October 2019 | 31–91 |
| Surgery to CT showing smaller lesions in January 2020 | 62–122 |
| Surgery to scan showing disappearance of the previously described nodules in May 2020 | 183–243 |

The ranges allow any calendar day in each named month. The last dated report of enlargement came **at least 31 days before surgery**. Shrinkage could already have started by the operation. The interval to a scan showing improvement cannot establish when the improvement started. The two panels in Image 3 span August 2019 to November 2024. The January and May observations come from the text.

The authors report prior systemic treatment including immunotherapy, trabectedin until August 2018 and a decision against further systemic therapy in April 2019. The 18 cm dimension in August 2019 is for the perineal mass. The imaging history gives no paired diameters for the same lung nodules across surgery. Prior treatment, change unrelated to the procedure and an effect of surgery cannot be distinguished. Disappearance on imaging does not prove elimination of all tumor cells.

## Which references represent another case?

The [citation ledger](citing.json) reconciles ten distinct titles across Semantic Scholar (10), OpenAlex (8), Europe PMC (7) and OpenCitations (6) on 14 December 2026. Only one of these ten titles supplied another reported course of pulmonary regression in metastatic EMC in the material checked.

- Carroll describes a separate clinical course and cites Kinoshita as reference 17. [Zhang, Discussion, reference 16](https://pmc.ncbi.nlm.nih.gov/articles/PMC6011095/), [Mizuno, Discussion, reference 12](https://pmc.ncbi.nlm.nih.gov/articles/PMC6547297/) and [Gannon, reference 22](https://pmc.ncbi.nlm.nih.gov/articles/PMC13179007/) supply no new paired lung measurements for Kinoshita. The review's pooled sarcoma numbers cannot be assigned to EMC.
- [Bounniyt, p. 2 and reference 11](https://doi.org/10.4172/2167-0870.1000332) discusses the earlier regression. In the authors' own case, staging showed lung and bone metastases. The team recommended palliative chemotherapy and reported death two months after treatment began. It supplies no serial lung endpoint or regimen. Death alone cannot establish pulmonary progression.
- [Endicott, indexed abstract](https://doi.org/10.5430/jst.v6n1p18) concerns a primary pulmonary tumor. The full text was unavailable. The remaining titles concern other diagnoses including a primary pulmonary myxoid sarcoma screened by title alone.

## Japanese reports and remaining gaps

- The [Japanese 2010 report](https://doi.org/10.11359/chubu.2010.397) concerns spontaneous regression of a lung metastasis from chondrosarcoma. Its title and [Japan Link Center metadata](https://api.japanlinkcenter.org/dois/10.11359/chubu.2010.397) do not specify EMC. The PDF link returned a subscription sign-in. Keep the subtype unresolved.
- A search using 骨外性粘液性軟骨肉腫 instead of 骨外性粘液型軟骨肉腫 recovered the same **treated** 1987 report by 山本正洋, [化学療法が肺転移に著効を示した骨外性粘液性軟骨肉腫の1例](https://cir.nii.ac.jp/crid/1573105975743576576), 東北整災紀要 31, p. 182. [Yoshino, p. 282, reference 5](https://www.jstage.jst.go.jp/article/skincancer1986/17/3/17_3_279/_pdf#page=4) supplies the drug names cisplatin and doxorubicin. The [serial catalogue](https://ci.nii.ac.jp/ncid/AN00167987) lists volume 31 within holdings at Tohoku University Medical Library (runs 21–43 and 1–46) and Akita University medical branch (17–47). These catalogue entries could guide lawful library retrieval. They give no measurements or proof of page availability. The original is still needed.
- [Search receipts](sources.json) record the December 14 cutoff, queries and cached checks. Across CiNii and J-STAGE, search terms included 肺転移, 自然消退, 自然退縮, author names and variant histology labels. The [CiNii English title](https://cir.nii.ac.jp/crid/1363388845802251904) and OpenAIRE point back to the indexed report. No usable legend or new follow-up was recovered. Failed routes cannot establish absence.
- An expanded Europe PMC query returned five conference volumes. In the [term screen](meetings.json), the nearest disease and regression phrases were over 78,000 characters apart in every volume. This is a retrieval check only. Unmatched wording, image-only text and pooled proceedings from the earlier search remain pending. No exhaustive review is claimed.

**Decision.** Shelve a standalone comparison against spontaneous regression. Retain these examples as cautions for interpreting treatment timing. Reopen first if the full Kinoshita legend or report becomes accessible. Check which lung nodules were sampled or removed, their sizes and scan dates relative to biopsy and surgery, and whether the same targets remained measurable.

Run `python check.py` for date bounds and citation counts. Add `--meetings` to retrieve the five public volumes and repeat the term screen with Poppler's pdftotext. The optional `--cache DIRECTORY` verifies cached source files named by receipt key, including the article identifier linking the images. All checks here were AI-assisted. Human review of the images, clinical interpretation and Japanese text is pending.
