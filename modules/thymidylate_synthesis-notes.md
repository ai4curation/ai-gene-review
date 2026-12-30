# Experimental evidence for the *P. falciparum* DHFR–TS reactions

The parasite enzyme supplies two activities in the module. Its TS domain converts dUMP to dTMP and produces dihydrofolate. Its DHFR domain uses NADPH to reduce dihydrofolate to tetrahydrofolate. Two primary studies distinguish the evidence for a shared protein from the evidence for each reaction.

- Both native activities tracked the same protein band through purification. [Native-enzyme study, abstract (PMID 3320742)](https://pubmed.ncbi.nlm.nih.gov/3320742/)
- The kinetic study follows dihydrofolate formation by TS and tetrahydrofolate formation by DHFR in the wild-type bifunctional protein. TS catalysis limits the combined rate, and ligand binding at either domain increases turnover at the other. [Kinetic study, Figure 3 (PMID 18189414)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2658879/#F3)

Both reaction records use the reviewed K1 protein P13922, the same representative used for parasite DHFR in the folate biosynthesis module. The K1 CB1 preparation used in the structural study was a resistant allele. Dasgupta and Anderson measured kinetics on their full-length wild-type preparation. The rate and coupling results refer to that preparation. [Structural study, PMID 12704428](https://pubmed.ncbi.nlm.nih.gov/12704428/) The 3D7 locus PF3D7_0417200 has its own reference sequence, XP_001351479.1. [UniProtKB P13922](https://www.uniprot.org/uniprotkb/P13922/entry) · [NCBI Gene 9221804](https://www.ncbi.nlm.nih.gov/gene/9221804)

The taxon on each bifunctional reaction identifies the species assayed. Dasgupta and Anderson also discuss bifunctional TS-DHFR in *Leishmania major*. The human activity records retain their cytosol and nuclear-pool evidence. Assigning localization to individual activities keeps that evidence scoped to the proteins and species examined. [Kinetic study](https://pmc.ncbi.nlm.nih.gov/articles/PMC2658879/)

The standalone TS alternative uses the family PTHR11548. Its membership includes both standalone and bifunctional enzymes, so an assignment to that family cannot establish the domain architecture on its own. [PANTHER family](https://www.ebi.ac.uk/interpro/entry/panther/PTHR11548/)

## Cryptosporidium parvum Iowa II

The Iowa II cgd4_4460 product is Q5CPQ4 (RefSeq XP_625460.1). Entry version 108 names the product “Bifunctional dihydrofolate reductase-thymidylate synthase” and places a DHFR domain at residues 15–187 and lists the thymidylate synthase signature IPR000398. The module assigns both activities to this protein. [UniSave version 108](https://rest.uniprot.org/unisave/Q5CPQ4?format=txt&versions=108)

Sun et al. identify DHFR-TS and thymidine kinase as two routes to dTMP. Their biochemical measurements describe the kinase. [source: PMID:20231284 "Curiously, these parasites possess redundant pathways to produce dTMP, one involving thymidine kinase (TK) and the second via thymidylate synthase-dihydrofolate reductase. Here we report the expression and characterization of TK from C. parvum."] Pawlowic et al. found that the parasite tolerated loss of DHFR-TS under the conditions studied. [source: PMID:31570573 "Surprisingly, we found that the parasite tolerates the loss of classical targets including dihydrofolate reductase-thymidylate synthase (DHFR-TS) and inosine monophosphate dehydrogenase (IMPDH)."] [source: PMID:31570573 "We show that thymidine kinase provides a route to thymidine monophosphate in the absence of DHFR-TS."]

Lau et al. used yeast carrying DHFR coding regions from parasite isolates. This supports the reductase activity at species level. The paper does not identify the yeast construct as the Iowa II reference protein. [source: PMID:11120964 "We replaced the DHFR gene from the budding yeast Saccharomyces cerevisiae with the DHFR-coding region from humans, P. falciparum, T. gondii, Pneumocystis carinii, and bovine or human-derived Cryptosporidium parvum."]

The [Iowa II thymidine kinase review](../genes/CRYPI/CpTK/CpTK-ai-review.yaml) covers the salvage reaction.
