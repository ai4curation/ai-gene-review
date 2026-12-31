# Equc1 — curation notes (ALLERGENS backlog, mammalian inhalant cohort)

Equ c 1, major horse allergen; secreted odorant-binding lipocalin; cross-reactive lipocalin group (Fel d 4/Can f 6/Bos d 2). ACCEPT odorant binding+extracellular; over-annotated generic small molecule binding.

## 2026-12-22 — re-review (second look, no prior history record)

- **Found the native-ligand study.** Tracing reference 26 of PMID:35991307 led to
  PMID:17087495 (D'Innocenzo et al., Biochemistry 2006):
  [source: PMID:17087495 "When purified from horse sweat, this protein contained oleamide and other organic molecules as natural ligands."]
  and
  [source: PMID:17087495 "Ligand binding experiments indicated good protein selectivity toward volatile compounds having a straight chain structure of 9-11 carbon atoms, suggesting a role of this lipocalin in chemical communication."].
  This makes Equ c 1's odorant-binding row the **best-evidenced** of the seven reviews in
  this family, and the only one with an identified natural ligand. Previously the row cited
  only the UniProt calycin/lipocalin family line.
- Added the PTN000152998 tree reading, PMID:10787420 (2.3 A structure: internal cavity,
  novel dimer described as the functional form) and PMID:20621650 (the Can f 2 structure
  paper, for the calyx comparison with Equ c 1, MUP1 and alpha-2u-globulin).
- `GO:0036094` relabelled MARK_AS_OVER_ANNOTATED → KEEP_AS_NON_CORE: native Equ c 1 was
  purified *with small molecules bound*, so the term is demonstrably true.
- Note on ligand chemistry: oleamide is a fatty acid **amide**, not a fatty acid, so it does
  not support `GO:0005504` (GO def: "aliphatic monocarboxylic acids"). No fatty-acid-binding
  row proposed for Equ c 1.
- Gap recorded: the signal the ligand conveys, and its receiver, have never been tested —
  unlike Fel d 4, where the protein itself was shown to act on the mouse VNO.
