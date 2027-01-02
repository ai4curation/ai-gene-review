# Curation Notes for Zebrafish `dennd11` (`UniProtKB:Q1LX49`)

## 1. Literature Search Record (2026-12-30)

- Exhaustive PubMed searches conducted on 2026-12-30 for `("dennd11"[tiab] OR "kiaa1147"[tiab] OR "lchn"[tiab] OR "ch211-238n5.4"[tiab] OR "zgc:158625"[tiab] OR "Q1LX49"[tiab]) AND (zebrafish OR "Danio rerio")` returned **0 experimental publications** characterizing zebrafish `dennd11` (`ZFIN:ZDB-GENE-050419-80`, `UniProtKB:Q1LX49`, 490 aa; `PE 3: Inferred from homology`).

## 2. Structural and Phylogenetic Context (`PTHR31017:SF2`)

- **Placement**: Zebrafish `dennd11` (`Q1LX49`, 490 aa, `PTN002025431`) is the single teleost ortholog of mammalian `DENND11`/`LCHN` within the monophyletic `PANTHER:PTHR31017:SF2` clade (`PANTHER:PTN002025417`), encoding a soluble cytoplasmic tripartite `uDENN` (`19–221`)–`cDENN` (`249–397`)–`dDENN` (`399–490`) protein lacking transmembrane helices (`maxKD19 = 1.674` at residue 302; `interpro/panther/PTHR31017/PTHR31017-bioinformatics/RESULTS.md`).
- **Conserved candidate Arf-GAP arginine finger vs erroneous UniProt GEF text**: `Q1LX49` preserves 100% identity across the mammalian `SF2` `uDENN` β4–β5 loop (`174-188 PVESELERGARMKSV`), retaining the predicted catalytic arginine finger **`R181`** (aligned to yeast `Avl9` `R116`, human `AVL9` `R111`, and human `DENND11` `R147`) and structural glycine **`G148`** (`PMID:42714338`, `PTHR31017-bioinformatics/RESULTS.md`). Conversely, `DENND11` lacks sequence conservation at the canonical `DENND1B` Rab-GEF interface (`PMID:42714338`), so UniProt's `CC:FUNCTION` statement `"Probable guanine nucleotide exchange factor (GEF). May promote the exchange of GDP to GTP, converting inactive GDP-bound small GTPases into their active GTP-bound form."` and keyword `Guanine-nucleotide releasing factor` are recorded as `WRONG_STATEMENT` on `UNIPROT`.

## 3. Annotation Decisions

- `GO:0005737` (`cytoplasm`, `IBA` from `PANTHER:PTN001256550` / `UniProtKB:Q8NBF6`): **`KEEP_AS_NON_CORE`** (per eukaryotic cytoplasm policy). Soluble globular tripartite DENN architecture conserved across `PTHR31017` and supported in `SF2` by somatodendritic/growth-cone cytoplasmic localization of rat `LCHN` (`PMID:17394467`).
- Explicit `BIOLOGY` (`dark_aspect: WHOLLY_DARK` / `MF_DARK`) knowledge gap recorded because `dennd11` is experimentally unstudied in zebrafish and no `PTHR31017:SF2` member has been biochemically tested for Arf/Arl GAP catalysis.
