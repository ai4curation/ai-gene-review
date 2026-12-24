# Human and rat ERMP1 alignment

Canonical human ERMP1 (Q7Z2K6, sequence version 2, 904 residues) and rat ERMP1 (Q6UPR8, sequence version 1, 898 residues) have 774 identical residues across 904 alignment columns. All seven examined human M28 sites align to identical rat residues.

| Human | H205 | D207 | D217 | E251 | E252 | E278 | H354 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Rat | H199 | D201 | D211 | E245 | E246 | E272 | H348 |

Run the check from the repository root.

```sh
uv run python genes/human/ERMP1/ERMP1-bioinformatics/check_alignment.py
```

The script reads the human UniProt record and the ungapped rat sequence from the committed FASTA. It regenerates the first optimal global alignment using the scoring parameters in the source record, checks both aligned rows, and prints the identity count and residue pairs. Positions are one-based in each ungapped protein. The alignment supports conservation of the M28 sites. Human cleavage activity and substrate specificity remain untested.
