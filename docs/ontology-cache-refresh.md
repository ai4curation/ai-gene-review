# Ontology cache maintenance

`just ontology-cache-coverage` measures cache coverage; its `--warm` mode fills
gaps. `just refresh-ontology-cache` **rechecks existing values** by starting LTV
with an empty staging cache. Both use the gene, prediction-review and PANTHER
family-review surfaces supported by the coverage tool. Module-specific validators
and arbitrary ontology metadata checks are outside this scope.

```bash
# Preview; retains the existing cache unchanged.
just refresh-ontology-cache

# Apply a verified candidate. Use a new output directory for each local run.
just refresh-ontology-cache --output-dir reports/refresh-2 --apply

# A small, explicitly scoped refresh.
just refresh-ontology-cache genes/human/TP53 --output-dir reports/refresh-tp53
```

The refresh runs real online LTV checks, with bounded retries for service outages,
a per-batch timeout, and a total runtime budget (`--max-runtime`, seconds).
It then checks the same input offline against only the
new cache. Unreadable files, unrecognized output, cache misses, blocking label
mismatches and validation errors prevent application. Label mismatches are judged by
the CI policy in `conf/oak_config.yaml` (docs/term_validation_severity.md): a GO
label that GOA or `term_label_aliases` carries is advisory release lag; any other
label mismatch blocks. An error produces a report without changing
the retained cache; fix or investigate the reported source/data problem and rerun.
No validation gate is weakened by installing this job.

Successful refreshes retain unrelated cache files and labels not used by the
selected corpus; those retained entries are **not** claimed freshly checked.
Online validation uses LTV's strict binding and dynamic-enum plugins, materializing
full closures for encountered enums except `NCBITaxonEnum`. GO closures therefore
still include members absent from the selected corpus. Fresh completion markers
travel with their CSVs; an incomplete full-closure replacement cannot be applied.

Taxonomy is deliberately progressive: each submitted taxon is checked through its
label and ancestry, without enumerating descendants of the NCBI taxonomy root.
These checks start from the empty staging cache, so retained positive memberships
cannot hide an invalid submitted taxon. Offline replay checks only that fresh cache.
The candidate then merges rechecked taxonomy memberships with unrelated retained
positives and removes any old completion marker on that refreshed taxonomy file.
Reports distinguish `rechecked` memberships from `retained_unchecked` entries;
the latter are preserved, not certified current. A taxonomy cache is never marked
complete by refresh. Only the canonical unrestricted `NCBITaxonEnum` definition
receives this policy; a changed definition fails closed pending explicit review.
A renamed or additional enum with `NCBITaxon:1` among its source nodes also
fails during preparation, naming the offending enum before any validation batch
runs. This prevents a schema change from silently restoring whole-taxonomy
expansion, including when the root is combined with other source nodes.

By default **any membership removal blocks application**. Inspect the per-enum
before/after counts and ontology changes, then explicitly authorize a bounded
number with `--max-enum-removals N` if justified. This is a removal budget, not
permission to use incomplete full closures or ignore validation failures.
The allowance is an aggregate across refreshed enums: inspect each enum's removed
count before choosing it. The first production run needs human inspection: it may
add completion markers to existing closures, and obsolete memberships will block
the default zero-removal run until the losses are understood.

LTV keys enum files by their definition. Identical `GOTermEnum` definitions in
family and mapping schemas share a cache file; refreshing that full closure also
affects mapping checks. Labels outside the selected corpus remain unrefreshed.
Unchanged labels retain their timestamps to avoid
timestamp-only PRs; run-level provenance records when they were rechecked.

`refresh-ontology-cache.yaml` is initially manual-only on the default branch.
Enable a monthly schedule only after a full-corpus preview completes within the
measured runtime budget; the first clean measurement is a deployment prerequisite.
It opens or updates one `auto/refresh-ontology-cache` PR only after successful
checks and a cache change. It never merges that PR automatically. The cadence is
managed by `.github/cron-profiles.yaml`; all profiles initially leave this job
unscheduled. The hosted job has a 360-minute limit and gives the refresh a
300-minute internal budget, leaving time to finish diagnostics and upload artifacts.

Reports are checkpointed before validation and after every batch, with phase,
completed/planned batch counts and elapsed time. A timeout or candidate/apply error
leaves `ready: false` and a durable diagnostic report. The summary includes label
changes, per-enum membership additions/removals, completion state, advisory label
mismatches and source hashes, so the maintenance PR remains reviewable after its
logs expire. Use a fresh output directory for each attempt; existing evidence is
never overwritten. Interrupted cache swaps keep a recovery directory outside any
automatically deleted temporary context.

The summary keeps exact counts and bounded examples, including blocking label
mismatches and ERROR findings for each validation phase, alongside phase completion
and checked-file counts. Phases not reached are marked `not run`, with their findings
unmeasured rather than zero. Long lists and messages
are abbreviated to keep maintenance PR bodies within GitHub's size limit. The
workflow also publishes this summary on failed runs, so the blocking examples
can be read on the run page without downloading the artifact. The
artifact's `report.yaml` retains the complete data; preserve it separately if the
full details are needed beyond artifact retention.

The scheduled job deliberately does not restore OAK SQLite databases, so the
available builds are resolved afresh. Locally, an existing OAK database **is**
reused: refreshing LTV's CSV files does not update that database. The report records
hashes of available local ontology sources, schema/configuration/input hashes,
tool versions and retrieval times. OLS remains a live, unpinned source, not an
asserted immutable release. Cache PR commit messages retain this provenance;
detailed reports/logs are workflow artifacts retained for 14 days.

This command owns LTV's CSV label/membership caches and enum completion markers,
not `cache/ontologies/go.tsv`. Unexpected staging files are rejected rather than
silently ignored. From the repository root, build the separate TSV label cache
with `uv run python -m ai_gene_review.tools.build_ontology_cache --ontology go`.
The consumer `uv run python -m ai_gene_review.tools.fix_labels --dry-run` previews
curated YAML label changes using that TSV; it does not refresh either cache.
Relative refresh CLI paths are resolved from the repository root,
including when invoked from a subdirectory.

The workflow leaves curated records and provider research untouched. If ontology
changes invalidate a record, it reports that drift for curation instead of fixing
the record automatically. A refresh cannot cover terms added after its run:
new-term PRs still need to warm and commit their required entries. Moving more
CI checks fully offline remains separate work tracked in #5731.
