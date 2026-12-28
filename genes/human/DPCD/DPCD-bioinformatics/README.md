# Reproducing the DPCD linker alignment

From the repository root, run `just fetch-panther-release` if the PANTHER 19.0 database is missing. Run the following command to compare the generated report with the committed result.

```sh
uv run python genes/human/DPCD/DPCD-bioinformatics/linker_alignment.py | diff - genes/human/DPCD/DPCD-bioinformatics/RESULTS.md
```

The script embeds the human model row in the full-length release sequence and requires an unambiguous match for each of residues 133–140. It then reads those same eight model columns in every tree leaf. Gaps and substitutions count against an exact match. [PANTHER 19.0 tree and alignment archive](https://data.pantherdb.org/ftp/downloads/TreeGrafter/PANTHER19.0_data.tar.gz) · [PANTHER 19.0 full sequences](https://data.pantherdb.org/ftp/panther_library/19.0/PANTHER19.0_fasta.tgz)
