# DDI1 notes

## Literature and evidence

- The automated deep-research providers were unavailable, so this review used the
  reviewed UniProt record, cached publications PMID:22933181, PMID:21266539 and
  PMID:30186740, and the local PTHR12917 PAINT files.
- Perteguer et al. 2013 reported baculovirus/insect-cell expression and
  biochemical analysis of recombinant L. major DDI1 and concluded that the
  protein is a functional aspartyl proteinase in L. major.
- White et al. 2011 expressed full-length L. major DDI1 in a yeast ddi1
  knockout: the wild-type L. major gene restored low protein secretion, and
  mutating the putative active-site Asp abolished complementation.
- Kumar and Suguna 2018 solved L. major DDI1 retropepsin-like domain structures
  from full-length and truncated constructs, giving structural support for the
  conserved aspartic-protease fold and dimer architecture.

## PAINT scope

Candidate IBA scope query, not an asserted PAINT defect: I7HUG0 is a reviewed
L. major PTHR12917:SF1 member, and PTHR12917 has eukaryotic-root IBD rows for
aspartic-type endopeptidase activity, proteolysis and cytoplasm at PTN000308560,
but L. major receives InterPro-backed GO_REF rows rather than GO-Central IBA
rows for the matching activity and process.

The cytoplasm IBD is broader than the unresolved in vivo L. major compartment,
so the most useful PAINT export request is for GO:0004190 and GO:0006508.
