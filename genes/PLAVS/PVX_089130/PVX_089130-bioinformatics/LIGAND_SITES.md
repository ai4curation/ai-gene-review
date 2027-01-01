# Human anamorsin ligand sites in Sal-1 Dre2

Bargagna et al. identify the first cysteine motif of human anamorsin as the electron donor in the reconstituted NUBP1 reaction. Zhang et al. map two ligand sets in yeast Dre2. The two studies provide independent anchors for the Sal-1 sequence comparison. [Human NUBP1 reaction](https://pubmed.ncbi.nlm.nih.gov/36916754/) · [Yeast Dre2 spectroscopy](https://pubmed.ncbi.nlm.nih.gov/27672211/)

The input proteins were human Q6FI81 (sequence version 2), yeast P36152 (version 1) and Sal-1 A5K5K4 (version 1), in that order. Clustal Omega 1.2.4 aligned the three full UniProt sequences with its default protein settings. Each pairwise comparison used Biopython 1.85, local BLOSUM62 scoring, a gap-opening score of −10 and an extension score of −0.5. The last column lists all placements across equally scoring pairwise alignments. The positions in the table are one-based within each protein. [Human sequence and ligand features](https://www.uniprot.org/uniprotkb/Q6FI81/entry) · [Yeast sequence](https://www.uniprot.org/uniprotkb/P36152/entry) · [Sal-1 sequence](../PVX_089130-uniprot.txt)

Anchor Q6FI81, target A5K5K4, 36 optimal local alignments
| Anchor | Multiple alignment | Pairwise placements |
|---|---|---|
| C237 | D161 | gap |
| C246 | C170 | C170 |
| C249 | C173 | C173 |
| C251 | C175 | C175 |
| C274 | C205 | C205 |
| C277 | C208 | C208 |
| C285 | C216 | C216 |
| C288 | C219 | C219 |

Anchor P36152, target A5K5K4, 4 optimal local alignments
| Anchor | Multiple alignment | Pairwise placements |
|---|---|---|
| C252 | D161 | gap |
| C263 | C170 | C170 |
| C266 | C173 | C173 |
| C268 | C175 | C175 |
| C311 | C205 | C205 |
| C314 | C208 | C208 |
| C322 | C216 | C216 |
| C325 | C219 | C219 |

Both methods place three site A cysteines at Sal-1 C170, C173 and C175 and all four site B cysteines at C205, C208, C216 and C219. Neither method maps a Sal-1 cysteine to human C237 or yeast C252. The multiple alignment assigns D161, while pairwise alignment gives a gap. This leaves the precise correspondence of the first ligand ambiguous. The sequences support a conserved site B ligand arrangement. Cluster composition and the electron donor in the Sal-1 protein remain unresolved.

To repeat the comparison, retrieve the three UniProt sequences above as FASTA and use their bare accessions as headers. Run the commands below in this directory. The ungapped rows of the archived alignment also recover the original inputs.

```sh
clustalo --threads 1 -i dre2.fa -o ligand-sites.afa --outfmt=fasta --force
uv run python compare_ligands.py ligand-sites.afa Q6FI81 A5K5K4 237 246 249 251 274 277 285 288
uv run python compare_ligands.py ligand-sites.afa P36152 A5K5K4 252 263 266 268 311 314 322 325
```
