# panE (PA4397, P. aeruginosa PAO1, Q9HW09) curation notes

## 2026-12-22 PANTHER 19.0 IBA Phylogenetic Context Audit
- Generated `panE-phylo.yaml` (`PANTHER:PTHR43765`, 47 leaves across 33 species; `panE` / `UniProtKB:Q9HW09` at leaf `PTN002464842` in `PTHR43765:SF2`, 4 steps below LUCA family root `PTN002464833` across 0 duplications and 1 horizontal-transfer node `PTN009172287`, path length 1.949).
- Unshared YAML `supported_by` anchors from sibling `IEA`/`ISS` rows and added structured `propagation_review` plus verbatim `panE-phylo.yaml` and `PTHR43765-review.yaml` quotes on all 3 GOA `IBA` rows:
  - `GO:0005737` (`cytoplasm`, `PTN002464833`, single xenolog seed `SGD:S000002605` `CBS2` in `PTHR43765:SF4`, 12 steps below LUCA root at 17% identity): `ACCEPT` (`NO_FAILURE_CORE`; unusual divergent mitochondrial seed in `SF4`, yet cytoplasmic localization holds `FAMILY_WIDE` across soluble `SF2` bacterial and fungal ketopantoate reductases per `PTHR43765-review.yaml`).
  - `GO:0008677` (`2-dehydropantoate 2-reductase activity`, `PTN002464833`, 2 Enterobacteriaceae 1:1 Gammaproteobacteria `SF2` ortholog seeds `UniProtKB:P37402` at 34% identity and `UniProtKB:P0A9J4` at 33% identity over 280 aligned columns, joining at `PTN001093759`): `ACCEPT` (`NO_FAILURE_CORE`).
  - `GO:0050661` (`NADP binding`, `PTN002464833`, single 1:1 Gammaproteobacteria ortholog seed `UniProtKB:P0A9J4` *E. coli* `panE` at 33% identity over 280 aligned columns): `KEEP_AS_NON_CORE` (`NO_FAILURE_NON_CORE`).
