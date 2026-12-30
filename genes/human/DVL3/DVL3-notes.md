# DVL3 manual evidence notes

Manual review performed 2026-12-12 after the local deep-research provider was unavailable; evidence was read from the cached GOA, UniProt, PAINT, Reactome, and PMID records.

- DVL1, DVL2, and DVL3 are cytosolic DIX/PDZ/DEP scaffold proteins that bind Frizzled receptors and transmit canonical and non-canonical Wnt signals.
- GO:0005515 protein binding rows are removed under the project protein-binding policy; the removals do not dispute the physical interaction evidence.
- PTHR10878 places `frizzled binding` on the Bilaterian DVL branch PTN000093831, after the DIXDC1/Dixin split, so the IBA is in scope for DVL3.
- PTHR10878 places `canonical Wnt signaling pathway` and `cytosol` at the family root PTN000093945; DVL3 retains both family-wide assertions.
- PMID:19388021 directly measured binding between human DVL PDZ and Frizzled tail peptides, supporting frizzled binding by DVL proteins. [source: PMID:19388021 "peptides derived from only Fz1, Fz2, Fz3, Fz4, and Fz7 directly bound to Dvl PDZ domain in our study"]
- PMID:18093802 knocked down DVL1, DVL2, and DVL3 and showed that all three isoforms are required to different extents for Wnt3a-sensitive canonical signaling. [source: PMID:18093802 "Activation of the canonical signaling pathway by Wnt3a was dependent upon the presence of Dvl1, Dvl2, and Dvl3"]
- PMID:23109420 supports DVL3 binding Rac1 and Tiam1 and places DVL3 in Wnt5a-induced Rac1 activation downstream of DVL. [source: PMID:23109420 "Tiam1, a Rac1 guanosine exchange factor (GEF), is expressed in the ventral midbrain, interacts with Dvl, facilitates Dvl-Rac1 interaction, and is required for Dvl- or Wnt5a-induced activation of Rac1."]
- PMID:17030191 supports marking the Prickle-1 signaling-receptor-binding row as over-annotated: Prickle-1 binds DVL3 and promotes DVL3 ubiquitination, but Prickle-1 is not a signaling receptor. [source: PMID:17030191 "Prickle-1 bound with Dvl3 and facilitated Dvl3 ubiquitination/degradation."]
- The GO:0005737 cytoplasm row is too general for DVL3 because this review keeps the more specific GO:0005829 cytosol location, and GO:0016055 Wnt signaling pathway is too general because this review keeps the more specific GO:0060070 and GO:0035567 Wnt pathway assertions.
- GO_REF:0000107 and GO_REF:0000024 DVL3 rows were assessed as orthology transfers: the mouse Dvl3 (UniProtKB:Q61062 / ENSMUSP00000003318) GO:0035567 rows trace to BHF-UCL/ParkinsonsUK-UCL IDA, NAS, and IGI donor rows on PMIDs 11274398, 15748172, 17244647, and 23109420; the mouse Dvl3 (UniProtKB:Q61062 / ENSMUSP00000003318) synapse and glutamatergic-synapse projections trace to SynGO IDA donor rows on PMID:16501258; and the rat Dvl3 (UniProtKB:D4ADV8) GO:0150012 projection traces to the rat IGI donor row on PMID:25424568.
- Retained DVL3 InterPro, ARBA, mouse-propagated, and PMID-backed rows now cite the direct cached support for the specific term rather than a bucketed manual-note summary.
