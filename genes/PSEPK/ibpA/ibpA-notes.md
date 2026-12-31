# IbpA in Pseudomonas putida KT2440

QuickGO returned zero annotations for UniProtKB Q88LF1 on 2026-12-30, consistent with the header-only GOA snapshot and the absence of GO cross-references in this unreviewed UniProt entry. Its Hsp20 domain spans residues 32–144. The literature identifies the locus directly. “ibpA encodes a small heat shock protein, located in PP_1982 locus.” [PMID:38026847](https://pubmed.ncbi.nlm.nih.gov/38026847/)

## Client protection

“Biochemical analysis of HspY, HspZ and P. putida IbpA demonstrated that they assemble into homo-oligomers of different sizes whose quaternary structures alter in a temperature-dependent manner.” [PMID:24612349](https://pubmed.ncbi.nlm.nih.gov/24612349/) “IbpA and HspY are able to prevent the model substrate citrate synthase from thermal aggregation in vitro.” [PMID:24612349](https://pubmed.ncbi.nlm.nih.gov/24612349/) These observations distinguish IbpA from the proteins encoded by the separate hspXYZ operon. The citrate synthase assay directly measures protection against aggregation. The KT2440 study describes the mechanism in its discussion. “IbpA is also considered a stress-related chaperone with an intrinsic holdase activity. This ATP-independent holding function allows them to bind to denatured and partly unfolded proteins under stress conditions.” [PMID:38026847](https://pubmed.ncbi.nlm.nih.gov/38026847/).

## Physiological evidence

“In this study, we show that a Pseudomonas putida ibpA deletion mutant has a severe growth defect under heat stress conditions and reduced survival during recovery revealing a critical role of IbpA in heat tolerance.” [PMID:23741480](https://pubmed.ncbi.nlm.nih.gov/23741480/) The paper’s strain table identifies both the parent and its deletion derivative. “P. putida PG5 | KT2440 Rifr Nalr (wild type)” [DOI:10.1371/journal.pone.0065168.s002](https://doi.org/10.1371/journal.pone.0065168.s002) “P. putida ΔibpA | PG5 ΔibpA32::[>km]R” [DOI:10.1371/journal.pone.0065168.s002](https://doi.org/10.1371/journal.pone.0065168.s002) In a separate KT2440 study IbpA was detected by proteomics. “Proteomic analysis showed a significant metabolic change and a pronounced induction of the heat shock protein IbpA and recombinase RecA in filament-inducing conditions.” [PMID:23186381](https://pubmed.ncbi.nlm.nih.gov/23186381/) The proteomic result alone does not assign a role in filament formation.

In the engineered polymer-producing strain PP05_15, the authors distinguish granule morphology from evidence that a particular enzyme is an IbpA client. “Whether or not the PhaC/other granule-associated proteins could be partially aggregated in the PP05_15 strain was not determined, yet our findings confirmed the importance of IbpA protein in granule size determination and GAPs localization.” [PMID:38026847](https://pubmed.ncbi.nlm.nih.gov/38026847/)

## Annotation checks

E. coli IbpA (P0C054) and IbpB (P0C058) are the same-role bacterial comparators. An exact-term QuickGO query on 2026-12-30 returned protein stabilization (GO:0050821, IEA) and response to heat (GO:0009408, IMP and IEP) for each. It returned zero GO:0044183 rows for the pair. This pattern supports placing the two process annotations on KT2440 IbpA and weighing the molecular mechanism on its own experimental evidence. [Bacterial comparator query](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=P0C054,P0C058&goId=GO:0009408,GO:0050821,GO:0044183&goUsage=exact)

The same exact GO:0044183 query returned two HSPB1 rows (IMP and IEA), confirming that the query detects the term. The merged HSPB1 review modifies both rows to the proposed holdase term. The project reserves GO:0044183 for folding assistance and GO:0140309 for client delivery to an acceptor or destination. The IbpA assay resolves protection against aggregation in situ, which the proposal names **holdase chaperone activity**. [QuickGO control](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=P04792&goId=GO:0044183&goUsage=exact) · [HSPB1 review](../../human/HSPB1/HSPB1-ai-review.yaml) · [Project guidance](../../../projects/UNFOLDED_PROTEIN_BINDING.md)

GO:0050821 and GO:0009408 are distinct processes. Neither is an ancestor of the other. The production GO-CAM index has no match for Q88LF1. PTHR47062 has no family review on main.

The literature search used IbpA, PP_1982, small heat shock protein, P. putida and KT2440. The cited primary studies were checked manually. The Perplexity provider was unavailable and the Claude Code fallback lacked an authenticated session.
