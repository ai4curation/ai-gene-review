# ETFRF1 motif conservation in PANTHER 19.0

Human ETFRF1 residues 14–16 align to columns 15–17 of the PTHR21024 model (one-based). At these columns 41 of 50 leaves read LYK, including human, fly and all three leaves of the Alveolata–Stramenopiles branch.

| Aligned residues | All leaves | Unikonts | Alveolata–Stramenopiles |
| --- | ---: | ---: | ---: |
| LYK | 41 | 38 | 3 |
| IYK | 3 | 3 | 0 |
| VYR | 1 | 1 | 0 |
| VYK | 1 | 1 | 0 |
| `--K` | 2 | 2 | 0 |
| `---` | 2 | 2 | 0 |

A dash denotes a gap in the model alignment. The counts describe conservation of the human motif. They do not test mitochondrial targeting or ETF inhibition.

## Reproduction

From the repository root with the PANTHER 19.0 release database installed, run

```sh
uv run python genes/human/ETFRF1/ETFRF1-bioinformatics/count_motifs.py
```

The script maps full-length human positions through the unambiguous residue embedding of Q6IPR1 (AN17). It reads those columns in every leaf, including rows with gaps, and reports counts for the root and each daughter clade. The fly reference is Q9VJG4 (AN66). [Release 19.0 alignment and tree](https://data.pantherdb.org/ftp/downloads/TreeGrafter/PANTHER19.0_data.tar.gz) · [Full-length sequences](https://data.pantherdb.org/ftp/panther_library/19.0/PANTHER19.0_fasta.tgz)
