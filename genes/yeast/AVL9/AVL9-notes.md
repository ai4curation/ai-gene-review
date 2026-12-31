# Curation Notes for *Saccharomyces cerevisiae* `AVL9` (`UniProtKB:Q12500`, `YLR114C`)

## 1. Identifier Verification (`Q12500` vs `P48562`)

- Authentic *S. cerevisiae* `AVL9` (`YLR114C`, `SGD:S000004104`, late secretory pathway protein Avl9) is **`UniProtKB:Q12500`** (764 aa, `PANTHER:PTHR31017:SF1`, leaf `PTN000773197`). Note that `UniProtKB:P48562` is `CLA4_YEAST` (PAK kinase Cla4 in `PTHR45832`), an unrelated gene.

## 2. Molecular Mechanism and Biological Roles (`PMID:17229886`, `PMID:42714338`, `PMID:42459062`)

- **Discovery in late-Golgi exocytic transport (`PMID:17229886` Harsay & Schekman 2007)**:
  - Isolated `AVL9` (`YLR114C`) in an `avl` (*a*rsenic/*v*ps1 *l*ethal) screen for mutants synthetically lethal in a `vps1Δ apl2Δ` double mutant lacking dynamin-like GTPase Vps1p and AP-1 subunit Apl2p.
  - Conditional depletion of Avl9p in `vps1Δ apl2Δ` cells blocks secretion of Bgl2p and invertase, accumulates abundant Golgi-like fenestrated/vesicular membranes, depolarizes the actin cytoskeleton, and impairs polarized bud growth; temperature-sensitive `avl9-G52D` (`G52` in `uDENN`) is deleterious in this sensitized background.
- **Biochemical identification as the prototype monomeric DENN-domain Arf-GAP (`PMID:42714338` Vignogna & Fromme 2026)**:
  - AlphaFold-Multimer modeling of `Avl9`–`Arf1` revealed a conserved `uDENN` β4–β5 loop arginine **`R116`** (`109-123 TKDKDVTRSTVQKAI`) positioned as a canonical catalytic arginine finger adjacent to the γ-phosphate of GTP.
  - Purified monomeric `Avl9` stimulates GTP hydrolysis on soluble `Arf1` at `1.5 x 10^4 M^-1 s^-1` (10-fold faster than established Arf-GAP `Age2`) and also activates yeast `Arl1` (`0.36 x 10^4 M^-1 s^-1`) and other yeast Arf-family GTPases in vitro. Alanine substitution **`R116A`** completely abolishes GAP activity in vitro and phenocopies `avl9Δ` synthetic lethality in `apl2Δ vps1Δ` cells without altering `Avl9` expression or localization.
  - Genetically, `avl9Δ` partially rescues the high-temperature lethality of `sec7-1` (temperature-sensitive allele of the late-Golgi Arf1 GEF `Sec7`), confirming antagonistic in vivo Arf1 GAP activity.
  - **Rab8/Sec4 effector recruitment on secretory vesicles**: Native/sole-copy `Avl9` colocalizes with `Sec4` (yeast Rab8) on polarized secretory vesicles at the cellular bud tip and bud neck. Prenylated `Rab8`/`Sec4` (but not `Rab5`) directly recruits purified `Avl9` to liposomes and boosts its GAP rate on membrane-bound myristoylated `Arf1` to `480 x 10^4 M^-1 s^-1`. Recruitment is mediated by two distinct Rab-binding surfaces on `Avl9`: `site A` (`F261`, `F272`, `L461`) and essential `site B` (`I141`, `G185`, `D370`, disrupted by `avl9-G52D`).
- **Endosomal cargo recycling (`PMID:42459062` Rioux, Manj & Prosser 2026)**:
  - Shows that `avl9Δ` impairs endosomal recycling of the v-SNARE `Snc1` without altering plasma-membrane delivery of endocytosis-defective `Snc1EN-`, and exhibits synthetic recycling defects with `rcy1Δ` and `snx4Δ` (but not `vps35Δ`), indicating that `Avl9` acts at the secretory/endosomal recycling interface.

## 3. Provider and Database Audits

- **SGD curated description (`AVL9-deep-research-sgd.md`)**: Already updated by SGD curators to state `"GTPase-activating protein for Arf1p (Arf-GAP); functions as a Sec4p-effector on secretory vesicles; involved in exocytic transport from the Golgi in the late secretory pathway..."` — 100% verified against `PMID:42714338`, `PMID:17229886`, `PMID:22842922`, and `PMID:26928762`!
- **Stale SGD `ND` row in GOA (`AVL9-goa.tsv`)**: Despite updating its prose summary, SGD's `20130807` `ND` annotation on `GO:0003674` (`molecular_function`, `GO_REF:0000015`) remains active in GOA! Marked **`REMOVE`** with `nd_case: STALE` and `source_defects` (`resource: SGD`, `requested_change: DELETE_ROW`).
- **UniProt `AVL9-uniprot.txt`**: `CC:FUNCTION` cites only `PMID:17229886` and omits `Avl9`'s Arf1 GAP enzymatic activity and Sec4 effector recruitment (`PMID:42714338`); recorded as `MISSING_STATEMENT` on `UNIPROT`.

## 4. Annotation Summary

- `GO:0003674` (`molecular_function`, `ND`): **`REMOVE`** (`nd_case: STALE`).
- `GO:0005737` (`cytoplasm`, `HDA` `PMID:14562095`, `HDA` `PMID:22842922`, `IBA`, `IEA`): **`TOO_GENERAL`** (all 4 rows, entailed by secretory vesicle, bud tip, and bud neck assertions per eukaryotic cytoplasm policy).
- `GO:0005934` (`cellular bud tip`, `HDA` `PMID:22842922`): **`ACCEPT`**.
- `GO:0005935` (`cellular bud neck`, `HDA` `PMID:26928762`): **`ACCEPT`**.
- `GO:0006892` (`post-Golgi vesicle-mediated transport`, `IMP` `PMID:17229886`): **`ACCEPT`**.
- `NEW` `GO:0005096` (`GTPase activator activity`, `IDA`, `PMID:42714338`): Direct biochemical proof of Arf1/Arl1 GAP catalysis requiring `R116` (harmonized with `PTHR31017-review.yaml` and `human/AVL9`).
- `NEW` `GO:0031267` (`small GTPase binding`, `IDA`, `PMID:42714338`): Direct liposome-pelleting binding of purified `Avl9` to prenylated `Sec4`/`Rab8` via sites A and B.
- `NEW` `GO:0099503` (`secretory vesicle`, `IDA`, `PMID:42714338`): Live-cell colocalization with `Sec4` on polarized secretory vesicles and direct recruitment to `Sec4`-bearing membranes.
