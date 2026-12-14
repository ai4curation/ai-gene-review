# C. glabrata HRI1 notes

## Scope

HRI1 is CAGL0I00462g / Q6FR71 in Nakaseomyces glabratus CBS 138. The
current GOA file has CGD no-data root annotations for molecular function and
biological process, UniProtKB-SubCell by-similarity `GO:0005634 nucleus` and
`GO:0005737 cytoplasm` IEA rows, EnsemblFungi Compara IEA rows to
`GO:0005789 endoplasmic reticulum membrane` and `GO:0006612 protein targeting
to membrane` from Saccharomyces cerevisiae HRI1 / YLR301W, and a CGD
`GO:0062040 fungal biofilm matrix` IDA row from Goncalves et al. 2021. The
fetched UniProt record has no PANTHER family and the fetched GOA has no IBA
rows, consistent with the organism-wide zero-IBA state for CANGA in the
FungiDB coverage report.

## Evidence Searched

- `just deep-research CANGA HRI1 --provider perplexity` failed before creating
  a provider file with a `Template file not found` error for
  `templates/gene_research_go_focused.md`; a direct `deep-research-client`
  retry with an absolute template path failed with the same error for
  `/srv/home/cmungall/orca/workspaces/ai-gene-review/aigr-ros-eukpath-fungi-slot4/templates/gene_research_go_focused.md`.
  This file therefore records manual notes, not provider deep research.
- Local and web searches for `HRI1`, `Q6FR71` and `CAGL0I00462g` found the C.
  glabrata biofilm-matrix proteome curated by CGD, but no C. glabrata paper
  testing a direct Hri1 binding, catalytic or transporter activity.
- The 2021 Goncalves et al. paper that CGD used for the `GO:0062040` IDA row is
  abstract-only in `PMID_33555340.md`. The abstract verifies that the study
  characterized the C. glabrata biofilm matrix proteome, but it does not name
  HRI1. The exact Hri1 peptide or table hit remains a full-text request against
  the article tables or supplement.
- The EnsemblFungi rows to `GO:0005789 endoplasmic reticulum membrane` and
  `GO:0006612 protein targeting to membrane` point to S. cerevisiae Hri1/Q05905
  and SGD `YLR301W`. Current QuickGO rows for Q05905 trace the ER-membrane and
  protein-targeting annotations to PMID:12518317 with SGD `S000004283`, SEC72,
  as the `WITH/FROM` partner. The abstract of PMID:12518317 supports an in vivo
  physical interaction between Hri1/YLR301W and Sec72; it does not show a C.
  glabrata HRI1 function.
- The UniProt `SUBCELLULAR LOCATION: Cytoplasm. Nucleus.` statement on Q6FR71
  is inferred by homology, and the fetched flat file and current UniProt JSON do
  not expose the ortholog behind that `ECO:0000250` assertion. The current
  Q05905 JSON says S. cerevisiae Hri1 is cytoplasmic and nuclear from the Huh et
  al. whole-genome GFP-localization study.

## Annotation Decisions

- Accept the `GO:0062040 fungal biofilm matrix` IDA. The exact Goncalves et al.
  Hri1 evidence is not visible in our abstract-only cache, but the paper is the
  intended C. glabrata matrix-proteomics study.
- Keep the `GO:0005789 endoplasmic reticulum membrane` IEA as non-core. This
  projection is plausible because the S. cerevisiae donor row rests on a Sec72
  interaction, but the exact C. glabrata evidence is currently limited to
  biofilm-matrix proteomics.
- Mark the `GO:0006612 protein targeting to membrane` IEA as over-annotated.
  The donor row is physical-interaction evidence for S. cerevisiae Hri1, while
  neither S. cerevisiae nor C. glabrata has a molecular function for Hri1 and
  there is no C. glabrata HRI1 perturbation assay.
- Keep the nucleus IEA as non-core and mark the cytoplasm IEA as too general.
  Both locations come from UniProt by-similarity statements, and cytoplasm is
  less precise than the plausible ER-membrane row.
- Accept the molecular-function ND as a true gap. The C. glabrata HRI1
  matrix-proteomics paper detects the protein but does not assay or infer a
  direct binding, catalytic or transporter activity.
- Accept the biological-process ND as a true gap. The C. glabrata paper is a
  localization-style study, and the ortholog-based protein-targeting row is not
  exact-species literature that makes CGD's ND stale.
