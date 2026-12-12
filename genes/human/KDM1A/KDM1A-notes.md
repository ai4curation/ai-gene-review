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

Compartment checks for nucleoplasm rows:
- Human Protein Atlas KDM1A subcellular main location: Nucleoplasm. Retrieved 2026-12-05 from https://www.proteinatlas.org/ENSG00000004487-KDM1A/subcellular.
- Reactome R-HSA-3214912 compartment: nucleoplasm. Retrieved 2026-12-05 from https://reactome.org/ContentService/data/query/R-HSA-3214912.
- Reactome R-HSA-3769447 compartment: nucleoplasm. Retrieved 2026-12-05 from https://reactome.org/ContentService/data/query/R-HSA-3769447.
- Reactome R-HSA-5625848 compartment: nucleoplasm. Retrieved 2026-12-05 from https://reactome.org/ContentService/data/query/R-HSA-5625848.
- Reactome R-HSA-5625849 compartment: nucleoplasm. Retrieved 2026-12-05 from https://reactome.org/ContentService/data/query/R-HSA-5625849.
- Reactome R-HSA-5625870 compartment: nucleoplasm. Retrieved 2026-12-05 from https://reactome.org/ContentService/data/query/R-HSA-5625870.
- Reactome R-HSA-5661123 compartment: nucleoplasm. Retrieved 2026-12-05 from https://reactome.org/ContentService/data/query/R-HSA-5661123.
- Reactome R-HSA-9011984 compartment: nucleoplasm. Retrieved 2026-12-05 from https://reactome.org/ContentService/data/query/R-HSA-9011984.
- Reactome R-HSA-9011985 compartment: nucleoplasm. Retrieved 2026-12-05 from https://reactome.org/ContentService/data/query/R-HSA-9011985.
- Reactome R-HSA-9024386 compartment: nucleoplasm. Retrieved 2026-12-05 from https://reactome.org/ContentService/data/query/R-HSA-9024386.
- Reactome R-HSA-9679787 compartment: nucleoplasm. Retrieved 2026-12-05 from https://reactome.org/ContentService/data/query/R-HSA-9679787.
- Reactome R-HSA-9764826 compartment: nucleoplasm. Retrieved 2026-12-05 from https://reactome.org/ContentService/data/query/R-HSA-9764826.
- Reactome R-HSA-9768067 compartment: nucleoplasm. Retrieved 2026-12-05 from https://reactome.org/ContentService/data/query/R-HSA-9768067.
- Reactome R-HSA-996727 compartment: nucleoplasm. Retrieved 2026-12-05 from https://reactome.org/ContentService/data/query/R-HSA-996727.
