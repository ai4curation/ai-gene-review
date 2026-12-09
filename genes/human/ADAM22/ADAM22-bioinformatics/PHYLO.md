# ADAM22 phylogenetic data provenance

This extraction uses a **PTHR11905-only SQLite subset**, not the complete PANTHER19.0
release. The native output header, `just phylo human ADAM22`, does not identify
this custom database; use explicit `--db` below. [phylo-provenance.json](phylo-provenance.json)
pins inputs, code, adapter, database and outputs.

The adapter requested the complete official family tree and A2M response sequentially,
without a taxon filter or full-release archive. All 1,042 topology nodes and 570
extant leaves remain. Native alignment rows comprise those 570 leaves at 504 model
match columns, selected from 6,128 A2M columns. The 472 ancestral alignment rows
were omitted, while their tree nodes remain. Only ADAM22/Q9P0K1 has a full sequence
(906 aa), independently matched to the pinned UniProt record. The database is
278,528 bytes.

The native PAINT slice reused three immutable caches and the pinned member CSV.
PAINT URLs in the JSON are **native configured URLs**, not verified historical
fetch origins/dates. Cache hashes identify those versions. Downloads are equivalent
only when hashes match; do not overwrite retained files to hide a mismatch.

## Reproduction

Use the existing authorized checkout/runtime from its repository root, with input
and code hashes matching the JSON. Preserve existing derived outputs before an
authorized regeneration. The adapter refuses an existing database. No installer
or `fetch-panther-release` is needed.

```sh
ADAM22_PYTHON=/absolute/path/to/existing/python
ADAM22_DB="$PWD/.cache/panther_release/PANTHER19.0-PTHR11905-single-family.sqlite"
export PYTHONPATH="$PWD/src" PYTHONDONTWRITEBYTECODE=1
export UV_NO_SYNC=1 UV_FROZEN=1 UV_OFFLINE=1
export UV_PROJECT_ENVIRONMENT="$(dirname "$(dirname "$ADAM22_PYTHON")")"
```

Prefer existing PAINT caches. Before recovering missing inputs, check URL
availability and storage: the required leaf GAF alone is about 402 MB. The native
loop below reuses existing files and downloads only missing resources explicitly
listed in the JSON, never a PANTHER release archive. All hashes must match.

```sh
"$ADAM22_PYTHON" - <<'PY'
import hashlib, json
from pathlib import Path
from ai_gene_review.etl.panther_paint import download_cached
root = Path.cwd()
meta = json.loads((root/'genes/human/ADAM22/ADAM22-bioinformatics/phylo-provenance.json').read_text())
def digest(p):
    with p.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()
for item in meta['native_code'] + meta['repository_inputs'] + [meta['adapter']]:
    assert digest(root/item['path']) == item['sha256'], item['path']
for item in meta['paint_inputs']:
    p = download_cached(item['configured_url'], root/'.cache/panther', force=False)
    assert digest(p) == item['sha256'], str(p)
PY
mkdir -p "$(dirname "$ADAM22_DB")"
"$ADAM22_PYTHON" genes/human/ADAM22/ADAM22-bioinformatics/build_pthr11905_db.py \
  --root "$PWD" \
  --mapping "$PWD/.cache/panther/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz" \
  --output "$ADAM22_DB"
"$ADAM22_PYTHON" - <<'PY'
from pathlib import Path
from ai_gene_review.etl.panther_paint import fetch_family_paint
root = Path.cwd()
family = root/'interpro/panther/PTHR11905'
fetch_family_paint('PTHR11905', entries_csv=family/'PTHR11905-entries.csv',
    out_dir=family, cache_dir=root/'.cache/panther', force_download=False)
PY
"$ADAM22_PYTHON" -m ai_gene_review.etl.gene_phylo human ADAM22 \
  --root "$PWD" --db "$ADAM22_DB"
```

Recorded execution used native `fetch_family_paint`, then `PantherRelease(db)` and
`write_gene_phylo`; the CLI selects the same writer through `--db`. The adapter is
renamed byte-for-byte. Source responses remained in RAM. MSA row ordering and the
manifest timestamp can change rebuilt database bytes: the canonical complete
PTN-to-sequence-map hash supplies the row-order-independent check. Output/database
hashes identify this recorded execution, not a promise of byte-identical rebuilds.

## Limits

This is acquisition/extraction provenance, not a scientific verdict. PAINT assertions
come from the separate native slice; no ancestral residue states are reconstructed.
Pairwise statistics concern model match columns, not full-length identity/coverage.
Donor full-sequence coordinates are unavailable; target embedding certainty must
also be checked before citing exact positions. Missing alias resolution is not
donor absence. This subset establishes neither global PANTHER absence nor an
ADAM17-to-ADAM22 catalytic-residue correspondence. Interpretation belongs in the
review and gene notes.
