# SWN (SWINGER / EZA1) curation notes

## Session 2026-10-06 (vernalization_flc_silencing module follow-up)

- Q9ZSM8, At4g02020. The UniProt primary name is EZA1; gene_symbol is SWN (TAIR name; a UniProt synonym), matching the folder.
- PHD-PRC2 E(z) subunit: [source: PMID:18854416 "a PHD-PRC2 complex forms composed of core PRC2 components (VRN2, SWINGER"].
- Redundancy with MEA in the gametophyte: [source: PMID:16924116 "MEA and SWN perform partially redundant functions in controlling the initiation of endosperm development before fertilization in Arabidopsis."]
- H3K27me3 deposition: [source: PMID:35394700 "HXK1 is required for CLF- and SWN-mediated histone H3 lysine 27 (H3K27me3) deposition"].

## Decisions
- Plasmodesma HDA (PD proteome) -> REMOVE. This nuclear PRC2 enzyme is very likely a contaminant: [source: PMID:21533090 "still has a significant number (35%) of putative cytoplasmic contaminants"].
- Protein-binding rows -> REMOVE. NEW ESC/E(Z) complex.

## 2026-12-04: re-review of REMOVE actions

- Plasmodesma HDA is now MARK_AS_OVER_ANNOTATED, not REMOVE: the detection is real and the paper itself limits what it shows [source: PMID:21533090 "still has a significant number (35%) of putative cytoplasmic contaminants"].
