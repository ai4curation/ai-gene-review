# E2F5 curation notes

## 2026-12-12

- Provider deep research was unavailable in this runtime, so no `E2F5-deep-research-{provider}.md` file was created. This pass used the cached PMIDs, UniProt, `E2F5-phylo.yaml`, Reactome records, and the already reviewed human E2F family files as context.
- E2F5 is a DP-dependent E2F: Sardet et al. showed that E2F-5 heterodimerizes with DP-1 for high-affinity E2F-site binding [PMID:7892279, "E2F-4 and -5 share common sequences with E2F-1, E2F-2, and E2F-3 and, like these other E2Fs, the ability to heterodimerize with DP-1"]. The rooted PANTHER IBA rows for E2F-site binding and transcription-factor activity are therefore biologically sound for this gene.
- The main human E2F5 mode is repressive DREAM/pocket-protein biology: Reactome models p130-bound E2F4/E2F5-DP in DREAM formation, HDAC1 recruitment, promoter binding, and G0/G1 release by cyclin D-CDK4/6 phosphorylation, consistent with the DREAM review [PMID:23842645, "p130 or p107 forms a multi-subunit protein complex containing dimerization partner (DP), RB-like, E2F and MuvB (DREAM)"] and the E2F5 UniProt subunit record.
- The activator annotations are real but context-specific. Lalioti et al. showed a GemC1-E2F5-TP73 trimer at the TP73 promoter during multiciliogenesis [PMID:31028178, "GemC1 acts in a trimeric complex with transcription factor E2F5 and tumor protein p73"], so those rows were kept as non-core or refined to the Pol II-specific activator term.
- Bare `GO:0005515 protein binding` rows were removed as uninformative. The RB/DP papers and high-throughput SPOP screen do not need wrong-reference defects; they either support general E2F-family binding or candidate interactions without asserting a better E2F5 function.
