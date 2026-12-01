# KCNQ2 curation notes

Deep research via Falcon with a Perplexity-lite fallback was attempted on KCNQ1 on 2026-11-30 and failed because neither provider was available in this runtime. The KCNQ2 review is therefore based on the cached GOA rows, the UniProtKB entry, the GOA-seeded primary papers, Reactome, and the PTHR47735 PAINT slice.

## Core function

KCNQ2/Kv7.2 is a pore-forming subunit of neuronal M-type voltage-gated potassium channels. It forms small homomeric currents and, with KCNQ3, heterotetrameric M channels that localize to the plasma membrane and help control neuronal excitability. The original Wang et al. expression paper identified KCNQ2 and KCNQ3 as molecular correlates of the M-current, while later structural and SMIT1 studies establish calmodulin binding and physical regulation through the pore module.

## Family and propagation

PTHR47735 PAINT transfers the conserved Kv7 voltage-gated K+ channel assertions to KCNQ2. `just paint-losses human KCNQ2` found no active loss to record; the cached tree did not leaf-match O43526 for a loss-lineage walk, so the IBA rows were judged against KCNQ2-specific channel evidence and the shared Kv7 mechanism.

## Curation decisions

- Core molecular-function and transport rows for voltage-gated potassium conductance are accepted, with generic parent rows marked too general.
- Plasma membrane and voltage-gated potassium-channel-complex rows are retained because they describe where the M-channel pore acts and what it assembles into.
- Ankyrin binding and node-of-Ranvier localization are kept as non-core specialized neuronal targeting statements, while axon-initial-segment localization is accepted as a core neuronal site for KCNQ2/KCNQ3 M-current channels.
- The chemical-synaptic-transmission and nervous-system-development TAS rows from the original epilepsy gene-discovery paper are overannotations: KCNQ2 variants cause neuronal disease because of channel dysfunction, but that positional-cloning paper did not show KCNQ2 directly executing either process.
