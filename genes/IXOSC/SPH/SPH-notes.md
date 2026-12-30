# SPH curation notes

## Setup

- `just fetch-gene IXOSC Q202J4 --uniprot-id Q202J4 --alias SPH` created the
  SPH seed review, GOA and UniProt files.
- `just deep-research-falcon IXOSC SPH --fallback perplexity-lite` could not run
  because the Falcon and Perplexity providers are unavailable in this
  environment. `just deep-research-claude-code IXOSC SPH` was attempted next,
  but the deep-research client reported that the `claude_code` provider was not
  logged in, so this review uses manual full-text literature triage instead of
  a provider-generated deep-research artifact.
- `just fetch-gene-pmids IXOSC SPH` found no PMID rows in the seeded GOA review.
  PMID:19292772 and PMID:32656091 were cached manually for the direct IsSMase
  literature.
- `just paint-losses IXOSC SPH` reported that Q202J4 is not a leaf of PANTHER
  PTHR43805, so no IRD or IKR loss can be checked on the SPH lineage.
- `just phylo IXOSC SPH` could not run because
  `.cache/panther_release/PANTHER19.0.sqlite` is absent in this checkout. The
  review has no IBA rows, so there is no row-level PAINT node to judge.

## Literature and database triage

Q202J4 is the reviewed I. scapularis SPH/IsSMase accession for GenBank
ABD73957. UniProt curates a 364-amino-acid secreted precursor with a predicted
residue 1-17 signal peptide and a mature residue 18-364 dermonecrotic toxin SPH
chain, assigns the entry to PLC-like phosphodiesterase TIM-barrel signature
IPR017946, SPH family signature IPR064083, Pfam PF31089 and PANTHER PTHR43805,
and gives the entry a similarity-based EC 4.6.1.- assignment.

The direct Alarcon-Chaidez et al. paper cloned the Q202J4 cDNA from a salivary
gland library, expressed secreted V5/His-tagged IsSMase in insect cells, and
showed Mg2+-dependent neutral choline release from sphingomyelin. The same
paper showed that recombinant IsSMase injected with antigen drives mouse
CD4-positive T cells to express IL-4, and that this Th2-skewing effect persists
after freeze-thaw treatment removes detectable activity in the coupled Amplex
Red sphingomyelinase assay.

The Amplex Red sphingomyelinase assay establishes cleavage of the
phosphocholine headgroup but not the identity of the second product. UniProt now
curates dermonecrotic toxins as intramolecular transphosphatidylases that form
cyclic phosphate products, based on product-resolved Lajoie studies of
Loxosceles enzymes. Because Q202J4's own product profile has not been assayed,
this review keeps sphingomyelin catabolism as the supported process but treats
the InterPro2GO hydrolase activity as over-specific for SPH.

Regmi et al. used the ABD73957/IsSMase sequence in a later Langat-virus study.
LGTV reduced IsSMase transcript, protein and choline-release activity in infected
I. scapularis nymphs and ISE6 tick cells, and GW4869 treatment reduced viral
loads while restoring IsSMase abundance and activity. Those data support a
relationship between IsSMase and tick-cell sphingomyelin levels during viral
infection, but they do not identify a different direct molecular activity for
SPH.

No candidate PAINT request is recorded because Q202J4 currently has a PANTHER
family assignment but is not a leaf in the locally queryable PTHR43805 tree, so
the missing IBA is a classification/tree-membership gap rather than a visible
PAINT propagation gap for a reviewed leaf.
