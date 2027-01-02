# PANTHER 19.0 bL27 assignments

Run from the repository root with the project environment. `family.py` reads the project's pinned PANTHER 19.0 SQLite release at `.cache/panther_release/PANTHER19.0.sqlite`. `classification.py` checks representative proteins against the corresponding release-19 species classification files. `chloroplast.py` extracts the locus-specific rows from the original Arabidopsis chloroplast proteome supplements.

```sh
d=interpro/panther/PTHR15893
python "$d/family.py" > "$d/family.tsv"
python "$d/classification.py" > "$d/classification.tsv"
python "$d/chloroplast.py" > "$d/chloroplast.tsv"
```

All nine representatives occur in the declared subfamilies in the species classifications. The family tree has 201 leaves. The 111-leaf green-plant node contains a 59-leaf branch with the 6XYW mitochondrial reference Q9ZVX0, a 50-leaf branch with the Arabidopsis chloroplast protein Q9FLN4, and two algal leaves with separate mitochondrial and chloroplast chain assignments. The numbered human Arg49 and Ser35 contact positions map to columns 48 and 35, respectively. Counts include gaps. [Tree and alignment](family.tsv) · [Release classifications](classification.tsv) · [PMID:18431481, Tables S1 and S2](chloroplast.tsv) · [Chain assignments](../../../genes/human/MRPL27/MRPL27-bioinformatics/sources.tsv)
