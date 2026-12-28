# PEX13.2 - Trypanosoma brucei TREU927 - curation notes

Automated deep research was not retried in this workspace because the REL2 run
had already established that `falcon`, `perplexity-lite`, and `claude_code` were
unavailable. This review uses manual literature review of the GOA-cited cached
papers instead.

## Key findings

- Brennand et al. identified PEX13.2 as a second, divergent kinetoplastid PEX13
  isoform associated with glycosomes. The cache is abstract-only, but it supports
  the glycosome location and RNAi glycosome-biogenesis phenotype.
- Crowe et al. showed that PEX13.2 is an integral glycosome membrane protein,
  interacts with PEX13.1 and PEX14, appears in multiple glycosome membrane
  complexes with PEX13.1/PEX14, and localizes to small peripheral foci that only
  partly overlap PEX13.1.
- PEX13.2 depletion in procyclic cells changes glycosome number, size, and
  density and preferentially disrupts PTS2 reporter import. GO:0044743 is
  therefore too broad and should be replaced by GO:0016560, while the
  glycosome-organization phenotype is kept as non-core because it may be
  downstream of importomer defects.
- The bare PEX13.2-PEX13.1 protein-binding row is removed as uninformative; the
  biologically meaningful complex is the PEX13-PEX14 glycosomal importomer.
- PEX13.2's interaction with PEX13.1 and PEX14 in parasite co-IPs supports an
  explicit `GO:0030674` protein-macromolecule adaptor activity row for its
  accessory role in the PEX13-PEX14 importomer when paired with UniProt's
  curated direct PEX5 interaction from the abstract-only Brennand et al. paper.
  PEX13.2 is not essential for the primary PEX13.1-PEX14 membrane association,
  so the row is grounded as accessory receptor-docking rather than required
  PEX13.1/PEX14 bridging.
- UniProt places PEX13.2 in PANTHER family PTHR19332, but there is no current
  PEX13.2 IBA row. This looks like a candidate PAINT propagation gap for
  kinetoplastid PEX13.2 members.
