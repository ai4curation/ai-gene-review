# KCNQ4 curation notes

Deep research via Falcon with a Perplexity-lite fallback was attempted on KCNQ1 on 2026-11-30 and failed because neither provider was available in this runtime. The KCNQ4 review is therefore based on the cached GOA rows, the UniProtKB entry, the GOA-seeded primary papers, Reactome, and the PTHR47735 PAINT slice.

## Core function

KCNQ4/Kv7.4 is a pore-forming voltage-gated K+ channel subunit that assembles as a tetramer and is important for the basal membrane conductance of cochlear outer hair cells. Human KCNQ4 was first cloned from the DFNA2 deafness locus and shown to produce voltage-dependent K+ currents; mammalian-cell recordings and the KCNQ4 cryo-EM study further support its slowly activating voltage-gated K+ conductance and lipid-dependent gating.

## Family and propagation

PTHR47735 PAINT places KCNQ4 under the same KCNQ3/KCNQ5 Kv7 node for voltage-gated potassium-channel activity and potassium transmembrane transport. `just paint-losses human KCNQ4` reported no active IRD or IKR loss on the human KCNQ4 lineage.

## Curation decisions

- Voltage-gated potassium-channel activity, potassium transmembrane transport, and voltage-gated potassium-channel-complex membership are accepted as KCNQ4 core function.
- Generic monoatomic ion-channel and membrane parents are marked too general next to those more precise rows; potassium channel activity and potassium ion transport are accepted under the November 2026 specificity ruling.
- Basal plasma membrane is kept as the more precise hair-cell location, while the broad Reactome/ARBA plasma-membrane rows are accepted at their own granularity.
- The negative-regulation-of-dopaminergic-synaptic-transmission electronic transfer is treated as a phenotype-level or neuronal-context overannotation; the reviewed KCNQ4 function is a K+ pore, not a direct presynaptic dopaminergic regulator.
