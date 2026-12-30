# Curation Notes for *Saccharomyces cerevisiae* `ATG12` (`UniProtKB:P38316`)

## 1. Sequence & Structural Verification (`PTHR13385:SF0`)
- **UniProtKB**: `P38316` (`ATG12_YEAST`), `186 aa`, `SV=1`, `SGD:S000000421` (`YBR217W`, `APG12`).
- **Programmatically verified coordinates (`survey_pthr13385.py`)**:
  - Disordered N-terminal regulatory region (`1..99`, containing `REGION 1..43` and `REGION 68..98`): negatively regulates `Atg7–Atg12` conjugation under nutrient-rich conditions (`ATG12-deep-research-sgd.md`), while the C-terminal UBL beta-grasp core (`100..186`, `PDB:3W1S`) is necessary and sufficient for `Atg5` conjugation and autophagy (`PMID:16874032`).
  - Backside `Atg3`-contacting surface: `Lys103` (`100-NIQKIQI-106`), `Val121` (`118-KPSVCKI-124`), `Cys122` (`119-PSVCKIS-125`) — diverged from the metazoan/plant `Lys54/Lys72/Trp73` pocket (`PMID:23202584`, `PMID:24191030`), while yeast `Atg12–Atg5` binds `Atg3` (`I29`–`I31` IAxY/E2-interface, `PMID:23238393`) and allosterically reorients `Atg3` catalytic `Cys234` toward `Thr213` (`PMID:23503366`).
  - Continuous E3-activating surface patch: `Gly112` (`109-QPIGSIG-115`) and penultimate `Phe185` (`182-SVAFG-186`).
  - `Atg5`-interface patch: `Phe154` (`151-NNSFAPS-157`) and `Gln159` (`156-PSPQQNI-162`).
  - Exposed C-terminal catalytic glycine: `Gly186` (`183-VAFG-186`, `FT CROSSLNK 186`, interchain glycyl-lysine isopeptide with `Lys149` of `Atg5`, `PMID:9759731`).

## 2. Source Defects Audited (`SGD` MOD Description & `UniProtKB:P38316`)
1. **SGD hand-written gene description (`ATG12-deep-research-sgd.md`)**:
   - Accurately summarizes `Atg5p` conjugation, `Atg8p` lipidation, `Atg3p` catalytic-site rearrangement (`PMID:23503366`), `Atg16p` membrane-binding complex (`PMID:11897782`, `PMID:23064152`), Cvt pathway (`PMID:9759731`), and N-terminal negative regulation, **EXCEPT** the final clause: **`"homolog of mammalian ULK1"`**!
   - **Defect (`IDENTIFIER_TRANSPOSITION`)**: Yeast **`ATG1`** (`YGL180W`) is the serine/threonine kinase homolog of mammalian `ULK1`; `ATG12` (`YBR217W`) is the homolog of mammalian ubiquitin-like modifier **`ATG12`** (`O94817`, `PMID:9852036`). Recorded as `CONFIRMED` `WRONG_STATEMENT` on `SGD:S000000421`.
2. **UniProtKB `P38316` (`ATG12-uniprot.txt`) `FT:MUTAGEN 154`**:
   - Asserts: `FT MUTAGEN 154 /note="F->A: Impairs conjugation to ATG5 and autophagic activity." /evidence="ECO:0000269|PubMed:16874032"`.
   - **Defect (`WRONG_STATEMENT`)**: Hanada & Ohsumi (`PMID:16874032`) explicitly demonstrate the opposite for conjugation: `"mutation at Y149 affects conjugate formation catalyzed by Atg10, an E2-like enzyme, while mutation at F154 has no effect on Atg12-Atg5 conjugate formation but its hydrophobic nature is essential for autophagy."` Only `Y149A` impairs `Atg12–Atg5` conjugation; `F154A` forms the covalent `Atg12–Atg5` conjugate normally while failing in `Atg12–Atg5·Atg16` complex assembly and `Atg8–PE` lipidation!

## 3. GOA Review Decisions (`43` review entries covering all `44` GOA rows)
- **Exact-duplicate GOA row collapsed (`44` GOA rows -> `43` `existing_annotations`)**: `(GO:0034274, part_of, IDA, PMID:11897782)` appears twice in `ATG12-goa.tsv`, differing only in assigning source (`ComplexPortal` `20240827` and `SGD` `20130807`).
- **Core functions (`ACCEPT`)**: `GO:0031386` (`protein tag activity`, 4 rows), `GO:0019776` (`Atg8-family ligase activity`, `contributes_to`, 2 rows), `GO:0000045` (`autophagosome assembly`, 4 rows), `GO:0006501` (`C-terminal protein lipidation`, 1 row), `GO:0016236` (`macroautophagy`, 1 row), `GO:0034274` (`Atg12-Atg5-Atg16 complex`, 2 rows), `GO:1990234` (`transferase complex`, 1 row), `GO:0000421` (`autophagosome membrane`, 1 row), `GO:0005829` (`cytosol`, 2 rows).
- **Refinements & Decompositions (`MODIFY`)**:
  - `GO:0008047` (`enzyme activator activity`, `IDA PMID:23503366`): `MODIFY` -> `GO:0019776` (`Atg8-family ligase activity`), because `Atg12–Atg5` stimulates `Atg3` E2 conjugase activity specifically as the E3-like Atg8-family ligase (`PMID:17986448`, `PMID:23503366`).
  - `GO:0061739` (`protein lipidation involved in autophagosome assembly`, `IMP PMID:24485455`): precomposed `"X involved in Y"` term decomposed (`MODIFY`) to genus `GO:0006501` (`C-terminal protein lipidation`, accepted on `P38316`) with `decomposed_into: {in_core_functions: true}` capturing `GO:0000045` (`autophagosome assembly`) in `core_functions`.
  - `GO:0034045` (`phagophore assembly site membrane`, 3 rows): retired upstream; `MODIFY` -> `GO:0061908` (`phagophore`).
- **Yeast-valid selective autophagy pathways (`KEEP_AS_NON_CORE`)**:
  - Unlike animals and plants, *S. cerevisiae* genuinely executes `GO:0032258` (`cytoplasm to vacuole targeting by the Cvt pathway`, `PMID:9759731`), `GO:0034727` (`piecemeal microautophagy of the nucleus`, `PMID:18701704`, where `SGD:S000000421` is the PAINT seed!), and `GO:0044804` (`nucleophagy`, late nucleophagy `PMID:22768199`), alongside `GO:0000422` (`autophagy of mitochondrion`, `PMID:19793921`), `GO:0061723` (`glycophagy`), and `GO:0097352` (`autophagosome maturation`). Keeping `GO:0034727` as `KEEP_AS_NON_CORE` on yeast `P38316` aligns 100% with `PTHR13385-review.yaml` (`MOVE_IBD -> PTN000333077` Saccharomycetaceae).
- **Generic terms**: `GO:0005737` (`cytoplasm`, 1 row) -> `TOO_GENERAL`; `GO:0005515` (`protein binding`, 11 `IPI` rows with `Atg5`/`Q12380` and `Atg16`/`Q03818`) -> `REMOVE` under `protein_binding_policy` (`GO:0031386` and `GO:0034274` are already directly annotated on `P38316`).
