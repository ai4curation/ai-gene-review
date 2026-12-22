# PcaR evidence notes

## Scope and primary sources — 2026-12-22 UTC

Q88N41 / PP_1375 is the 291-residue KT2440 IclR-family PcaR. PMID:8083169 and PMID:10231483 establish promoter binding and the dual activation/autorepression mechanism; both cached publications are abstract-only. The scanned 1994 page 5772 and the accessible 1999 publisher PDF were inspected to check experimental strain context: the classic work used PRS2000 and its derivatives, including PRS3015. These are conserved-function evidence, not direct KT2440 promoter experiments.

Sources: [1994 paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC196781/), [1999 full text](https://onlinelibrary.wiley.com/doi/pdfdirect/10.1046/j.1365-2958.1999.01342.x). The 1999 Results and Table 1 report negative autoregulation in PRS2000/PRS3015, while its footprinting distinguishes pcaR from pcaIJ promoter occupancy.

## Structure and construct identity

The 2024 paper [PMID:38696354](https://febs.onlinelibrary.wiley.com/doi/full/10.1111/febs.17149) describes recombinant PcaR, dicarboxylate ligand assays, and an engineered yeast biosensor. These assays do not establish a native KT2440 succinate-controlled regulon. Its Methods cite GenBank L33795.1. The current GenBank source feature identifies PRS1 / ATCC 12633, with translation AAA57136.1. By contrast, [PDB 8EJU](https://www.rcsb.org/structure/8EJU) entity 1 is assigned to KT2440 and its deposited 291-residue canonical sequence exactly matches the local Q88N41 UniProt sequence. L33795.1 differs at nine positions (Q88N41/legacy): 7 G/V, 10 S/P, 11 G/V, 13 A/P, 15 V/P, 96 T/S, 197 E/G, 210 N/H, 245 V/I. The deposited sequence supports structural relevance to Q88N41, but the Methods accession discrepancy is retained as an unresolved construct-provenance question; no wrong-gene accusation follows from it.

## Ontology interpretation to review

QuickGO was queried on 2026-12-22 for GO:0046278, GO:0032993 and transcription/regulation terms. GO:0046278 describes chemical reactions/pathways involving protocatechuate. A regulator's control of the pca enzymes should be represented as regulation/pathway context, not assumed catalytic participation. GO:0032993 has the scope comment excluding transcription factor complexes that merely interact with DNA; the two CollecTF rows need the same source-scope assessment used in the CatR batch. Neither judgement asserts that promoter binding is false.

## Research availability

On 2026-12-22 UTC, the default Falcon request failed authentication (403); the configured Perplexity-lite fallback failed with exhausted quota (401). No provider report was created or manually substituted. Review proceeds from primary publications and explicitly authored notes. FEBA retrieval found no reachable source and wrote no fitness artifact; this is unavailable evidence, not a negative phenotype. The MOD-description command skipped PSEPK because no provider is configured.

## Completed annotation decisions and audit trail

All 13 source assertions are retained with reviewed actions. PcaR's direct contribution to RNAP-promoter assembly supports retaining DNA-templated transcription (GO:0006351); this does not claim RNA synthesis was measured. By contrast, the protocatechuate metabolic-process term denotes the chemical reactions performed by the enzymes, so that pathway association is marked over-annotated and retained as regulated context. The 1994 negative-function rows remain accepted as biological claims, with explicit later corroboration by the 1999 PRS2000/PRS3015 reporter comparison.

The current [GO:0032993](https://www.ebi.ac.uk/QuickGO/term/GO:0032993) comment, retrieved 2026-12-22, reads:

> Note that this term is intended to classify complexes that have DNA as one of the members of the complex, that is, the complex does not exist if DNA is not present. Protein complexes that interact with DNA e.g. transcription factor complexes should not be classified here.

The two CollecTF CC assertions are exportable PROBABLE/CHECK scope queries, consistent with the ongoing [COLLECTF_EVALUATION](../../../projects/COLLECTF_EVALUATION.md) project and CatR review. Promoter binding is retained; neither the experimental identity nor the binding observation is challenged. The InterPro IPR012794 pathway mapping is a separate PROBABLE/CHECK query. These have not been reported upstream.

GO:0001046 is a current descendant of both GO:0043565 and GO:0000976. The 1999 footprint resolves core promoter binding, supporting refinement of its own IPI row; the generic electronic DNA-binding row stops at GO:0000976 using its own IclR signature source. No unsupported cellular-component location is added.
