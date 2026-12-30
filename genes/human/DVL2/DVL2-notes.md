# DVL2 manual evidence notes

Manual review performed 2026-12-12 after the local deep-research provider was unavailable; evidence was read from the cached GOA, UniProt, PAINT, Reactome, and PMID records.

- DVL1, DVL2, and DVL3 are cytosolic DIX/PDZ/DEP scaffold proteins that bind Frizzled receptors and transmit canonical and non-canonical Wnt signals.
- GO:0005515 protein binding rows are removed under the project protein-binding policy; the removals do not dispute the physical interaction evidence.
- PTHR10878 places `frizzled binding` on the Bilaterian DVL branch PTN000093831, after the DIXDC1/Dixin split, so the IBA is in scope for DVL2.
- PTHR10878 places `canonical Wnt signaling pathway` and `cytosol` at the family root PTN000093945; DVL2 retains both family-wide assertions.
- PMID:19388021 directly measured binding between human DVL PDZ and Frizzled tail peptides, supporting frizzled binding by DVL proteins. [source: PMID:19388021 "peptides derived from only Fz1, Fz2, Fz3, Fz4, and Fz7 directly bound to Dvl PDZ domain in our study"] (PMID:19388021:)
- PMID:19137009 supports DVL2 and DVL3 in FZD10-driven non-canonical DVL-Rac1-JNK signaling in human synovial sarcoma cells. [source: PMID:19137009 "We found a significant enhancement of phosphorylation of the Dishevelled (Dvl)2/Dvl3 complex as well as activation of the Rac1-JNK cascade"] (PMID:19137009:)
- PMID:25805136 identifies FOXK1 and FOXK2 as DVL-interacting proteins that positively regulate Wnt/beta-catenin signaling by translocating DVL into the nucleus. [source: PMID:25805136 "FOXK1 and FOXK2 positively regulate the canonical Wnt pathway by promoting the nuclear translocation of DVL."] (PMID:25805136:)
- The many Reactome cytosol TAS rows all reflect cytosolic DVL2 participation in Wnt receptor, phosphoprotein, and Rac1 signaling reactions.
- The GO:0005737 cytoplasm rows are too general for DVL2 because this review keeps the more specific GO:0005829 cytosol location, and GO:0016055 Wnt signaling pathway is too general because this review keeps the more specific GO:0060070 and GO:0035567 Wnt pathway assertions.
- GO_REF:0000107 and GO_REF:0000024 projections from mouse Dvl2 (UniProtKB:Q60838 / ENSMUSP00000019362) were assessed as orthology transfers: QuickGO donor rows include mouse Dvl2 IMP GO:0001843, GO:0007379, and GO:0007507 rows on PMID:12421720; IMP/IGI GO:0003151 and IGI GO:0001947 rows on PMIDs 12464179 and 22841628; IPI GO:0019901 on PMID:17244647; IPI GO:0019904 on PMID:15579909; IGI GO:0035282 on PMID:8887313; IDA GO:0016328 on PMID:23533177; IDA GO:0030136 on PMID:17005174; IDA GO:0045177 on PMID:19300477; IDA GO:0035567 rows on PMIDs 17244647, 21483795, and 23109420; and EXP GO:0031410 rows on PMIDs 17199046 and 21189423.
- Retained DVL2 non-core rows now cite the direct cached PMID or Reactome support for the specific term rather than a bucketed manual-note summary.
