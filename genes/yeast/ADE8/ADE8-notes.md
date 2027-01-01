# ADE8 (YDR408C, P04161) notes

- Monofunctional GAR transformylase (GART family), EC 2.1.2.2; GAR + 10-formyl-THF -> FGAR + THF [source: file:yeast/ADE8/ADE8-uniprot.txt "Reaction=N(1)-(5-phospho-beta-D-ribosyl)glycinamide + (6R)-10-"]; [source: file:yeast/ADE8/ADE8-uniprot.txt "Belongs to the GART family."].
- In yeast the GARS and AIRS steps are on the separate bifunctional ADE5,7 protein (contrast with trifunctional animal GART) -- background knowledge, not from a cached reference.
- GCN4-dependent induction [source: file:yeast/ADE8/ADE8-uniprot.txt "Induced by amino acid and purine starvation in a GCN4"].
- ade8 mutants accumulate GAR (title only cached) "The accumulation of glycinamide ribotide by ade3 and ade8 mutants of Saccharomyces cerevisiae" (PMID:4581491).
- ade8 epistatic to ade2 red pigment [source: PMID:8939809 "epistatic mutations in the same pathway, i.e. ade8, preclude this phenomenon, resulting in normal white colonies"].
- GFP: cytoplasm + nucleus [PMID:14562095].
- Legacy IMP "adenine biosynthetic process" (PMID:17247984, 1960 mapping paper): adenine auxotrophy reflects a block in IMP synthesis, not free-base synthesis -> MODIFY to de novo IMP biosynthetic process.
- Salvage RCA (PWY3O-285) removed: de novo-only step.


## 2026-12-13 Single-organism IBA distance review (Batch K)

- Generated `ADE8-phylo.yaml` (`PANTHER 19.0`, `PTHR43369:SF2`), added `propagation_review` and tree summaries across all three GOA `IBA` rows (`GO:0004644`, `GO:0005737`, `GO:0006189`), and added `ADE8-deep-research-sgd.md` with `reference_review`.
- Updated both `GO:0005737` (`cytoplasm`) rows (`HDA` `PMID:14562095` and single-seed `R1` Tier 7 LUCA `IBA` at `PTN000055290` from *E. coli* `PurN`/`UniProtKB:P08179`, 31% identity, 0 duplications) from `ACCEPT` to `TOO_GENERAL` (`TERM_SCOPING_PROBLEM` / `GRANULARITY_MISMATCH`), since `GO:0005829` (`cytosol`) is already accepted on five YeastPathways `RCA` rows and in `core_functions` (`cytoplasm_policy`).
