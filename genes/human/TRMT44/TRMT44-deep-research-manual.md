# Human TRMT44 and the origin of the U44 assignment

Literature and database records checked on 2026-12-18 under TRMT44, METTL19, Q8IYL2 and yeast TRM44/YPL030W. The yeast enzyme is the experimentally characterized member. The human records distinguish an orthology-based reaction assignment, protein localization in cultured cells, and a genetic association.

## Which reaction was measured?

Kotelawala and colleagues found that deletion of budding yeast TRM44 depleted Um44 in serine tRNA. Purified yeast Trm44 transferred a methyl group to the ribose at U44 of serine tRNA in vitro. The paper also reports reduced levels of two serine tRNAs in a temperature-sensitive double mutant. That result depends on the genetic background and does not establish a role in maintaining those tRNA concentrations in human cells. The human EC assignment refers back to the yeast protein. I found no human substrate assay establishing which isoacceptors human TRMT44 modifies. [Kotelawala et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC2151035/) · [Human catalytic activity record](https://www.uniprot.org/uniprotkb/Q8IYL2/entry)

## Family evidence

The PANTHER 19.0 tree has an opisthokont branch and a smaller Dictyostelium branch. Both PAINT assertions use the same budding yeast seed. The human and yeast leaves meet at a speciation, share the Trm44-specific domain, and align over 409 positions. A narrower human substrate assignment is plausible on this orthologous branch. Substrate exclusivity across all 46 leaves is an open question.

Both Dictyostelium proteins (Q55E88 and F0ZI09) and budding yeast Trm44 (Q02648) carry the Trm44-specific IPR011671 signature and its associated N-terminal domain IPR060419. Human TRMT44 also matches IPR011671. Its C-terminal CCCH finger (IPR000571) is absent from the InterPro assignments of those three proteins. The independent domain comparisons support transfer of the broad reaction to the two branches, while the human accessory domain has a narrower distribution. [D. discoideum](https://rest.uniprot.org/uniprotkb/Q55E88.json) · [D. purpureum](https://rest.uniprot.org/uniprotkb/F0ZI09.json) · [S. cerevisiae](https://rest.uniprot.org/uniprotkb/Q02648.json) · [H. sapiens](https://rest.uniprot.org/uniprotkb/Q8IYL2.json)

The family evidence file preserves the four complete InterPro cross-reference lists and the UniProt entry versions returned on 2026-12-18. [UniProtKB table](https://rest.uniprot.org/uniprotkb/search?query=%28accession%3AQ55E88+OR+accession%3AF0ZI09+OR+accession%3AQ02648+OR+accession%3AQ8IYL2%29&format=tsv&fields=accession%2Cid%2Cversion%2Cxref_interpro)

## What the human data establish

The Human Protein Atlas detected TRMT44 in the cytosol of three lines and in nuclear bodies in K-562 cells. The location of U44 methylation remains unresolved. The associated cell-line observations are transcribed in the gene notes. [Human Protein Atlas](https://www.proteinatlas.org/ENSG00000155275-TRMT44/subcellular)

Leschziner and colleagues studied a linked interval in a family with epilepsy. A TRMT44 coding variant was among multiple segregating variants. The abstract reports brain expression and nominates a candidate gene. It supplies no assay of tRNA modification or evidence for a specific neuronal function. [Leschziner et al.](https://pubmed.ncbi.nlm.nih.gov/21658913/)
