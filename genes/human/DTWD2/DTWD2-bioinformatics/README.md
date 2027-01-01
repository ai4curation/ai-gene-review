# Reproducing the DTWD2 residue comparison

From the repository root, run `just fetch-panther-release` if the PANTHER 19.0 database is missing. Reproduce the report with the following command.

```sh
uv run python genes/human/DTWD2/DTWD2-bioinformatics/dxtw_alignment.py | diff - genes/human/DTWD2/DTWD2-bioinformatics/RESULTS.md
```

The script maps the two anchor positions in each of three full-length release sequences to unambiguous alignment columns. All three proteins must agree on both columns. The report includes every tree leaf in its release subfamily. Gaps remain in the denominator and denote missing alignment information. [PANTHER 19.0 tree and alignment archive](https://data.pantherdb.org/ftp/downloads/TreeGrafter/PANTHER19.0_data.tar.gz) · [PANTHER 19.0 full sequences](https://data.pantherdb.org/ftp/panther_library/19.0/PANTHER19.0_fasta.tgz)
