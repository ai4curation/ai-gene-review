# Curation Notes for Mouse Agrp (`UniProtKB:P56473`)

## 1. Provider & MOD Policy Note
- Per `AGENTS.md` and `projects/MOD_DESCRIPTIONS.md`, `mod_description_deep_research` is skipped for `mouse`, and Affinage deep research is run for human genes only.

## 2. Sequence Architecture & Neuroendocrine Mechanism (`PANTHER:PTHR16551:SF4`)
- **Precursor & Mature Cleavage Chain**: 131 aa (`P56473`, sequence version 1); signal peptide `1-20`, autoinhibitory N-terminal propeptide `21-81` (`PRO_0000434045`, `PMID:17185225`), cleaved by `Pcsk1` at `81-82` to release bioactive **`Agrp(82-131)`** (`PRO_0000001035`, modeled in `functional_isoforms`).
- **C-Terminal ICK Scaffold & Residue Verification**: Five disulfides (`Cys86-Cys101`, `Cys93-Cys107`, `Cys100-Cys118`, `Cys104-Cys128`, `Cys109-Cys116`) presenting the **`Arg110-Phe111-Phe112`** pharmacophore loop (`Cys109-Cys116`) selectively to central `Mc3r` and `Mc4r` (`PMID:9311920`, `PMID:9892020`). Note `Leu127` in `mouse [Leu127Pro]AGRP` (`PMID:9892020`) matches canonical `Leu127` in `P56473` sv=1 directly (`121-LGTATNLCSRT-131`).
- **GO Ontology Sign & PAINT Audit**:
  - Core molecular function is `GO:0048019` (`receptor antagonist activity`, under `GO:0030547`); `GO:0005184` (`neuropeptide hormone activity`, x5) is retained as `KEEP_AS_NON_CORE` because `Agrp` is an experimental hypothalamic neuropeptide seed while `GO:0005184` sits under `GO:0030546` (`projects/LIGANDS_IN_SIGNALING.md`).
  - False PAINT `IBA` `GO:0070996` (`type 1 melanocortin receptor binding`) at `PANTHER:PTN002703177` is `REMOVE`d because both seeds sit inside actinopterygian branch `PANTHER:PTN002703182` (`Agrp-phylo.yaml`, `PTHR16551-tree-nodes.yaml`) and mammalian `Agrp` does not bind `Mc1r` (`PMID:9311920`, `PMID:9892020`).
  - Specific central receptor-binding rows `GO:0031781` (`Mc3r`) and `GO:0031782` (`Mc4r`) are `ACCEPT`ed with direct mouse `Agrp` biochemical support (`PMID:9311920`, `PMID:9892020`), so parent `GO:0031779` is not proposed as a redundant `NEW` ancestor.

## 3. Reconciled Annotation Action Summary (`Agrp-ai-review.yaml`)
- **Total reviewed entries**: `50` (`50` existing GOA rows + `0` `NEW` rows):
  - `ACCEPT`: `26` (`GO:0005576` x6, `GO:0007218` x5, `GO:0008343` x3, `GO:0031781` x1, `GO:0031782` x1, `GO:0032100` x2, `GO:0048019` x2, `GO:0106072` x2, `GO:1904000` x1, `GO:2000253` x3)
  - `KEEP_AS_NON_CORE`: `11` (`GO:0005184` x5, `GO:0005796` x3, `GO:0009755` x1, `GO:0043025` x2)
  - `MODIFY`: `5` (`GO:0032098` x3 -> `GO:0032100`; `GO:0060259` x2 -> `GO:2000253`)
  - `TOO_GENERAL`: `3` (`GO:0005102` x1, `GO:0042755` x2)
  - `MARK_AS_OVER_ANNOTATED`: `2` (`GO:0007623`, `GO:0032868`)
  - `REMOVE`: `3` (`GO:0048571` long-day photoperiodism IEA; `GO:0060135` maternal pregnancy IEA; `GO:0070996` teleost-seeded PAINT `Mc1r` IBA)
