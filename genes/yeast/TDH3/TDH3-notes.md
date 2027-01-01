# TDH3 notes (P00359)

Shared GAPDH family evidence (TDH1/TDH2/TDH3 are paralogous NAD+-dependent phosphorylating GAPDHs, EC 1.2.1.12):
- Activity partition among paralogs [source: PMID:3905788 "The contribution of the TDH1, TDH2, and TDH3 gene products to the total glyceraldehyde-3-phosphate dehydrogenase activity in wild type cells is 10-15, 25-30, and 50-60%, respectively"]; all three active [source: PMID:3905788 "These data confirm that the three yeast glyceraldehyde-3-phosphate dehydrogenase genes encode catalytically active enzyme"].
- Same relative expression on glucose and ethanol (supports gluconeogenic as well as glycolytic role) [source: PMID:3905788 "The relative proportions of expression of each gene is the same in cells grown in the presence of glucose or ethanol as carbon source"].
- Tdh2/Tdh3 homotetramers; Tdh3 lower Vmax [source: PMID:3905788 "The apparent Vmax for the homotetramer encoded by TDH3 is 2-3-fold lower than the homotetramer encoded by TDH2"].
- Cell wall + cytosol [source: PMID:11158358 "Tdh2 and Tdh3 polypeptides are present in the cell wall, as well as in the cytosol, of exponentially growing cells"]; [source: PMID:11158358 "Tdh1 is only detected in stationary-phase cells, again in both cytosol and cell wall extracts"].
- Side activity: NAD(P)H hydratase [source: file:yeast/TDH3/TDH3-uniprot.txt "FUNCTION: As a side activity, catalyzes the hydration of the"]; NADP binding IEA from IPR006424 judged over-annotation for an NAD-specific GAPDH.
- Peripheral mitochondrial pool [source: PMID:16962558 "all glycolytic enzymes are associated with mitochondria in yeast"]; minor lipid-particle co-fractionation [source: PMID:10515935 "glyceraldehyde-3-phosphate dehydrogenase (GAPDH) and Yju3p (the amount of Yju3p was greater than GAPDH)"].
- Melatonin affinity pull-down hit [source: PMID:31708896 "glyceraldehyde-3-phosphate dehydrogenase (Tdh1p, Tdh2p, Tdh3p; band f)"]; weak affinity-capture evidence marked over-annotated.
- NO/S-nitrosation and apoptosis (TDH2/TDH3 IMP) [source: PMID:17726063 "NO signalling and GAPDH S-nitrosation are linked with H2O2-induced apoptotic cell death"] (abstract only; kept non-core).

TDH3-specific (moonlighting, all kept non-core):
- RNA binding: crystal structure + RNA specificity [source: PMID:25288528 "identify its RNA-binding specificity"]; RIP-chip [source: PMID:18959479 "associated with 38 and 155 RNAs, respectively, at 1% FDR"]; FAS1 mRNA [source: PMID:37792491 "Our results highlight the role of a key glycolytic enzyme (Tdh3p) through its moonlighting RNA-binding properties in the expression of another enzyme (Fas1p) involved in fatty acid biosynthesis."].
- Heme buffering/allocation, TDH3-specific among paralogs [source: PMID:27247412 "Deletion of TDH3 homologs TDH1 and TDH2 does not affect LH pools"]; [source: PMID:27247412 "GAPDH is involved in buffering cytosolic heme and regulates the activity of Hap1p"]; conserved His needed for heme binding [source: PMID:30012884 "We identified a conserved histidine in GAPDH that is needed for its robust heme binding both in vitro and in mammalian cells."].
- Mitochondrion in UniProt from proteomics [source: file:yeast/TDH3/TDH3-uniprot.txt "Mitochondrion {ECO:0000269|PubMed:16823961}."].

Decisions: as TDH1 (but mitochondrion IEA kept non-core, matching UniProt), plus KEEP_AS_NON_CORE RNA/mRNA binding, heme binding, heme transport, nucleus, apoptotic process, ROS metabolic process.

## QA pass (2026-11-19)

- Glucose metabolic process is TOO_GENERAL in the review (entailed by the accepted glycolysis/gluconeogenesis rows).
- ROS metabolic process (IMP, PMID:17726063) changed KEEP_AS_NON_CORE -> MARK_AS_OVER_ANNOTATED, as for TDH2: indirect consequence of redox perturbation, not a ROS-metabolising activity. Not removed (abstract only).
- Description: S-nitrosation is stated for yeast GAPDH generally, since PMID:17726063 does not resolve the isoform in its abstract.
- Added the SGD description (deep-research-sgd) and PMID:24292082 as references, with the antimicrobial-peptide sentence in the description, matching TDH1. The SGD "AU-rich" wording rests on a GAPDH-family statement [source: PMID:25288528 "GAPDH has long been known as a 3' AU-rich element-binding protein"]; RNA binding (GO:0003723) kept at that level since the abstract does not give Tdh3's specificity.
- Heme transport (GO:0015886) kept: its definition covers movement "within a cell", which fits heme allocation to Hap1.
- Extended the truncated UniProt CC:FUNCTION quotes. Status set to COMPLETE.
