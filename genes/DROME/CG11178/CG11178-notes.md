# Curation Notes for *Drosophila melanogaster* `CG11178` (`UniProtKB:Q9VYB2`, `FBgn0030499`)

## 1. Literature and MOD Search Record (2026-12-30)

- Exhaustive PubMed searches conducted on 2026-12-30 for `("CG11178"[tiab] OR "FBgn0030499"[tiab] OR "Q9VYB2"[tiab])` and `("Avl9"[tiab] AND Drosophila)` returned **0 primary experimental publications** characterizing *Drosophila* `CG11178` (`UniProtKB:Q9VYB2`, 707 aa, `PE 3: Inferred from homology`).
- Running `ai-gene-review mod-description-deep-research DROME CG11178` confirmed that FlyBase carries **no hand-written curated gene summary** for `FBgn0030499`.

## 2. Phylogenetic and Structural Analysis (`PTHR31017:SF1`)

- **Single *Drosophila* member of `PTHR31017`**: `CG11178` (`Q9VYB2`, 707 aa, leaf `PTN000773192`) is the sole one-to-one *D. melanogaster* ortholog of yeast `Avl9` (`Q12500`) and human `AVL9` (`Q8NBF6`, 44% sequence identity over 477 aligned match columns; speciation at `Bilateria` `PTN000773181`; `CG11178-phylo.yaml`), as insects secondarily lost the sister `PTHR31017:SF2` (`DENND11`) paralog (`interpro/panther/PTHR31017/PTHR31017-bioinformatics/RESULTS.md`).
- **Complete conservation of the monomeric DENN Arf/Arl-GAP active site**:
  - `CG11178` retains all three lobes of the soluble tripartite `uDENN`–`cDENN`–`dDENN` fold (`uDENN` occupancy `1.0`, `cDENN` occupancy `1.0`, `dDENN` occupancy `0.9174`; `maxKD19 = 1.637` at residue 200, no transmembrane helices).
  - Crucially, `CG11178` conserves the `uDENN` β4–β5 loop catalytic arginine finger at **`R105`** (`98-112 IRTADLTRSTVQKSV`), matching yeast `Avl9` `R116` (`TKDKDVTRSTVQKAI`) and human `AVL9` `R111` (`VRQADITRETVQKSV`), along with `uDENN` structural glycine **`G59`** (`avl9-G52` equivalent) and Rab8 site B residues **`L130`** and **`G173`** (`PMID:42714338`, `PTHR31017-bioinformatics/RESULTS.md`).

## 3. Annotation Decisions

- `GO:0003674` (`molecular_function`, `ND`, `GO_REF:0000015`): **`ACCEPT`** with `nd_case: INFERABLE` (citing this 2026-12-30 search showing 0 *Drosophila*-specific experimental MF publications, while monomeric Arf/Arl GAP catalysis is experimentally established across fungal and human `SF1` orthologs in `PMID:42714338`).
- `GO:0005737` (`cytoplasm`, `IBA` from `PANTHER:PTN001256550` / `UniProtKB:Q8NBF6`): **`KEEP_AS_NON_CORE`** (per eukaryotic cytoplasm policy).
- `GO:0016477` (`cell migration`, `ISS` from `UniProtKB:Q8NBF6`): **`KEEP_AS_NON_CORE`** (plausible metazoan cellular context transferred by FlyBase from human `AVL9`, downstream of core vesicular Arf/Arl GAP trafficking and untested in *Drosophila*).
- `GO:0055037` (`recycling endosome`, `ISS` from `UniProtKB:Q8NBF6`): **`KEEP_AS_NON_CORE`** (consistent with read-only `human/AVL9` and `mouse/Avl9`).
- `NEW` `GO:0005096` (`GTPase activator activity`, `ISS` from `UniProtKB:Q8NBF6`, `PMID:42714338`): Proposed based on one-to-one Bilaterian orthology (44% identity over 477 columns) and exact conservation of the β4–β5 loop catalytic arginine finger `R105`.
