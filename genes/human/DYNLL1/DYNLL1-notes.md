## Manual review notes

Perplexity-lite deep research was unavailable in this workspace, so this review used manual evidence
notes against the fetched GOA, UniProt, PANTHER phylogeny and publication cache.

- DYNLL1 is a cytoplasmic LC8 dynein light-chain/adaptor subunit in `PTHR11886:SF91`. The
  `GO:0005868` and `GO:0045505` IBA rows are biologically safe for DYNLL1, but the PAINT IBDs at
  `PTN004317989` are deeper than the DYNLL1/DYNLL2 cytoplasmic LC8 branch.
- He et al. and Ronato et al. support a dynein-independent DYNLL1 role at DNA double-strand breaks:
  DYNLL1 binds MRE11 and blocks MRE11-dependent DNA end resection, with TP53BP1 recruiting DYNLL1 to
  a subset of breaks.
- Dunsch et al. support the mitotic CHICA-HMMR adaptor rows; Di Bartolomeo et al. support the
  contextual AMBRA1/dynein cytoskeletal interaction; and Jung et al. support the contextual
  IkappaBalpha phosphorylation row.
- The `GO:0035721` and `GO:0044458` IBA rows both come from a single mouse Dynll1 ciliary seed placed
  thirteen steps below the Deuterostomia IBD. Because that seed is a near-identical mouse ortholog
  across later duplications of DYNLL1, the human rows were kept as non-core while the family review
  records that the Deuterostomia IBD itself may still be too broad.
- PMID:18084006 could not be fetched during this pass, so DYNLL1 mitochondrion rows that depend on
  the apoptosis-translocation paper were left `UNDECIDED`.
