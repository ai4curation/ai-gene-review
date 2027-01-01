# GnT-II family alignment

The PANTHER 19.0 alignment contains 94 proteins from 69 species. Human MGAT2 and Arabidopsis GnT-II have experimentally established transferase activity. PDB 5VCM and the human UniProt record identify D261 and H374 as manganese ligands. The W346A and D347A substitutions in the human enzyme each abolish measured activity. [Human structural study](https://pubmed.ncbi.nlm.nih.gov/29666272/) · [Human feature annotations](https://www.uniprot.org/uniprotkb/Q10469/entry#function) · [Arabidopsis enzyme study](https://pubmed.ncbi.nlm.nih.gov/11229321/)

| PANTHER subfamily | Aligned leaves | Match at all four human positions |
| --- | ---: | ---: |
| SF0 | 79 | 75 |
| SF3 | 2 | 2 |
| SF4 | 4 | 0 |
| SF5 | 3 | 3 |
| SF6 | 3 | 0 |
| SF7 | 3 | 3 |

The frog Mgat2-like proteins in SF6 have G and N at the two metal-ligand columns. SF7 frog Mgat2 proteins retain D and H. The anemone and placozoan SF4 proteins retain both ligands but have P or S at the human D347 column. An assay of the natural paralogs would resolve whether these differences change metal dependence or glycan acceptor specificity.

Four SF0 sequences need individual interpretation. The Nelumbo sequence has Y at the D261 column. The Citrus alignment has a gap at H374. The two partial Ixodes models have gaps at three of the four columns and their source accessions are retired. A gap in a historical alignment does not establish a biological deletion. The least common ancestor of SF0 spans all 94 leaves, so that node cannot delimit SF0.

From the repository root with the pinned PANTHER release installed, run the following.

```sh
uv run python interpro/panther/PTHR12871/members.py
uv run python interpro/panther/PTHR12871/source_records.py
```

The first script uses the human sequence to place the four residues unambiguously on the alignment, then reports the amino acid or gap at each column for every leaf. The second script extracts UniProt classifications, inactive record status and human feature evidence. The leaf observations and subfamily counts are in [members.tsv](members.tsv) and [subfamilies.tsv](subfamilies.tsv). [UniProt source records](source-records.tsv)
