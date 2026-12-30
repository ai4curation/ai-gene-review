# Curation Notes: Mouse Atxn7l3 (`UniProtKB:A2AWT3`)

## Summary & Sequence Conservation
- **Gene / Protein**: `Atxn7l3` (Ataxin-7-like protein 3; `UniProtKB:A2AWT3`, `MGI:1919750`, sequence version 1, 347 aa; `PANTHER:PTHR46367:SF1`, leaf `PTN002495511`).
- **Domain & Residue Conservation (`survey.tsv`)**:
  - 95.1% identical (330/347 aa) to human `ATXN7L3` (`Q14CW9`) with identical domain coordinates:
    - Conserved `PGLDIFG` linker at `67:PGLDIFG`.
    - `ZnF-Sgf11` C2HC zinc finger at `Cys86`, `Cys89`, `His101`, `Cys105` (`86-105:CPNCSRSIAASRFAPHLEKC`) with the intact nucleosome acidic-patch-docking basic triad `Arg91`, `Arg97`, `Lys104`.
    - C-terminal `SCA7` C3H zinc finger at `Cys209`, `Cys220`, `Cys226`, `His229` (`209-229:CGVISEHTKKMCTRSLRCPQH`).
  - Alternative isoforms: canonical `A2AWT3-1` (347 aa) and `A2AWT3-2` (`VSP_036728`, missing C-terminal residues 297..347).

## Direct Mouse Experimental Evidence (`PMID:33731875`)
- **Wang et al. 2021 (`PMID:33731875`)** generated constitutive `Atxn7l3-/-` knockout mice alongside `Usp22-/-` mice and derived `Atxn7l3-/-` mouse embryonic stem cells (mESCs) and primary mouse embryonic fibroblasts (MEFs):
  - `Atxn7l3-/-` embryos exhibit severe developmental delay by embryonic day E7.5 and embryonic lethality at mid-gestation (~E10.5), earlier and more severe than `Usp22-/-` embryos (which are normal at E7.5 and die at E14.5), reflecting ATXN7L3's role as the shared obligate adaptor for `USP22`, `USP27X`, and `USP51`.
  - Global histone `H2Bub1` levels are strongly increased (~4-5-fold) in `Atxn7l3-/-` mouse embryos, mESCs, and MEFs (whereas `Usp22-/-` embryos show minimal global H2Bub1 change).
  - Transcriptomic (`RNA-seq`) and Pol II `ChIP-seq` / `anti-Pol II-Ser2P` analyses in `Atxn7l3-/-` mESCs and MEFs show that ATXN7L3-dependent DUB activity regulates cell-type-specific subsets of RNA polymerase II-transcribed genes rather than global Pol II transcription elongation.

## Existing Annotation Decisions
- **Core Retained (`ACCEPT`)**: `GO:0000124` (`SAGA complex`), `GO:0033276` (`transcription factor TFTC complex`), `GO:0071819` (`DUBm complex`), `GO:0003713` (`transcription coactivator activity`), `GO:0005634` (`nucleus`), `GO:0006357` (`regulation of transcription by RNA polymerase II` — reinforced directly in mouse by `PMID:33731875`), `GO:0008270` (`zinc ion binding`), and `GO:0045893` (`positive regulation of DNA-templated transcription`).
- **`TOO_GENERAL`**: `GO:0070461` (`SAGA-type complex`, `ARBA:ARBA00029111` `IEA`) — subsumed by `GO:0000124` (`SAGA complex`).
- **`MARK_AS_OVER_ANNOTATED`**: `GO:0006282` (`regulation of DNA repair`, `NAS` `PMID:11406595`, `PMID:11564863`) and `GO:0043484` (`regulation of RNA splicing`, `NAS` `PMID:11564863`) — ComplexPortal orthology projections of pre-2008 human TFTC/STAGA bulk co-purifications that never tested ATXN7L3.
- **Proposed `NEW` Annotations**:
  - `GO:0035520` (`monoubiquitinated protein deubiquitination`, `IMP`, `PMID:33731875`) — directly demonstrated in `Atxn7l3-/-` mouse embryos, mESCs, and MEFs where loss of `Atxn7l3` causes strong global accumulation of `H2Bub1`.
  - `GO:0035800` (`deubiquitinase activator activity`, `ISS` with `UniProtKB:Q14CW9`, `PMID:27601583` / `PMID:33731875`) — mouse Atxn7l3 shares 100% identity across the N-terminal ENY2-binding helix, `PGLDIFG` linker, and `ZnF-Sgf11` domain with human ATXN7L3 and is required in vivo for H2Bub1 deubiquitinase activity across USP22/USP27X/USP51 modules.
  - `GO:0031491` (`nucleosome binding`, `ISS` with `UniProtKB:Q03067`, `PMID:26912860`) — mouse Atxn7l3 retains all three basic nucleosome acidic-patch-docking residues (`Arg91`, `Arg97`, `Lys104`).
