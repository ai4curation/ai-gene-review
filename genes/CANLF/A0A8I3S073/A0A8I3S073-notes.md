# Curation Notes for Canine `AUNIP` (`UniProtKB:A0A8I3S073`)

## Orthology & Sequence Architecture (`PANTHER:PTHR14526`)

- Canine `AUNIP` (`UniProtKB:A0A8I3S073`, `368 aa`, sequence version `1`, `GOA` symbol `AUNIP`, encoded at `ENSCAFG00845005018`) represents `Carnivora` / `Laurasiatheria` (`PANTHER:PTN000376930`) at PANTHER 19.0 leaf `AN21` (`PTN001427120`) in `PANTHER:PTHR14526:SF2`, joining human `AUNIP` (`UniProtKB:Q9H7T9`) as a 1:1 ortholog at `Eutheria` (`PANTHER:PTN000376928`, `0.681` pairwise identity across `355` aligned columns).
- Sequence and alignment analysis (`interpro/panther/PTHR14526/PTHR14526-bioinformatics/RESULTS.md`) confirms complete retention of both functional modules, alongside the conserved placental isoform-2 (`AIBp`-like) C-terminal splice exon:
  1. **N-terminal NLS and fork-DNA-binding module**: Conserves `W14`, tetrabasic NLS `21..24:KRRR`, and `45/46` aligned columns (`0.674` identity to human) across the essential `25–70`-equivalent DNA-binding domain, including conservative `50..53:LTQR` (`Arg53`, `PANTHER:PTHR14526#nterm_dna_binding_arg53`).
  2. **Central hydrophilic charged linker**: `210 aa` (`FCR = 0.257`), soluble (`max_kd19 = 0.879` at `144..162`, `0` transmembrane windows, contrasting with the retired chimeric feline readthrough `M3WHM0` on the sister `Carnivora` branch).
  3. **C-terminal direct `CtIP` (`RBBP8`) and `Aurora-A` binding module**: Conserves `76/76` aligned columns (`0.750` core identity to human), the 16-residue `CtIP`-binding signature `284..299:SQLFTEDSQGQRVIAH` (`Phe287` at `PANTHER:PTHR14526#cterm_ctip_binding_phe288`, `Ser291`), and downstream `341..347:LFTQDSE` followed by the `AIBp`/isoform-2 alternative exon tail (`VQAPAQDCCKRFLTERQPGLW`, homologous to human `Q9H7T9-2` `VSP_044288`).

## Annotation Decisions

- **Core accepted terms (`ACCEPT`)**: `GO:0000724` (IBA/IEA), `GO:0140612` (IBA/IEA), `GO:0003684` (IEA), and `GO:0090734` (IBA/IEA).
- **Non-core retained terms (`KEEP_AS_NON_CORE`)**: `GO:2001033` (IEA), `GO:0007051` (IBA/IEA), `GO:0005813` (IEA), and `GO:0000922` (IEA).
- **Proposed `NEW` annotation (`ISS` from `UniProtKB:Q9H7T9`)**: `GO:0030674` (`protein-macromolecule adaptor activity`) based on retention of both the N-terminal fork-DNA-binding domain and C-terminal `CtIP`-binding domain (`PMID:29042561`).
