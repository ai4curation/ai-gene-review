# TACC3 manual review notes

Perplexity deep research was unavailable in this workspace (`Provider 'perplexity' not available. Available: claude_code`), so this review used the cached UniProt/GOA/PANTHER records and the seeded primary literature caches.

## Mitotic spindle core

PMID:21297582 shows that clathrin at the mitotic spindle is in a TACC3/ch-TOG/clathrin complex anchored by TACC3 and ch-TOG, and that TACC3 depletion removes short inter-microtubule bridges from K-fibers. PMID:23532825 then uses knocksideways to remove TACC3-ch-TOG-clathrin complexes from K-fibers within about 5 minutes after nuclear envelope breakdown or at metaphase, causing chromosome-alignment and anaphase delays, reduced K-fiber tension, shorter spindles and altered kinetochore dynamics. Together these make mitotic spindle/K-fiber stabilization the human TACC3 core function.

## Inherited neural-progenitor rows

The PAINT GO:0007097/GO:0022008 rows reflect the conserved TACC role in centrosome-mediated interkinetic nuclear migration described in mouse/fly sources and summarized by UniProt by similarity. They are kept as non-core developmental-context rows rather than treated as the direct human TACC3 spindle activity.

Manual lookup of the Human Protein Atlas JSON for ENSG00000013810 on 2026-12-06 reported Subcellular location values Golgi apparatus, Mitotic spindle, Centriolar satellite, Basal body, and Cytosol. That resolves the exact HPA GO_REF:0000052 centriolar-satellite and ciliary-basal-body rows as non-core locations rather than leaving them undecided.

## Bare protein-binding rows

The CLTA and CKAP5 rows from PMID:21297582 are real interactions in the TACC3/ch-TOG/clathrin complex, and the EGFR row from PMID:27956147 may be a real secondary interaction. The row term, however, is only GO:0005515 protein binding. These and the high-throughput HuRI/BioPlex/cell-map rows are removed under the project protein-binding policy while the spindle complex itself is represented by microtubule binding, the generic microtubule associated complex parent and location/process rows.
