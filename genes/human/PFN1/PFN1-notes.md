# PFN1 review notes

## 2026-12-07

Seeded PFN1 with `just fetch-gene human PFN1`; the generated Falcon and
perplexity-lite deep-research providers were unavailable in this checkout, so this
manual note records the literature synthesis used for curation.

PFN1 is the ubiquitous profilin isoform in `PTHR13936`. The core rows are actin
monomer binding, actin nucleotide-exchange activity, PtdIns(4,5)P2 binding and
proline-rich region binding to actin assembly factors. PMID:7758455 directly
compared human profilin I and II and supports PFN1/PFN2 actin-monomer binding,
PtdIns(4,5)P2 binding and acceleration of nucleotide exchange on monomeric actin.
PMID:17914456 supports profilin-actin recruitment by VASP poly-Pro segments during
filament elongation.

PMID:23153535 is the main PFN1/PFN2 phenotype paper. It shows PFN1 and PFN2 are
not interchangeable in epithelial migration: PFN1 depletion suppresses motility
and protrusion, while PFN2 depletion increases protrusion and invasion. The same
paper argues against blindly transferring PFN2 stress-fiber assembly to PFN1:
PFN1 knockdown increases F-actin bundles/stress fibers, whereas PFN2 knockdown
reduces them and PFN2 overexpression promotes stress fibers.

Several PFN1 GOA rows are broad interactome or localization screens whose cached
publications do not name PFN1 in the available text. Those were left `UNDECIDED`
rather than accepted from a table that is absent from the local cache.

PMID:26951674 resolves part of the transferred mouse Pfn1 neuronal set: the
abstract supports PFN1/PFN2a regulation of spine actin dynamics and the need for
both profilins during synaptogenesis, while still not demonstrating direct PFN1
modulation of chemical synaptic transmission or a glutamatergic-synapse
localization.

PMID:10445846 supports a TC10/profilin interaction, but the abstract-only cache
does not resolve the assayed profilin isoform, so the transferred mouse Pfn1
small-GTPase-binding row stays `UNDECIDED`.
