# UBE2B manual deep-research notes

The remote deep-research providers were unavailable, so these notes record the primary-paper synthesis used for the UBE2B review.

## Literature synthesis

- UBE2B/RAD6B is the autosomal human RAD6 paralog; like UBE2A, it complements the DNA repair and mutagenesis defects of yeast rad6 mutants: [source: PMID:1717990 "Genetic complementation experiments reveal that HHR6A as well as HHR6B can carry out the DNA repair and mutagenesis functions of RAD6 in S. cerevisiae rad6 delta mutants."].
- Human RAD18 binds UBE2B/RAD6B to recruit the complex to stalled replication forks and to monoubiquitinate PCNA during post-replication repair: [source: PMID:18363965 "human RAD18 complexed with RAD6B protein preferentially binds to forked and single-stranded DNA (ssDNA) structures, which are known to be localized at stalled replication forks."].
- RAD18 redirects Rad6B away from free chain formation toward PCNA monoubiquitination: [source: PMID:21422291 "The E2/E3 complex Rad6/Rad18 exclusively monoubiquitinates the proliferating cell nuclear antigen (PCNA) to signal for ... error prone ... DNA damage tolerance"].
- RAD6B participates in the same RNF20:RNF40/WAC HULC histone-H2B ubiquitination module as RAD6A: [source: PMID:19410543 "RAD6 is the cognate E2 of the BRE1 complex and solely responsible for H2B ubiquitylation at lysine 120 in human cells"].
- Human cells with excess RAD6B are more resistant to adriamycin and cisplatin, while antisense RAD6B makes them hypersensitive and post-replication-repair-compromised: [source: PMID:14981545 "MCF10A cells stably transfected with antisense RAD6B display hypersensitivity to these damage-inducing drugs."].
- In breast-cancer cells, RAD6B can mediate beta-catenin K63-linked polyubiquitination and stabilization, so the Wnt/beta-catenin annotations are plausible but peripheral to the conserved RAD6 E2 role: [source: PMID:18339854 "In vitro ubiquitination assays confirmed that Rad6B mediates beta-catenin polyubiquitination, and ubiquitin chain extensions involve lysine 63 residues that are insensitive to 26S proteasome."].
- UBR2 interacts with HR6B and histone H2A in meiotic chromatin and promotes HR6B-to-H2A ubiquitin transfer, consistent with a non-core role in spermatogenesis and meiotic chromatin silencing: [source: PMID:20080676 "UBR2 interacts with the ubiquitin conjugating enzyme HR6B and its substrate H2A and promotes the HR6B-H2A interaction and the HR6B-to-H2A transfer of ubiquitin."].
- A direct human UBE2B infertility paper is genetic and does not assay the protein biochemically, so it is weaker support than the mouse and UBR2 mechanistic literature: [source: PMID:18497339 "Sequence analyses of the UBE2B gene in 530 infertile ... and 300 fertile control men revealed the presence of 5 substitution single-nucleotide polymorphisms"].

## Reactome compartment checks

- Reactome ContentService check, 2026-11-28: R-HSA-5652005 "RAD18:UBE2B or RBX1:CUL4:DDB1:DTL ubiquitin ligase complex binds PCNA:POLD,POLE:RPA:RFC associated with damaged dsDNA" reports compartment GO:0005654 nucleoplasm.
- Reactome ContentService check, 2026-11-28: R-HSA-5652009 "RAD18:UBE2B or RBX1:CUL4:DDB1:DTL monoubiquitinates PCNA" reports compartment GO:0005654 nucleoplasm.
- Reactome ContentService check, 2026-11-28: R-HSA-8852130 "UBA1 conjugates ubiquitin to nuclear E2 enzymes" reports compartment GO:0005654 nucleoplasm.
- Reactome ContentService check, 2026-11-28: R-HSA-8942099 "RNF20:RNF40 binds PAF complex, Ubiquitin:UBE2A,B (Ubiquitin:RAD6), WAC and Histone H2B" reports compartment GO:0005654 nucleoplasm.
- Reactome ContentService check, 2026-11-28: R-HSA-8942101 "RNF20:RNF40 monoubiquitinates Histone H2B" reports compartment GO:0005654 nucleoplasm.
- Reactome ContentService check, 2026-11-28: R-HSA-8943003 "SHPRH polyubiquitinates monoubiquitinated PCNA" reports compartment GO:0005654 nucleoplasm.
- Reactome ContentService check, 2026-11-28: R-HSA-8943007 "SHPRH binds monoUb-K164-PCNA, RAD6:RAD18, UBE2V2:Ub:UBE2N" reports compartment GO:0005654 nucleoplasm.
- Reactome ContentService check, 2026-11-28: R-HSA-8943040 "HLTF polyubiquitinates monoubiquitinated PCNA" reports compartment GO:0005654 nucleoplasm.
- Reactome ContentService check, 2026-11-28: R-HSA-8943041 "HLTF binds monoUb-K164-PCNA, RAD6:RAD18, UBE2V2:Ub:UBE2N" reports compartment GO:0005654 nucleoplasm.
