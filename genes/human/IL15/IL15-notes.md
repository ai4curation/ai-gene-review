# IL15 notes

## Falcon integration, 2026-05-12

- Falcon deep research frames IL15 as a common gamma-chain cytokine that is usually delivered by IL15RA-dependent trans-presentation rather than only as freely soluble cytokine: "an IL-15-presenting cell displays a membrane IL-15/IL-15Ralpha complex that stimulates neighboring lymphocytes through IL2RB/IL2RG" [file:human/IL15/IL15-deep-research-falcon.md].
- The most informative MF term beyond generic cytokine activity is interleukin-15 receptor binding. Generic protein binding annotations remain over-annotated because the curated biology is IL15RA binding plus recruitment of IL2RB/IL2RG [file:human/IL15/IL15-deep-research-falcon.md].
- Added NEW BP terms for NK-cell proliferation/activation, B-cell proliferation/immunoglobulin production, and neutrophil chemotaxis because the existing broad cell proliferation and immune response annotations obscure these assayed cell-type-specific functions [file:human/IL15/IL15-deep-research-falcon.md].
- Retained isoform-specific cellular component interpretation: IL15-S48AA is the secreted form, while IL15-S21AA is intracellular with cytoplasm/nucleus localization, matching the existing UniProt-based review text [UniProtKB:P40933; file:human/IL15/IL15-deep-research-falcon.md].

## 2026-11-24 ORGANELLES endosome batch 2

- Two GO:0005768 endosome rows, both TAS: Reactome R-HSA-8983335 and PMID:10851076 (PINC).
  No stage rows.
- Reactome's event summary repeats the abstract of Dubois et al. 2002 (fetched as
  PMID:12433361, abstract only; the summary dates it 2000): [source: PMID:12433361 "The formation of IL-15/IL-15Ralpha complexes on cell surfaces induces a trans-endosomal recycling of IL-15"].
  PMID:10851076 (abstract only) sees IL15 in early endosomes of CD34+ progenitors by confocal
  microscopy, with no marker named.
- Verdict: both rows ACCEPT to KEEP_AS_NON_CORE. The root holds on two independent lines, but
  IL15 is the cargo of IL15RA recycling and of secretion; its cytokine activity is at the cell
  surface. ACCEPT (core) was weighed, since recycling sustains trans-presentation, and not
  taken. No stage row: the lines name no shared stage and no marker.
- Replaced the title-only supporting_text quotes on the PMID:10851076 endosome row with an
  abstract quote; the other PMID:10851076 rows (Golgi, cytoplasm, extracellular space) were not
  touched.
