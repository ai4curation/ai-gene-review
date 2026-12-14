# GREM1 curation notes

## Evidence review

- `just deep-research-falcon human GREM1 --fallback perplexity-lite --timeout 600` could not reach Falcon or Perplexity; the review was built manually from cached UniProt, GOA, PAINT/phylo context, the cached publication records, and GO issue 6717.
- The conserved DAN-family role is extracellular BMP antagonism. The cached GREM1-specific and PANTHER evidence support Gremlin-1 as a secreted BMP-binding inhibitor rather than as a BMP receptor ligand.
- GO issue 6717 clarifies that `GO:0016015` morphogen activity now sits under receptor ligand activity and is no longer suitable for BMP antagonists that sequester ligands without activating a receptor.
- PMID:27036124 directly supports GREM1 binding BMP2 and forming the BMP2/Gremlin-1 assembly.
- PMID:20660291 is abstract-only in the local cache, but the abstract directly states that Gremlin binds VEGFR2 and activates VEGFR2-dependent angiogenic responses. This justifies keeping the KDR-binding and receptor-tyrosine-kinase activator rows while treating downstream endothelial migration and angiogenesis rows as peripheral.
- All three human GO:0048018 rows are kept as non-core on the VEGFR2 evidence. Human GREM1 is not an IBD seed for this term. The SF2 pruning request and the two legacy morphogen source corrections are documented in the family review.

## Donor annotation and assay checks

BHF-UCL assigns mouse Grem1 (MGI:MGI:1344337, UniProtKB:O70326) GO:0048018 by IPI and GO:0030297 by IDA from PMID:20660291. The fly Bursicon seed has independent hormone activity. Issue 6717 requests correction of the frog Grem1 and mouse Nbl1 morphogen annotations. [Mouse experimental annotations](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=UniProtKB%3AO70326&goId=GO%3A0048018%2CGO%3A0030297) and [GO annotation issue 6717](https://github.com/geneontology/go-annotation/issues/6717).

Gremlin stimulation caused fluorescently tagged VEGFR2 dimers to enter early endosomes in endothelial cells. Mitola et al. report this in supplemental Figure 3. Their binding and activation data are also in the cached abstract. [Primary paper](https://doi.org/10.1182/blood-2010-06-291930).

Cross-linking recombinant gremlin on endothelial cells recovered a cell-surface complex. Stabile et al. also measured phosphorylation at focal contacts and of focal adhesion kinase. These measurements do not distinguish assembly from signaling at existing contacts. [Primary paper, Figures 2 and 3](https://pubmed.ncbi.nlm.nih.gov/17077323/).
