# Curation Notes for Rat `Aunip` (`UniProtKB:D3ZUC4`)

## Orthology & Sequence Architecture (`PANTHER:PTHR14526`)

- Rat `Aunip` (`UniProtKB:D3ZUC4`, `AUNIP_RAT`, `347 aa`, sequence version `1`, `RGD:1311441`) is a reviewed Swiss-Prot entry and PANTHER 19.0 leaf `AN12` (`PTN000376937`) in `PANTHER:PTHR14526:SF2`, joining mouse `Aunip` at `Murinae` (`PANTHER:PTN000376935`) and human `AUNIP` (`UniProtKB:Q9H7T9`) as a 1:1 ortholog at `Euarchontoglires` (`PANTHER:PTN000376929`, `0.606` pairwise identity over `345` aligned columns).
- Sequence and alignment analysis (`interpro/panther/PTHR14526/PTHR14526-bioinformatics/RESULTS.md`) confirms intact bipartite domain conservation:
  1. **N-terminal NLS and fork-DNA-binding module**: Conserves `W14`, basic NLS `21..24:KRQK`, and `42/46` aligned columns (`0.652` identity to human) across the essential `25–70` DNA-binding region, including `50..53:FTQR` (`Arg53`, `PANTHER:PTHR14526#nterm_dna_binding_arg53`).
  2. **Central hydrophilic charged linker**: `206 aa` (`FCR = 0.243`), soluble (`max_kd19 = 0.737` at `140..158`, `0` transmembrane windows).
  3. **C-terminal direct `CtIP` (`Rbbp8`) and `Aurora-A` binding module**: Conserves `75/76` aligned columns (`0.647` core identity to human), the `CtIP`-binding signature `277..292:SQLFTEDSQGHQVIAH` (`Phe280` at `PANTHER:PTHR14526#cterm_ctip_binding_phe288`, `Ser284`), downstream `334..340:LFTQDSE`, and canonical isoform-1 `GNRVIRH` C-tail.

## Annotation Decisions

- **Core accepted terms (`ACCEPT`)**: `GO:0000724` (IBA/ISO/ISS), `GO:0140612` (IBA/ISO), `GO:0003684` (ISO/ISS), `GO:0090734` (IBA/ISO/ISS), `GO:0005634` (IEA/ISO/ISS), and `GO:0005694` (IEA/ISO/ISS).
- **Non-core retained terms (`KEEP_AS_NON_CORE`)**: `GO:2001033` (ISO/ISS), `GO:0007051` (IBA/ISO/ISS), `GO:0005813` (IEA/ISO/ISS), and `GO:0000922` (IEA/ISO/ISS).
- **Proposed `NEW` annotation (`ISS` from `UniProtKB:Q9H7T9`)**: `GO:0030674` (`protein-macromolecule adaptor activity`) based on retention of both the N-terminal fork-DNA-binding domain and C-terminal `CtIP`-binding domain (`PMID:29042561`).
