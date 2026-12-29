# Curation Notes: Saccharomyces cerevisiae SGF11 (`UniProtKB:Q03067`)

## Summary & Structural Anchor Role
- **Gene / Protein**: `SGF11` (`YPL047W`; `SGD:S000005968`; `UniProtKB:Q03067`, sequence version 1, 99 aa; classified in `PANTHER:PTHR46367:SF1` via UniProt/InterPro HMM scan, out-of-tree in PANTHER 19.0 reference proteome slice).
- **Structural Anchor Coordinates (`survey.tsv`, `PDB:3KIK`, `PDB:3MHH`, `PDB:3MHS`, `PDB:4ZUX`)**:
  1. **N-terminal Sus1-binding alpha-helix** (residues 4-44; `PDB:3KIK`, `PMID:20007317`), clamped onto the `Ubp8` ZnF-UBP domain by `Sus1` (`UniProtKB:Q6WNK7`) in the DUBm assembly lobe.
  2. **Sgf73-contacting linker** (`57:DING`), bridging the assembly and catalytic lobes across `Sgf73` (`1-104`).
  3. **C-terminal `ZnF-Sgf11` C2HC zinc finger**: `Cys73`, `Cys76`, `His88`, `Cys92` (`73-92:CENCGRDVSANRLAAHLQRC`; UniProt `FT ZN_FING 71..92` starts at `Pro71`), binding next to the `Ubp8` catalytic cleft to stabilize active-site loops (`PMID:20395473`, `PMID:20434206`) and presenting the solvent-exposed basic triad `Arg78`, `Arg84`, `Arg91` that docks directly into the nucleosome H2A/H2B acidic patch (`H2A-Glu64`, `H2B-Glu107`, `H2A-Glu61`) in `PDB:4ZUX` (`PMID:26912860`).
  4. Lacks the C-terminal `SCA7` domain (`SCA7 = NONE`), a secondary loss across Dikarya fungi.

## Key Literature Synthesis
- **Discovery in SAGA & SLIK (`PMID:15282323`, `PMID:15506919`, `PMID:15647753`, `PMID:33864814`)**: Powell et al. (`PMID:15282323`) and Sanders et al. (`PMID:15506919`) identified Ypl047wp (`Sgf11`) as an integral subunit of SAGA; `PMID:33864814` confirmed identical subunit architecture and DUB kinetics in SLIK (`GO:0046695`).
- **Discrete Ubp8-Sgf11 H2B deubiquitination module (`PMID:15657441`, `PMID:15657442`, `PMID:18488019`)**: Ingvarsdottir et al. (`PMID:15657441`) and Lee et al. (`PMID:15657442`) showed Sgf11 is required for Ubp8 association with SAGA and for histone H2B deubiquitination in vivo; Kohler et al. (`PMID:18488019`) reconstituted the minimal `Ubp8`-`Sgf11`-`Sus1`-`Sgf73(1-104)` heterotetrameric DUBm and demonstrated cooperative allosteric activation of `Ubp8` enzymatic activity.
- **High-resolution crystal structures (`PMID:20007317`, `PMID:20395473`, `PMID:20434206`, `PMID:22771212`, `PMID:26912860`)**: Established atomic coordinates for `Sus1`-`Sgf11` (`PDB:3KIK`), apo and ubiquitin-aldehyde-bound `DUBm` (`PDB:3MHH`, `PDB:3MHS`), and `DUBm` bound to H2Bub1-monoubiquitinated nucleosomes (`PDB:4ZUX`), proving `Sgf11` acts both as an allosteric `Ubp8` activator (`GO:0035800`) and as the direct nucleosome acidic-patch docking subunit (`GO:0031491` `nucleosome binding`).

## Audit of SGD Gene Description (`SGF11-deep-research-sgd.md`)
- **Text**: *"Integral subunit of SAGA histone acetyltransferase complex; regulates transcription of a subset of SAGA-regulated genes, required for the Ubp8p association with SAGA and for H2B deubiquitylation"*
- **Verdict**: `relevance: HIGH`, `correctness: VERIFIED` — concise, completely accurate summary directly traceable to `PMID:15282323` and `PMID:15657441` (no false or outdated claims).

## Existing Annotation Decisions (23 GOA Rows)
- **Core Retained (`ACCEPT`)**: `GO:0000124` (`SAGA complex`), `GO:0046695` (`SLIK (SAGA-like) complex`), `GO:0071819` (`DUBm complex`), `GO:0003713` (`transcription coactivator activity`), `GO:0005634` (`nucleus`), `GO:0006357` (`regulation of transcription by RNA polymerase II`), `GO:0008270` (`zinc ion binding`), and `GO:0045893` (`positive regulation of DNA-templated transcription`).
- **`MODIFY`**: `GO:0008047` (`enzyme activator activity`, `IDA` `PMID:18488019`) -> `GO:0035800` (`deubiquitinase activator activity`), refining the general parent to the exact child term supported by `PMID:18488019`, `PMID:20395473`, and `PMID:20434206`.
- **`TOO_GENERAL`**: `GO:0070461` (`SAGA-type complex`, `ARBA:ARBA00029111` `IEA`) — subsumed by `GO:0000124` (`SAGA complex`) and `GO:0046695` (`SLIK (SAGA-like) complex`).
- **`REMOVE`**: 5 `GO:0005515` (`protein binding`) `IPI` rows with `Sus1` (`UniProtKB:Q6WNK7`: `PMID:20007317`, `PMID:20434206`, `PMID:21734642`, `PMID:22771212`, `PMID:37968396`) under the generic `GO:0005515` policy, as stoichiometric assembly with Sus1 inside the heterotetrameric DUBm is captured by `GO:0071819` (`DUBm complex`).
- **Proposed `NEW` Annotations**: `GO:0035520` (`monoubiquitinated protein deubiquitination`, `IMP`, `PMID:15657441`) and `GO:0031491` (`nucleosome binding`, `IDA`, `PMID:26912860`).
