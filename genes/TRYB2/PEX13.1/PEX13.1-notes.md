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

## Verification of the localization evidence

- The atlas identifies the cell line and tag strategy. “We used the SmOxP9 line, which expresses T7 polymerase and Tet repressor74.” “We generated cell lines and microscopy data in the procyclic life cycle stage by endogenous N- or C-terminal tagging, using the workflow outlined in the project announcement12.” [PMID:36804636]. TableS3 A241 identifies `Tb927.10.14720`. N241 (C-terminal) reads `glycosome`; Y241 (N-terminal) reads `Golgi apparatus[50%],glycosome[50%,weak]`. Both P241 and AA241, the respective faint classifications, are `n`. The weaker signal in Y241 is glycosomal. “The ‘weak’ modifier was reserved for localizations with signal comparable to background auto-fluorescence (Supplementary Table 2).” [PMID:36804636]. Independent support for the glycosome membrane comes from the original GFP and fractionation study. “The localization of T. brucei PEX13 in the glycosomal membrane was confirmed by expression of a fusion construct with Green Fluorescent Protein, and western blot analysis of purified organelles and membranes.” [PMID:19185591].
- The ER assignment depends on condition and assay. “Interestingly, when cells were grown in low glucose media, TbPex13.1 was no longer detected in fractions harboring other glycosome‐resident proteins (Fig. 1A, right panel). Instead, the protein was found in higher fractions (26–30), which also contained the ER resident protein BiP.” [PMID:27339640]. In cells expressing HA-tagged TbPex13.1 the two organelle markers overlap. “In low glucose conditions, BiP staining was no longer reticular but contained within discrete areas of the cell that labeled with antibodies that recognize HATbPex13.1 and aldolase (Fig. 4B).” [PMID:27339640]. The fractionation therefore distinguishes the low-glucose pool more clearly than the HA images.
