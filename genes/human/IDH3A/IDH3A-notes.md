# IDH3A curation notes

## 2026-12-10

Deep-research generation was not available in this checkout: the only configured
provider was `claude_code`, so the review was assembled manually from the cached
UniProt record, GOA rows, PAINT/phylo summaries, Reactome records, and primary
papers.

IDH3A is the catalytic alpha subunit of the mitochondrial NAD-dependent IDH3
complex. Soundar et al. showed that a human recombinant enzyme with the
IDH3A alpha-R88Q substitution had no detectable activity, while beta-R99Q and
gamma-R97Q complexes retained residual activity [PMID:14555658]. Later
mutagenesis of alpha-Asp230/alpha-Asp234 and alpha-Asp181 likewise identified
IDH3A residues as essential for catalysis [PMID:16737955; PMID:17432878].

Ma et al. mapped the alpha-gamma active site and the IDH3G allosteric site by
crystallography and kinetics [PMID:28098230]. The IDH3A/IDH3G heterodimer can
catalyze the NAD-IDH reaction and responds to citrate plus ADP; the full
IDH3A2-IDH3B-IDH3G enzyme requires both alpha-beta and alpha-gamma heterodimers
for maximal function [PMID:28139779; PMID:33349631]. This supports retaining
GO:0004449, GO:0000287, GO:0051287, GO:0006099, GO:0006102, GO:0005759, and
GO:0045242 for IDH3A, while treating the generic oxidoreductase parent
GO:0016616 as less informative.

The sperm-nucleus HDA row from PMID:21630459 was left `UNDECIDED`: the cached
paper is abstract-only and describes a 403-protein sperm-nuclear proteome without
naming IDH3A. The old PINC carbohydrate-metabolism NAS row from PMID:8833160 was
marked over-annotated because the cached abstract is a chromosomal assignment
report rather than a metabolic assay.
