# Manual deep research for LEIMA P45520

Perplexity deep research was unavailable in this runtime, so the relevant
evidence was assembled manually from cached publications and local database
records.

## Direct L. major actin evidence

- PMID:8112581 cloned and sequenced the single-copy `L. major` actin gene.
- PMID:35705539 purified the `L. major` LmjF.04.1230 actin product, showed that
  it can polymerize into long filaments, measured unusually rapid
  depolymerization from both filament ends, and solved cryo-EM structures of
  ADP, ADP-Pi and cofilin-bound Leishmania actin filaments.
- PMID:38340794 solved the 2.2 A crystal structure of `L. major` ATP-actin in a
  1:1 complex with `L. major` profilin and showed that Leishmania profilin uses
  a parasite-specific WH2-like motif to strengthen actin monomer binding and
  promote actin nucleotide exchange.

## Ortholog and synthesis evidence

- PMID:14747148 localized `L. donovani` actin with antibodies raised against
  recombinant LdACT and found broad subcellular distribution, including the
  flagellum, flagellar pocket, nucleus, kinetoplast and several membrane faces.
- PMID:18539603 purified His-tagged recombinant `L. donovani` actin and found
  noncanonical polymerization and ATPase properties. The later untagged
  `L. major` filament paper is stronger direct support for P45520.
- PMID:20147461 showed that `L. donovani` actin can bind and nick kinetoplast DNA
  in vitro and can interact with bacterial type II topoisomerase; this makes
  kDNA remodeling an open candidate function for `L. major` actin.
- PMID:41011848 reviews Leishmania actin and actin-binding proteins and is useful
  for open questions, especially the unresolved mechanisms of actin nucleation
  and the limited evidence from disease-stage amastigotes.

## PAINT and GOA

The L. major P45520 UniProt record places the protein in PANTHER family
PTHR11937. That family groups conventional actins with diverse actin-related
proteins. The PAINT snapshot records a GO:0005200 IBD on ancestral actin-fold
node PTN000940351, downstream IRD losses in ARP clades, and a GO:0015629 actin
cytoskeleton IBD on conventional-actin node PTN002631484. P45520 appears in
`PTHR11937-entries.csv`, but `just paint-losses LEIMA P45520` reports that the
accession is not a leaf of the cached PTHR11937 tree, so any absent IBA rows are
best treated as an accession/tree-scope query rather than a concrete PAINT node
defect.
