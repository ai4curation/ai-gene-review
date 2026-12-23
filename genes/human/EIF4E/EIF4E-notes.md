# EIF4E manual notes

Automated Falcon and Perplexity deep-research generation were not available in
this checkout; only `claude_code` is configured as a deep-research provider. I
therefore used the fetched GOA/UniProt/PANTHER context, the cached primary
papers, and the Reactome summaries directly.

## Core function

EIF4E is the canonical human eIF4E cap-binding subunit of eIF4F. The core
cytosolic activity is binding the m7G cap of mRNAs and recruiting eIF4G/eIF4A to
initiate cap-dependent translation. PMID:22578813 summarizes the mechanism:
"Translation initiation commences with the binding of the eIF4F complex to the
cap structure. eIF4F is comprised of the cap-binding protein, eIF4E, an
ATP-dependent helicase, eIF4A, and a scaffolding protein, eIF4G."

EIF4E also has a nuclear cap-dependent mRNA-export role for selected messages.
PMID:23471078 reports that "Blockade of eIF4E by ribavirin or overexpression of
the promyelocytic leukemia protein (PML) decreased iNOS expression due to
reduced iNOS mRNA export from the nucleus." PMID:10648556 localizes the nuclear
pool to the nucleoplasm and nuclear speckles, and showed that "incubation of
cells with m7GpppG specifically released eIF4E from the nucleus".

## Peripheral localizations and regulatory contexts

P-bodies, stress granules, RISC and neuronal repressor complexes are supported
but peripheral to the main cap-dependent initiation and nuclear export
functions. PMID:16157702 states that "eIF4E colocalized with Dcp1a and 4E-T in
P-bodies"; PMID:18805096 identifies the CYFIP1/FMRP/eIF4E repressor complex at
synapses.

The negated GO:0010507 negative regulation of autophagy row from PMID:18426977
is supported for EIF4E. The paper directly compared eIF4GI, DAP5, eIF4GII and
EIF4E silencing and reports that "eIF4E silencing, although decreasing
translation rates to a similar extent as eIF4GI or DAP5 silencing (Fig. S4 B),
did not cause any of these same alterations including induction of autophagy".
