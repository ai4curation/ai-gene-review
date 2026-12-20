# Af293 Erg2 sequence and phylogenetic placement

## Pairwise alignment of the ISS donor

Run the following command from the repository root with Biopython 1.85. The script reads the two committed UniProtKB flat files and takes the first optimal global alignment (BLOSUM62, gap open −10, extension −0.5, including end gaps). A paired position contains a residue from each sequence. Identity uses paired positions as the denominator. Coverage uses each full-length sequence as the denominator.

```sh
python genes/ASPFU/erg2/erg2-bioinformatics/align_erg2.py
```

```text
Q4WJU9 and P32352 share 106 identical residues across 214 paired positions.
Identity among paired positions: 49.5%
Q4WJU9 coverage: 214/239 (89.5%)
P32352 coverage: 214/222 (96.4%)
```

## PANTHER placement of the IBA annotations

With the indexed PANTHER 19.0 release installed, run `just phylo ASPFU erg2` from the repository root. For an existing index elsewhere, run `python -m ai_gene_review.etl.gene_phylo ASPFU erg2 --db /path/to/PANTHER19.0.sqlite`. The generated extract records the full root-to-leaf lineage of Q4WJU9, the annotated ancestors, the seed relationships and the PAINT losses checked for each row. [Canonical tree extract](../erg2-phylo.yaml)

Af293 inherits the isomerase and ergosterol pathway annotations from the Dikarya node PTN001280219. The activity seeds span a yeast clade outside Af293, while the pathway seeds span Ascomycota, which includes Af293. The ER annotation comes from the eukaryotic root PTN001328958, with yeast Erg2 the closest seed to Af293. PANTHER calculates seed similarity from its family alignment. For P32352, that alignment pairs 203 columns with Q4WJU9 (48.8% identity, 84.9% target coverage).
