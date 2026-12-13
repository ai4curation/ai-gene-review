# NBL1 curation notes

## Evidence review

- `just deep-research-falcon human NBL1 --fallback perplexity-lite --timeout 600` could not reach Falcon or Perplexity; the review was built manually from cached UniProt, GOA, PANTHER/phylo records, and the cached NBL1 publications.
- Human NBL1/DAN is a secreted DAN-family BMP antagonist. PMID:23063586 directly tests purified human DAN/NBL1 and reports BMP signaling inhibition plus DAN homodimerization.
- PMID:25561725 is abstract-only in the local cache and supports NBL1 structural similarity to PRDC/GREM2-like BMP antagonists; the review quotes only the cached abstract.
- GO issue 6717 clarifies that `GO:0016015` morphogen activity is no longer appropriate for DAN-family BMP antagonists that bind BMP ligands rather than receptors. The old NBL1 morphogen rows are therefore modified toward receptor ligand inhibitor activity where row evidence supports that correction.
- Rows describing intracellular or developmental consequences that could not be resolved to direct NBL1 activity from the cached papers were left `UNDECIDED` rather than forced into over-annotation calls.
