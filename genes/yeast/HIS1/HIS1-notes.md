# HIS1 (YER055C, P00498) notes

Pathway context: YeastPathways HISTSYN-PWY, step 1 (EC 2.4.2.17).

- Identity: ATP phosphoribosyltransferase, HisG family with HisG + HisG_C domains (Pfam PF01634, PF08029) [source: file:yeast/HIS1/HIS1-uniprot.txt "RecName: Full=ATP phosphoribosyltransferase;"].
- Reaction: PRPP + ATP <-> PR-ATP + PPi (Rhea:18473) [UniProt:P00498]. Feedback/rate control by histidine is only "By similarity" in UniProt; no cached yeast enzymology.
- Genetics: his1 mutants correlate with loss of this step [source: PMID:14190241 "Each of the histidine mutants of Saccharomyces cerevisiae has been correlated with a particular step in histidine biosynthesis"]. Abstract-only.
- Location: cytoplasm (by similarity) [source: file:yeast/HIS1/HIS1-uniprot.txt "SUBCELLULAR LOCATION: Cytoplasm {ECO:0000250}."].
- Curation decisions: all MF/BP rows for ATP-PRTase ACCEPT; Mg2+ binding (InterPro) non-core; RCA "nucleotide biosynthetic process" comes from the PRPP-PWY-1 superpathway bundle and is REMOVEd (sharing PRPP with nucleotide synthesis is not participation).
