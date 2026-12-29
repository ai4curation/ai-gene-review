#!/usr/bin/env bash
# Download the inputs of the cell-cell communication resource audit.
# Usage: projects/SPATIAL_CELL_COMMUNICATION/scripts/fetch_data.sh [DATA_DIR]
# Default DATA_DIR is .cache/spatial_ccc (git-ignored). Nothing here is committed.
set -euo pipefail
DATA_DIR="${1:-.cache/spatial_ccc}"
CPDB_TAG="${CPDB_TAG:-v5.0.0}"
mkdir -p "$DATA_DIR/cellphonedb"
for f in interaction_input complex_input protein_input gene_input; do
  curl -sSfL -o "$DATA_DIR/cellphonedb/$f.csv" \
    "https://raw.githubusercontent.com/ventolab/cellphonedb-data/$CPDB_TAG/data/$f.csv"
done
echo "$CPDB_TAG" > "$DATA_DIR/cellphonedb/VERSION"
echo "fetched CellPhoneDB data $CPDB_TAG"
# OmniPath: directed interactions from the omnipath and ligrecextra datasets, and
# generic composite ligand / receptor roles from the intercell database.
curl -sSfL -o "$DATA_DIR/omnipath_interactions.tsv" \
  "https://omnipathdb.org/interactions?datasets=omnipath,ligrecextra&genesymbols=yes&fields=sources,references,curation_effort,datasets&license=academic"
curl -sSfL -o "$DATA_DIR/omnipath_intercell.tsv" \
  "https://omnipathdb.org/intercell?categories=ligand,receptor&scope=generic&aspect=functional&source=composite"
date -u +%Y-%m-%d > "$DATA_DIR/OMNIPATH_RETRIEVED"
echo "fetched OmniPath interactions and intercell roles"
curl -sSfL -o "$DATA_DIR/HOM_MouseHumanSequence.rpt" https://www.informatics.jax.org/downloads/reports/HOM_MouseHumanSequence.rpt
echo "fetched MGI human-mouse homology report"
# GO: set GO_RELEASE (a dated directory on release.geneontology.org, e.g.
# 2026-08-05) to pin the ontology and the archived human GAF
# (annotations/gaf/HUMAN-uniprot.gaf.gz) together. Unset, the live files are used:
# the PURL ontology and the GAF served at current.geneontology.org, which can lag
# the ontology by months. The committed results used the live files (GO
# releases/2026-07-26, a version with no dated archive; GAF generated
# 2026-05-21); summary.json records both, and OmniPath is a live service that
# cannot be pinned, so a re-run will not reproduce the committed numbers exactly.
if [ -n "${GO_RELEASE:-}" ]; then
  GO_BASE="https://release.geneontology.org/$GO_RELEASE"
  curl -sSfL -o "$DATA_DIR/goa_human.gaf.gz" "$GO_BASE/annotations/gaf/HUMAN-uniprot.gaf.gz"
  curl -sSfL -o "$DATA_DIR/go-basic.obo" "$GO_BASE/ontology/go-basic.obo"
else
  curl -sSfL -o "$DATA_DIR/goa_human.gaf.gz" https://current.geneontology.org/annotations/goa_human.gaf.gz
  curl -sSfL -o "$DATA_DIR/go-basic.obo" https://purl.obolibrary.org/obo/go/go-basic.obo
fi
echo "fetched goa_human.gaf.gz and go-basic.obo ($(grep -m1 '^data-version' "$DATA_DIR/go-basic.obo"))"
