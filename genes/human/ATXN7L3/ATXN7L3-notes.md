# Curation Notes: Human ATXN7L3 (`UniProtKB:Q14CW9`)

## Summary & Domain Architecture
- **Gene / Protein**: `ATXN7L3` (Ataxin-7-like protein 3; `UniProtKB:Q14CW9`, sequence version 1, 347 aa; `PANTHER:PTHR46367` / `PANTHER:PTHR46367:SF1`, leaf `PTN002495514`).
- **Modular Structure (`survey.tsv`)**:
  1. **N-terminal Sus1/ENY2-clamped assembly helix** (~residues 4-50), homologous to the yeast Sgf11 N-terminal helix (`PDB:3KIK`, `PMID:20007317`) and 74% identical to the cytoplasmic paralog `ATXN7L3B` (`PTHR47733`, `PMID:27601583`).
  2. **Conserved `PGLDIFG` linker** (`67:PGLDIFG`) contacting the ATXN7/Sgf73 ZnF-anchoring region (`PDB:3MHH`, `PDB:3MHS`).
  3. **Sgf11-type C2HC zinc finger (`ZnF-Sgf11`)**: `Cys86`, `Cys89`, `His101`, `Cys105` (`86-105:CPNCSRSIAASRFAPHLEKC`; note UniProt `FT ZN_FING 84..105` starts two residues upstream at `Cys84-Val85`) carrying the conserved nucleosome acidic-patch-docking basic triad `Arg91`, `Arg97`, `Lys104` (orthologous to yeast `Arg78`, `Arg84`, `Arg91` in `PDB:4ZUX`, `PMID:26912860`).
  4. **C-terminal atypical C3H `SCA7` zinc finger (`PDB:2KKT`)**: `Cys209`, `Cys220`, `Cys226`, `His229` (`209-229:CGVISEHTKKMCTRSLRCPQH`, `PMID:20634802`). Solution NMR demonstrates that although ATXN7 and ATXN7L3 share the `C-x(9,10)-C-x(5)-C-x(2)-H` zinc-coordinating motif, their flanking alpha-helices pack on opposite faces of the zinc cage, and the isolated ATXN7L3 SCA7 domain does not bind nucleosomes on its own (`PMID:20634802`).
- **Isoforms**: Canonical `Q14CW9-1` (347 aa) and `Q14CW9-2` (`VSP_036721`, missing residues 297..347 downstream of both zinc fingers).

## Key Literature Synthesis
- **Discovery in human TFTC/STAGA (`PMID:18206972`)**: Zhao et al. (2008) identified ATXN7L3, USP22, and ENY2 as three subunits forming the histone H2A/H2B deubiquitination module (`DUBm`) of the 2 MDa GCN5-containing metazoan TFTC/STAGA (human SAGA) complex, required as cofactors for full transcriptional activation by nuclear receptors.
- **Obligate allosteric regulator of multiple H2Bub1 DUBs (`PMID:21746879`, `PMID:27132940`, `PMID:27601583`)**:
  - `PMID:21746879` showed shRNA knockdown of ATXN7L3 inactivates SAGA DUB activity, strongly elevating global H2Bub1 and moderately elevating H2Aub1, and impairing full induction of SAGA-dependent stress/inducible genes.
  - `PMID:27132940` discovered that ATXN7L3 and ENY2 also assemble SAGA-independent H2Bub1 deubiquitinase modules with `USP27X` and `USP51`, which compete with `USP22` for `ATXN7L3`/`ENY2` binding; consequently, `ATXN7L3` depletion strongly increases global H2Bub1 whereas `USP22` ablation alone reduces H2Bub1 due to overcompensation by `USP27X`/`USP51`.
  - `PMID:27601583` showed ATXN7L3 localizes to the nucleus (`GO:0005634`), decreases H2Bub1 upon overexpression, and competes with cytoplasmic `ATXN7L3B` for `ENY2` binding.
