## small-GTPase BP cleanup (2026-12-10)

The mouse Nf1 cleanup follows the practical option-C policy for go-ontology#20864:
the Ras/Rac family-level BP buckets are removed, the RasGAP activity remains on
`GO:0005096`, and the affected rows are redirected to same-publication concrete
processes where MGI already curated one.

Rows to `GO:0035021`, `GO:0046580`, and `GO:0007265` therefore become `MODIFY`
rows with concrete replacements such as actin cytoskeleton organization,
negative regulation of cell population proliferation, osteoblast or Schwann cell
development, altered endothelial heart development, and the neural-crest rescue
phenotypes, rather than `MARK_AS_OVER_ANNOTATED` removals. `GO:1902531` remains
`TOO_GENERAL` because it is a PAINT bucket over the same RasGAP family and should
not narrow to the child family-level Ras bucket under the small-GTPase policy.
