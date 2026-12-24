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

## MGI extensions for the embryonic neuron survival study

On 2026-12-22, QuickGO returned these 12 mouse Nf1 IGI rows for UniProtKB:Q04690, assigned by MGI from PMID:10845775. Each comma joins two extensions on one source row. The local GOA TSV supplies the partner but omits the extension column. [QuickGO query](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=UniProtKB%3AQ04690&reference=PMID%3A10845775&assignedBy=MGI)

| Source GO term | WITH/FROM | Source extensions |
|---|---|---|
| GO:0007265 | Hras (MGI:MGI:96224) | `occurs_in(CL:0000029)`, `occurs_in(EMAPA:16668)` |
| GO:0007265 | Hras (MGI:MGI:96224) | `occurs_in(CL:0000029)`, `occurs_in(EMAPA:16797)` |
| GO:0007265 | Hras (MGI:MGI:96224) | `occurs_in(CL:0000029)`, `occurs_in(EMAPA:16798)` |
| GO:0007265 | Kras (MGI:MGI:96680) | `occurs_in(CL:0000029)`, `occurs_in(EMAPA:16668)` |
| GO:0007265 | Kras (MGI:MGI:96680) | `occurs_in(CL:0000029)`, `occurs_in(EMAPA:16797)` |
| GO:0007265 | Kras (MGI:MGI:96680) | `occurs_in(CL:0000029)`, `occurs_in(EMAPA:16798)` |
| GO:0043525 | Hras (MGI:MGI:96224) | `occurs_in(EMAPA:16668)`, `positively_regulates(GO:0051402)` |
| GO:0043525 | Hras (MGI:MGI:96224) | `occurs_in(EMAPA:16797)`, `positively_regulates(GO:0051402)` |
| GO:0043525 | Hras (MGI:MGI:96224) | `occurs_in(EMAPA:16798)`, `positively_regulates(GO:0051402)` |
| GO:0043525 | Kras (MGI:MGI:96680) | `occurs_in(EMAPA:16668)`, `positively_regulates(GO:0051402)` |
| GO:0043525 | Kras (MGI:MGI:96680) | `occurs_in(EMAPA:16797)`, `positively_regulates(GO:0051402)` |
| GO:0043525 | Kras (MGI:MGI:96680) | `occurs_in(EMAPA:16798)`, `positively_regulates(GO:0051402)` |

The EMAPA labels verified in OLS are dorsal root ganglion (16668), trigeminal ganglion (16797) and vagus ganglion (16798). Vogel et al. call the last preparation nodose. They also studied superior cervical ganglion neurons, which have no separate row in this set. The Ras and apoptosis annotations for each partner and ganglion share an experimental endpoint. The H-Ras add-back is specific to the dorsal root ganglion experiment. [Vogel et al.](https://pubmed.ncbi.nlm.nih.gov/10845775/)

The review retains the neural crest extension for dorsal root ganglion neurons. Mouse fate mapping distinguishes nodose from jugular neuronal lineages and finds contributions from both neural crest and placodes in trigeminal ganglia. The abstract gives no lineage selection for the trigeminal preparation. The corresponding four Ras rows carry MGI queries. The six apoptosis rows retain the anatomical context and flag the redundant process extension. [Mouse vagal lineage tracing](https://pmc.ncbi.nlm.nih.gov/articles/PMC11236582/) · [Mouse cranial ganglion fate mapping](https://pmc.ncbi.nlm.nih.gov/articles/PMC5091808/)
