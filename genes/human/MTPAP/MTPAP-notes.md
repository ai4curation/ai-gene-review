# Human MTPAP (PAPD1, mtPAP)

## Mitochondrial mRNA polyadenylation

Loss of MTPAP shortens the tails of specific human mitochondrial mRNAs. [source: PMID:15547249 "Inhibition of expression of the enzyme by RNA interference results in significant shortening of the poly(A) tails of the mitochondrial ND3, COX III and ATP 6/8 transcripts, suggesting that the investigated protein represents a bona fide mitochondrial poly(A) polymerase."]

The biochemical substrate and the role of LRPPRC were separately tested with recombinant polymerase. [source: PMID:22661577 "Either COX2 or COX3 mRNA transcript was oligoadenylated with the recombinant MTPAP in the presence of [α-32P] ATP (Figure 5B)."] [source: PMID:22661577 "Polyadenylation of these mRNAs was stimulated in a dose-dependent manner after the addition of recombinant LRPPRC (Figure 5B), indicating that LRPPRC directly promoted MTPAP-mediated polyadenylation of mRNAs in vitro."]

RNA interference in HeLa cells and overexpression of wild-type protein in the familial fibroblast study independently link polymerase function to tail length in human cells. [source: PMID:15769737 "Partial inactivation of hmtPAP by RNA interference using small interfering RNA in HeLa cells resulted in shortened poly(A) tails and decreased steady state levels of some mt mRNAs as well as their translational products."] [source: PMID:25008111 "Decreases in transcript polyadenylation and in respiratory chain complexes were effectively rescued by overexpression of wild-type mtPAP."]

Polyadenylation can complete mitochondrial stop codons; its consequences for stability depend on the transcript. [source: PMID:15769737 "The polyadenylation of mt mRNAs is known to be a key process needed to create UAA stop codons that are not encoded in mtDNA."] [source: PMID:25008111 "Interestingly, this had differential effects on transcript stability that were dependent on the particular species of transcript."]

## Homodimer, nucleotides and location

Divalent metal supports nucleotide transfer by the recombinant human catalytic construct. A mutant that remains a stable monomer lost polymerase activity. [source: PMID:21292163 "Wild-type PAPD1 (residues 44–538) showed robust PAP activity in the presence of Mg2+ and especially Mn2+ cations (Fig. 6B)."] [source: PMID:21292163 "Surprisingly, the sextuple mutant, H259A/K260A/I261A/H294A/F295A/P297A, which forms a stable monomer in solution, also failed to show any PAP activity (Fig. 6B), indicating that dimerization is essential for PAPD1 function."]

UTP is an alternative substrate in vitro. The observed kinetic preference was for ATP. [source: PMID:21292163 "Overall, the kinetic analysis suggests that the activity towards ATP is nine-fold higher than UTP (based on Vmax/Km values) in this in vitro assay."]

Figure 3A tests endogenous MTPAP in HeLa cells with a tagged granule marker. [source: PMID:25008111 "HeLa cells expressing an HA-tagged version of GRSF1 isoform 1 (GRSF1) were immunolabelled with anti-HA and anti-mtPAP (endogenous) antibodies and then analysed by confocal microscopy."] [source: PMID:25008111 "As shown in Figure 3A, both antibodies revealed discrete co-localizing foci within the mitochondrial network, demonstrating that mtPAP is indeed present in MRGs."]

Independently, the human MitoCarta3.0 inventory places Q9NVV4 in the matrix and records APEX_matrix evidence. MitoCoP lists it in group 10912. HPA058232 stains mitochondria in Rh30 and U2OS cells and stains vesicles and nucleoplasm in A-431. The gene-level HPA reliability score is Supported. A single antibody in different cell lines does not establish additional physiological locations. [MitoCarta row](MTPAP-bioinformatics/mitocarta.tsv) · [MitoCoP rows](MTPAP-bioinformatics/mitocop.tsv) · [HPA entries](MTPAP-bioinformatics/sources.tsv)

UniProt lists two splice isoforms. In Q9NVV4-2 the region replacing residues 1–52 of the displayed sequence overlaps the predicted mitochondrial transit peptide (residues 1–37). The reviewed evidence does not establish an isoform-specific location or substrate. [UniProt alternative products and features](MTPAP-uniprot.txt)

