## small-GTPase BP cleanup (2026-12-10)

The mouse Nf1 cleanup follows the practical option-C policy for
go-ontology#20864: the Ras/Rac family-level BP buckets are treated as retired
families, the RasGAP activity remains on `GO:0005096`, and the affected Ras rows
are redirected primarily to the named MAPK-cascade output that Nf1 controls.

Rows to `GO:0046580` and `GO:0007265` therefore become `MODIFY` rows whose
primary replacement is `GO:0043409` negative regulation of MAPK cascade, with
same-publication phenotype terms only as secondary replacements where the
abstract or full text reaches them. The `GO:0035021` Rac-family row becomes a
`MODIFY` to `GO:0030036` actin cytoskeleton organization. `GO:1902531` remains
`TOO_GENERAL` because the retained, more specific `GO:0043409` row entails this
generic negative regulation of intracellular signal transduction parent.
