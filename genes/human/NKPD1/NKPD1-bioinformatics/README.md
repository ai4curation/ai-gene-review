# NKPD1 Walker A scan

Run `just scan` in this directory. The script reads the adjacent cached human UniProtKB flat file, checks its declared length and scans all overlapping windows for `[AG]....GK[ST]`. Supply a different UniProtKB flat file to scan another protein. The optional `--window FIRST LAST` displays a subsequence with 1-based inclusive coordinates. Python 3.13.15 was used with the standard library. The search pattern follows the [RCSB Walker A sequence-motif example](https://www.rcsb.org/docs/search-and-browse/advanced-search/sequence-motif-search).

To reproduce the positive control from a sparse checkout, run these commands from the repository root.

```sh
git -c gc.auto=0 show HEAD:genes/human/HRAS/HRAS-uniprot.txt | python3 genes/human/NKPD1/NKPD1-bioinformatics/scan_walker_a.py /dev/stdin
```
