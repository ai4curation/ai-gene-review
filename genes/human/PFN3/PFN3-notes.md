# PFN3 review notes

## 2026-12-07

Seeded PFN3 with `just fetch-gene human PFN3 --uniprot-id P60673` after the
symbol-resolution call reset its connection twice. Falcon/perplexity-lite deep
research was unavailable, so this manual note records the evidence used.

PFN3 is a sparse testis-specific member of the actin-binding profilin family.
The UniProt functional statement reports actin, poly-L-proline and
phosphoinositide binding and a slight reduction of actin polymerization, which is
enough to keep the family-level actin-binding and actin-filament-polymerization
rows. The nucleus row is retained as a non-core predicted location by similarity.

The broad `PTN000358484` stress-fiber IBA is over-annotated for PFN3. The PAINT
row is seeded by PFN2-family evidence, while the cached PFN3-specific record
supports actin polymerization effects but no PFN2-like stress-fiber assembly
phenotype.

PMID:19419568 is now cached and cited directly for PFN3. It confirms PFN3 in
vitro binding to beta-actin, phosphoinositides, poly-L-proline and mDia3 and
reports reduced actin-polymerization kinetics for PFN3, so the accepted actin
binding and generic actin-polymerization rows stand on PFN3-specific primary
evidence rather than on the broad PAINT family-root node.
