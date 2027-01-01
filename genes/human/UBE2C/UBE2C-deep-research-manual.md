# UBE2C manual deep-research notes

The remote deep-research providers were unavailable, so these notes record the primary-paper synthesis used for the UBE2C review.

## Literature synthesis

- UBE2C/UbcH10 is the chain-initiating E2 for APC/C; dominant-negative human UbcH10 blocks cyclin A and cyclin B destruction in mammalian cells and inhibits anaphase onset: [source: PMID:9122200 "When transfected into mammalian cells, mutant UbcH10 inhibits the destruction of both cyclin A and B, arrests cells in M phase, and inhibits the onset of anaphase"].
- Human APC/C with UbcH10 assembles K11-linked ubiquitin chains on its substrates: [source: PMID:18485873 "We find that the APC/C triggers substrate degradation by assembling K11-linked ubiquitin chains"].
- UbcH10/UBE2C initiates K11 chains and UBE2S elongates them in the physiological APC/C E2 module: [source: PMID:19822757 "UbcH10 and Ube2S constitute a physiological E2-module for APC/C, the activity of which is required for spindle assembly and cell division."].
- UBE2C and UBE2S can also partner with SAG/RBX2-containing cullin-RING ligases to make K11 chains on beta-TrCP1; this is a real but peripheral K11-linked degradation pathway outside APC/C: [source: PMID:27910872 "silencing either UBCH10 or UBE2S, but not UBCH5C caused beta-TrCP1 accumulation"].
- The older RAG1 paper is abstract-only in the local cache and the abstract does not expose the UbcH10 assay; it is used only as a secondary supporting citation when the same claim is covered by direct APC/C studies: [source: PMID:12629039 "It acts as an E3 ligase in the ubiquitylation of a test substrate and formation of polyubiquitin chains in vitro."].
- UBE3D/H10BH binds UbcH10 and ubiquitinylates cyclin B in vitro, but the evidence describes a transient E2-E3 enzyme pair rather than a stable ubiquitin ligase complex containing UBE2C: [source: PMID:15749827 "H10BH bound UbcH10, and the amino acid sequence between 235 and 257 was necessary for this binding."].
- UBE2C did not assemble free unattached chains in the UBE2S free-chain study: [source: PMID:20622874 "UBE2S generated small amounts of free diubiquitin (Fig. 1a), while UBE2C did not assemble unattached ubiquitin chains"].

## Reactome compartment checks

