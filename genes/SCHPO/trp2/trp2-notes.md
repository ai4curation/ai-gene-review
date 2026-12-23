# trp2 (SPAC19A8.15; UniProt O13831) Curation Notes

## Identity & Architecture
- **Organism**: *Schizosaccharomyces pombe* 972h- (`NCBITaxon:284812`)
- **Product**: Bifunctional single-chain tryptophan synthase (`EC 4.2.1.20`, 697 aa), fusing an N-terminal TrpA alpha domain and a C-terminal PLP-dependent TrpB beta domain (`PTHR48077:SF3`), orthologous to *S. cerevisiae* `TRP5` (`P00931`).

## PANTHER 19.0 IBA Phylogenetic Context Audit (2026-12-23)
- Generated `trp2-phylo.yaml` (`PTHR48077:SF3`, leaf `PTN000034409`, 8 steps and `0` duplications below LUCA speciation node `PTN000034394`; family review `interpro/panther/PTHR48077/PTHR48077-review.yaml` assessed `MOSTLY_COHERENT` with `SF3` uniformly tryptophan synthase).
- Added structured `propagation_review` and verbatim `trp2-phylo.yaml` + `PTHR48077-review.yaml` quotes across all 3 GOA `IBA` rows:
  - `GO:0000162` (`L-tryptophan biosynthetic process`, `ACCEPT`, `NO_FAILURE_CORE`): 4/4 ortholog seeds resolved across both child branches (`target_in_seed_clade: true`), nearest *Aspergillus nidulans* `Q5AZP9` (70% identity over 426 cols) and *S. cerevisiae* `TRP5` (68% identity over 426 cols).
  - `GO:0004834` (`tryptophan synthase activity`, `ACCEPT`, `NO_FAILURE_CORE`): single bacterial seed leaf *E. coli* `TrpB` (`UniProtKB:P0A879`, `target_in_seed_clade: false`, one-to-one ortholog across LUCA speciation `PTN000034394` at 53% identity over 383 aligned columns spanning 96% of `P0A879`); transfer holds across canonical `SF3` (`0` duplications) and matches biochemically confirmed fungal single-chain `TRP5`.
  - `GO:0005737` (`cytoplasm`, `IBA`, `is_active_in`): updated from `ACCEPT` to `TOO_GENERAL` (`TERM_SCOPING_PROBLEM` / `GRANULARITY_MISMATCH`) under `projects/CYTOPLASM.md` because `is_active_in` `GO:0005829` (`cytosol`, `HDA`, `PMID:16823372`) is accepted in this review and entails `cytoplasm`. Note that `interpro/panther/PTHR48077/PTHR48077-review.yaml` (line 76) predates this granularity pass and lists `trp2` among recipients keeping `cytoplasm`; `TOO_GENERAL` still affirms the term is true while deferring to `GO:0005829` (updating shared family-review prose is deferred to a separate family-review PR per `AGENTS.md`).
