---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/GBP1
affinage_run_date: 2026-06-10T01:55:21
uniprot_accession: P32455
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 33
citation_count: 33
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for GBP1 (human)

## Current model (mechanistic narrative)

GBP1 is an interferon-inducible large GTPase that functions as a cytosolic immune effector and pattern-recognition receptor against intracellular pathogens [PMID:32581219, PMID:32510692]. Upon escape of Gram-negative bacteria into the cytosol, GBP1 binds LPS directly through high-affinity electrostatic interactions and polymerizes—uniquely among human GBP paralogs via a C-terminal triple-arginine motif—to coat the bacterial surface, seeding sequential recruitment of GBP2-4 [PMID:32581219, PMID:29233899]. Cryo-electron tomography of intact infected cells shows this defense complex comprises ~30,000 GBP1 molecules, requires GTP hydrolysis, and adopts an extended 'open conformer' that inserts into the bacterial membrane; cryo-EM of soluble and membrane-bound oligomers defines an outstretched dimeric building block with a large-GTPase-domain helix mediating the oligomerization interface [PMID:38422126, PMID:38267655]. The coat acts as a non-canonical inflammasome platform: GBP1 drives detergent-like LPS clustering that disrupts the O-antigen barrier and releases lipid A, recruiting and activating caspase-4 together with Gasdermin D to trigger pyroptosis [PMID:32510692, PMID:38422126]. Bacterial surface coating is not strictly required for this pro-pyroptotic function, since recombinant polymerized GBP1 (or GBP2) enhances caspase-4 activation in vitro and a coat-defective triple-arginine mutant still rescues pyroptosis [PMID:37023136]. Beyond inflammasome assembly, the GBP1 coat blocks IcsA-dependent actin-based motility and septin caging of Shigella to restrict cell-to-cell spread [PMID:29233899, PMID:33885766], and against Toxoplasma gondii GBP1 disrupts the parasite-containing vacuole in a GTPase- and prenylation-dependent manner to release parasite DNA for AIM2-dependent, caspase-8/ASC-driven apoptosis [PMID:31268602]. GBP1 activity is tightly regulated: caspase-1 cleaves GBP1 at D192 as negative feedback limiting pyroptosis [PMID:32783936], and PIM1-mediated phosphorylation drives 14-3-3σ sequestration that blocks membrane association and limits self-damage [PMID:37797010]. Independent of its GTPase-driven antimicrobial role, the GBP1 C-terminal helical domain mediates an anti-proliferative effect of inflammatory cytokines, acting through an α9-helix peptide that binds and inhibits the Hippo transcription factor TEAD and through suppression of β-catenin/TCF signaling [PMID:11598000, PMID:30120107, PMID:22692453].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0003924 GTPase activity, GO:0008289 lipid binding, GO:0140110 transcription regulator activity, GO:0140299 molecular sensor activity, GO:0005198 structural molecule activity
- **localization:** GO:0005829 cytosol, GO:0005764 lysosome, GO:0005739 mitochondrion, GO:0005856 cytoskeleton
- **pathway (Reactome):** R-HSA-168256 Immune System, R-HSA-5357801 Programmed Cell Death, R-HSA-1643685 Disease, R-HSA-162582 Signal Transduction
- **partners:** GBP2, GBP3, GBP4, CASP4, GSDMD, PIM1, TEAD, SFN
- **complexes:** GBP1 antimicrobial coat (GBP1-GBP2/3/4), non-canonical caspase-4/GSDMD inflammasome platform

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2020 | High | Human GBP1 directly binds LPS through electrostatic interactions with high affinity, associates with the surface of cytosolic Salmonella seconds after bacterial vacuole escape, initiates sequential recruitment of GBP2-4 to assemble a GBP coat, and this coat promotes caspase-4 recruitment to the bacterial surface and caspase activation in the absence of bacteriolysis, establishing GBP1 as a cytosolic LPS sensor and caspase-4 activation platform assembler. | PMID:32581219 | Nature communications |
| 2020 | High | Polymeric hGBP1 binds directly to LPS via protein polymerization, inducing 'detergent-like' LPS clustering that disrupts the O-antigen barrier, unmasks lipid A, elicits caspase-4 recruitment, enhances antibacterial activity of polymyxin B, and blocks the function of the Shigella outer membrane actin motility factor IcsA. | PMID:32510692 | The EMBO journal |
| 2017 | High | Human GBP1, uniquely among seven human GBP paralogs, associates with cytosolic Gram-negative bacteria (Burkholderia thailandensis and Shigella flexneri) via a C-terminal triple-arginine motif; this targeting promotes co-recruitment of GBP2, GBP3, GBP4, and GBP6, and GBP1-decorated Shigella fail to form actin tails, leading to intracellular aggregation and restriction of cell-to-cell spread. | PMID:29233899 | mBio |
| 2023 | High | GBP2, like GBP1, can directly bind and aggregate free LPS through protein polymerization, and supplementation of recombinant polymerized GBP1 or GBP2 to an in vitro reaction is sufficient to enhance LPS-induced caspase-4 activation; a GBP1 triple-arginine mutant that cannot form the bacterial microcapsule can still rescue pyroptosis in GBP1KO cells, showing that bacterial surface binding is dispensable for GBPs to promote pyroptosis. | PMID:37023136 | Proceedings of the National Academy of Sciences of the United States of America |
| 2024 | High | Cryo-electron tomography of native human cells revealed that GBP1 polymerizes ~30,000 molecules over gram-negative bacterial surfaces to form a massive defense complex; complex construction requires GTP hydrolysis, takes several minutes, remains stable for hours, recruits GBP2/3/4 plus caspase-4 and Gasdermin D; GBP1 can adopt an extended 'open conformer' conformation for bacterial membrane insertion, triggering LPS release that activates co-assembled caspase-4. | PMID:38422126 | Science (New York, N.Y.) |
| 2024 | High | Cryo-EM structures of soluble and membrane-bound GBP1 oligomers show that GBP1 assembles in an outstretched dimeric conformation; a surface-exposed helix in the large GTPase domain contributes to the oligomerization interface and undergoes nucleotide- and dimerization-dependent movements that facilitate formation of an antimicrobial protein coat on gram-negative bacteria. | PMID:38267655 | The EMBO journal |
| 2019 | High | Human GBP1 promotes Toxoplasma gondii detection by AIM2 through disruption of Toxoplasma-containing vacuoles in a GTPase-activity- and prenylation-dependent manner, leading to GSDMD-independent, ASC- and caspase-8-dependent apoptosis; GBP1 also facilitates caspase-4 recruitment to Salmonella, enhancing its activation and pyroptosis. | PMID:31268602 | The EMBO journal |
| 2020 | High | GBP1 promotes lysis of Toxoplasma gondii-containing vacuoles and parasite plasma membranes, releasing Tg-DNA; caspase-1 cleaves and inactivates GBP1 at D192, and a cleavage-deficient GBP1-D192E mutant increases caspase-4-driven pyroptosis due to absence of feedback inhibition. | PMID:32783936 | Cell reports |
| 2023 | High | The kinase PIM1 phosphorylates GBP1, leading to its sequestration by 14-3-3σ, which prevents GBP1 membrane association; this mechanism limits self-damage in IFN-γ-exposed macrophages. During Toxoplasma gondii infection, the virulence protein TgIST interferes with IFN-γ signaling and depletes PIM1, thereby increasing GBP1 activity. | PMID:37797010 | Science (New York, N.Y.) |
| 2001 | High | The C-terminal helical domain of GBP-1 (not its GTPase activity or isoprenylation) specifically mediates the anti-proliferative effect of inflammatory cytokines on endothelial cells, as demonstrated by domain deletion and point mutant analysis. | PMID:11598000 | The EMBO journal |
| 2018 | High | The α9-helix of GBP-1 (residues 376VDHLFQK382 at its N-terminus) is sufficient to inhibit cell proliferation by directly binding the DNA-binding domain of the Hippo signaling transcription factor TEAD, inhibiting TEAD transcriptional activity and downregulating TEAD-target genes; mutation of this sequence abrogates both TEAD interaction and anti-proliferative activity. | PMID:30120107 | The Biochemical journal |
| 2012 | Medium | GBP-1 mediates the anti-proliferative effect of IFN-γ in intestinal epithelial cells by suppressing β-catenin protein levels and β-catenin serine 552 phosphorylation through a non-canonical mechanism independent of GSK3β and proteasomal degradation, inhibiting β-catenin/TCF signaling. | PMID:22692453 | Mucosal immunology |
| 1999 | Medium | Stable expression of hGBP-1 in HeLa cells confers resistance to the cytopathic effects of VSV and EMCV and reduces viral progeny; antisense-mediated knockdown of hGBP-1 partially abrogates the IFN-mediated antiviral response against these viruses. | PMID:10087221 | Virology |
| 2013 | High | Mouse Gbp1 restricts Toxoplasma gondii in an IFN-γ-dependent, cell-autonomous manner; virulent T. gondii virulence factors ROP18 (active serine/threonine kinase) and pseudokinase ROP5 prevent Gbp1 recruitment to the parasitophorous vacuole; Gbp1 recruitment to Δrop18 or Δrop5 parasites correlates with clearance dependent on the autophagy protein Atg5. | PMID:23633952 | PLoS pathogens |
| 2016 | Medium | Endogenous or ectopically expressed human GBP1 fails to associate with pathogen-containing vacuoles (PVs) formed by Chlamydia trachomatis, Salmonella typhimurium, or Toxoplasma gondii in human cells; hGBP1 expression has no discernible effect on intracellular replication of C. trachomatis and S. typhimurium, but CRISPR-deleted hGBP1 results in enhanced early Toxoplasma replication, revealing a PV-translocation-independent anti-Toxoplasma function. | PMID:26874079 | Cellular microbiology |
| 2021 | Medium | GBP-1's antiviral effect against Hepatitis E virus (HEV) is independent of GTPase activity but requires GBP1 homodimerization; dimerization-competent GBP1 targets the viral capsid protein to the lysosomal compartment for inactivation; silencing of GBP1 abolishes the antiviral effect of IFN-γ on HEV. | PMID:33472929 | Journal of virology |
| 2023 | Medium | GBP1 facilitates rupture of the Legionella-containing vacuole (LCV) in a type IV secretion system (T4SS)-dependent manner, promoting bacterial exposure to the host cell cytosol and enhancing inflammasome responses in human macrophages; GBP1 co-localizes with Legionella and/or LCVs. | PMID:37737612 | mBio |
| 2023 | Medium | Shigella effector IpaH9.8 (an E3 ubiquitin ligase) targets GBPs for degradation; in the absence of IpaH9.8, GBP1-dependent shedding of LPS from Shigella into the host cell cytosol is increased, providing caspase-4 with enhanced access to cytosolic LPS and promoting pyroptosis. | PMID:37014865 | Proceedings of the National Academy of Sciences of the United States of America |
| 2021 | Medium | GBP1 microcapsules block septin cage assembly around Shigella flexneri, likely by interfering with IcsA (the outer membrane protein required for both actin-based motility and septin cage formation); Shigella escaping GBP1 microcapsules via IpaH9.8-mediated GBP degradation are often subsequently captured within septin cages. | PMID:33885766 | Pathogens and disease |
| 2014 | Medium | GBP1 associates with microtubules (via class III β-tubulin) and binds the pro-survival kinase PIM1 to initiate a signaling pathway that induces resistance to paclitaxel; the GBP1:PIM1 interaction interface maps to the junction between the helical and LG domains of GBP1; a small-molecule inhibitor (NSC756093) inhibits the GBP1:PIM1 interaction in vitro (surface plasmon resonance) and in vivo. | PMID:25211704 | Journal of medicinal chemistry |
| 2023 | Medium | Human GBP1 is involved in the repair of damaged phagosomes/endolysosomes; GBP1 puncta are recruited to ruptured endolysosomes in a GTP-binding- and isoprenylation-dependent manner; in vitro lipid-binding assays demonstrated direct binding of hGBP1 to PI4P, and hGBP1 is targeted to PI4P- and PI(3,4)P2-positive endolysosomes upon damage; hGBP1 mediates endolysosomal repair. | PMID:37298652 | International journal of molecular sciences |
| 2020 | Medium | GBP1 interacts with phosphoglycerate kinase 1 (PGK1) as identified by mass spectrometry and confirmed by co-immunoprecipitation; GBP1 regulates epithelial-mesenchymal transition (EMT) through PGK1, contributing to erlotinib resistance in non-small cell lung cancer. | PMID:32582960 | International journal of oncology |
| 2021 | Medium | hGBP1 accumulates on parasitophorous vacuole membranes of Toxoplasma gondii in IFN-γ-stimulated human mesenchymal stromal cells; GBP1 knockdown results in loss of anti-T. gondii activity whereas GBP2 and GBP5 knockdowns have no effect, demonstrating a GBP1-specific role. | PMID:28123064 | Proceedings of the National Academy of Sciences of the United States of America |
| 2022 | Medium | PRRSV non-structural protein 4 (nsp4), a 3C-like serine proteinase, interacts with GBP1 (mapping the interaction to the N-terminal GTPase domain of GBP1 and amino acids 1-69 of nsp4) and cleaves GBP1 at glutamic acid 338, antagonizing GBP1's antiviral activity; GBP1 disrupts fibrous actin structures required for PRRSV replication, and the K51 and R48 residues of GBP1 are essential for suppression of PRRSV replication. | PMID:35804432 | Veterinary research |
| 2024 | Medium | In glioblastoma cells, GBP-1 is substantially localized to the cytosolic side of the outer mitochondrial membrane; elevated GBP-1 promotes movement of the mitochondrial fission GTPase Drp1 from cytosol to mitochondria, resulting in shorter and wider mitochondria (mitochondrial fission), and contributes to cell migration; GBP-1 and Drp1 are molecularly co-localized only at mitochondria. | PMID:39457021 | International journal of molecular sciences |
| 2025 | Medium | GBP1 is recruited to actin-rich pedestals formed by extracellular EPEC and EHEC via LPS-independent, actin polymerization-dependent mobilization; GBP1-dependent caspase-4 trafficking to these sites leads to pyroptosis and IL-18 release; a chimeric FcγR-Tir receptor that generates 'sterile' actin-rich pedestals (without bacteria) is sufficient to recruit GBP1, demonstrating LPS-independent mobilization of GBP1 by actin polymerisation. | PMID:41040234 | bioRxiv : the preprint server for biology |
| 2024 | Low | In cervical cancer cells, GBP1 interacts with the transcription factor SP1, and this interaction promotes STAT3 activation, contributing to enhanced proliferation, migration, and invasion. | PMID:38840385 | Experimental dermatology |
| 2021 | Low | GBP1 knockdown attenuates BCG-induced apoptosis in RAW 264.7 macrophages by suppressing phosphorylation of p38 and JNK pathway molecules, decreasing levels of cleaved caspase-3, caspase-9, BAX, cytochrome C, and APAF1, and altering mitochondrial membrane potential and ROS accumulation. | PMID:34826624 | Infection, genetics and evolution |
| 2021 | Low | Tupaia GBP1 (tGBP1) interacts with Tupaia STING, sequestosome 1, and LC3, forming a complex that promotes autophagy in response to HSV-1 infection; the antiviral function of tGBP1 against HSV-1 was lost in tSTING knockout cells and rescued by tSTING-ΔCTT (autophagy-only STING mutant). | PMID:34732469 | Journal of immunology |
| 2021 | Medium | GBP1 upregulation in the thyroid primordium is required for developmental thyroid morphogenesis; GBP1 promotes β-catenin translocation into the cytosol and suppresses formation of cellular adhesion complexes; gbp1 knockdown in zebrafish caused thyroid cells to fail to dissociate and form individual follicles, and suppression of cell-cell adhesion rescued this defect. | PMID:34194003 | Genetics in medicine |
| 2024 | Low | GBP1 inhibits HSV-1 replication by remodeling cytoskeletal organization to impede nuclear entry of the HSV-1 genome; GBP1 is degraded by the bacterial E3 ubiquitin ligase IpaH9.8 via proteasomal degradation. | PMID:37223114 | Molecular therapy oncolytics |
| 2020 | Low | Cytokine-stimulated ovarian cancer cells release full-length GBP1 extracellularly through non-classical pathways not involving microvesicles, as shown by ELISA, immunoblotting, and secretome mass spectrometry; full-length GBP1 accumulates in the ascites of EOC patients. | PMID:32093058 | Cancers |
| 2024 | Medium | GBP1 mediates lysosomal recruitment to intracellular mycobacteria in human macrophages; phagosome damage by the mycobacterial ESX-1 secretion system triggers calcium release, leading to GBP1 recruitment from lysosomes; GBP1 at mycobacteria-containing phagosomes promotes phagolysosome maturation and proteolytic activity for mycobacterial cargo degradation. | PMID:bio_10.1101_2025.04.28.650982 | bioRxiv |

## Citations

- PMID:10087221
- PMID:11598000
- PMID:22692453
- PMID:23633952
- PMID:25211704
- PMID:26874079
- PMID:28123064
- PMID:29233899
- PMID:30120107
- PMID:31268602
- PMID:32093058
- PMID:32510692
- PMID:32581219
- PMID:32582960
- PMID:32783936
- PMID:33472929
- PMID:33885766
- PMID:34194003
- PMID:34732469
- PMID:34826624
- PMID:35804432
- PMID:37014865
- PMID:37023136
- PMID:37223114
- PMID:37298652
- PMID:37737612
- PMID:37797010
- PMID:38267655
- PMID:38422126
- PMID:38840385
- PMID:39457021
- PMID:41040234
- PMID:bio_10.1101_2025.04.28.650982
