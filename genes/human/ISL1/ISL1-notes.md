# ISL1 review notes

Deep research could not be generated locally: `just deep-research-falcon human ISL1 --fallback perplexity-lite` found only the `claude_code` provider and did not fall back to a usable provider. This review therefore used cached UniProt and GOA records, the PTHR24204 phylogenetic summaries, and locally cached primary publications.

ISL1 is a nuclear LIM-homeodomain transcription factor. The direct human insulin-promoter papers support RNA polymerase II cis-regulatory DNA binding, transcription activator activity and BETA2 binding, while the PTHR24204 PAINT rows support the conserved ISL-family DNA-binding transcription-factor, nuclear, transcriptional-activation, neuron-fate and axonogenesis annotations.

Several propagated mouse and rat developmental terms were kept deliberately conservative. Sensory-neuron and sinoatrial-node claims are supported by cached mouse primary papers, and pancreas development is supported by the original Islet1 knockout abstract. In contrast, the specific cytokine-production rows from the myocardial-infarction gene-transfer source, the precise cardiac septum/outflow/right-ventricle rows, nuclear receptor binding, Smoothened signaling and promoter-specific chromatin binding were left `UNDECIDED` where the cached records did not expose row-specific evidence.
