# B8441 Ura1 and its C. albicans ortholog

The comparison uses the complete UniProt sequence version 1 records for A0A2H0ZKN0 (B8441) and Q874I4 (SC5314). Biopython 1.85 produced the following result with the first optimal global alignment, BLOSUM62, gap opening −10 and extension −0.5. Paired positions have a residue from each sequence. The alignment supports homology across the proteins. The evidence for quinone specificity comes from class-specific signatures and the ortholog literature.

```text
A0A2H0ZKN0: 427 residues
Q874I4: 444 residues
448 alignment columns
306 identical residues across 423 paired positions
```

From the repository root, run the comparison against the SC5314 record retained in the merged URA9 review. The pinned revision also works from a sparse checkout.

```bash
git show 97a3eea98fa18d34fcf84df7ad7db0785b6ed7d2:genes/CANAL/URA9/URA9-uniprot.txt |
  uv run python genes/CANAR/URA1/URA1-bioinformatics/compare_sequences.py \
    genes/CANAR/URA1/URA1-uniprot.txt /dev/stdin
```
