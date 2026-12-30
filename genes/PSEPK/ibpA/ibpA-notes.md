# IbpA in Pseudomonas putida KT2440

QuickGO returned zero annotations for UniProtKB Q88LF1 on 2026-12-30, consistent with the header-only GOA snapshot and the absence of GO cross-references in this unreviewed UniProt entry. Its Hsp20 domain spans residues 32–144. The literature identifies the locus directly. “ibpA encodes a small heat shock protein, located in PP_1982 locus.” [PMID:38026847](https://pubmed.ncbi.nlm.nih.gov/38026847/)

## Client protection

“Biochemical analysis of HspY, HspZ and P. putida IbpA demonstrated that they assemble into homo-oligomers of different sizes whose quaternary structures alter in a temperature-dependent manner.” [PMID:24612349](https://pubmed.ncbi.nlm.nih.gov/24612349/) “IbpA and HspY are able to prevent the model substrate citrate synthase from thermal aggregation in vitro.” [PMID:24612349](https://pubmed.ncbi.nlm.nih.gov/24612349/) These observations distinguish IbpA from the proteins encoded by the separate hspXYZ operon. The assay supports protein stabilization and the inference of chaperone activity. Client transfer to an acceptor, a requirement of GO:0140309, was not measured.

## Physiological evidence

“In this study, we show that a Pseudomonas putida ibpA deletion mutant has a severe growth defect under heat stress conditions and reduced survival during recovery revealing a critical role of IbpA in heat tolerance.” [PMID:23741480](https://pubmed.ncbi.nlm.nih.gov/23741480/) The paper’s strain table identifies both the parent and its deletion derivative. “P. putida PG5 | KT2440 Rifr Nalr (wild type)” [DOI:10.1371/journal.pone.0065168.s002](https://doi.org/10.1371/journal.pone.0065168.s002) “P. putida ΔibpA | PG5 ΔibpA32::[>km]R” [DOI:10.1371/journal.pone.0065168.s002](https://doi.org/10.1371/journal.pone.0065168.s002) In a separate KT2440 study IbpA was detected by proteomics. “Proteomic analysis showed a significant metabolic change and a pronounced induction of the heat shock protein IbpA and recombinase RecA in filament-inducing conditions.” [PMID:23186381](https://pubmed.ncbi.nlm.nih.gov/23186381/) The proteomic result alone does not assign a role in filament formation.

In the engineered polymer-producing strain PP05_15, the authors distinguish granule morphology from evidence that a particular enzyme is an IbpA client. “Whether or not the PhaC/other granule-associated proteins could be partially aggregated in the PP05_15 strain was not determined, yet our findings confirmed the importance of IbpA protein in granule size determination and GAPs localization.” [PMID:38026847](https://pubmed.ncbi.nlm.nih.gov/38026847/)

## Annotation checks

On 2026-12-30 the exact [QuickGO comparator query](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=P0C054,P0C058&goId=GO:0009408,GO:0050821,GO:0044183&goUsage=exact) returned GO:0009408 by IMP and IEP and GO:0050821 by IEA for both E. coli IbpA and IbpB. Neither has GO:0044183. Human small heat shock protein HSPB1 has GO:0044183 by IMP in the [corresponding query](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=P04792&goId=GO:0044183&goUsage=exact). The P. putida proposals use the experiments on IbpA. None uses a comparator as a donor.

GO:0044183 is part of protein folding. GO:0050821 covers protection against aggregation, while GO:0009408 covers the physiological response to heat. Neither process is an ancestor of the other. The production GO-CAM index has no match for Q88LF1. PTHR47062 has no family review on main.

The literature search used IbpA, PP_1982, small heat shock protein, P. putida and KT2440. The cited primary studies were checked manually. The Perplexity provider was unavailable and the Claude Code fallback lacked an authenticated session.
