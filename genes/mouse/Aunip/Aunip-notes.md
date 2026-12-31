# Curation Notes for Mouse `Aunip` (`UniProtKB:E9Q6Z5`)

## Orthology & Sequence Architecture (`PANTHER:PTHR14526`)

- Mouse `Aunip` (`UniProtKB:E9Q6Z5`, `AUNIP_MOUSE`, `340 aa`, sequence version `1`) is the sole reviewed Swiss-Prot record for murine `Aunip` (`MGI:1917135`, formerly `2610002J02Rik`) and corresponds directly to PANTHER 19.0 leaf `AN11` (`PTN000376936`) in single-subfamily `PANTHER:PTHR14526:SF2` (`AURORA KINASE A AND NINEIN-INTERACTING PROTEIN`), joining human `AUNIP` (`UniProtKB:Q9H7T9`, `357 aa`) as a 1:1 ortholog at `Euarchontoglires` (`PANTHER:PTN000376929`, `0.592` pairwise identity across `338` aligned columns).
- Non-circular sequence and alignment analysis (`interpro/panther/PTHR14526/PTHR14526-bioinformatics/RESULTS.md`) confirms complete retention of both functional modules mapped in human `AUNIP` (`PMID:29042561`):
  1. **N-terminal NLS and fork-DNA-binding module (`1–70`)**: Conserves `W14`, the tetrabasic NLS `21..24:KRRK`, and `42/46` aligned columns (`0.696` identity to human) across the essential `25–70` structure-specific DNA-binding region, including `50..53:FTQR` (`Arg53`, `PANTHER:PTHR14526#nterm_dna_binding_arg53`).
  2. **Central hydrophilic charged linker**: `199 aa` (`FCR = 0.251`), soluble (`max_kd19 = 0.563` at `132..150`, `0` transmembrane windows).
  3. **C-terminal direct `CtIP` (`Rbbp8`) and `Aurora-A` binding module**: Conserves `75/76` aligned columns (`0.647` pre-splice core identity to human), the 16-residue `CtIP`-binding core signature `270..285:SQLFTEDSQGQQVIAH` (`Phe273` at `PANTHER:PTHR14526#cterm_ctip_binding_phe288`, `SQ` motif `Ser277`), downstream `327..333:LFTQDSE`, and canonical isoform-1 `GNRVIRH` C-tail.

## Annotation Decisions (Harmonized with Human `AUNIP` & `PTHR14526-review.yaml`)

- **Core accepted terms (`ACCEPT`)**: `GO:0000724` (`double-strand break repair via homologous recombination`, IBA/IEA/ISO/ISS), `GO:0140612` (`DNA damage sensor activity`, IBA/IEA), `GO:0003684` (`damaged DNA binding`, IEA/ISO/ISS), `GO:0090734` (`site of DNA damage`, IBA/IEA/ISO/ISS), `GO:0005634` (`nucleus`, IEA/ISO/ISS), and `GO:0005694` (`chromosome`, IEA/ISO/ISS).
- **Non-core retained terms (`KEEP_AS_NON_CORE`)**: `GO:2001033` (`negative regulation of double-strand break repair via nonhomologous end joining`, IEA/ISO/ISS — downstream pathway-choice consequence of resection commitment in `PMID:29042561`) and mitotic/centrosomal terms from `PMID:20596670` (`GO:0007051` `spindle organization` IBA/IEA/ISO/ISS, `GO:0005813` `centrosome` IEA/ISO/ISS, `GO:0000922` `spindle pole` IEA/ISO/ISS).
- **Proposed `NEW` annotation (`ISS` from `UniProtKB:Q9H7T9`)**: `GO:0030674` (`protein-macromolecule adaptor activity`), reflecting conservation of both the N-terminal `25–70` fork-DNA-binding module and the C-terminal `270..285:SQLFTEDSQGQQVIAH` `CtIP`-binding module that bridges damaged DNA to `CtIP`/`Rbbp8` (`PMID:29042561`).
