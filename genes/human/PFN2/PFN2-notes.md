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
