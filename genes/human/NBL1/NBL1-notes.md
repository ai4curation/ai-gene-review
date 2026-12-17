# NBL1 curation notes

## Evidence review

- `just deep-research-falcon human NBL1 --fallback perplexity-lite --timeout 600` could not reach Falcon or Perplexity; the review was built manually from cached UniProt, GOA, PANTHER/phylo records, and the cached NBL1 publications.
- Human NBL1/DAN is a secreted DAN-family BMP antagonist. PMID:23063586 directly tests purified human DAN/NBL1 and reports BMP signaling inhibition plus DAN homodimerization.
- The local PMID:25561725 cache contains the abstract. Figure 1A–B in the published full text measures full-length wild-type NBL1 separately from the gain-of-function mutants. Wild-type human NBL1 inhibited BMP2 and BMP7 signaling in the BRITER reporter assay, with IC50 values of 177 nM and 199 nM, respectively. These values describe inhibition of signaling, rather than equilibrium binding affinity. [Nolan et al., Figure 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC4335214/).
- GO issue 6717 clarifies that `GO:0016015` morphogen activity is no longer appropriate for DAN-family BMP antagonists that bind BMP ligands rather than receptors. The old NBL1 morphogen rows are therefore modified toward receptor ligand inhibitor activity where row evidence supports that correction.
- In mouse rhombic lip cultures, NBL1 promoted differentiation of neural progenitors (PMID:16325379). The neurite morphology endpoint needs to be distinguished from this differentiation response. PMID:15528323 separately reports inhibition of monocyte chemotaxis by DAN.
