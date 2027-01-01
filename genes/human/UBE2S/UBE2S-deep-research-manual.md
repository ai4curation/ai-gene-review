# UBE2S manual deep-research notes

The remote deep-research providers were unavailable, so these notes record the primary-paper synthesis used for the UBE2S review.

## Literature synthesis

- UBE2S is the APC/C chain-elongating E2 that works after UBE2C/UbcH10 chain initiation: [source: PMID:19820702 "In vitro, UBE2S elongates ubiquitin chains initiated by the E2 enzymes UBCH10 and UBCH5, enhancing the degradation of APC/C substrates by the proteasome."].
- UbcH10/UBE2C and UBE2S form a physiological APC/C E2 module that assembles K11-linked ubiquitin chains on mitotic regulators for degradation: [source: PMID:19822757 "UbcH10 and Ube2S constitute a physiological E2-module for APC/C, the activity of which is required for spindle assembly and cell division."].
- UBE2S is intrinsically K11-specific, and substrate-assisted catalysis by UBE2S and ubiquitin explains that linkage preference: [source: PMID:21376237 "The recognition of the acceptor ubiquitin surface around Lys11, but not around other lysines, generates a catalytically competent active site, which is composed of residues of both Ube2S and ubiquitin."].
- UBE2S can make limited unattached K11-linked chains in vitro: [source: PMID:20622874 "UBE2S generated small amounts of free diubiquitin (Fig. 1a), while UBE2C did not assemble unattached ubiquitin chains"].
- SAG/RBX2-containing cullin-RING ligases can also use UBCH10/UBE2S to ubiquitylate beta-TrCP1 via K11 linkages, supporting a real but non-core pathway outside APC/C: [source: PMID:27910872 "silencing either UBCH10 or UBE2S, but not UBCH5C caused beta-TrCP1 accumulation"].
- Emi1 inhibits APC/C substrate binding and UBE2S-dependent APC/C chain elongation; this paper supports UBE2S binding to the APC cullin subunit ANAPC2 but does not make Emi1 a core UBE2S effector: [source: PMID:23708001 "the carboxy-terminal tail of Emi1 antagonizes chain elongation by Ube2S, by competitively preventing its binding to the APC cullin subunit through electrostatic interaction."].
- The original E2-EPF cloning paper demonstrated that the cloned enzyme forms a ubiquitin thioester with E1, sufficient for the very broad protein-modification row but much less specific than later APC/C work: [source: PMID:1379239 "The keratinocyte ubiquitin carrier protein expressed in bacteria ... exhibited the ability to form a thiol ester linkage with ubiquitin in a ubiquitin activating enzyme (E1)-dependent manner"].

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
- Reactome ContentService check, 2026-11-28: R-HSA-8852127 "UBA6 conjugates ubiquitin to cytosolic E2 enzymes" reports compartment GO:0005829 cytosol.
- Reactome ContentService check, 2026-11-28: R-HSA-8852129 "UBA1 conjugates ubiquitin to cytosolic E2 enzymes" reports compartment GO:0005829 cytosol.
