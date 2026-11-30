# KCNQ1 curation notes

Deep research via Falcon with a Perplexity-lite fallback was attempted on 2026-11-30, but neither provider was available in this runtime. This review is therefore based on the cached GOA rows, the UniProtKB entry, the GOA-seeded primary papers, Reactome summaries, and the PTHR47735 PAINT slice.

## Core function

KCNQ1/Kv7.1 is the pore-forming alpha subunit of voltage-gated potassium channels. In cardiomyocytes, KCNQ1 assembles with KCNE1 to form the slowly activating delayed rectifier I(Ks) current that contributes to action-potential repolarization; KCNQ1 also forms epithelial and vascular channels with other KCNE or Kv7 subunits. The original expression papers and mutant papers establish voltage-dependent K+ conductance in the human clone, and later work documents accessory-subunit modulation by KCNE1, KCNE2, KCNE3, KCNE4, KCNE5, and KCNQ5.

Several KCNQ1 biological-process rows are electronic mouse phenotype transfers. The channel directly participates in cardiac repolarization and can support epithelial K+ recycling for gastric, intestinal, and renal transport, but the available evidence does not make the KCNQ1 pore itself a direct executor of development, behavior, erythrocyte differentiation, insulin response, or cilium assembly.

## Family and propagation

PTHR47735 PAINT places the conserved voltage-gated potassium-channel complex, potassium-channel activity, and potassium transport assertions across the KCNQ/Kv7 clade. `just paint-losses human KCNQ1` reported no active IRD or IKR loss that needs to be recorded for this review; the cached tree did not leaf-match P51787 for a loss-lineage walk, so the IBA rows were judged against KCNQ1-specific evidence and the shared Kv7 family mechanism.

## Curation decisions

- Generic ion channel, ion transport, potassium transport, and membrane rows are treated as true parent terms that add no information beyond the accepted KCNQ1 voltage-gated potassium-channel and plasma-membrane rows.
- Bare `GO:0005515` protein-binding rows are removed under the project policy; removal does not deny the physical interaction, only the uninformative GO term.
- KCNQ1-to-KCNE and KCNQ1-to-KCNQ5 binding rows are kept as non-core because they capture accessory-subunit assembly, while rows that make KCNQ1 directly bind PKA or PP1 are overannotations of the AKAP9-scaffolded signaling complex.
- The imported-K+ row is changed to direction-neutral potassium ion transmembrane transport. The KCNQ1 pore conducts K+ down the electrochemical gradient, and a fixed import direction is not supported for this voltage-gated channel.
