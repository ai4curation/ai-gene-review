# FBL notes

## 2026-11-29

Deep research through `just deep-research-falcon human FBL --fallback perplexity-lite` could not run in this runtime because only the `claude_code` provider was available. I reviewed the fetched GOA rows, the UniProt record, the PTHR10335 PAINT table and the cached primary references manually instead.

Key conclusions:

- FBL is the canonical fibrillarin catalytic subunit of box C/D snoRNPs. Its core activity is guide-snoRNA-dependent 2'-O-methylation of pre-rRNA in the nucleolus.
- Human FBL also has direct histone H2AQ104 methyltransferase evidence at rDNA chromatin, and UniProt curates an inferred U6 snRNA 2'-O-ribose methyltransferase activity.
- SSU-processome, Cajal-body and nucleoplasm rows are biologically plausible assembly or location contexts, but they are secondary to the RNA methyltransferase reaction. The snoRNA-localization row is unresolved until the FBL-specific IMP evidence can be checked in full text.
- The HDA osteoblast/membrane and exosome rows do not establish FBL residence or execution in those compartments/processes. The bare GO:0005515 protein-binding rows are removed under the project policy without disputing the reported interactions.
