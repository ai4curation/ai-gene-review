## small-GTPase BP cleanup (2026-12-10)

The mouse Nf1 cleanup follows the practical option-C policy for
go-ontology 20864: the Ras/Rac family-level BP buckets are dropped, the RasGAP
activity remains on `GO:0005096`, and the affected Ras rows are redirected to
same-publication outputs.

Rows to `GO:0046580` and `GO:0007265` become `MODIFY` rows whose replacements
are limited to outputs supported by the row's own paper: `GO:0043409`
negative regulation of MAPK cascade only where the paper names MAPK/ERK, and
phenotype outputs otherwise. The `GO:0035021` Rac-family row becomes a `MODIFY`
to `GO:0030036` actin cytoskeleton organization. This pass also changes the
generic IBA parent `GO:1902531` to `TOO_GENERAL` because the kept, more specific
`GO:0043409` row entails it.

Most phenotype-output replacements already exist as same-publication GO rows
that this review keeps as non-core; the `MODIFY` rows intentionally re-type the
obsolete family-level buckets onto those concrete outputs rather than
deduplicating them or marking the same claims core.
