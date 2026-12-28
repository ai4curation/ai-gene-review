# Hexosamine biosynthesis evidence

## Uap1 structure records

From the repository root, compare a fresh RCSB extract with the two deposited records in this directory.

```sh
dir=modules/hexosamine_biosynthesis-source-analysis
python3 "$dir/fetch_uap1_pdb.py" | diff -u "$dir/uap1-pdb.tsv" -
```

The script reads the deposition title and primary PMID from each entry, the author chain IDs and SIFTS accession from polymer entity 1, and the ligand ID and name from the nonpolymer entity. The TSV records the three source URLs for each structure. Chains A and B map to O74933 in both structures. The ligand is GN1 in 2YQH and UD1 in 2YQJ. [Substrate complex](https://www.rcsb.org/structure/2YQH) · [Product complex](https://www.rcsb.org/structure/2YQJ)

## Candida Uap1 cytosol inference

The PANTHER 19.0 tree places the Candida UAP1 gene below the cytosol gain and outside the loss branch. The tree check uses the CGD gene identifier in the PAINT donor list. The gain and loss come from the two GO:0005829 records in the [family PAINT file](../../interpro/panther/PTHR11952/PTHR11952-paint.tsv).

Run from the repository root with its pinned release database. For an alternate copy, set `PANTHER_DB` to its path.

```sh
uv run python - <<'PY'
import os
from pathlib import Path
from ai_gene_review.etl.panther_release import DEFAULT_DB, PantherRelease

tree = PantherRelease(Path(os.environ.get("PANTHER_DB", DEFAULT_DB))).tree("PTHR11952")
gene = tree.find_leaf("CGD:CAL0000180804")
for event, node in [("gain", "PTN000237224"), ("loss", "PTN007553518")]:
    print(event, node, tree.is_ancestor(tree.an_of[node], gene))
PY
```

Expected output for CAL0000180804 in release 19.0:

```text
gain PTN000237224 True
loss PTN007553518 False
```

## Aspergillus Agm1 structure comparison

Run from the repository root to compare the 4BJU and 5OAW polymer entities with the Af293 reference protein Q4WJF0.

```sh
dir=modules/hexosamine_biosynthesis-source-analysis
python3 "$dir/check_agm1_structures.py" | diff -u "$dir/agm1-structures.tsv" -
```

Each identical block gives the inclusive residue range in Q4WJF0 followed by its range in the deposited entity. Numbering starts at 1 in both sequences. The species and SIFTS columns describe the deposition records.