- **Gene-selective Pol II coactivation & disease (`PMID:33186807`, `PMID:36659919`, `PMID:28604753`, `PMID:38753057`)**:
  - `PMID:33186807` showed ATXN7L3 coactivates ERalpha-mediated `SMAD7` transcription by promoter recruitment and local H2Bub1 deubiquitination in hepatocellular carcinoma cells.
  - `PMID:36659919` showed ATXN7L3-associated DUB activity regulates 5'-proximal H2Bub1 dynamics and RNA polymerase II elongation kinetics before and after UV irradiation.
  - `PMID:38753057` identified de novo heterozygous loss-of-function variants in `ATXN7L3` (including recurrent `c.340C>T; p.(Arg114Ter)`, which truncates downstream of `ZnF-Sgf11` and before `SCA7`, reducing ATXN7L3 protein and elevating H2Bub1 in patient fibroblasts) causing a syndromic neurodevelopmental disorder with global developmental delay, hypotonia, and distinctive facial features.

## Audit of Provider Deep Research (`ATXN7L3-deep-research-affinage.md`)
- **Narrative & Citations**: High-relevance synthesis citing 12 real, verified PubMed papers (`PMID:18206972`, `PMID:21746879`, `PMID:26559831`, `PMID:27132940`, `PMID:27601583`, `PMID:28604753`, `PMID:33186807`, `PMID:33731875`, `PMID:36659919`, `PMID:38753057`, `PMID:39254477`, `PMID:40209519`). Zero fabricated citations or homonym collisions.
- **Source Defect (`WRONG_TERM` on `AFFINAGE` `molecular_activity`)**: Despite correctly stating in prose that *"ATXN7L3 is a non-enzymatic adaptor subunit"*, Affinage's structured `molecular_activity` profile asserts `GO:0140096 catalytic activity, acting on a protein` alongside coarse slim terms (`GO:0060090`, `GO:0098772`, `GO:0140110`). ATXN7L3 has no catalytic active site; it activates `USP22`, `USP27X`, and `USP51` (`GO:0035800` `deubiquitinase activator activity`). Recorded in `reference_review` (`correctness: DISPUTED`) with `source_defects` (`resource: AFFINAGE`, `slot: molecular_activity`, `defect_type: WRONG_TERM`).

## Existing Annotation Decisions
- **Core Retained (`ACCEPT`)**: `GO:0000124` (`SAGA complex`), `GO:0033276` (`transcription factor TFTC complex`), `GO:0071819` (`DUBm complex`), `GO:0003713` (`transcription coactivator activity`), `GO:0005634` (`nucleus`), `GO:0006357` (`regulation of transcription by RNA polymerase II` — noting on the `PMID:9603525` ComplexPortal `IDA` row via `source_defects` that `PMID:9603525` predates ATXN7L3 discovery by 10 years and should cite `PMID:18206972`/`PMID:33186807`), `GO:0008270` (`zinc ion binding`), and `GO:0045893` (`positive regulation of DNA-templated transcription`).
- **`TOO_GENERAL`**: `GO:0070461` (`SAGA-type complex`, `ARBA:ARBA00029111` `IEA`) — subsumed by `GO:0000124` (`SAGA complex`).
- **`MARK_AS_OVER_ANNOTATED`**: `GO:0006282` (`regulation of DNA repair`, `NAS` `PMID:11406595`, `PMID:11564863`) and `GO:0043484` (`regulation of RNA splicing`, `NAS` `PMID:11564863`) — pre-2008 ComplexPortal rollups from bulk TFTC/STAGA co-purification with SAP130/DDB1 that never assayed ATXN7L3.
- **`GO:0005515` (`protein binding`)**:
  - `IPI` rows with `USP22` (`UniProtKB:Q9UPT9`) from `PMID:18206972` and `PMID:27601583`: `MODIFY` to `GO:0035800` (`deubiquitinase activator activity`), as both papers demonstrate that ATXN7L3 directly binds and is required to activate USP22 deubiquitinase activity on H2Bub1.
  - Remaining 7 `IPI` rows (`PMID:24981860`, `PMID:27601583` with `ENY2` `Q9NPA8`, `PMID:32296183` HuRI with `Q9NPA8`/`Q9UPT9-2`, `PMID:33961781` BioPlex, `PMID:35271311` OpenCell, `PMID:40205054` U2OS map): `REMOVE` under the generic `GO:0005515` policy (stoichiometric DUBm assembly is already captured by `GO:0071819`).
- **Proposed `NEW` Annotations**: `GO:0035520` (`histone deubiquitination`, `IMP`, `PMID:27132940`) and `GO:0035800` (`deubiquitinase activator activity`, `IDA`, `PMID:27601583`) — capturing the core biological process and biochemical function omitted from GOA.
