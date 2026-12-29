# PFN2 review notes

## 2026-12-07

Seeded PFN2 with `just fetch-gene human PFN2`. Generated Falcon/perplexity-lite
deep research was unavailable locally, so these manual notes capture the review
decisions.

PFN2 keeps the conserved profilin actin-monomer/PtdIns(4,5)P2 functions from
PMID:7758455. One seeded PMID:7758455 row asserted `GO:0016887` ATP hydrolysis
activity, but the abstract shows the assay was stimulation of nucleotide exchange
on monomeric actin, not ATP hydrolysis by profilin; that row is removed.

PMID:23153535 gives PFN2 its isoform-specific biology: profilin-2 preferentially
drives EVL-mediated linear polymerization, increases contractile actin bundles
and stress fibers when overexpressed, and suppresses protrusion, migration and
invasion in mammary epithelial/tumor models. That supports the PFN2 stress-fiber,
actin-bundling, negative migration and negative ruffle/protrusion rows as
contextual but real non-core outputs of the core actin-polymerization activity.

The synapse rows seeded from mouse PFN2 ortholog transfers were left `UNDECIDED`;
the human UniProt record supports brain enrichment, but the current local cache
does not include a source review or human publication that verifies those exact
Schaffer collateral/presynaptic/post-synaptic assertions.

The source mouse Pfn2 synaptic papers resolve most of that set. PMID:17541406
shows profilin2 in pre- and postsynaptic compartments, enrichment in the
presynaptic matrix and a presynaptic vesicle-exocytosis phenotype in Pfn2-null
glutamatergic neurons. PMID:21976510 independently supports Profilin2 as a
regulator of activity-dependent presynaptic F-actin assembly, and PMID:26951674
supports the PFN2a adult spine-actin role. The Schaffer collateral-CA1 row
remains `UNDECIDED`, because PMID:17541406 uses Schaffer-collateral field
recordings but reports no LTP/LTD defect or direct Pfn2 activity specific to that
compartment.
