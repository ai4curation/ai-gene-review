# panE (E. coli K-12, P0A9J4) curation notes

## 2026-12-22 PANTHER 19.0 IBA Phylogenetic Context Audit
- Generated `panE-phylo.yaml` (`PANTHER:PTHR43765`, 47 leaves across 33 species; `panE` / `UniProtKB:P0A9J4` at leaf `PTN001473313` in `PTHR43765:SF2`, 5 steps below LUCA family root `PTN002464833` across 0 duplications and 1 horizontal-transfer node `PTN009172287`, path length 1.854).
- Unshared YAML `supported_by` anchors from sibling `IEA`/`IDA` rows and added structured `propagation_review` plus verbatim `panE-phylo.yaml` and `PTHR43765-review.yaml` quotes on all 3 GOA `IBA` rows:
  - `GO:0005737` (`cytoplasm`, `PTN002464833`, single xenolog seed `SGD:S000002605` `CBS2` in `PTHR43765:SF4`, 12 steps below LUCA root at 17% identity): `ACCEPT` (`NO_FAILURE_CORE`; although `CBS2` is a divergent mitochondrial translational activator, `GO:0005737` is assessed `FAMILY_WIDE` in `PTHR43765-review.yaml` and purified *E. coli* PanE is a soluble cytoplasmic monomer, `PMID:10736170`).
  - `GO:0008677` (`2-dehydropantoate 2-reductase activity`, `PTN002464833`, 2 Enterobacteriaceae `SF2` seeds: self `UniProtKB:P0A9J4` and 1:1 *S. typhimurium* ortholog `UniProtKB:P37402` at 88% identity over 292 aligned columns): `ACCEPT` (`NO_FAILURE_CORE`; `NEEDS_PRUNING` only on Rossmann-lacking `SF4` `CBS2`).
  - `GO:0050661` (`NADP binding`, `PTN002464833`, sole seed `UniProtKB:P0A9J4`, the target itself): `KEEP_AS_NON_CORE` (`NO_FAILURE_NON_CORE`; self-seed marks direct kinetic NADPH-binding grounding from `PMID:10736170` while `PTN002464833` encodes `SF2` inheritance).
