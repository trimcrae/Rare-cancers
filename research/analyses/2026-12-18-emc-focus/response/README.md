---
id: DOC-EMC-RESP31-20261218
title: What did the preoperative treatment reports measure?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Separate pathological response, relapse surveillance and claims about drug activity.
scope: Four partial AI reviews of eligible clinical reports. Human review pending.
audience: [external reviewers, maintainers]
---

# What did the preoperative treatment reports measure?

The [thoracic wall case](https://api.crossref.org/works/10.52768/2379-1039/2159) reports complete pathological response at surgery after radiation, chemotherapy and hyperthermia. The added effect of hyperthermia remains unknown. The [Kochi thigh case](https://api.crossref.org/works/10.4103/joasis.joasis_6_26) reports two years without detected disease after preoperative radiation and excision. These abstracts do not provide a measured imaging response. Publisher access failed for both.

The Kochi abstract extends the question in case29-23. [Bishop, Tables 1–2](https://pmc.ncbi.nlm.nih.gov/articles/PMC7771031/) compared 33 patients receiving combined treatment with eight receiving surgery alone. The difference in ten-year local control favored combined care. Five-year distant metastasis-free survival was 67% versus 75% respectively (P=.91). This agrees with BISHLC-23. The data cannot establish prevention of distant relapse or a surveillance effect.

## Chemotherapy and the foot case

The [foot report, pp27–29](https://saspublishers.com/media/articles/SJMCR_101_27-30.pdf) describes biopsy, preoperative chemotherapy, complete excision, postoperative ifosfamide and radiation. There was no reported recurrence or metastasis at 24 months. No preoperative tumor response is given. The report cites a missing pathology figure and describes EWS rearrangement without establishing its partner.

Its general assertion of no chemotherapy response conflicts with [its own first reference](https://pubmed.ncbi.nlm.nih.gov/11153986/) and [Stacchiotti, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC3879193/). Four assessable patients had RECIST partial responses in the latter. The prose mentions five responses by regimen, but includes discussion of a minor response among patients with stable disease. Use the four table entries without assigning drugs to individual responders. [Patel](https://pubmed.ncbi.nlm.nih.gov/7900708/) and [Drilon](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/) report negative experience. Responses occurred in some series. These data do not establish comparative benefit.

The foot report's symptom and survival citations include [35](https://pubmed.ncbi.nlm.nih.gov/6825046/) and [111](https://pubmed.ncbi.nlm.nih.gov/3697943/) **mesenchymal** chondrosarcomas. Treat the population mismatch as one source problem across outcomes. Withhold those figures for myxoid disease. [Oliveira](https://pubmed.ncbi.nlm.nih.gov/10955458/) also reports 89% vimentin positivity against the report's universal statement.

## Additional thigh case and limits

[Shah, pp1778–81](https://www.msjonline.org/index.php/ijrms/article/download/9581/6537) reports diagnosis after excision without a postoperative observation interval. Its six years concern presentation. The [later citing case, C91](https://doi.org/10.21276/apalm.3332) is clinically distinct. Its numerical fusion frequency cannot be recovered from Shah. The later TAF15 issue remains with safe30-30. The unrelated-looking second citing record in cite21 remains a tracker lead only. No overlap established across the four reports.

Crossref updates searches found none and OpenAlex showed no retraction flags. These checks do not exclude notices elsewhere. Obtain the two inaccessible articles and attachments, foot pathology exhibit and assay, and unresolved original references including Shah's textbooks before closure. Retain as evidence for the systematic review only. No standalone treatment claim or pooled response rate is warranted. See [checks](checks.csv), [coverage](coverage.csv) and [retrieval receipts](sources.json). Run `python check.py` with an optional raw directory.
