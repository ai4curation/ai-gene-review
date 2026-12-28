# Fungal Uap1 structures and Candida Uap1 phylogeny

## Structure records

From the repository root, compare a fresh RCSB extract with the three deposited records in this directory.

```sh
dir=modules/hexosamine_biosynthesis-source-analysis
python3 "$dir/fetch_uap1_pdb.py" | diff -u "$dir/uap1-pdb.tsv" -
```

The script reads the deposition title and primary PMID from each entry, the author chain IDs and SIFTS accession from polymer entity 1, and the ligand ID and name from the nonpolymer entity. The TSV records the three source URLs for each structure. Chains A and B map to O74933 in both Candida structures. The ligand is GN1 in 2YQH and UD1 in 2YQJ. [Substrate complex](https://www.rcsb.org/structure/2YQH) · [Product complex](https://www.rcsb.org/structure/2YQJ)

The Aspergillus structure 6TN3 contains GlcNAc-1-P (GN1). SIFTS maps both protein chains to Q4WAR0. The accompanying `ASPFU-Uap1-identifiers.txt` preserves the accession, recommended name, Af293 locus and PANTHER cross-reference from the UniProt flat file retrieved on 2026-12-27. [RCSB entry for 6TN3](https://www.rcsb.org/structure/6TN3) · [UniProt record for Q4WAR0](https://rest.uniprot.org/uniprotkb/Q4WAR0.txt)

## Cytosol inference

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
