# Research & Curation Notes: zebrafish `atp5mf` (`UniProtKB:F6P873`)

## 1. Gene Identity & Symbol Resolution
- **ZFIN symbol**: `atp5mf` (`ZFIN:ZDB-GENE-050309-87`, UniProt `F6P873`, `F6P873_DANRE`, 89 aa; synonyms `atp5j2`, `im:7148816`, `si:ch211-194i10.5`, chromosome 3).
- Belongs to actinopterygian subfamily `PANTHER:PTHR13080:SF17` (*ATP SYNTHASE SUBUNIT F, MITOCHONDRIAL*), 1:1 orthologous to mammalian `ATP5MF` (`PTHR13080:SF16`).

## 2. Sequence & Structural Conservation (`PANTHER:PTHR13080`)
- Zebrafish `F6P873` (89 aa, `SV=1`, PeptideAtlas proteomics-verified `PE=1`) preserves the canonical metazoan Fo subunit f domain architecture:
  - Matrix amphipathic wedge helix `fH1` aromatic `Trp24` (aligning to human `P56134` `Trp29`, `PANTHER:PTHR13080#fh1_wedge_trp29`),
  - Matrix `fH2` cardiolipin `CDL3`-coordinating basic dyad `Arg45` and `Lys49` (aligning to human `P56134` `Arg50` and `Lys54`, `#fh2_cdl3_arg50` / `#fh2_cdl3_lys54`),
  - Single-pass inner-membrane transmembrane helix (Phobius residues 56–75; hydrophobic span up to residue 80),
  - IMS C-terminal polar motif `-K81-H82-D83-R84-W85-R86-K87-Y88-H89` retaining `His82` (human `P56134` `His87`, `#ims_inlet_his87`).

## 3. Spurious `EC:3.6.1.14` / `GO:0047624` (`adenosine-tetraphosphatase activity`) Audit
- `F6P873` carries an unreviewed TrEMBL `DE` line imported from `RefSeq:NP_001290058.1`:
  `EC=3.6.1.14 {ECO:0000313|RefSeq:NP_001290058.1};`
- Via `GO_REF:0000003` (EC2GO), `EC:3.6.1.14` generated `GO:0047624` (`adenosine-tetraphosphatase activity`, `IEA`).
- **Root cause (`IDENTIFIER_TRANSPOSITION` + non-catalytic subunit)**:
  1. Legacy Complex V proton-translocating ATPase was `EC 3.6.1.34` (since transferred to `EC 7.1.2.2` H+-transporting two-sector ATPase); a single-digit transposition (`3.6.1.34` -> `3.6.1.14`) on the RefSeq model attached `EC 3.6.1.14` (adenosine-tetraphosphatase, which hydrolyzes adenosine 5'-tetraphosphate to ATP + Pi).
  2. Furthermore, `atp5mf` is an 89-aa non-catalytic Fo inner-membrane wedge subunit with zero nucleotide-binding or hydrolase fold.
- Action: `REMOVE` `GO:0047624` and record `WRONG_TERM` `source_defects` (`resource: UNIPROT`, `record: UniProtKB:F6P873`, `slot: DE:EC`, `requested_change: DELETE_VALUE`, `asserted_value: EC:3.6.1.14`, `cause: IDENTIFIER_TRANSPOSITION`, `confidence: CONFIRMED`).
