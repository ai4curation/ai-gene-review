# DDI1 manual deep-research fallback

Falcon and Perplexity-lite deep research were unavailable for LEIMA I7HUG0 on
2026-12-11, so this file records the manual evidence survey used for the review.

## Primary L. major papers

- PMID:22933181, Perteguer et al. 2013: cloned the L. major DDI1 cDNA, expressed
  recombinant DDI1 in baculovirus/insect cells, and showed aspartyl-proteinase
  activity against synthetic A2-family substrates under acidic conditions. The
  abstract reports inhibition of the proteolytic activity by aspartyl-proteinase
  inhibitors.
- PMID:21266539, White et al. 2011: amplified the L. major Friedlin DDI1
  coding region and expressed it in a Saccharomyces cerevisiae ddi1 knockout.
  L. major DDI1 restored low protein secretion; an active-site Asp mutant failed
  to restore that phenotype, and inhibitors blocked the effect of wild-type
  L. major DDI1 in the yeast assay. The paper explicitly describes the assay as
  indirect because a kinetic assay with purified recombinant DDI1 was not yet
  successful.
- PMID:30186740, Kumar and Suguna 2018: solved two L. major DDI1
  retropepsin-like domain crystal structures, deposited as PDB 5YS4 and 5YQ8,
  and showed a DDI1-RVP dimer with an ordered flap region in one crystal form.
  The authors note that the L. major structure preserves the fold, catalytic
  motif and hydrophobic substrate-binding cavity of HIV-1 protease but has a
  larger, flexible binding cavity, and they leave the endogenous L. major
  substrate open.

## Propagation and localization

- InterPro IPR019103 maps to GO:0004190 aspartic-type endopeptidase activity
  and GO:0006508 proteolysis for I7HUG0; the biochemical literature supports
  those assignments.
- PTHR12917 has PTN000308560 IBD rows for GO:0005737 cytoplasm, GO:0004190
  aspartic-type endopeptidase activity and GO:0006508 proteolysis at the
  eukaryotic root, but L. major receives no GO-Central IBA rows in the current
  GOA export. That is a candidate PAINT/GO-Central taxon-scope issue rather
  than evidence against the activity/process terms.
- UniProt localizes I7HUG0 to cytoplasm by similarity to S. cerevisiae DDI1
  (P40087). No direct L. major localization assay was found, so cytoplasm is
  best kept as non-core broad context.
