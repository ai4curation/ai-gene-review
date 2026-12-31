# UBE2A manual deep-research notes

The remote deep-research providers were unavailable, so these notes record the primary-paper synthesis used for the UBE2A review.

## Literature synthesis

- UBE2A/RAD6A is one of the two human RAD6 paralogs. The original cloning paper showed that both HHR6A and HHR6B complement the DNA repair and mutagenesis defects of yeast rad6 mutants: [source: PMID:1717990 "Genetic complementation experiments reveal that HHR6A as well as HHR6B can carry out the DNA repair and mutagenesis functions of RAD6 in S. cerevisiae rad6 delta mutants."].
- Human RAD18 binds both RAD6 paralogs and forms stable complexes with them, connecting UBE2A to RAD18-dependent lesion-bypass DNA damage tolerance: [source: PMID:10908344 "Human RAD18 protein (hRAD18) was found to interact with HHR6A and HHR6B."].
- UBE2A/RAD6A can act with the human RNF20:RNF40 HULC complex for transcription-coupled histone H2B Lys120 ubiquitylation in the nucleoplasm and on chromatin: [source: PMID:19410543 "RAD6 is the cognate E2 of the BRE1 complex and solely responsible for H2B ubiquitylation at lysine 120 in human cells"].
- WAC binds the RNF20:RNF40/RAD6 module and stimulates transcription-coupled H2B ubiquitination, making WAC an accessory HULC factor rather than a separate core function for UBE2A: [source: PMID:21329877 "the coiled-coil motif of WAC interacts with the coiled-coil motif of RNF20/40, which could be the molecular basis for an oligomer formation that provides docking sites for RAD6A/B"].
- CDK phosphorylation of hHR6A increases its in vitro ubiquitin-conjugating activity and peaks at G2/M, but that paper shows cell-cycle regulation of UBE2A activity rather than UBE2A itself executing the G2/M transition: [source: PMID:11953320 "hHR6A is phosphorylated in vitro by CDK-1 and -2 on Ser120"].
- UBE2A can support Parkin-dependent mitophagy in a neuronal-disease context: [source: PMID:23685073 "RAD6A acts as an E2 ubiquitin-conjugating enzyme that, in combination with an E3 ubiquitin ligase such as Parkin, ubiquitinates mitochondrial proteins to facilitate the clearance of dysfunctional mitochondria in cells."].
- UBR4 recruits UBE2A/UBE2B as cognate E2 enzymes through a distinct C-terminal hemiRING-UZI E3 module: [source: PMID:38182926 "HA-UBR4 underwent robust autoubiquitination activity, but only when partnered with UBE2A, or its paralogue, UBE2B"].
- KCMF1 can link the RAD6 E2 pair to UBR4 and lysosomal degradation, but the existing KCMF1 binding rows remain bare protein-binding assertions and do not justify a separate molecular-function term for UBE2A: "KCMF1 (potassium channel modulatory factor 1) Links RAD6 to UBR4 (ubiquitin N-recognin domain-containing E3 ligase 4) and lysosome-mediated degradation." (PMID:25582440).
- The same KCMF1 work places RAD6 at late endosomes and lysosomes in the KCMF1/UBR4 context: [source: PMID:25582440 "KCMF1 and RAD6 colocalize at late endosomes and lysosomes"].

## Reactome compartment checks

- Reactome ContentService check, 2026-11-28: R-HSA-8852130 "UBA1 conjugates ubiquitin to nuclear E2 enzymes" reports compartment GO:0005654 nucleoplasm.
- Reactome ContentService check, 2026-11-28: R-HSA-8942099 "RNF20:RNF40 binds PAF complex, Ubiquitin:UBE2A,B (Ubiquitin:RAD6), WAC and Histone H2B" reports compartment GO:0005654 nucleoplasm.
- Reactome ContentService check, 2026-11-28: R-HSA-8942101 "RNF20:RNF40 monoubiquitinates Histone H2B" reports compartment GO:0005654 nucleoplasm.
- Reactome ContentService check, 2026-11-28: R-HSA-983140 "Transfer of Ub from E2 to substrate and release of E2" reports compartment GO:0005829 cytosol.
- Reactome ContentService check, 2026-11-28: R-HSA-983152 "Transfer of ubiquitin from E1 to E2" reports compartment GO:0005829 cytosol.
- Reactome ContentService check, 2026-11-28: R-HSA-983156 "Polyubiquitination of substrate" reports compartment GO:0005829 cytosol.
- Reactome ContentService check, 2026-11-28: R-HSA-983157 "Interaction of E3 with substrate and E2-Ub complex" reports compartment GO:0005829 cytosol.
- Reactome ContentService check, 2026-11-28: R-HSA-983168 "Antigen processing: Ubiquitination & Proteasome degradation" reports compartment GO:0005829 cytosol.
