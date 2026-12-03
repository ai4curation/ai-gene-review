# KCNQ5 curation notes

Deep research via Falcon with a Perplexity-lite fallback was attempted on KCNQ1 on 2026-11-30 and failed because neither provider was available in this runtime. The KCNQ5 review is therefore based on the cached GOA rows, the UniProtKB entry, the GOA-seeded primary papers, Reactome, and the PTHR47735 PAINT slice.

## Core function

KCNQ5/Kv7.5 is a brain-expressed pore-forming voltage-gated K+ channel subunit. It can assemble as a homomeric channel and with KCNQ3 to form M-type channels that are sensitive to retigabine, linopirdine, and barium. KCNQ5 can also form KCNQ1/KCNQ5 heteromers in vascular contexts, but the core conserved assertion in this review is the plasma-membrane Kv7 K+ pore and the resulting K+ transmembrane transport.

## Family and propagation

PTHR47735 PAINT places KCNQ5 under the same KCNQ3/KCNQ4 Kv7 node for voltage-gated potassium-channel activity and potassium transmembrane transport. `just paint-losses human KCNQ5` reported no active IRD or IKR loss on the human KCNQ5 lineage.

## Curation decisions

- Voltage-gated potassium-channel activity, potassium transmembrane transport, plasma-membrane localization, and voltage-gated potassium-channel-complex membership are accepted.
- The KCNQ1/KCNQ5 protein-binding row is removed because `GO:0005515` is the bare protein-binding term, while the specific heteromerization evidence is represented by channel-complex statements.
- The clathrin-coat row from the KCNQ1/KCNQ5 vascular paper remains undecided because the cached abstract supports KCNQ1/KCNQ5 heteromers and ER/lipid-raft relocalization but does not mention a clathrin coat.
