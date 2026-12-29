# PANTHER 19.0 mL41 tree and RNA-contact column

Run these commands from the repository root. The tree script uses the project PANTHER 19.0 SQLite release at `.cache/panther_release/PANTHER19.0.sqlite`. The classification check reads the release-19 species files for the five representative accessions.

```sh
d=interpro/panther/PTHR21338
python "$d/family.py" > "$d/family.tsv"
python "$d/classification.py" > "$d/classification.tsv"
```

The two main branches contain 44 and 57 sequences. The human and yeast PAINT donors both lie on the first; the cauliflower mitochondrial model uses an Arabidopsis mL41 sequence on the second. The separate pepper and tobacco SF1 sequences both carry lysine at the alignment column of human Lys24. Of the 99 SF0 sequences, 98 have lysine and one is gapped. The human atom pair is measured directly in 7QI4. [Tree and columns](family.tsv) · [Species classifications](classification.tsv) · [Chain assignments](../../../genes/human/MRPL41/MRPL41-bioinformatics/sources.tsv) · [Contact measurements](../../../genes/human/MRPL41/MRPL41-bioinformatics/structure.tsv)
