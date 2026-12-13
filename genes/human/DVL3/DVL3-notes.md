# DVL3 manual evidence notes

Manual review performed 2026-12-12 after the local deep-research provider was unavailable; evidence was read from the cached GOA, UniProt, PAINT, Reactome, and PMID records.

- DVL1, DVL2, and DVL3 are cytosolic DIX/PDZ/DEP scaffold proteins that bind Frizzled receptors and transmit canonical and non-canonical Wnt signals.
- GO:0005515 protein binding rows are removed under the project protein-binding policy; the removals do not dispute the physical interaction evidence.
- PTHR10878 places `frizzled binding` on the Bilaterian DVL branch PTN000093831, after the DIXDC1/Dixin split, so the IBA is in scope for DVL3.
- PTHR10878 places `canonical Wnt signaling pathway` and `cytosol` at the family root PTN000093945; DVL3 retains both family-wide assertions.
- PMID:19388021 directly measured binding between human DVL PDZ and Frizzled tail peptides, supporting frizzled binding by DVL proteins. [PMID:19388021: "peptides derived from only Fz1, Fz2, Fz3, Fz4, and Fz7 directly bound to Dvl PDZ domain in our study"]
- PMID:18093802 knocked down DVL1, DVL2, and DVL3 and showed that all three isoforms are required to different extents for Wnt3a-sensitive canonical signaling. [PMID:18093802: "Activation of the canonical signaling pathway by Wnt3a was dependent upon the presence of Dvl1, Dvl2, and Dvl3"]
- PMID:23109420 supports DVL3 binding Rac1 and Tiam1 and places DVL3 in Wnt5a-induced Rac1 activation downstream of DVL. [PMID:23109420: "Tiam1, a Rac1 guanosine exchange factor (GEF), is expressed in the ventral midbrain, interacts with Dvl, facilitates Dvl-Rac1 interaction, and is required for Dvl- or Wnt5a-induced activation of Rac1."]
- PMID:17030191 supports marking the Prickle-1 signaling-receptor-binding row as over-annotated: Prickle-1 binds DVL3 and promotes DVL3 ubiquitination, but Prickle-1 is not a signaling receptor. [PMID:17030191: "Prickle-1 bound with Dvl3 and facilitated Dvl3 ubiquitination/degradation."]
- The GO:0005737 cytoplasm row is too general for DVL3 because this review keeps the more specific GO:0005829 cytosol location, and GO:0016055 Wnt signaling pathway is too general because this review keeps the more specific GO:0060070 and GO:0035567 Wnt pathway assertions.
- The InterPro/ARBA-propagated GO:0035556 and GO:0045944 rows are kept as broad, non-core sequence inferences from the conserved DVL domain architecture rather than the direct cytosolic Frizzled/Wnt signalosome scaffold function.
- Mouse Dvl3-propagated GO:0030674 and GO:1990909 rows capture core DVL3 adaptor and Wnt-signalosome assertions, whereas GO:0045202 and GO:0098978 are kept as supported synaptic contexts rather than developmental phenotypes.
- Rat Dvl3-propagated GO:0150012 rows are kept as non-core neuronal arborization contexts rather than the direct cytosolic Frizzled/Wnt signalosome scaffold function.
- PMID-supported DVL3 GO:0000785, GO:0002020, GO:0007264, GO:0008013, GO:0032880, GO:0032956, GO:0045893, GO:0045944, GO:0046330, and GO:0050821 rows are kept as non-core chromatin, protease-binding, Wnt/Rac/JNK, beta-catenin-binding, transcriptional, or stabilization contexts rather than the direct Frizzled/adaptor Wnt-signalosome scaffold function.
