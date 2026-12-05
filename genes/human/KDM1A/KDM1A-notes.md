# KDM1A curation notes

KDM1A/LSD1 is the canonical FAD-dependent lysine demethylase in this pair. Its
core activity is chromatin-associated H3K4me1/2 demethylation in RCOR/CoREST and
other transcriptional repressor complexes, with context-specific H3K9me1/2
demethylation in androgen-receptor and neuronal LSD1+8a/SVIL complexes.
Neuron-specific exon 8a isoforms also demethylate H4K20me1/2.

Deep research note: `just deep-research-claude-code human KDM1A` failed because
agentapi/claude_code was not authenticated in this environment. I built this
review from the fetched GOA and UniProt records, the existing PTHR10742 family
review and PAINT cache, Reactome event caches, and the cached primary
publications.

PAINT note: `just paint-losses human KDM1A` stalled while trying to download the
remote PANTHER tree. The local `PTHR10742-paint.tsv` cache has no KDM1A-lineage
IRD rows; its relevant animal-clade IBD nodes are PTN004187732 for
GO:0003682, GO:0050660, GO:0140682 and GO:0040029, and PTN008310288 for
GO:0000785 and GO:0005634.
