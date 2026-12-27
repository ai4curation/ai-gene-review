# ISL2 review notes

Deep research could not be generated locally: both the fallback Falcon-style attempt and a direct `just deep-research human ISL2 --provider perplexity` run found only the `claude_code` provider. This review therefore used cached UniProt and GOA records, the PTHR24204 phylogenetic summaries, and locally cached primary publications.

Human ISL2 has a smaller direct literature surface in the cached human review than ISL1. Its reviewed core is the conserved nuclear ISL-family LIM-homeodomain transcription-factor role inherited from the PTHR24204 root. The human cloning paper supports the LIM/homeodomain domain architecture, and the PAINT rows support RNA polymerase II transcription-factor activity, cis-regulatory DNA binding, positive transcriptional regulation, axonogenesis and neuron fate specification. A remaining open question is whether the mouse Isl2 retinal ganglion cell and visceral motor neuron literature supports additional process transfers to human ISL2.

The generic protein-binding rows were removed under the repository protein-binding policy. The `PMID:20096094` peripheral-nervous-system neuron development row was marked over-annotated because the paper directly studies Brn3a, with Islet2 mentioned only as a possible transient redundancy factor in proprioceptors.
