# C-terminal hydropathy in the vertebrate ORP5/ORP8 branch

Of the 39 leaves under PTN008957699, 36 returned a protein sequence. A terminal window met the hydropathy cutoff in 35 of those 36 sequences. A0A6I8NSZ9 fell just below it at 1.5526. Three accessions (A0A5F5XU59, A0A5K1VB48 and A0A8M9Q0X9) returned no sequence and remain unresolved.

| Protein | UniProt accession | Best window (1-based, inclusive) | Mean hydropathy |
|---|---|---:|---:|
| Human ORP5 | Q9H0X9 | 860–878 | 1.8684 |
| Human ORP8 | Q9BZF1 | 870–888 | 2.2737 |
| Below-cutoff member | A0A6I8NSZ9 | 856–874 | 1.5526 |

These results support conservation of a hydrophobic C-terminal segment across both subfamilies. Human localization experiments establish the link to ER anchoring and ER–plasma membrane exchange. Hydropathy alone cannot establish membrane insertion, organelle identity or the site of activity for any individual ortholog. [ORP5 localization](https://pubmed.ncbi.nlm.nih.gov/21220512/) · [ORP8 localization](https://pubmed.ncbi.nlm.nih.gov/17991739/) · [Lipid-exchange study](https://pubmed.ncbi.nlm.nih.gov/26206935/)

## Inputs and calculation

The PANTHER release 19.0 tree for PTHR10972 assigns 18 SF213 and 21 SF216 leaves to PTN008957699. We took their UniProt accessions from the project's compact tree (`under[PTN008957699]` and the corresponding `leaves` records). On 2026-12-25 we queried UniProtKB release 2026_04 by accession for sequence, length and sequence version. The input table preserves each leaf, subfamily, accession, sequence version, full length and final 52 amino acids. The terminal segment is marked `NA` for unresolved leaves. [Frozen inputs](terminal_segments.tsv) · [PANTHER tree assessment](../PTHR10972-tree-nodes.yaml) · [UniProtKB](https://rest.uniprot.org/uniprotkb/search)

For each available sequence, the script scores every contiguous 19-residue window wholly within the last 52 residues. It reports the maximum mean Kyte–Doolittle hydropathy and the first maximum in a tie. Classification uses the unrounded score and an inclusive cutoff of 1.6. The tail length, window and cutoff are the settings of this screen. [Kyte and Doolittle (1982)](https://pubmed.ncbi.nlm.nih.gov/7108955/) · [Scoring script](score_tails.py) · [Per-leaf scores](tail_scores.tsv)

## Reproduction

Run `just verify` in this directory, or run `python3 score_tails.py terminal_segments.tsv | diff -u tail_scores.tsv -`. Python's standard library is sufficient. The comparison reproduced all 39 rows offline. Separate controls consisting of 19 isoleucines and 52 aspartates yielded means of 4.5 and −3.5 respectively.
