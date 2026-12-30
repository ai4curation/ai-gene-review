# CpGAPDH reference and assay constructs

Both wild-type structures, 1VSU (apo) and 1VSV (NAD-bound), match all 339 residues of Iowa II Q5CWT6. The PDB source organism for these proteins is *C. parvum* and SIFTS links them to Q7YYQ9. Sequence identity establishes that the assayed protein sequence applies to Q5CWT6. It does not establish the strain of the specimen. PDBe records 1VSU and 1VSV as the replacements for the paper’s original 3CHZ and 3CIE. [Apo structure](https://www.rcsb.org/structure/1VSU) · [Holo structure](https://www.rcsb.org/structure/1VSV)

The ternary complex 3CIF matches 337 of 339 residues, with C153S and F298L in Iowa II numbering. Cook et al. describe the catalytic-site substitution. The sequence deposit establishes the second difference but does not establish its origin or its effect. The separate Iowa II structure 3CPS matches residues 4–339 exactly. [Ternary complex](https://www.rcsb.org/structure/3CIF) · [Iowa II structure](https://www.rcsb.org/structure/3CPS)

Run `python compare.py` from this directory to retrieve entity 1 from each RCSB entry and compare its depositor sequence with the adjacent archived UniProt record (entry version 114, sequence version 1). Positions refer to the complete deposited polymer, including any tag. Electron density can cover fewer positions.

- 1VSU entity 1: Q5CWT6 1–339, polymer 21–359, 339/339 identical; differences: none
- 1VSV entity 1: Q5CWT6 1–339, polymer 21–359, 339/339 identical; differences: none
- 3CIF entity 1: Q5CWT6 1–339, polymer 21–359, 337/339 identical; differences: C153S, F298L
- 3CPS entity 1: Q5CWT6 4–339, polymer 19–354, 336/336 identical; differences: none
