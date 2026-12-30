# Curation Notes for Bovine `AUNIP` (`UniProtKB:A4IFU8`)

## Orthology & Sequence Architecture (`PANTHER:PTHR14526`)

- Bovine `AUNIP` (`UniProtKB:A4IFU8`, `AUNIP_BOVIN`, `357 aa`, sequence version `1`) is a reviewed Swiss-Prot record representing `Artiodactyla` / `Laurasiatheria` (`PANTHER:PTN000376930`) at PANTHER 19.0 leaf `AN16` (`PTN000376939`) in `PANTHER:PTHR14526:SF2`, joining human `AUNIP` (`UniProtKB:Q9H7T9`, `357 aa`) as a 1:1 ortholog at `Eutheria` (`PANTHER:PTN000376928`, `0.688` pairwise identity across `355` aligned columns).
- Sequence and alignment analysis (`interpro/panther/PTHR14526/PTHR14526-bioinformatics/RESULTS.md`) confirms complete retention of both functional modules:
  1. **N-terminal NLS and fork-DNA-binding module**: Conserves `W16`, tetrabasic NLS `23..26:KRRK`, and `46/46` aligned columns (`0.717` identity to human) across the essential `25–70`-equivalent DNA-binding domain, including `52..55:FTQR` (`Arg55`, `PANTHER:PTHR14526#nterm_dna_binding_arg53`).
  2. **Central hydrophilic charged linker**: `208 aa` (`FCR = 0.245`), soluble (`max_kd19 = 0.758` at `163..181`, `0` transmembrane windows).
  3. **C-terminal direct `CtIP` (`RBBP8`) and `Aurora-A` binding module**: Conserves `76/76` aligned columns (`0.735` core identity to human), the 16-residue `CtIP`-binding signature `285..300:SQLFTEDSQGQRVIAH` (`Phe288` at `PANTHER:PTHR14526#cterm_ctip_binding_phe288`, `Ser292`), downstream `342..348:LFTQDSE`, and canonical isoform-1 `GNQVIRHQA` C-tail.

## Annotation Decisions

- **Core accepted terms (`ACCEPT`)**: `GO:0000724` (IBA/ISS), `GO:0140612` (IBA), `GO:0003684` (ISS), `GO:0090734` (IBA/ISS), `GO:0005634` (IEA/ISS), and `GO:0005694` (IEA/ISS).
- **Non-core retained terms (`KEEP_AS_NON_CORE`)**: `GO:2001033` (ISS), `GO:0007051` (IBA/ISS), `GO:0005813` (IEA/ISS), and `GO:0000922` (IEA/ISS).
- **Proposed `NEW` annotation (`ISS` from `UniProtKB:Q9H7T9`)**: `GO:0030674` (`protein-macromolecule adaptor activity`) based on full conservation of both DNA-binding and `CtIP`-tethering domains (`PMID:29042561`).
