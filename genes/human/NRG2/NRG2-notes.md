# NRG2 notes

## 2026-12-10 NRG family review

`just deep-research human NRG2 --provider perplexity` could not run in this
checkout because the wrapper reported that only `claude_code` was configured.
No `NRG2-deep-research-*` file was written, so this review used the cached
GOA/UniProt/PAINT context and the cached publications seeded from existing
GOA references.

NRG2 sits in the vertebrate neuregulin-2 branch of PTHR11100 and is a membrane
precursor for an ErbB-family ligand. Its two 1997 discovery papers both support
direct receptor-ligand biology. Chang et al. showed that recombinant
neuregulin-2 beta induces ErbB2/3/4 phosphorylation and only activates cells
with ErbB3 and/or ErbB4 [source: PMID:9168114 "neuregulin-2beta only activates those with ErbB3 and/or ErbB4, suggesting that signalling by neuregulin-2 is mediated by ErbB3 and/or ErbB4 receptors"]. Carraway et al. independently
identified NRG2 as a distinct gene whose EGF-like domain binds ErbB3 and ErbB4
[source: PMID:9168115 "the EGF-like domain of the new ligands binds to both the ErbB3- and ErbB4-receptor tyrosine kinases"].

The GOA row set contained no direct `GO:0048018` receptor ligand activity row
despite retaining both signaling-receptor-binding and signal-transduction rows.
This review adds receptor ligand activity as the defining molecular function
and treats the generic signaling rows as non-core or modifies the direct
PMID rows to the ERBB4 pathway term. The HPA-only
nucleolus and nucleoplasm calls are marked over-annotations because no cached
NRG2 source supports a nuclear role for this secreted/plasma-membrane ligand.
