# NFE2 manual notes

Deep research via `deep-research-perplexity-lite` was attempted for NFE2 but the local wrapper reported that the Perplexity provider was unavailable and only `claude_code` was installed. These notes therefore summarize the cached GOA literature directly.

- NFE2/p45 is the hematopoietic CNC-bZIP NF-E2 subunit. UniProt summarizes the core function as NF-E2-complex control of erythroid and megakaryocytic maturation and beta-globin LCR binding, requiring MAFK or other small Maf proteins for NF-E2-motif binding.
- The abstract of PMID:7774011 shows the platelet-production phenotype cleanly: NF-E2-null mice lack circulating platelets and die of hemorrhage while their megakaryocytes lack cytoplasmic platelet formation. This supports megakaryocyte/platelet biology but not direct execution of the hemostasis cascade by the NFE2 protein.
- Reactome `R-HSA-1008200` is a valid NFE2 event: its summary says NF-E2 binds two AP1-like HS2 sites in the beta-globin locus control region. Reactome `R-HSA-8938338` probably describes NFE2 as the target gene because the summary says RUNX1:CBFB stimulates transcription of the `NFE2` gene; the participant list should be checked upstream.
- PMID:9305852 is abstract-only and supports p45/NF-E2 WW-domain binding; its abstract does not show the nucleosome-disassembly process also attributed to NFE2.
- Several `GO:0005515` rows are broad interactome edges, including viral MDV005 and neurodegeneration-network hits. I treated these row-by-row, preserving each WITH/FROM value, and only proposed `GO:0043522` for the NFE2-NFE2L3 bZIP edge where the partner context fits leucine-zipper dimerization.
