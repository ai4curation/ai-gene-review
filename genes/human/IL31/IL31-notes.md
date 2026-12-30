# IL31 (human, UniProt Q6EBC2) — review notes

Reviewed 2026-12-23. Status DRAFT. All 10 GOA rows reviewed; rows sharing a term share a verdict.

## What the gene is

Interleukin-31, a secreted four-helix-bundle cytokine of the IL-6/gp130 family made by activated
T helper cells, signalling through the IL31RA/OSMR heterodimer.
[source: file:human/IL31/IL31-uniprot.txt "Functions as a cytokine that binds to IL31RA, a membrane-bound signal-transducing subunit of the IL31 receptor complex"]
[source: PMID:15627637 "We demonstrate that in response to IL-31, its receptor complex recruits Jak1, Jak2, STAT1, -3, -5 signaling pathways, as well as the Pi3 kinase / AKT cascade."]

## Sources and limits

- `IL31-uniprot.txt` (FUNCTION, INTERACTION, SUBCELLULAR LOCATION, TISSUE SPECIFICITY, INDUCTION).
- Cached publications for all three GOA PMIDs: PMID:15627637 and PMID:21182835 are abstract-only;
  PMID:32296183 (HuRI) has full text, used only for the NTAQ1 row.
- Reactome R-HSA-448660 read with `git show HEAD:reactome/...` (outside the sparse checkout); its
  title was filled from the cached display name and it is not quoted.
- QuickGO term search for "interleukin-31": GO has only interleukin-31 production (GO:0072635); no
  IL-31 receptor binding or IL-31 signalling-pathway term exists, so cytokine receptor binding and
  cytokine-mediated signaling pathway are kept as the most specific available terms.
- PubMed search `interleukin-31 IL31RA OSMR receptor pruritus` (11 hits) for orientation; none of
  the hits is cached, so nothing from them is quoted. The discovery paper (Dillon et al. 2004,
  PMID:15184896) is not cached in the repository.
- No PANTHER/phylo extract (PANTHER data unreachable); no IBA row is overruled.
- No provider deep research.

## Decisions

- Core: cytokine activity in cytokine-mediated signalling, extracellular region.
- Bare protein binding (NTAQ1, HuRI) REMOVE under the protein-binding policy.
- PMID:21182835's abstract names murine IL-31; the human extracellular-region IDA is kept, since the
  curator read the full text and the location is not in doubt. No source defect asserted.
