# GO-CAM check: folic acid terms in folate models

Parent page: [FOLATE](../FOLATE.md). Source: `gocams/index.tsv` and the cached
`gocams/<model>/<model>-src.yaml` files, scanned 2026-12-14 for activities whose
molecular function or biological process is one of the folate/folic acid terms
listed in [GRANULARITY_ANALYSIS.md](GRANULARITY_ANALYSIS.md), or the
class-level folate process terms.

## Models that use a molecule-level folic acid term

| Model | Title | Activities on a folic acid term | What would change |
|---|---|---|---|
| `66a3e0bb00002988` | pteridine-containing compound metabolic process (GO:0042558), mitochondrial (*S. pombe*) | dfr1 DHFR `part_of` GO:0046655; fol1 (three activities), abz1, abz2 `part_of` GO:0046656; flx1 `enables` GO:0008517 folic acid transmembrane transporter activity | GO:0046655 → GO:0046654 for dfr1 (the model's other DHFR context); GO:0046656 → GO:0046654 (or the renamed class term) for fol1/abz1/abz2; GO:0008517 is right only if renamed to the class; flx1's folate transport is itself unproven (see SPBC27B12.09c review) |
| `6870555700003085` | pteridine-containing compound metabolic process (GO:0042558), cytosolic (*S. pombe*) | dfr1 `part_of` GO:0046655; mtd1 NAD-MTHFD `part_of` GO:0046656; fol1, abz1, abz2 `part_of` GO:0046656 | as above; mtd1 belongs in GO:0035999 folate cycle, not biosynthesis |
| `671ae02600003666` | Tetrahydrofolylpolyglutamate biosynthetic process 1 (Mouse) | Folr1 `enables` GO:0061714 folic acid receptor activity; Slc46a1 GO:0140211 folic acid:proton symporter activity | rename-only (proposals 8, 9) |
| `67369e7600001117` | Tetrahydrofolylpolyglutamate biosynthetic process 2 (Mouse) | Slc25a32 and Slc46a1 `enables` GO:0008517 | rename-only; the Slc25a32 activity should be reconsidered (primary substrate FAD) |
| `YeastPathways_PWY3O-20` | folate polyglutamylation (SGD import) | MET7, FOL3, DFR1, MET12, MET13, MIS1, ADE3, SHM1, SHM2 all `part_of` GO:0046655 | replace with GO:0046901 (MET7, FOL3) and GO:0035999 (one-carbon enzymes); DFR1 GO:0046654 |
| `YeastPathways_PWY3O-697` | folate interconversions (SGD import) | MTD1, MET12, MET13, DFR1, MIS1, ADE3, GCV complex, SHM1, SHM2, CDC21 `part_of` GO:0046655 | GO:0035999 folate cycle throughout (the pathway is the folate cycle) |
| `YeastPathways_PWY3O-45` | folate biosynthesis II (SGD import) | ABZ1, ABZ2, FOL1, FOL2, FOL3, DFR1 `part_of` GO:0046656 | GO:0046654 tetrahydrofolate biosynthetic process |
| `YeastPathways_PWY-6147` | 6-hydroxymethyl-dihydropterin diphosphate biosynthesis I | FOL1, FOL2 `part_of` GO:0046656 | GO:0046654 (or a pterin-branch term) |
| `YeastPathways_PWY-6543` | 4-aminobenzoate biosynthesis | ABZ1, ABZ2 `part_of` GO:0046656 | GO:0046654; the activities make pABA, the folate precursor |

## Models already at class level (no change)

`60e7989d00001485`, `67369e7600001890`, `67369e7600003532`,
`67369e7600003835` (mouse tetrahydrofolate interconversion 1a, 2, 3, 4) use
GO:0035999; `YeastPathways_FOLSYN-PWY-1` and `YeastPathways_PWY-2201` use
GO:0035999; `YeastPathways_PWY-6614` uses GO:0046654. These show the
class-level pattern the other models should follow. Two of them have unrelated
oddities that a GO-CAM review should pick up: `YeastPathways_FOLSYN-PWY-1`
places ABZ1/ABZ2, FOL1/FOL2/FOL3 and DFR1 `part_of` GO:0035999 folate cycle
(they are biosynthesis), and `671ae02600003666` places Folr1 and Slc46a1
`part_of` GO:0046654 tetrahydrofolate biosynthetic process (uptake is not
biosynthesis in an animal).

## Summary

- 9 models (2 PomBase, 2 MGI-style mouse, 5 SGD YeastPathways imports) carry
  a molecule-level folic acid term on 50+ activities.
- If GO merges GO:0046655/GO:0046656 into the class terms (proposals 1-2), the
  YeastPathways and PomBase activities are repaired automatically by the merge;
  no curator edit is needed, though the more specific GO:0046654/GO:0035999/
  GO:0046901 are better targets than the merged class term.
- The transport and receptor activities need only a rename.
- None of the models uses GO:0046657 or GO:0005542.
