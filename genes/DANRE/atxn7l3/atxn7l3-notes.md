# Curation Notes: Zebrafish atxn7l3 (`UniProtKB:A1L209`)

## Summary & Teleost Paralog Context
- **Gene / Protein**: `atxn7l3` (Ataxin-7-like protein 3; `UniProtKB:A1L209`, `ZFIN:ZDB-GENE-050419-163`, sequence version 1, 367 aa; `PANTHER:PTHR46367:SF1`, leaf `PTN000912798`).
- **Phylogenetic Placement & Domain Architecture (`PTHR46367-tree-nodes.yaml`, `survey.tsv`)**:
  - Within teleosts, an Actinopterygii/Clupeocephala duplication (`PTN009197449`) splits full-length canonical `atxn7l3` (`A1L209`, 367 aa, leaf `PTN000912798`) from shorter `atxn7l3b`-like paralogs (`E7FC00` 175 aa `si:dkey-4c23.7` at `PTN002495524` and `A0A8M2B264` 217 aa `zgc:158654` at `PTN001319950`) that lack the C-terminal `SCA7` domain.
  - `A1L209` retains the complete canonical vertebrate ATXN7L3 architecture:
    - N-terminal ENY2/Sus1-binding assembly helix + conserved `67:PGVDIFG` Sgf73/ATXN7-linker motif.
    - `ZnF-Sgf11` C2HC zinc finger (`Cys86`, `Cys89`, `His101`, `Cys105`; `86-105:CPNCSRSIAASRFAPHLEKC`) with 100% conservation of the nucleosome H2A/H2B acidic-patch-docking basic triad (`Arg91`, `Arg97`, `Lys104`).
    - C-terminal `SCA7` atypical C3H zinc finger (`Cys212`, `Cys223`, `Cys229`, `His232`; `212-232:CGVVSEHTKKMCTRSQRCPQH`).
- **Experimental Status**: `A1L209` comes from the NIH Zebrafish Gene Collection full-length cDNA (`BC095377`, `PMID:12477932`) without dedicated biochemical or genetic perturbation studies in *Danio rerio*; all 15 GOA rows are computational/orthology transfers (`IBA`, `ISS`, `IEA`).

## Existing Annotation Decisions (15 GOA Rows)
- **Core Retained (`ACCEPT`)**:
  - `GO:0000124` (`SAGA complex`, `IBA` + `IEA` + `ISS`)
  - `GO:0071819` (`DUBm complex`, `IBA` + `IEA`)
  - `GO:0003713` (`transcription coactivator activity`, `IBA` + `IEA` + `ISS`)
  - `GO:0005634` (`nucleus`, `IEA`)
  - `GO:0006357` (`regulation of transcription by RNA polymerase II`, `IBA`)
  - `GO:0008270` (`zinc ion binding`, `IEA`) — backed by dual `ZnF-Sgf11` (`C86,C89,H101,C105`) and `SCA7` (`C212,C223,C229,H232`) zinc fingers.
  - `GO:0045893` (`positive regulation of DNA-templated transcription`, `IBA` + `IEA` + `ISS`)
- **`TOO_GENERAL`**:
  - `GO:0070461` (`SAGA-type complex`, `ARBA:ARBA00029111` `IEA`) — umbrella parent term subsumed by `GO:0000124` (`SAGA complex`).
- **Proposed `NEW` Annotation**:
  - `GO:0031491` (`nucleosome binding`, `ISS` with `UniProtKB:Q03067`, `PMID:26912860`) — zebrafish `A1L209` retains all three basic nucleosome acidic-patch-docking residues (`Arg91`, `Arg97`, `Lys104`).