- Reactome ContentService check, 2026-11-28: R-HSA-174057 "Multiubiquitination of APC/C-associated Cdh1" reports compartment GO:0005654 nucleoplasm.
- Reactome ContentService check, 2026-11-28: R-HSA-174058 "Degradation of multiubiquitinated Cdh1" reports compartment GO:0005654 nucleoplasm.
- Reactome ContentService check, 2026-11-28: R-HSA-174079 "Phosphorylation of Cdh1 by Cyclin A:Cdk2" reports compartment GO:0005654 nucleoplasm.
- Reactome ContentService check, 2026-11-28: R-HSA-174119 "Free APC/C phosphorylated by Plk1" reports compartment GO:0005654 nucleoplasm.
- Reactome ContentService check, 2026-11-28: R-HSA-174132 "Free APC/C phosphorylated by Cyclin B:Cdc2" reports compartment GO:0005654 nucleoplasm.
- Reactome ContentService check, 2026-11-28: R-HSA-174139 "Dissociation of phospho-Cdh1 from the APC/C complex" reports compartment GO:0005654 nucleoplasm.
- Reactome ContentService check, 2026-11-28: R-HSA-188191 "APC/C:Cdh1-mediated degradation of Skp2" reports compartment GO:0005654 nucleoplasm.
- Reactome ContentService check, 2026-11-28: R-HSA-188371 "Association of Cyclin A:Cdk2 with Cdh1" reports compartment GO:0005654 nucleoplasm.
- Reactome ContentService check, 2026-11-28: R-HSA-3788705 "CDKN1A (p21) prevents phosphorylation of Cdh1 by Cyclin A:Cdk2" reports compartment GO:0005654 nucleoplasm.
- Reactome ContentService check, 2026-11-28: R-HSA-3788708 "CDKN1A (p21) prevents association of Cyclin A:Cdk2 with Cdh1" reports compartment GO:0005654 nucleoplasm.
- Reactome ContentService check, 2026-11-28: R-HSA-3788724 "Cdh1:APC/C ubiquitinates EHMT1 and EHMT2" reports compartment GO:0005654 nucleoplasm.
- Reactome ContentService check, 2026-11-28: R-HSA-3788725 "Cdh1:APC/C complex binds EHMT1:EHMT2" reports compartment GO:0005654 nucleoplasm.
- Reactome ContentService check, 2026-11-28: R-HSA-68712 "The geminin component of geminin:Cdt1 complexes is ubiquitinated, releasing Cdt1" reports compartment GO:0005829 cytosol.
- Reactome ContentService check, 2026-11-28: R-HSA-8852130 "UBA1 conjugates ubiquitin to nuclear E2 enzymes" reports compartment GO:0005654 nucleoplasm.
- Reactome ContentService check, 2026-11-28: R-HSA-9686969 "APC/C:Cdh1 polyubiquitinates SKP2" reports compartment GO:0005654 nucleoplasm.
- Reactome ContentService check, 2026-11-28: R-HSA-9686980 "RB1 recruits APC/C:Cdh1 complex to SKP2" reports compartment GO:0005654 nucleoplasm.
- Reactome ContentService check, 2026-11-28: R-HSA-9687377 "Defective RB1 does not form a complex with SKP2 and FZR1" reports compartment GO:0005829 cytosol.
- Reactome ContentService check, 2026-11-28: R-HSA-141423 "Binding of the MCC complex to the APC/C complex" reports compartment GO:0005829 cytosol.
- Reactome ContentService check, 2026-11-28: R-HSA-174070 "Association of Cdh1 with the APC/C" reports compartment GO:0005829 cytosol.
- Reactome ContentService check, 2026-11-28: R-HSA-174088 "Association of cell cycle proteins with the APC/C:Cdh1 complex" reports compartment GO:0005829 cytosol.
- Reactome ContentService check, 2026-11-28: R-HSA-174104 "Ubiquitination of Cyclin A by APC/C:Cdc20 complex" reports compartment GO:0005829 cytosol.
- Reactome ContentService check, 2026-11-28: R-HSA-174105 "Degradation of multiubiquitinated cell cycle proteins" reports compartment GO:0005829 cytosol.
- Reactome ContentService check, 2026-11-28: R-HSA-174120 "Association of Cyclin B:Cdc2 with Cdc20:APC/C complex" reports compartment GO:0005829 cytosol.
- Reactome ContentService check, 2026-11-28: R-HSA-174121 "Association of Securin with Cdc20:APC/C complex" reports compartment GO:0005829 cytosol.
- Reactome ContentService check, 2026-11-28: R-HSA-174144 "Ubiquitination of Securin by phospho-APC/C:Cdc20 complex" reports compartment GO:0005829 cytosol.
- Reactome ContentService check, 2026-11-28: R-HSA-174157 "Degradation of multiubiquitinated Cyclin B" reports compartment GO:0005829 cytosol.
- Reactome ContentService check, 2026-11-28: R-HSA-174171 "Association of Cyclin A with the APC/C" reports compartment GO:0005829 cytosol.
- Reactome ContentService check, 2026-11-28: R-HSA-174195 "Ubiquitination of cell cycle proteins targeted by the APC/C:Cdh1complex" reports compartment GO:0005829 cytosol.
- Reactome ContentService check, 2026-11-28: R-HSA-174202 "Degradation of multiubiquitinated Securin" reports compartment GO:0005829 cytosol.
- Reactome ContentService check, 2026-11-28: R-HSA-174224 "Dissociation of Cdc20 from APC/C complex" reports compartment GO:0005829 cytosol.
- Reactome ContentService check, 2026-11-28: R-HSA-174227 "Ubiquitination of Cyclin B by phospho-APC/C:Cdc20 complex" reports compartment GO:0005829 cytosol.
- Reactome ContentService check, 2026-11-28: R-HSA-174238 "Activation of APC/C:Cdc20 by dissociation of Cdc20:phospho-APC/C from Cdc20:phospho-APC/C:Mad2:Bub3:BubR1" reports compartment GO:0005829 cytosol.
- Reactome ContentService check, 2026-11-28: R-HSA-174255 "Degradation multiubiquitinated Cyclin A" reports compartment GO:0005829 cytosol.
- Reactome ContentService check, 2026-11-28: R-HSA-179410 "Association of Nek2A with MCC:APC/C" reports compartment GO:0005829 cytosol.
- Reactome ContentService check, 2026-11-28: R-HSA-179417 "Multiubiquitination of Nek2A" reports compartment GO:0005829 cytosol.
- Reactome ContentService check, 2026-11-28: R-HSA-179421 "Degradation of multiubiquitinated Nek2A" reports compartment GO:0005829 cytosol.
- Reactome ContentService check, 2026-11-28: R-HSA-69015 "Cytoplasmic phosphorylated Cdc6 is ubiquitinated by the anaphase-promoting complex" reports compartment GO:0005829 cytosol.
- Reactome ContentService check, 2026-11-28: R-HSA-8852129 "UBA1 conjugates ubiquitin to cytosolic E2 enzymes" reports compartment GO:0005829 cytosol.
