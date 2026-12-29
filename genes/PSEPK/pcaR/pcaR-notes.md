# PcaR evidence notes

## Scope and primary sources — 2026-12-22 UTC

Q88N41 / PP_1375 is the 291-residue KT2440 IclR-family PcaR. PMID:8083169 and PMID:10231483 establish promoter binding and the dual activation/autorepression mechanism; both cached publications are abstract-only. The scanned 1994 page 5772 and the accessible 1999 publisher PDF were inspected to check experimental strain context: the classic work used PRS2000 and its derivatives, including PRS3015. These are conserved-function evidence, not direct KT2440 promoter experiments.

Sources: [1994 paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC196781/), [1999 full text](https://onlinelibrary.wiley.com/doi/pdfdirect/10.1046/j.1365-2958.1999.01342.x). The 1999 Results and Table 1 report negative autoregulation in PRS2000/PRS3015, while its footprinting distinguishes pcaR from pcaIJ promoter occupancy.

## Structure and construct identity

The 2024 paper [PMID:38696354](https://febs.onlinelibrary.wiley.com/doi/full/10.1111/febs.17149) describes recombinant PcaR, dicarboxylate ligand assays, and an engineered yeast biosensor. These assays do not establish a native KT2440 succinate-controlled regulon. Its Methods cite GenBank L33795.1. The current GenBank source feature identifies PRS1 / ATCC 12633, with translation AAA57136.1. By contrast, [PDB 8EJU](https://www.rcsb.org/structure/8EJU) entity 1 is assigned to KT2440 and its deposited 291-residue canonical sequence exactly matches the local Q88N41 UniProt sequence. L33795.1 differs at nine positions (Q88N41/legacy): 7 G/V, 10 S/P, 11 G/V, 13 A/P, 15 V/P, 96 T/S, 197 E/G, 210 N/H, 245 V/I. The deposited sequence supports structural relevance to Q88N41, but the Methods accession discrepancy is retained as an unresolved construct-provenance question; no wrong-gene accusation follows from it.

## Ontology interpretation to review

QuickGO was queried on 2026-12-22 for GO:0046278, GO:0032993 and transcription/regulation terms. GO:0046278 describes chemical reactions/pathways involving protocatechuate. A regulator's control of the pca enzymes should be represented as regulation/pathway context, not assumed catalytic participation. GO:0032993 has the scope comment excluding transcription factor complexes that merely interact with DNA; the two CollecTF rows require an entity-specific scope assessment. Neither judgement asserts that promoter binding is false.

## Research availability

On 2026-12-22 UTC, the default Falcon request failed authentication (403); the configured Perplexity-lite fallback failed with exhausted quota (401). No provider report was created or manually substituted. Review proceeds from primary publications and explicitly authored notes. FEBA retrieval found no reachable source and wrote no fitness artifact; this is unavailable evidence, not a negative phenotype. The MOD-description command skipped PSEPK because no provider is configured.

## Completed annotation decisions and audit trail

All 13 source assertions are retained with reviewed actions. PcaR-dependent RNAP-promoter assembly is retained as the mechanism of positive transcriptional regulation. GO:0006351 is marked over-annotated because the experiment does not establish an additional execution role beyond regulatory recruitment. By contrast, the protocatechuate metabolic-process term denotes the chemical reactions performed by the enzymes, so that pathway association is marked over-annotated and retained as regulated context. The 1994 negative-function rows remain accepted as biological claims, with explicit later corroboration by the 1999 PRS2000/PRS3015 reporter comparison.

The current [GO:0032993](https://www.ebi.ac.uk/QuickGO/term/GO:0032993) comment, retrieved 2026-12-22, reads:

> Note that this term is intended to classify complexes that have DNA as one of the members of the complex, that is, the complex does not exist if DNA is not present. Protein complexes that interact with DNA e.g. transcription factor complexes should not be classified here.

The two CollecTF CC assertions are accepted for the core DNA-containing promoter assembly. The existing [COLLECTF_EVALUATION](../../../projects/COLLECTF_EVALUATION.md) guidance explicitly permits functional protein-DNA complexes, with HexR/PtxS controls. The earlier stricter scope interpretation is corrected consistently in the open CatR [PR #9223](https://github.com/ai4curation/ai-gene-review/pull/9223) and NtrC/RpoN [PR #8981](https://github.com/ai4curation/ai-gene-review/pull/8981) reviews. The earlier claim of project consensus was too strong. No per-gene CollecTF defect is asserted here. A direct QuickGO check on 2026-12-22 confirms that GO:0034206 enhanceosome is an is_a child of GO:0032993, with a definition explicitly including transcription factors assembled with enhancer DNA. This illustrates inclusion of functional DNA-containing regulatory assemblies; it does not assign enhanceosome to PcaR. The InterPro IPR012794 pathway mapping remains a separate unreported PROBABLE/CHECK query.

GO:0001046 is a current descendant of both GO:0043565 and GO:0000976. The 1999 footprint resolves core promoter binding, supporting refinement of its own IPI row; the generic electronic DNA-binding row stops at GO:0000976 using its own IclR signature source. No unsupported cellular-component location is added.

## PR #9292 review follow-up

The transcription participation call is narrowed: enhanced RNAP-promoter occupancy is the demonstrated activation mechanism, not evidence of an additional RNA-synthesis role. This does not impose a catalytic-only participation rule; genuine structural/cofactor execution can count, but these data do not distinguish it from regulatory recruitment. Two (not three) source CC assertions are present in the seeded review. Their DNA-containing assembly is accepted as part of the core regulatory mechanism; the earlier PROBABLE CollecTF scope queries are withdrawn, while the source-level interpretation disagreement is documented rather than presented as settled precedent.

### Verified primary-source excerpt for the regulatory sidecar

Source: PMID:10231483, Guo and Houghton 1999, Discussion p. 261 and Fig. 7 context; [publisher PDF](https://onlinelibrary.wiley.com/doi/pdfdirect/10.1046/j.1365-2958.1999.01342.x), inspected 2026-12-22. The immutable publication cache is abstract-only. This short excerpt is explicitly preserved from the primary full text, not inferred from the review:

> does promote the formation of a larger PcaR–RNAPEc–DNA complex.

The complex contains PRS2000-derived PcaR/promoter and E. coli RNA polymerase. The finding supports activation through joint promoter assembly; it does not measure RNA output or establish open-complex formation or DNA twisting. The sidecar cites this notes excerpt with its primary PMID and source URL; local quote matching is not independent verification of the publisher text.
