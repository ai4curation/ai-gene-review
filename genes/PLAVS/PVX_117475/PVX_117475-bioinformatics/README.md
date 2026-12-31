# Reproduce the donor lookup

Run from the repository root using the project Python environment with openpyxl. The script uses the gene’s committed GOA WITH/FROM identifier, the PANTHER 19.0 SQLite database built by `just fetch-panther-release`, the 28 August 2026 TreeGrafter annotation release and van Esveld et al.’s Table S1. It matches the 3D7 genomic identifier from the donor leaf to the workbook’s ID column. Rank and classification refer to the 3D7 ortholog. [Table S1, PMID:34494883](https://pmc.ncbi.nlm.nih.gov/articles/PMC8550323/)

```bash
inputs=$(mktemp -d)
curl -fsSL https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz -o "$inputs/annotations.gz"
curl -fsSL https://pmc-oa-opendata.s3.amazonaws.com/PMC8550323.1/msphere.00614-21-st001.xlsx -o "$inputs/table-s1.xlsx"
analysis=genes/PLAVS/PVX_117475/PVX_117475-bioinformatics
uv run python "$analysis/check_donor.py" .cache/panther_release/PANTHER19.0.sqlite "$inputs/annotations.gz" "$inputs/table-s1.xlsx" > "$analysis/RESULTS.md"
```
