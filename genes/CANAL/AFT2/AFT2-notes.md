# AFT2 curation notes

## Evidence checked

- `just fetch-gene CANAL AFT2` created the Q59Z29 UniProt and GOA seed on
  2026-12-07.
- The GOA seed contains 18 rows: three InterPro/GO_REF:0000002 IEA rows, one
  UniProt SubCell nucleus IEA row, one CGD molecular-function ND row, and 13
  CGD rows from PMID:20595261 or PMID:23626810.
- The AFT2 UniProt record has the fungal AFT InterPro signature IPR014842 but
  no PANTHER family, so the review has no PAINT/IBA rows.
- PMID:20595261 is abstract-only in the local cache. The abstract verifies that
  Liang et al. cloned CaAFT2, tested complementation of S. cerevisiae aft1, and
  found AFT2-dependent ferric reductase, peripheral-hypha and virulence
  phenotypes, but it does not expose the full morphogenetic media or any direct
  DNA-binding assay.
- PMID:23626810 is full text in the local cache. Xu et al. used BPS iron
  limitation and AFT2 deletion to show lower cellular iron, altered expression
  of iron-regulon genes, and altered FRP1 and SIT1 promoter reporters.
- Xu et al. localized Aft2-GFP. In normal YPD the fusion was diffuse, and BPS,
  serum and Spider medium shifted the signal to DAPI-stained nuclei.
- Xu et al. showed that aft2/aft2 cells were hypersensitive to high H2O2 and
  accumulated more reactive oxygen species.
- Xu et al. showed context-dependent morphogenesis effects: AFT2 promotes
  invasive filamentation on solid Spider and M199 media but represses liquid
  serum- and Spider-induced hyphal aggregation.
- Xu et al. showed that AFT2 represses flocculation, hydrophobicity and
  polystyrene adhesion; the broad CGD cell-adhesion row was therefore rewritten
  as negative regulation of cell adhesion.
- UniProt's curated Q59Z29 FUNCTION comment claims Aft2 negatively regulates
  MRS4 through a conserved CACCC AFT-type sequence. That claim was recorded as
  an over-specific UniProt statement to check: Xu et al.'s MRS4/CACCC sentence
  is in the Discussion and points to citation 49, while the cached Results
  sections expose no Aft2 ChIP, EMSA or CACCC-mutagenesis assay.
- Deep research was attempted with the `perplexity` provider, but the wrapper
  failed before creating a provider artifact because the configured
  `templates/gene_research_go_focused.md` file was absent.

## Review decisions

- Aft2 is an experimentally supported nuclear transcriptional regulator of the
  iron regulon and of morphogenesis-associated phenotypes, but the full-text
  local papers do not directly assay DNA binding. The InterPro IPR014842
  DNA-binding transcription-factor row was kept as a sequence-based inference
  while the CGD MF ND row was accepted as a gap in direct molecular-function
  evidence.
- The nucleus IDA and UniProt SubCell IEA rows were accepted because Aft2-GFP
  moves into the nucleus under all three assayed regulatory cues.
- Intracellular iron ion homeostasis, cellular response to iron ion starvation
  and oxidative stress rows were kept as central AFT2 biology.
- The GO:0006355 ISS row was narrowed to the supported positive and negative
  RNA-polymerase-II transcription regulatory children to match Aft2's nuclear
  regulatory roles in C. albicans.
- The GO:0007155 cell adhesion row was redirected to GO:0007162 negative
  regulation of cell adhesion because aft2/aft2 loss-of-function cells have
  increased flocculation, hydrophobicity and polystyrene adhesion.
- The generic GO:0009267 and GO:0030447 rows were modified to the starvation-
  and biotic-stimulus filamentous-growth children that CGD also curated from
  the abstract-only 2010 paper.
- AFT2's 2013 liquid-medium phenotype supports a new GO:1900429 negative
  regulation of filamentous growth of a population of unicellular organisms
  annotation alongside the existing positive rows from the 2010 solid colony
  assays.
