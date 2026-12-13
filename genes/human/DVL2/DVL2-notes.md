# DVL2 manual evidence notes

Manual review performed 2026-12-12 after the local deep-research provider was unavailable; evidence was read from the cached GOA, UniProt, PAINT, Reactome, and PMID records.

- DVL1, DVL2, and DVL3 are cytosolic DIX/PDZ/DEP scaffold proteins that bind Frizzled receptors and transmit canonical and non-canonical Wnt signals.
- GO:0005515 protein binding rows are removed under the project protein-binding policy; the removals do not dispute the physical interaction evidence.
- PTHR10878 places `frizzled binding` on the Bilaterian DVL branch PTN000093831, after the DIXDC1/Dixin split, so the IBA is in scope for DVL2.
- PTHR10878 places `canonical Wnt signaling pathway` and `cytosol` at the family root PTN000093945; DVL2 retains both family-wide assertions.
- PMID:19388021 directly measured binding between human DVL PDZ and Frizzled tail peptides, supporting frizzled binding by DVL proteins. [PMID:19388021: "peptides derived from only Fz1, Fz2, Fz3, Fz4, and Fz7 directly bound to Dvl PDZ domain in our study"]
- PMID:19137009 supports DVL2 and DVL3 in FZD10-driven non-canonical DVL-Rac1-JNK signaling in human synovial sarcoma cells. [PMID:19137009: "We found a significant enhancement of phosphorylation of the Dishevelled (Dvl)2/Dvl3 complex as well as activation of the Rac1-JNK cascade"]
- PMID:25805136 identifies FOXK1 and FOXK2 as DVL-interacting proteins that positively regulate Wnt/beta-catenin signaling by translocating DVL into the nucleus. [PMID:25805136: "FOXK1 and FOXK2 positively regulate the canonical Wnt pathway by promoting the nuclear translocation of DVL."]
- The many Reactome cytosol TAS rows all reflect cytosolic DVL2 participation in Wnt receptor, phosphoprotein, and Rac1 signaling reactions.
- The GO:0005737 cytoplasm rows are too general for DVL2 because this review keeps the more specific GO:0005829 cytosol location, and GO:0016055 Wnt signaling pathway is too general because this review keeps the more specific GO:0060070 and GO:0035567 Wnt pathway assertions.
- Mouse Dvl2-propagated GO:0001843, GO:0001947, GO:0003151, GO:0005634, GO:0005886, GO:0007264, GO:0007379, GO:0007507, GO:0016328, GO:0019901, GO:0019904, GO:0030136, GO:0030674, GO:0031267, GO:0031410, GO:0035282, GO:0042802, GO:0045177, and GO:0046330 rows are retained as non-core developmental, membrane, vesicle, or binding contexts rather than the direct cytosolic Frizzled/Wnt signalosome scaffold function.
- Rat Dvl2-propagated GO:0150012 rows are kept as non-core neuronal arborization contexts rather than the direct cytosolic Frizzled/Wnt signalosome scaffold function.
- The InterPro/ARBA-propagated GO:0035556 and GO:0045944 rows are kept as broad, non-core sequence inferences from the conserved DVL domain architecture rather than the direct cytosolic Frizzled/Wnt signalosome scaffold function.
- PMID/Reactome-supported DVL2 GO:0005634, GO:0005737, GO:0006355, GO:0031410, GO:0032956, GO:0042127, GO:0042802, GO:0045334, GO:0045944, GO:0046330, and GO:1901798 rows are kept as non-core nuclear, cytoplasm, transcriptional, vesicle, actin/JNK, proliferation, polymerization, endocytic, and p53-signaling contexts rather than the direct cytosolic Frizzled/Wnt signalosome scaffold function.
