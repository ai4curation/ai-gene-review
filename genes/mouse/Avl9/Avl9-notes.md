# Curation Notes for Mouse `Avl9` (`UniProtKB:Q80U56`)

## 1. Literature Search Record (2026-12-30)

- Exhaustive PubMed searches conducted on 2026-12-30 for `("Avl9"[tiab] OR "Kiaa0241"[tiab] OR "D6Ertd365e"[tiab]) AND (mouse OR murine OR "Mus musculus")` returned **0 primary biochemical or molecular-function characterization papers** on mouse `Avl9` (`MGI:1926187`, `UniProtKB:Q80U56`, 649 aa). Only large-scale cDNA cloning and global phosphoproteomics screens appear in `Avl9-uniprot.txt`, none of which assays enzymatic or binding activity in mouse.

## 2. Orthology, Active-Site Conservation, and Membrane Feature Audit (`PTHR31017:SF1`)

- **One-to-one mammalian ortholog of human `AVL9`**: Mouse `Avl9` (`Q80U56`, 649 aa) shares 96% sequence identity over 497 aligned match columns (tree distance `0.019` from speciation node `PTN000773184` at `Euarchontoglires`) with human `AVL9` (`UniProtKB:Q8NBF6`, 648 aa) in `PANTHER:PTHR31017:SF1` (`Avl9-phylo.yaml`).
- **Conserved monomeric DENN Arf/Arl-GAP catalytic site (`PMID:42714338`)**:
  - Vignogna & Fromme 2026 (`PMID:42714338`) demonstrated that *S. cerevisiae* `Avl9` (`Q12500`) is a Rab8/Sec4-recruited Arf1/Arl1 GAP requiring catalytic arginine finger `R116`, and that purified human `AVL9` (`Q8NBF6`) exhibits robust GAP activity toward human `ARL1` (`3.9 x 10^4 M^-1 s^-1`) and requires the orthologous `uDENN` β4–β5 catalytic arginine **`R111`** to promote cell migration.
  - Mouse `Avl9` (`Q80U56`) is 100% identical to human `AVL9` across the catalytic β4–β5 loop (`104-118 VRQADITRETVQKSV`), conserving **`R111`**, `uDENN` structural glycine **`G65`**, and Rab8 site B residues **`L136`**, **`G177`**, and **`F493`** (`interpro/panther/PTHR31017/PTHR31017-bioinformatics/RESULTS.md`).
- **Audit of UniProt `FT TRANSMEM 204..229` (`Single-pass membrane protein`)**:
  - `Avl9-uniprot.txt` annotates `FT TRANSMEM 204..229` and `CC -!- SUBCELLULAR LOCATION: ... Single-pass membrane protein {ECO:0000305}`. However, residues `204..229` lie squarely inside the soluble globular `cDENN` subdomain (`FT DOMAIN 173..341`), with `maxKD19 = 1.737` (below 1.8) and mean segment Kyte-Doolittle hydropathy `1.554` (`PTHR31017-bioinformatics/RESULTS.md`). Recorded as `WRONG_STATEMENT` on `UNIPROT`. Because `AVL9` genuinely associates peripherally with secretory and recycling endosome membranes via Rab GTPases (`PMID:25621300`, `PMID:42714338`), `GO:0016020` (`membrane`, `IEA`) is retained as `KEEP_AS_NON_CORE` on peripheral-membrane biological grounds.

## 3. Annotation Decisions (Harmonized 100% with Read-Only `human/AVL9` and `PTHR31017-review.yaml`)

- `GO:0003674` (`molecular_function`, `ND`, `GO_REF:0000015`): **`ACCEPT`** with `nd_case: INFERABLE` (no mouse-specific MF paper exists per our 2026-12-30 literature search, whereas ARL1/Arf GAP activity is established in human and yeast orthologs `PMID:42714338`, so no `MF_DARK` biology gap applies).
- `GO:0005737` (`cytoplasm`, `IBA`): **`KEEP_AS_NON_CORE`** (per eukaryotic cytoplasm policy).
- `GO:0016020` (`membrane`, `IEA`): **`KEEP_AS_NON_CORE`** (peripheral endosomal/secretory vesicle membrane association, while flagging UniProt's `Single-pass membrane protein` defect).
- `GO:0016477` (`cell migration`, `IEA` / `ISO` / `ISS` from `Q8NBF6`): **`ACCEPT`** across all three rows, matching read-only `human/AVL9`.
- `GO:0055037` (`recycling endosome`, `IEA` / `ISO` / `ISS` from `Q8NBF6`): **`KEEP_AS_NON_CORE`** across all three rows, matching read-only `human/AVL9`.
- `NEW` `GO:0005096` (`GTPase activator activity`, `ISS` from `UniProtKB:Q8NBF6`, `PMID:42714338`): Proposed based on 96% overall identity and 100% conservation of the `R111` catalytic arginine finger in human `AVL9`.
