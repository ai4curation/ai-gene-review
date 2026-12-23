# Curation Notes for *Mus musculus* `Atg12` (`UniProtKB:Q9CQY1`)

## 1. Sequence & Structural Verification (`PTHR13385:SF0`)
- **UniProtKB**: `Q9CQY1` (`ATG12_MOUSE`), `141 aa`, `SV=1`, `MGI:MGI:1914776`.
- **Programmatically verified coordinates (`survey_pthr13385.py`)**:
  - Disordered N-terminal segment: `1..53` (`1-MSEDSEVVLQLPSAPVGAGGESLPELSPETATPEPPSSAAVSPGTEEPPGDTK-53`).
  - Backside `Atg3`-recruiting triad: `Lys55` (`52-TKKKIDI-58`), `Lys73` (`70-KTKKWAV-76`), `Trp74` (`71-TKKWAVE-77`).
  - Continuous E3-activating surface patch: `Gly64` (`61-KAVGDTP-67`) and penultimate `Trp140` (`137-SQAWG-141`).
  - `Atg5`-interface patch: `Phe109` (`106-NQSFAPS-112`) and `Asp114` (`111-PSPDQEV-117`).
  - Exposed C-terminal catalytic glycine: `Gly141` (`138-QAWG-141`, `FT CROSSLNK 141`).

## 2. Source Defects & GOA Audit (`59` review entries covering all `61` GOA rows)
- **Exact-duplicate GOA rows collapsed (`61` GOA rows -> `59` `existing_annotations`)**:
  - `(GO:0000045, involved_in, IMP, PMID:11266458)`: two identical GOA rows differing only in assigning source (`ComplexPortal` `20240827` and `UniProt` `20080707`).
  - `(GO:0032991, part_of, ISO, GO_REF:0000096, RGD:1306306)`: two identical `GO_Central` GOA rows differing only in date stamp (`20250828` and `20260723`).
- **UniProtKB `Q9CQY1` (`Atg12-uniprot.txt`) `CC:SUBUNIT` partner-attribution defects**:
  1. Asserts `"The ATG12-ATG5 conjugate interacts with RAB33A; this interaction is bridged by ATG16L1 and promotes ATG12-ATG5-ATG16L1 complex recruitment to phagophores (By similarity)."` — transferred from human `O94817`, where `PubMed:32960676` characterizes `RAB33B` (not `RAB33A`).
  2. Asserts `"The ATG12-ATG5 conjugate interacts with PDCD6IP (via the BRO1 domain); this interaction is bridged by ATG12 and promotes multiple PDCD6IP-mediated functions such as endolysosomal trafficking, macroautophagy and exosome biogenesis (PubMed:25686249)."` — Murrow et al. (`PMID:25686249`) demonstrate in mouse cells that the **`ATG12–ATG3` conjugate** (not `ATG12–ATG5`) binds the `BRO1` domain of `Alix`/`PDCD6IP`!
- **Stale Orthology Transfer (`GO:0005654` `nucleoplasm`, `ISO GO_REF:0000119` from `UniProtKB:O94817`)**:
  - Current human `ATG12` (`O94817`) GOA contains no `GO:0005654` annotation (`SOURCE_STALE_OR_MISSING`), and mouse `Atg12` acts in the cytosol and on phagophores/autophagosomes; `REMOVE` with `GO_CENTRAL` `source_defects`.
- **Over-propagated PAINT `GO:0034727` (`piecemeal microautophagy of the nucleus`)**:
  - `REMOVE` (`PROPAGATION_BAD`, `[LINEAGE_OR_TAXON_MISMATCH]`), quoting `PMID:18701704` and `file:mouse/Atg12/Atg12-phylo.yaml`.
- **Obsolete `GO:0034045` (`phagophore assembly site membrane`, 6 rows)**:
  - `MODIFY` -> `GO:0061908` (`phagophore`), directly demonstrated in mouse ES cells and fibroblasts (`PMID:11266458`, `PMID:12665549`).
- **Generic `GO:0005515` `protein binding` (`11` `IPI` rows)**:
  - The 6 rows assaying covalent conjugation of mouse `Atg12` to `Atg5` (`UniProtKB:Q99J83`; `PMID:11266458`, `PMID:12482611`, `PMID:12665549`, `PMID:20723759`) or covalent conjugation of mouse `Atg12` to `Atg3` (`UniProtKB:Q9CPX6`; `PMID:20723759`, `PMID:25686249`) are refined (`MODIFY`) to `GO:0031386` (`protein tag activity`).
  - The 5 non-tag physical-interaction rows (`Atg7` `PR:Q9D906` in `PMID:11890701`/`PMID:12482611`; `Atg10` `PR:Q8R1P4` in `PMID:12482611`; non-covalent `Atg3` `UniProtKB:Q9CPX6` E2 recruitment in `PMID:18321988`; `Pdcd6ip` `UniProtKB:Q9WU78-1` in `PMID:25686249`) are `REMOVE` under `protein_binding_policy`.
