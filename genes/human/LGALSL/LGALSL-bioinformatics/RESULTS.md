# The galectin binding pocket in human LGALSL

The PANTHER 19.0 alignment puts all 28 SF98 members below PTN002602539. Human LGALSL has Arg94 and Arg106 at positions corresponding to human galectin-1 His53 and Trp69. Chicken LGALSL has Arg93 and Trp105. The chicken protein retains this tryptophan despite lacking canonical lactose binding. These comparisons justify examining the ligand assay for each ortholog before transferring specificity. [source: PMID:27268118 "The chicken protein is monomeric and has lost the canonical galectin property of binding lactose."]

The family review assesses all seven PAINT gains for carbohydrate, galactoside and lactose binding. Its focus is the root gain inherited by LGALSL and the ligand-specific gains in comparison clades. The remaining 23 PAINT assertions concern other terms. Human galectin-1 structure 1GZW and frog galectin-Ib structure 3WUD each contain lactose, giving direct support on both branches of the tetrapod SF97 gain. The ligand names, chains and accession lookup are in `ligand_records.tsv`.

Run these commands from the repository root with its Python environment and pinned PANTHER 19.0 release. The first two scripts write the adjacent TSV. The third prints the mapping, antibody and pair-specific interaction records.

```bash
study=genes/human/LGALSL/LGALSL-bioinformatics
PYTHONPATH=src python "$study/binding_site.py"
python "$study/ligand_records.py"
python "$study/sources.py" > "$study/sources.tsv"
```
