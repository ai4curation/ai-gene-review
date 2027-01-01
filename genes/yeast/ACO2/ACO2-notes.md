# ACO2 (YJL200C, P39533) notes

- UniProt renamed to homocitrate dehydratase [source: file:yeast/ACO2/ACO2-uniprot.txt "Catalyzes the reversible dehydration of (R)-homocitrate to"].
- Fazius et al. 2012: Aco2p prefers homoaconitate ~950-fold over aconitate [source: PMID:23106124 "displayed a 950-fold higher specific activity with homoaconitate than with aconitate"]; does not contribute to TCA cycle [source: PMID:23106124 "As Aco2p does not contribute to the citric acid cycle, it cannot recover glutamate auxotrophy derived from aco1 deletion."]; K610 (Arg in TCA aconitases) explains specificity.
- Chen et al. 2019 (minor isozymes): aco2 deletion 25% fitness defect on trehalose; aconitate slightly up, aKG down [source: PMID:30834327 "the aconitate levels were somewhat elevated and α-ketoglutarate depleted"]. Interpreted as aconitase role — conflicts with Fazius; could reflect lysine/homocitrate effects.
- No GO term for homocitrate dehydratase (RHEA:26101); GO:0004409 homoaconitate hydratase is the Lys4p reaction (EC 4.2.1.36). Proposed new term; NEW involved_in L-lysine biosynthetic process (GO:0009085).

Curation: aconitate hydratase rows kept as non-core (residual activity); glyoxylate-cycle and cytosol rows are YeastCyc paralog/superpathway artefacts.
