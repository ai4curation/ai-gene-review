# POT1 (FOX3/POX3, YIL160C; UniProt P27796) notes

## Identity and activity
- Peroxisomal 3-ketoacyl-CoA thiolase, EC 2.3.1.16, last step of the peroxisomal beta-oxidation cycle [source: file:yeast/POT1/POT1-uniprot.txt "Responsible for the thiolytic cleavage of straight chain 3-"].
- Purified from S. cerevisiae as a homodimer of 45 kDa subunits; peroxisomal location by subcellular fractionation and immunogold [source: PMID:7754706 "isolation of the 3-oxoacyl-CoA thiolase of the peroxisomal beta-oxidation system from Saccharomyces cerevisiae as a dimer of identical subunits"].
- Purified ScFox3 shows thiolase activity [source: PMID:19470242 "Purified yeast ScFox3 exhibited thiolase activity that catalyzed the thiolytic cleavage of 3-ketoacyl-CoA to acetyl-CoA and acyl-CoA"]. Same paper reports antifungal activity of the purified protein (in vitro; physiological relevance unclear).

## Beta-oxidation role
- fox3 deletion changes the polyhydroxyalkanoate (PHA) monomer profile, consistent with a block at the thiolase step [source: PMID:12819196 "deficient in the peroxisomal 3-ketothiolase (fox3 Delta 0)"].

## Targeting
- N-terminal PTS2 (aa 1-16) necessary and sufficient for peroxisomal targeting [source: PMID:8125978 "the amino-terminal 16 amino acids of S. cerevisiae thiolase are necessary and sufficient for targeting to peroxisomes"].
- PTS2 is bound by the PEX7 receptor together with PEX21/PEX18 co-receptors; crystal structure of the Pex7p-Pex21p-PTS2(thiolase) complex [source: PMID:23812376 "containing Pex7p, the C-terminal region of Pex21p and the PTS2 of the peroxisomal 3-ketoacyl-CoA thiolase"]; Y2H with Pex18p/Pex21p [source: PMID:9864360 "full-length thiolase exhibited a clear interaction with Pex18p"]. These "protein binding" IPIs reflect import-cargo recognition, not enzyme function.
- Also detected in the mitochondrial IMS proteome (Vogtle et al. 2012, PMID:22984289) - minor/secondary location, physiological meaning unknown.

## Other
- mRNA binding: Pot1p identified in an RNA-binding protein screen; associated mRNAs enriched for translation GO terms [source: PMID:21124907 "messages associated with Map1p, Pot1p, and Ymr1p are commonly related to translation"]. Moonlighting, not established functionally.
- IBA phenylacetate catabolic process: donor E. coli PaaJ (P0C7L2, 3-oxoadipyl-CoA thiolase). S. cerevisiae has no Paa ring-cleavage pathway; this is node over-propagation.
- YeastPathways RCA places the FAO pathway in cytosol; yeast beta-oxidation is exclusively peroxisomal -> cytosol RCA is wrong.
