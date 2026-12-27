---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATM
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q13315
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 36
citation_count: 36
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATM (human)

## Current model (mechanistic narrative)

ATM is a PI3K-like serine/threonine protein kinase that serves as the apical sensor and signal transducer of DNA double-strand breaks (DSBs) and related genome-destabilizing stresses, coordinating cell-cycle checkpoints, DSB repair, apoptosis, and telomere maintenance [PMID:12556884, PMID:16327781, PMID:8553072]. In resting cells ATM is held catalytically inactive as a head-to-head homodimer in which FAT- and kinase-domain inter-subunit contacts, together with the N-terminal helical solenoid and the PIKK regulatory insert, sterically occlude substrate access [PMID:27229179, PMID:27097373, PMID:31740029]; DNA damage triggers intermolecular autophosphorylation at Ser1981 and dimer dissociation into active monomers [PMID:12556884]. Activation at breaks is driven by the MRE11-RAD50-NBS1/XRS2 (MRN/MRX) complex, which recruits ATM to DNA ends through the Xrs2/NBS1 C-terminus and requires an ATP-bound, closed Rad50 conformation and long nucleosome-free DNA rather than the break terminus itself [PMID:12923051, PMID:31073030, PMID:30698745, PMID:21402778]; oxidative stress independently activates ATM through a distinct disulfide-crosslinked dimer dependent on a critical cysteine, bypassing MRN [PMID:20966255]. Once active, ATM phosphorylates a broad substrate network—CHK2/Rad53, p53, RASSF1A, NCOA4, ATP6V1A, GIT2, and the telomere protein Ccq1—to enact checkpoint signaling, an ATM→p53→Bax apoptotic cascade in neural cells, ferritinophagy/ferroptosis, lysosomal transport, and telomerase recruitment [PMID:8553072, PMID:36752571, PMID:22302936, PMID:19962312, PMID:32757690, PMID:25605334, PMID:11303911]. Cofactor competition between NBS1 and ATMIN partitions ATM output toward DSB-induced versus chromatin-stress pathways [PMID:23219553], while chromatin modifiers KAT5/Tip60 acetylation, UFL1-dependent histone H4 ufmylation, and RNF8/Chfr ubiquitin ligases tune activation efficiency [PMID:30886146, PMID:21706008, PMID:26420831]. Beyond the DNA-damage response, ATM also acts in mitosis within a non-DDR complex with Tankyrase1, NuMA1, and BRCA1 to support bipolar spindle structure via NuMA1 PARylation [PMID:24553124].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140096 catalytic activity, acting on a protein, GO:0140657 ATP-dependent activity, GO:0140299 molecular sensor activity, GO:0098772 molecular function regulator activity
- **localization:** GO:0005634 nucleus, GO:0005764 lysosome, GO:0000228 nuclear chromosome
- **pathway (Reactome):** R-HSA-73894 DNA Repair, R-HSA-1640170 Cell Cycle, R-HSA-5357801 Programmed Cell Death, R-HSA-8953897 Cellular responses to stimuli, R-HSA-1474165 Reproduction, R-HSA-4839726 Chromatin organization
- **partners:** NBS1, ATMIN, MRE11, RAD50, FOXO3A, KAT5, UFL1, BRCA1
- **complexes:** MRN/MRX complex (associated activator), ATM-Tankyrase1-NuMA1-BRCA1 mitotic complex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2003 | High | ATM is held inactive in unirradiated cells as a dimer or higher-order multimer, with the kinase domain bound to a region surrounding serine 1981 in the FAT domain. DNA damage induces rapid intermolecular autophosphorylation of serine 1981, causing dimer dissociation and initiating ATM kinase activity. ATM activation does not require direct binding to DNA strand breaks but may result from changes in chromatin structure. | PMID:12556884 | Nature |
| 2010 | High | ATM can be directly activated by oxidative stress in the absence of DNA double-strand breaks and the MRN complex. Oxidized ATM forms a disulfide-cross-linked dimer distinct from the inactive dimer seen in unirradiated cells. Mutation of a critical cysteine residue involved in disulfide bond formation specifically blocked activation through the oxidation pathway. | PMID:20966255 | Science |
| 2005 | High | ATM and the nuclease activity of Mre11 are required for processing DNA double-strand breaks to generate RPA-coated ssDNA needed for ATR recruitment and subsequent Chk1 phosphorylation. ATM-dependent ATR activation in response to DSBs is restricted to S and G2 cell cycle phases and requires CDK kinase activity. | PMID:16327781 | Nature Cell Biology |
| 1996 | High | In S. cerevisiae, the ATM homolog TEL1 and the ATR homolog MEC1 have overlapping functions in response to DNA damage and replication blocks. Both MEC1 and TEL1 control phosphorylation of Rad53p (the RAD53/SAD1 checkpoint kinase) in response to DNA damage, placing RAD53 as a signal transducer downstream of these two kinases. | PMID:8553072 | Science |
| 2001 | High | In S. cerevisiae, Tel1 (ATM homolog) and the Mre11 complex define a DNA damage checkpoint pathway. The Tel1-Mre11 complex pathway activates Rad53 and its interaction with Rad9 in mitotic cells, while in meiosis it acts via Rad9 and Mek1. Activation depends on the Mre11 complex as a damage sensor and on unprocessed DSBs. | PMID:11430828 | Molecular Cell |
| 1999 | High | ATM kinase activity is directly inhibited by caffeine in vitro, and caffeine inhibits radiation-induced activation of Cds1/Chk2 in vivo. This provides a molecular explanation for caffeine's ability to override DNA-damage checkpoint responses. | PMID:10531013 | Current Biology |
| 2003 | High | In budding yeast, Tel1 (ATM homolog) associates with DNA double-strand breaks through a mechanism dependent on the C terminus of Xrs2 (Nbs1 homolog). This association is required for activation of DNA damage responses including cell survival and Rad53 phosphorylation. | PMID:12923051 | Genes & Development |
| 1999 | High | ATM is specifically cleaved and inactivated during apoptosis in a caspase-dependent manner. ATM is an efficient substrate for caspase-3 but not caspase-6 in vitro. Apoptotic cleavage of ATM abrogates its protein kinase activity against p53 but has no apparent effect on DNA binding properties of ATM. | PMID:10454555 | Molecular and Cellular Biology |
| 2008 | Medium | FOXO3a interacts with ATM to promote phosphorylation of ATM at Ser1981 and downstream mediator nuclear foci formation in response to DNA damage. The C-terminal domain of FOXO3a binds to the FAT domain of ATM. Silencing FOXO3a abrogates ATM-pS1981 and phospho-H2AX foci after DNA damage; increasing FOXO3a promotes ATM-regulated signaling and DNA repair. | PMID:18344987 | Nature Cell Biology |
| 2019 | Medium | ATM phosphorylates NCOA4, facilitating NCOA4-ferritin interaction and sustaining ferritinophagy (selective autophagic degradation of ferritin). This phosphorylation by ATM dominates intracellular labile free iron availability and is required for ferroptosis execution. ATM ablation-induced ferroptotic resistance is largely independent of TRP53. | PMID:36752571 | Autophagy |
| 2019 | Medium | UFL1 (ufmylation E3 ligase) is recruited to DSBs by the MRE11/RAD50/NBS1 complex and monoufmylates histone H4 following DNA damage. Monoufmylated histone H4 promotes Suv39h1 and Tip60 recruitment to enable ATM activation. ATM phosphorylates UFL1 at serine 462, enhancing UFL1 E3 ligase activity and forming a positive feedback loop for ATM activation. | PMID:30886146 | Nature Communications |
| 2019 | Medium | MRE11 is UFMylated on K282, and this modification is required for MRN complex formation under unperturbed conditions and for DSB-induced optimal ATM activation. A cancer-associated mutation MRE11(G285C) phenocopies the UFMylation-defective mutant MRE11(K282R), impairing ATM activation. | PMID:30783677 | Nucleic Acids Research |
| 2011 | Medium | RNF8 and Chfr E3 ubiquitin ligases synergistically regulate histone ubiquitination to control histone H4 Lys16 acetylation through MRG15-dependent acetyltransferase complexes, thereby controlling chromatin relaxation and ATM activation following DNA damage. Loss of both RNF8 and Chfr suppresses DNA damage-induced ATM kinase activation. | PMID:21706008 | Nature Structural & Molecular Biology |
| 2016 | High | Cryo-EM structure of intact homodimeric ATM/Tel1 from S. pombe reveals that two monomers contact head-to-head through FAT and kinase domains. The N-terminal helical solenoid tightly packs against FAT and kinase domains. The dimer interface and consecutive HEAT repeats inhibit binding of kinase substrates and regulators by steric hindrance. | PMID:27229179 | Nature Communications |
| 2016 | Medium | Single-particle electron microscopy of human dimeric ATM reveals that in the dimeric resting state, the active sites are buried, restricting substrate access. The N-terminal and C-terminal regions of ATM were localized by fitting of mTOR crystal structure into the EM map. | PMID:27097373 | Cell Cycle |
| 2019 | High | Cryo-EM structure of nucleotide-bound Tel1 (ATM ortholog) reveals that catalytic residues are in a productive conformation for catalysis, but the PIKK regulatory domain insert restricts peptide substrate access and the N-lobe is in an open conformation, explaining the requirement for Tel1 activation. Structural comparisons suggest a conserved allosteric activation mechanism among PIKKs. | PMID:31740029 | Structure |
| 2009 | High | In S. cerevisiae, telomeric proteins Rif1 and Rif2 attenuate Tel1 recruitment to DNA ends through distinct mechanisms. Rif2 competes with Tel1 for binding to the C terminus of Xrs2, thereby preventing Tel1 localization to DNA ends. Once Tel1 is delocalized, MRX does not associate efficiently with Rap1-covered DNA ends. | PMID:19217405 | Molecular Cell |
| 2008 | Medium | S. cerevisiae Tel2 interacts with Tel1 and is specifically required for Tel1 localization to a DNA break and its activation of downstream targets, even when Tel1 protein levels are high. Computational analysis revealed structural homology between Tel2 and Ddc2 (ATRIP), suggesting a common structural principle for partners of PI3K-like kinases. | PMID:18334620 | Genes & Development |
| 2012 | High | Tel1 (ATM ortholog) and Rad3 (ATR ortholog) in fission yeast phosphorylate the telomere protein Ccq1 at Thr93. This phosphorylation is required for telomerase recruitment to telomeres; a ccq1-T93A mutant fails to recruit telomerase and shows gradual telomere shortening. | PMID:22302936 | Genes & Development |
| 2015 | High | Tel1 (ATM) in S. cerevisiae mediates distance-dependent DSB interference in cis during meiosis, in which the occurrence of a DSB suppresses adjacent DSB formation. Loss of Tel1 causes DSBs to cluster within discrete zones, and Tel1 kinase activity is required for this suppression. | PMID:25539084 | Nature |
| 2009 | Medium | ATM phosphorylates RASSF1A on Ser131 in response to DNA damage, leading to activation of MST2 and LATS1 kinases and stabilization of p73. Polymorphism S131F in RASSF1A (at the ATM phosphorylation site) confers resistance to DNA-damaging agents. | PMID:19962312 | Current Biology |
| 2012 | High | NBS1 and ATMIN compete for ATM binding, controlling ATM signaling pathway choice. ATMIN is required for ATM signaling induced by chromatin stress but not DSBs (where NBS1 is required). Loss of one cofactor increases flux through the alternative pathway; NBS1/ATMIN double deficiency causes complete abrogation of ATM signaling. | PMID:23219553 | Cell Reports |
| 2019 | High | Tel1 (ATM ortholog) activation requires Rad50 ATPase activity and long nucleosome-free DNA, but does not require DNA double-strand termini. Either Mre11 or Xrs2, but not both, is required in addition to DNA and Rad50. All three MRX subunits show physical association with Tel1. | PMID:31073030 | Journal of Biological Chemistry |
| 2019 | High | The ATP-bound conformation of the Mre11-Rad50 (MR) complex is essential for Tel1/ATM activation. Separation-of-function alleles mre11-S499P and rad50-A78T specifically impair Tel1 activation by reducing Tel1-MRX interaction without impairing DSB repair. Molecular dynamics simulations show MR bound to ATP adopts a tightly closed conformation critical for Tel1 activation. | PMID:30698745 | Nucleic Acids Research |
| 2011 | Medium | In S. cerevisiae, Tel1 promotes MRX retention at DSBs, which is important for end-tethering and DSB repair by both homologous recombination and NHEJ. Rif2, recruited to DSBs, counteracts Tel1's role in MRX accumulation and enhances ATP hydrolysis by MRX, attenuating MRX end-tethering function. | PMID:26901759 | PLoS Biology |
| 2011 | Medium | Tel1 (ATM) promotes nucleolytic processing (resection) of telomeres by promoting MRX activity. The hyperactive Tel1-hy909 variant shows increased association at DSBs with telomeric repeats and increases persistence of MRX and Est1 at DSBs adjacent to telomeric repeats, accounting for increased telomere resection and elongation. Rif2 cannot inhibit processing at Tel1-hy909 telomeres. | PMID:22354991 | Molecular and Cellular Biology |
| 2013 | Medium | In S. cerevisiae, Mec1 (ATR ortholog) regulates resection of DSB ends, and loss of Mec1 accelerates resection by reducing Rad9 loading at DSBs. Extensive resection caused by Mec1 loss leads to prolonged MRX presence at DSBs and unscheduled Tel1 (ATM) activation, which in turn impairs checkpoint switch-off. | PMID:24357557 | EMBO Journal |
| 2011 | High | In S. cerevisiae, Tel1 activation is enhanced by protein-bound DNA ends via the MRX complex. In vivo, Tel1 activation is increased in sae2Δ or mre11-3 mutants (defective in removing topoisomerase I from DNA) after camptothecin treatment. In vitro, tethering Fab fragments to DNA ends inhibits MRX-mediated end processing but enhances Tel1 activation. | PMID:21402778 | Molecular and Cellular Biology |
| 2015 | Medium | ATM forms a complex with Tankyrase 1 (TNKS1, a PAR polymerase), NuMA1, and BRCA1 during mitosis, independently of DNA damage. This complex is required for efficient poly(ADP-ribosyl)ation of NuMA1. A NuMA1 mutant non-phosphorylatable at ATM-dependent phosphorylation sites is poorly PARylated and induces loss of spindle bipolarity. | PMID:24553124 | Cell Cycle |
| 2015 | Medium | ATM promotes HER2 protein stability by promoting a complex of HER2 with the chaperone HSP90, preventing HER2 ubiquitination and degradation. ATM sustains AKT activation downstream of HER2. | PMID:25881002 | Nature Communications |
| 2020 | Medium | ATM is found associated with lysosomes and physically interacts with the retrograde transport motor protein dynein. ATM kinase phosphorylates ATP6V1A (lysosomal proton pump). ATM loss causes enhanced retrograde lysosomal transport with perinuclear accumulation, impaired SLC2A4/GLUT4 plasma membrane translocation, and reduced glucose uptake. | PMID:32757690 | Autophagy |
| 2015 | Medium | KAT5 (Tip60) acetyltransferase is responsible for acetylation and activation of ATM in response to formaldehyde-induced chromatin damage during S phase. KAT5 and ATM are equally important for triggering the intra-S-phase checkpoint. ATM activation by formaldehyde did not require MRE11. | PMID:26420831 | Nucleic Acids Research |
| 2015 | Medium | Nuclear GIT2 is phosphorylated by ATM kinase following DNA damage. GIT2 is rapidly recruited to DNA double-strand breaks in an H2AX-, ATM-, and MRE11-dependent but MDC1- and RNF8-independent manner. GIT2 forms complexes with multiple DDR-associated factors and promotes DNA repair through stabilization of BRCA1. | PMID:25605334 | Molecular and Cellular Biology |
| 2000 | High | In the developing mouse nervous system, Atm is essential for ionizing radiation-induced apoptosis in select postmitotic neural populations. ATM-dependent apoptosis requires p53, and the proapoptotic effector Bax is required for most (but not all) ATM-dependent apoptosis, defining an ATM→p53→Bax apoptotic cascade in differentiating neural cells. | PMID:11303911 | Apoptosis |
| 2007 | Medium | A FRET-based biosensor using an ATM phosphorylation site and an FHA phosphospecific binding domain measures ATM kinase activity in single living cells. The reporter responds to DSBs and is specific for ATM over ATR or DNA-PK. | PMID:17428747 | DNA Repair |
| 1997 | Medium | ATM co-localizes with RPA along synapsed meiotic chromosomes and at sites where interhomologous DNA interactions occur during meiotic prophase. In Atm-/- spermatocytes, RPA is present along synapsing chromosomes and at SC fragmentation sites, suggesting a functional interaction between ATM and RPA at meiotic recombination sites. | PMID:9398850 | Nature Genetics |

## Citations

- PMID:10454555
- PMID:10531013
- PMID:11303911
- PMID:11430828
- PMID:12556884
- PMID:12923051
- PMID:16327781
- PMID:17428747
- PMID:18334620
- PMID:18344987
- PMID:19217405
- PMID:19962312
- PMID:20966255
- PMID:21402778
- PMID:21706008
- PMID:22302936
- PMID:22354991
- PMID:23219553
- PMID:24357557
- PMID:24553124
- PMID:25539084
- PMID:25605334
- PMID:25881002
- PMID:26420831
- PMID:26901759
- PMID:27097373
- PMID:27229179
- PMID:30698745
- PMID:30783677
- PMID:30886146
- PMID:31073030
- PMID:31740029
- PMID:32757690
- PMID:36752571
- PMID:8553072
- PMID:9398850
