# Dae2 notes

- `just fetch-gene IXOSC A0ACM8F717 --alias Dae2` seeded a current PalLabHiFi
  I. scapularis Dae2 folder from UniProt accession A0ACM8F717. UniProt maps the
  entry to RefSeq `XP_040077735.1`; Guizzo et al. list `XP_040077735.1` as the
  abundant I. scapularis Dae2-type1 ortholog in their Table 3, which bridges the
  current LOC120849570 model to the older Dae2Is literature.
- The GOA file has no existing GO annotations, so there were no seeded rows to
  adjudicate. This entry also has no PANTHER family cross-reference in UniProt,
  so the zero-IBA state is a family-classification gap rather than a
  tick-specific PAINT propagation gap.
- Perplexity deep research was unavailable in this runtime (`Provider
  'perplexity' not available. Available: claude_code`), and `claude_code` would
  be a second agent process. I therefore cached and read the primary open-access
  papers manually: Chou et al. 2015 for Dae2 discovery, peptidoglycan amidase
  activity, salivary-gland/midgut protein detection and the post-engorgement
  Borrelia phenotype; Smith et al. 2016 for host IFN-gamma to tick
  STAT/IGTPase induction of Dae2; Hayes et al. 2020 for expanded
  Gram-positive peptidoglycan hydrolysis, direct killing of mammalian skin
  commensals, saliva secretion and Staphylococcus in vivo phenotypes; and Guizzo
  et al. 2024 for the current `XP_040077735.1` identity.
- `GO:0061785` peptidoglycan endopeptidase activity is the best existing MF
  term. Dae2 began as a Tae2-family amidase acting on mDAP-containing PG and was
  later shown to hydrolyze lysine-containing Staphylococcus peptidoglycan too,
  so an overly bond-specific new term would be premature.
- The Dae2Is C43 catalytic cysteine from Chou et al. corresponds to C38 in the
  A0ACM8F717 sequence. A0ACM8F717 is five residues shorter upstream of the
  IGCSD motif, but that difference sits inside the predicted N-terminal signal
  peptide, and the motif itself is intact immediately downstream of the
  predicted cleavage site. This is a numbering correspondence rather than
  enough evidence for a gene_model_issues entry.
- Dae2 directly kills Staphylococcus epidermidis, Staphylococcus hominis and
  Corynebacterium propinquum in vitro, and its knockdown or antibody
  neutralization raises Staphylococcus burden during a mouse blood meal.
  Conversely, intact Borrelia burgdorferi is intrinsically resistant to Dae2 in
  vitro even though Dae2 can cleave purified B. burgdorferi peptidoglycan.
  Therefore the core process is defense response to Gram-positive bacterium; the
  Borrelia phenotype is real but kept as a mechanistic question rather than a
  direct core process.
