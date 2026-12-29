# ALKBH2 metal-binding residues in PANTHER 19.0

Human Q6NS38 positions H171, D173 and H236 map to alignment columns 244, 246 and 328 (one-based). The H-D-H pattern occurs in 77 of 82 SF1 sequences and four of five SF4 sequences. Gaps or substitutions in this alignment do not establish loss of catalysis. The ligands identify a metal-coordination geometry. Substrate chemistry requires independent evidence. [Human complex, Fig. 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC2587245/)

Run from the repository root with the release 19.0 SQLite database available to PantherRelease.

```sh
uv run python genes/human/ALKBH2/ALKBH2-bioinformatics/metal_site_columns.py
```

The checked-in TSV lists every leaf, its subfamily and all three residues. Mouse Q6P6J4 and Arabidopsis Q9SIE0 retain H-D-H. Their first ligand is H149 and H213 in the respective Swiss-Prot records. [Mouse](https://www.uniprot.org/uniprotkb/Q6P6J4/entry) · [Arabidopsis](https://www.uniprot.org/uniprotkb/Q9SIE0/entry)
