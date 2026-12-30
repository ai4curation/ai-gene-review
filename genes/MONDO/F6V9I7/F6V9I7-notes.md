# Curation Notes for *Monodelphis domestica* `F6V9I7` (`UniProtKB:F6V9I7`)

## Basal Metatheria Outgroup & Root Validation (`PANTHER:PTHR14526`)

- Gray short-tailed opossum `F6V9I7` (`UniProtKB:F6V9I7`, `352 aa`, sequence version `2`, encoded at `ENSMODG00000014021`) is the sole marsupial (`Metatheria`) leaf (`AN22`, `PTN000376941`) in `PANTHER:PTHR14526` (`PANTHER:PTHR14526:SF2`), branching directly from the family root `PANTHER:PTN000376927` (`Theria`, `1` step below the root, sister to all 11 `Eutheria` leaves at `PANTHER:PTN000376928`; `0.439` overall pairwise identity to human `UniProtKB:Q9H7T9` over `330` aligned columns).
- Because all four PAINT `IBD` assertions in `PTHR14526` sit at `PANTHER:PTN000376927` (`Theria`) and are seeded solely by human `Q9H7T9`, `F6V9I7` is the critical phylogenetic test for whether `Theria`-root propagation is sound or over-deep (`interpro/panther/PTHR14526/PTHR14526-bioinformatics/RESULTS.md`):
  1. **N-terminal NLS and fork-DNA-binding module**: `F6V9I7` preserves the complete N-terminal cap and tetrabasic NLS (`12..25:EACGVWLDAAALKRRK`, `W15`, `22..25:KRRK`) and aligns across `46/46` columns (`0.522` identity to human) of the essential `25–70` structure-specific DNA-binding domain, strictly conserving `51..54:FTQR` (`Arg54`, `PANTHER:PTHR14526#nterm_dna_binding_arg53`).
  2. **Central hydrophilic charged linker**: `200 aa` (`FCR = 0.295`), soluble (`max_kd19 = 0.521` at `172..190`, `0` transmembrane windows).
  3. **C-terminal direct `CtIP` (`RBBP8`) and `Aurora-A` binding module**: `F6V9I7` aligns across `75/76` columns (`0.574` pre-splice core identity to human), retaining the exact 16-residue `CtIP`-binding core signature `276..291:SQLFTEDSQGQRVIAH` (`Phe279` at `PANTHER:PTHR14526#cterm_ctip_binding_phe288` and `Ser283`), downstream `336..342:LFTQDSQ`, and canonical isoform-1 `GNRVIKHCFF` C-tail.

## Annotation Decisions

- **Core accepted IBA terms (`ACCEPT`)**: `GO:0000724` (`double-strand break repair via homologous recombination`), `GO:0140612` (`DNA damage sensor activity`), and `GO:0090734` (`site of DNA damage`).
- **Non-core retained IBA term (`KEEP_AS_NON_CORE`)**: `GO:0007051` (`spindle organization`), consistent with human `AUNIP` and Eutheria orthologs.
- **Proposed `NEW` annotations (`ISS` from `UniProtKB:Q9H7T9`)**: `GO:0003684` (`damaged DNA binding`, absent from `F6V9I7` GOA which carries only the 4 PAINT IBAs) and `GO:0030674` (`protein-macromolecule adaptor activity`), reflecting intact conservation of both the `25–70`-equivalent fork-DNA-binding module and the `276..291:SQLFTEDSQGQRVIAH` `CtIP`-binding module (`PMID:29042561`).
