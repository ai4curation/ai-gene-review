# PANTHER tree check for the MnmA tRNA thiolation module

Supporting analysis for `modules/bacterial_mnma_trna_thiolation.yaml` and the six family
reviews it relies on: PTHR33279 (TusA), PTHR34874 (TusD), PTHR38780 (TusC), PTHR37526
(TusB), PTHR37010 (TusE) and PTHR11933 (MnmA/TRMU).

## Files

- `tree_check.py` lists, for each family, every reference-tree leaf, every internal
  node (clade) with the leaves it covers, and the leaves under each PAINT node in the
  family's `interpro/panther/<PTHR>/<PTHR>-paint.tsv`. Nothing in the output is typed by
  hand.
- `tree-check.txt` is the output. Family reviews cite its leaf and clade lines as
  `file:modules/bacterial_mnma_trna_thiolation-analysis/tree-check.txt`.

## Provenance

- Trees are PANTHER release 19.0 reference-genome trees, loaded by
  `ai_gene_review.etl.panther_trees.load_family`, which refuses any tree that the
  PANTHER service serves for a release other than the pinned
  `ai_gene_review.etl.panther_families.PANTHER_RELEASE`. The first line of
  `tree-check.txt` records that release.
- Each family block records the PAINT snapshot date(s) of its `-paint.tsv` rows, or says
  that the family has no PAINT table (PTHR33279).
- PTN node ids and leaf sets are release-specific. Re-run the check before reusing a
  clade id against a later PANTHER release.

## Running

From anywhere in the checkout:

```bash
uv run python modules/bacterial_mnma_trna_thiolation-analysis/tree_check.py            # six default families
uv run python modules/bacterial_mnma_trna_thiolation-analysis/tree_check.py PTHR37010  # chosen families
uv run python modules/bacterial_mnma_trna_thiolation-analysis/tree_check.py --restamp  # header and PAINT lines only
```

A full run needs the cached trees under `.cache/panther_trees/19.0/` or access to the
PANTHER treeinfo service. `--restamp` refreshes only the release header and PAINT lines of
the existing output and leaves the tree lines as they are. It refuses to run unless every
family has a cached release-19.0 tree; `--restamp --force` skips that check. The 2026-11-28 header was added
with `--restamp` (before the cache check existed), because the service was not reachable
from that session. The tree lines are those of the original run: `load_family` only returns
trees served for the pinned release, so that run was release 19.0.
