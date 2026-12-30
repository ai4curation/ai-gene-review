# Curation Notes for Mouse Asip (`UniProtKB:Q03288`)

## 1. Provider & MOD Policy Note
- Per `AGENTS.md` and `projects/MOD_DESCRIPTIONS.md`, `mod_description_deep_research` is skipped for `mouse` (MGI notes summarize mutant phenotypes rather than hand-written wild-type gene function prose), and Affinage deep research is run for human genes only.

## 2. Sequence Architecture & Paracrine Core Function (`PANTHER:PTHR16551:SF1`)
- **Precursor & Mature Chain**: 131 aa (`Q03288`, sequence version 2); signal peptide `1-22`, secreted paracrine protein `23-131` with `Asn39` N-glycosylation, basic/proline-rich N-terminal Attractin (`Atrn`, `Q9WU60`) coreceptor-binding region (`PMID:11137996`), and five-disulfide C-terminal `ICK` domain (`Cys92-Cys131`).
- **Mutagenesis-Verified Pharmacophore**: Alanine scanning in full-length mouse Asip (`PMID:9454589`) mapped essential melanocortin-receptor binding determinants to `Asp108` and the exposed **`Arg116-Phe117-Phe118`** beta-hairpin loop (`Cys115-Cys122`).
- **Wild-Type Cutaneous Restriction vs Neomorphic Gain-of-Expression Alleles**:
  - Endogenous wild-type mouse `Asip` is expressed locally in hair-follicle dermal papillae and neonatal epidermis (`PMID:8449404`, `PMID:7935841`), where it competitively antagonizes and inverse-agonizes follicular `Mc1r` (`GO:0048019`, `GO:0070996`, `GO:0106072`) to downregulate eumelanin synthesis (`GO:0048022`) and produce banded agouti fur (`GO:0043473`).
  - Conversely, MGI rows curated from **lethal yellow (`A^y`, `MGI:1855937`)** promoter deletions (`PMID:12177191`, `PMID:17873059`) reflect neomorphic ubiquitous ectopic overexpression phenocopying `Agrp` at central `Mc4r` (`GO:0006091`, `GO:0008343` x3 -> `REMOVE`), and rows curated from **viable yellow (`A^vy`, `MGI:1855930`)** (`PMID:12601169`) conflate *cis*-methylation of an upstream IAP retrotransposon with *trans*-acting epigenetic protein function (`GO:0040029` x2, `GO:0044725` x2 -> `REMOVE`).
  - Bare `GO:0005515` (`protein binding` to `Atrn`, `PMID:11137996`) is `REMOVE`d per repository protein-binding policy while preserving the `Atrn` coreceptor mechanism in `description` and `core_functions`.
  - Root-placed PAINT `IBA` `GO:0005184` (`neuropeptide hormone activity`) at `PANTHER:PTN000421821` is `REMOVE`d as paralog over-propagation from `PTN002703177` (`Asip-phylo.yaml`, `PTHR16551-tree-nodes.yaml`).

## 3. Reconciled Annotation Action Summary (`Asip-ai-review.yaml`)
- **Total reviewed entries**: `32` (`32` existing GOA rows + `0` `NEW` rows):
  - `ACCEPT`: `13` (`GO:0005576` x5, `GO:0031779` x2, `GO:0043473` x1, `GO:0048019` x1, `GO:0048022` x2, `GO:0070996` x1, `GO:0106072` x1)
  - `KEEP_AS_NON_CORE`: `2` (`GO:0031781`, `GO:0031782` biochemical in vitro `Mc3r`/`Mc4r` binding)
  - `MODIFY`: `2` (`GO:0042438` x2 -> `GO:0048022`)
  - `TOO_GENERAL`: `1` (`GO:0005102`)
  - `MARK_AS_OVER_ANNOTATED`: `4` (`GO:0009755`, `GO:0032402`, `GO:0032438`, `GO:0048023`)
  - `REMOVE`: `10` (`GO:0005184` PAINT IBA; `GO:0005515` bare IPI; `GO:0006091` IGI; `GO:0008343` x3 neomorphic `A^y`; `GO:0040029` x2 cis-IAP `A^vy`; `GO:0044725` x2 cis-IAP `A^vy`)
