# PEX13.1 - Trypanosoma brucei TREU927 - curation notes

Automated deep research was not retried in this workspace because the REL2 run
had already established that `falcon`, `perplexity-lite`, and `claude_code` were
unavailable. This review uses manual literature review of the GOA-cited cached
papers instead.

## Key findings

- PEX13.1 is the original unusual Trypanosoma brucei PEX13 glycosomal membrane
  protein. The abstract-only Verplaetse et al. cache supports glycosome membrane
  localization, PEX5 and PEX14 binding, and an RNAi phenotype that missorts
  glycosomal matrix proteins and kills parasites.
- Because PEX13.1's cytosolic C-terminal half binds both PEX5 and PEX14, it
  supports an explicit `GO:0030674` protein-macromolecule adaptor activity row
  for coupling the PTS1 receptor to the glycosomal membrane docking complex.
- Bauer et al. found that PEX13.1 is glycosomal in glucose-rich procyclic
  medium and shifts to an ER-associated pool under low glucose in endogenous
  Optiprep gradients that separate glycosome-rich fractions from lighter,
  BiP-containing fractions [PMID:27339640, "Instead, the protein was found in
  higher fractions (26–30), which also contained the ER resident protein BiP."].
  Both the endoplasmic reticulum and endoplasmic reticulum membrane rows are
  therefore kept as real but non-core locations. The low-glucose HA-tagged IFA
  line is treated as secondary because the transgenic low-glucose cells also
  relocalized BiP and aldolase into the same foci.
- Crowe et al. resolved glycosomal membrane complexes containing PEX13.1,
  PEX13.2, and PEX14, confirming importomer membership.
- The Erben et al. tethering-screen row is over-annotated for PEX13.1. The paper
  itself treats peroxin RNA binding as surprising, and no follow-up establishes a
  physiological mRNA-regulatory role for a glycosome import-channel subunit.
- Live TrypTag JSON for Tb927.10.14720 lists N-terminal localisations Golgi
  apparatus, 50%, and glycosome, 50%, weak; the C-terminal localisation is
  glycosome with a C-terminal targeting warning.
- The UniProt record has no `DR   PANTHER` line for PEX13.1. No candidate
  PAINT request is recorded for this gene.
