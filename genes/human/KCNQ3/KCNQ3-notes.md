# KCNQ3 curation notes

Deep research via Falcon with a Perplexity-lite fallback was attempted on KCNQ1 on 2026-11-30 and failed because neither provider was available in this runtime. The KCNQ3 review is therefore based on the cached GOA rows, the UniProtKB entry, the GOA-seeded primary papers, Reactome, and the PTHR47735 PAINT slice.

## Core function

KCNQ3/Kv7.3 is a pore-forming Kv7 subunit that partners with KCNQ2 to form neuronal M-type K+ channels, and can also pair with KCNQ5 in vitro. The KCNQ2/KCNQ3 M-current dampens subthreshold excitability; KCNQ3 contributes a plasma-membrane pore, the tetrameric voltage-gated potassium-channel complex, potassium conductance, and calmodulin-dependent assembly or gating.

## Family and propagation

PTHR47735 PAINT places KCNQ3 with KCNQ4/KCNQ5 under a Kv7 subfamily node for voltage-gated potassium-channel activity, potassium-channel complex, and K+ transport. `just paint-losses human KCNQ3` reported no active IRD or IKR loss on the human KCNQ3 lineage.

## Curation decisions

- The voltage-gated potassium-channel activity, channel-complex, plasma-membrane, calmodulin-binding, and potassium-transport rows are retained.
- Broad parents such as monoatomic ion channel activity, voltage-gated cation channel activity, and membrane are marked too general; potassium channel activity is accepted under the November 2026 specificity ruling.
- Node-of-Ranvier localization remains non-core, while axon-initial-segment localization is accepted as a core neuronal site for KCNQ2/KCNQ3 M-current channels supported by the conserved ankyrin-G targeting motif.
- The chemical-synaptic-transmission and synapse rows are downgraded because the cached evidence supports KCNQ3 control of neuronal excitability, not a direct KCNQ3 step in synaptic transmission.
