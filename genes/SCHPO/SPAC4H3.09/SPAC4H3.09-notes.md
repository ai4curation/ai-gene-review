# SPAC4H3.09 (UniProt Q10217) Curation Notes

## Identity & Role
- **Organism**: *Schizosaccharomyces pombe* 972h- (`NCBITaxon:284812`)
- **Product**: Mitochondrial acyl carrier protein (`PTHR20863:SF28`, 112 aa, transit peptide 1–28, phosphopantetheinylated Ser69), ortholog of *S. cerevisiae* `ACP1` (`P32463`) and human `NDUFAB1` (`O14561`).

## PANTHER 19.0 IBA Phylogenetic Context Audit (2026-12-23)
- Generated `SPAC4H3.09-phylo.yaml` (`PTHR20863:SF28`, leaf `PTN000466676`; family review `interpro/panther/PTHR20863/PTHR20863-review.yaml` assessed `COHERENT`).
- Added structured `propagation_review` and verbatim `SPAC4H3.09-phylo.yaml` + `PTHR20863-review.yaml` quotes across all 3 GOA `IBA` rows:
  - `GO:0000036` (`acyl carrier activity`, `ACCEPT`, `NO_FAILURE_CORE`): LUCA family-root node `PTN000466551`, 7/7 seeds resolved across both branches (`target_in_seed_clade: true`).
  - `GO:0005739` (`mitochondrion`, `ACCEPT`, `NO_FAILURE_CORE`): Eukaryota speciation node `PTN000466616` (`0` duplications), 8/8 seeds resolved across both branches (`target_in_seed_clade: true`), retained alongside `GO:0005759` (`mitochondrial matrix`, `ISS`).
  - `GO:0000035` (`acyl binding`, `KEEP_AS_NON_CORE`, `NO_FAILURE_NON_CORE`): LUCA root `PTN000466551` seeded by bacterial *E. coli* `AcpP` (`P0A6A8`, 43% identity over 76 cols) and *M. tuberculosis* `AcpM` (`P9WQF3`, `target_in_seed_clade: false`); thioester acyl attachment at Ser69 is conserved across coherent `PTHR20863` and subsidiary to `GO:0000036`.
