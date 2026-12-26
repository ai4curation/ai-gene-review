# Sal-1 NAD(P)HX epimerase (PVX_117475)

## Cofactor repair

The Sal-1 record assigns A5K3F9 to the HAMAP NADHX epimerase profile MF_01966 and gives separate reactions for NADHX (RHEA:32215) and NADPHX (RHEA:32227). These are family-based assignments. Marbaix et al. established the activity of the eukaryotic homologs: “We also show that eukaryotic proteins homologous to the N-terminal domain of YjeF (apolipoprotein A-1-binding protein (AIBP) in mammals, YNL200C in yeast) catalyze the epimerization of the S and R forms of NAD(P)HX, thereby allowing, in conjunction with the energy-dependent dehydratase, the repair of both epimers of NAD(P)HX.” The dehydratase performs the subsequent repair step. [Sal-1 UniProt record](https://www.uniprot.org/uniprotkb/A5K3F9/entry) · [PMID:21994945](https://pubmed.ncbi.nlm.nih.gov/21994945/)

## Localization

The mitochondrial PAINT assignment traces to mouse Naxe. “The Aibp gene encodes two different proteins, which we show to be targeted to the mitochondria (mAIBP) and the cytosol (cAIBP).” This result establishes differential targeting in mammals. [PMID:24611804](https://pubmed.ncbi.nlm.nih.gov/24611804/)

Van Esveld et al. describe the threshold for their *P. falciparum* mitochondrial proteome: “At a corrected false discovery rate of 25%, we identified 445 proteins with a sensitivity of 87% and a specificity of 97%.” In Table S1 the 3D7 donor PF3D7_1459700 ranks 747th and is classified “No” at that threshold. Its absence from the predicted set cannot determine Sal-1 localization. [PMID:34494883, Table S1](https://pmc.ncbi.nlm.nih.gov/articles/PMC8550323/) · [Reproduce the lookup](PVX_117475-bioinformatics/README.md)

I searched Europe PMC for “PVX_117475” or “A5K3F9”, and for “Plasmodium vivax” together with “NAD(P)HX”, “NAXE” or “NADHX epimerase” in titles or abstracts on 2026-12-26. The search returned no papers. Neither direct catalytic measurements nor localization of the endogenous Sal-1 protein were established by the sources above.

## Candidate PAINT request

PANTHER 19.0 contains the *P. falciparum* SF10 donor PTN000996845. A5K3F9 has an SF10 classification but no PTHR13232 reference-tree leaf. The donor descends from PTN000325829, where PAINT placed both epimerase activity and mitochondrial localization. If Sal-1 enters the reference tree, review the activity transfer to SF10 in light of the NnrE profile and ortholog biochemistry. Examine mitochondrial targeting independently before extending the organelle assignment to Sal-1. [Family review](../../../interpro/panther/PTHR13232/PTHR13232-review.yaml) · [Donor lookup](PVX_117475-bioinformatics/RESULTS.md)
