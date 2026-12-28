# Reproduce the Sal-1 DHS comparison

From the repository root, use the repo environment and a PANTHER 19.0 release database built with `just fetch-panther-release`. The script translates the complete deposited CDS, checks the deposited translation, compares it with the gene's committed UniProt record, and looks up the GOA WITH/FROM identifier independently in the family tree and the dated TreeGrafter export.

```bash
analysis=genes/PLAVS/PVX_085825/PVX_085825-bioinformatics
inputs=$(mktemp -d)
curl -fsSL https://www.ebi.ac.uk/ena/browser/api/embl/AJ549098.2 -o "$inputs/AJ549098.embl"
curl -fsSL https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz -o "$inputs/annotations.gz"
uv run python "$analysis/compare_records.py" "$inputs/AJ549098.embl" "$inputs/annotations.gz" .cache/panther_release/PANTHER19.0.sqlite > "$analysis/RESULTS.md"
```

The tree lookup uses the node table and the family tree from the [PANTHER 19.0 TreeGrafter release](https://data.pantherdb.org/ftp/downloads/TreeGrafter/PANTHER19.0_data.tar.gz). The normalized annotation line lists the family node, subfamily, GO identifiers and persistent node identifier in source order.
