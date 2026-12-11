# C. glabrata TDA7 notes

## Scope

TDA7 is CAGL0J11176g / Q6FNJ6 in Nakaseomyces glabratus CBS 138. The current
GOA file has CGD no-data root annotations for molecular function and biological
process, one UniProtKB-SubCell `GO:0005774 vacuolar membrane` IEA row, and one
CGD `GO:0062040 fungal biofilm matrix` IDA row from Goncalves et al. 2021. The
fetched UniProt record has no PANTHER family and the fetched GOA has no IBA
rows, consistent with the organism-wide zero-IBA state for CANGA in the FungiDB
coverage report.

## Evidence Searched

- `just deep-research CANGA TDA7 --provider perplexity` failed before creating
  a provider file because the current branch lacks
  `templates/gene_research_go_focused.md`. This file therefore records manual
  notes, not provider deep research.
- Local and web searches for `TDA7`, `Q6FNJ6` and `CAGL0J11176g` found two C.
  glabrata proteomics studies that list or curate Tda7 in extracellular
  fractions, but no paper testing a Tda7 binding, catalytic or transporter
  activity.
- The 2021 Goncalves et al. paper that CGD used for the `GO:0062040` IDA row is
  abstract-only in `PMID_33555340.md`. The abstract verifies that the study
  characterized the C. glabrata biofilm matrix proteome, but it does not name
  TDA7. The exact Tda7 peptide or table hit remains behind CGD's full-text or
  supplement read.
- El Khoury et al. 2025 is full text in `PMID_40131896.md` and independently
  names Tda7 as a putative adhesin-like protein detected among proteins
  exclusive to virulent fluconazole-exposed clinical isolates' cell-wall
  proteomes. It is still a proteomics paper, not a TDA7 functional assay.
- The UniProt `SUBCELLULAR LOCATION: Vacuole membrane` statement is inferred by
  homology and the UniProt sequence records one predicted transmembrane helix.
  No C. glabrata localization paper directly places Tda7 at the vacuole
  membrane.

## Annotation Decisions

- Accept the `GO:0062040 fungal biofilm matrix` IDA. The exact Goncalves et al.
  Tda7 evidence is not visible in our abstract-only cache, but the paper is the
  intended matrix-proteomics study and the later El Khoury et al. paper provides
  independent support for extracellular recovery of Tda7 from a wall-enriched
  proteome.
- Keep the `GO:0005774 vacuolar membrane` IEA as non-core. This is a plausible
  homology-based location for a single-pass TDA7-family membrane protein, but
  the species-specific C. glabrata evidence is wall or matrix proteomics.
- Accept the molecular-function ND as a true gap. The two C. glabrata TDA7
  proteomics papers detect the protein but do not assay or infer a direct
  binding, catalytic or transporter activity.
- Accept the biological-process ND as a true gap. The two C. glabrata TDA7
  proteomics papers are localization-style studies; neither deletes TDA7,
  perturbs Tda7, or tests a direct biological process for the protein.
