# Curation Notes for Human AGRP (`UniProtKB:O00253`)

## 1. Family, Proteolytic Processing & Sequence Architecture (`PANTHER:PTHR16551:SF4`)
- **Precursor & Bioactive Cleavage Product**: 132 aa (`O00253`, sequence version 1); signal peptide `1-20`, unstructured autoinhibitory N-terminal propeptide `21-82` (`PRO_0000434044`, lacking Attractin binding and suppressing MC4R affinity ~10-fold, `PMID:17185225`), cleaved intracellularly after `Arg79-Glu80-Pro81-Arg82` primarily by **proprotein convertase 1/3 (`PCSK1`)** (`PMID:16384863`) to liberate mature **`AGRP(83-132)`** (`PRO_0000001034`, modeled under `functional_isoforms`).
- **C-Terminal ICK Scaffold**: Five disulfide bridges (`Cys87-Cys102`, `Cys94-Cys108`, `Cys101-Cys119`, `Cys105-Cys129`, `Cys110-Cys117`; `PDB:1HYK`, `PMID:11747427`) presenting the `Arg111-Phe112-Phe113` active-loop pharmacophore selectively to central **`MC3R` and `MC4R`** (weak `MC5R`, **zero binding to human `MC1R`**, mapped to receptor exoloops 2 and 3 in `PMID:9892020` and `PMID:10318826`).

## 2. GO Ontology Sign Audit & PAINT Tree Check
- Human `AGRP(83-132)` is a canonical endogenous **competitive antagonist and inverse agonist** at `MC3R` and `MC4R` (`PMID:9311920`, `PMID:11145747`, `PMID:12860205`) that also recruits beta-arrestins to drive receptor endocytosis (`PMID:17041250`).
- Core molecular function is anchored to **`GO:0048019`** (`receptor antagonist activity`, under `GO:0030547` `signaling receptor inhibitor activity`). Existing `GO:0005184` (`neuropeptide hormone activity`) rows are retained as **`KEEP_AS_NON_CORE`** because `AGRP` is a genuine hypothalamic neuropeptide self-seed, even though `GO:0005184` currently sits under `GO:0030546` in GO (`projects/LIGANDS_IN_SIGNALING.md`).
- **False `GO:0070996` (`type 1 melanocortin receptor binding`) PAINT `IBA` (`REMOVE`)**: Both seeds at `PANTHER:PTN002703177` sit inside the neopterygian duplication branch `PANTHER:PTN002703182` (`AGRP-phylo.yaml`, `PTHR16551-tree-nodes.yaml`), whereas human `AGRP` experimentally does not bind `MC1R` (`PMID:9892020`, `PMID:10318826`, `PMID:9311920`). Conversely, missing direct specific receptor-binding terms `GO:0031781` (`MC3R`) and `GO:0031782` (`MC4R`) are added as `NEW` (`IDA`, `PMID:9892020`; parent `GO:0031779` is omitted as redundant with its proposed children, and weak in-vitro-only `MC5R` interaction is omitted as non-physiological).

## 3. External Provider Audit (`AGRP-deep-research-affinage.md`)
- Rated `correctness: DISPUTED` (`relevance: MEDIUM`) and **not cited in `supported_by`**.
- **Defects recorded in `source_defects`**:
  1. Grounds `molecular_activity` to sign-inverted `GO:0048018` (`receptor ligand activity`, under `GO:0030546` `signaling receptor activator activity`) instead of `GO:0048019` / `GO:0030547`.
  2. Conflates mouse `Agrp-Cre` arcuate-neuron circuit/ablation studies mediated by co-released **NPY** and **GABA** (`Slc32a1`)—and cell-intrinsic regulators (`Foxo1`, `Tet3`, `Dnmt3a`, `Ptprd`, `Tfrc`)—with human `AGRP` peptide function, while omitting core human `AGRP` papers (`PMID:9311920`, `PMID:9892020`, `PMID:11145747`, `PMID:11747427`, `PMID:16384863`).

## 4. Reconciled Annotation Action Summary (`AGRP-ai-review.yaml`)
- **Total reviewed entries**: `37` (`35` existing GOA rows + `2` `NEW` rows):
  - `ACCEPT`: `16` (`GO:0005576` x3, `GO:0007218` x4, `GO:0008343` x2, `GO:0032100` x1, `GO:0048019` x2, `GO:0106072` x2, `GO:2000253` x2)
  - `KEEP_AS_NON_CORE`: `8` (`GO:0005184` x4, `GO:0005796` x2, `GO:0009755` x1, `GO:0043025` x1)
  - `MODIFY`: `3` (`GO:0032098` x2 -> `GO:0032100`; `GO:0060259` -> `GO:2000253`)
  - `TOO_GENERAL`: `3` (`GO:0005102` x2, `GO:0042755` x1)
  - `MARK_AS_OVER_ANNOTATED`: `2` (`GO:0007623`, `GO:0032868` Ensembl rat transcriptomic projections)
  - `REMOVE`: `3` (`GO:0048571` long-day photoperiodism IEA; `GO:0060135` maternal pregnancy IEA; `GO:0070996` teleost-seeded PAINT `MC1R` IBA)
  - `NEW`: `2` (`GO:0031781`, `GO:0031782` `IDA` from `PMID:9892020`)