## Discriminator repair in mitochondrial tRNA-Tyr

Human mitochondrial tRNA-Tyr and tRNA-Cys overlap. MTPAP supplies the missing discriminator A in a tRNA-Tyr precursor before CCA addition. [source: PMID:26354863 "In many metazoan mitochondrial genomes some tRNA genes overlap with downstream genes; in the case of human mitochondria the genes for tRNA(Tyr) and tRNA(Cys) overlap by one nucleotide."] [source: PMID:26354863 "In vitro, a tRNA(Tyr) lacking the discriminator is a substrate for mtPAP."] [source: PMID:26354863 "Complete repair could be reconstituted in vitro with three enzymes: mtPAP frequently added more than one A to the 3' end of the truncated tRNA, and either the mitochondrial deadenylase PDE12 or the endonuclease RNase Z trimmed the oligo(A) tail to a single A before CCA addition."]

The recombinant protein used in the repair study is human Q9NVV4, and the cell experiments test maturation with altered MTPAP levels. [source: PMID:26354863 "The coding sequence of mtPAP (UniProt accession number Q9NVV4) was amplified from HeLa cell cDNA and cloned into pcDNA5/FRT (Invitrogen) for expression as a fusion protein with C-terminal His8 and FLAG tags."] [source: PMID:26354863 "In vivo, an altered mtPAP protein level affected tRNA(Tyr) maturation, as shown by sequencing the 3' ends of mitochondrial tRNAs."]

Human QuickGO annotations for mitochondrial tRNA 3′-end processing (GO:1990180, with is_a and part_of descendants) include ELAC2 (three) and TRNT1 (three). MTPAP and PDE12 had no entries. In the reconstitution MTPAP adds the discriminator, and other enzymes remove surplus A or add CCA. The mitochondrial mRNA-tail annotation addresses a separate substrate.

## Scope of other annotations

The fly ortholog independently supports the SF133 bilaterian assignment for mitochondrial mRNA adenylation. Its tRNA-Cys phenotype does not establish the specific human discriminator repair in the fly. [source: PMID:27176048 "We studied knockdown and knockout models of the mitochondrial poly(A) polymerase (MTPAP) in Drosophila melanogaster and demonstrate that polyadenylation of mitochondrial mRNAs is exclusively performed by MTPAP."] [source: PMID:27176048 "Additionally, loss of MTPAP leads to reduced steady-state levels and disturbed maturation of tRNACys, indicating that polyadenylation in mitochondria might be important for the stability and maturation of specific tRNAs."]

The 2008 study establishes uridylation during regulated histone mRNA decay. The current UniProt entry assigns a role in that pathway to MTPAP, but an independent retest of PAPD1 depletion did not reproduce the effect. [source: PMID:18172165 "We report that the initial step in histone mRNA degradation is the addition of uridines to the 3' end of the histone mRNA, both after inhibition of DNA replication and at the end of S phase."] [source: PMID:21051505 "Knockdown of ZCCHC11 selectively blocked histone mRNA degradation following inhibition of DNA replication, whereas knockdown of PAPD1 or PAPD5, previously proposed as candidate histone mRNA U-transferases, had no such effect."]

RBPbase assigns Q9NVV4’s gene to both the HeLa and HEK293 mRNA capture datasets. The assays identify the selected RNA class but leave the individual transcript and contact site unresolved. [Study records](MTPAP-bioinformatics/rbpbase.tsv)

The HeLa experiment targeted the human mRNA interactome. [source: PMID:22658674 "Employing two complementary protocols for covalent UV crosslinking of RBPs to RNA, we describe a systematic, unbiased, and comprehensive approach, termed ... interactome capture, ... to define the mRNA interactome of proliferating human HeLa cells."]

The second survey enriched polyadenylated RNA using oligo(dT). [source: PMID:22681889 "We developed a photoreactive nucleotide-enhanced UV crosslinking and oligo(dT) purification approach to identify the mRNA-bound proteome using quantitative proteomics and to display the protein occupancy on mRNA transcripts by next-generation sequencing."]

The reviewed UniProt record lists associations with CALCOCO2, human TBK1 and mouse Azi2. These partner assignments alone do not define a separate molecular function of the mitochondrial polymerase. [UniProt interactions](MTPAP-uniprot.txt)
