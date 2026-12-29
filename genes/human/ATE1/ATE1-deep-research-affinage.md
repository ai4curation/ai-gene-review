---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATE1
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: O95260
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 22
citation_count: 22
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATE1 (human)

## Current model (mechanistic narrative)

ATE1 is an evolutionarily conserved arginyl-tRNA-protein transferase that post-translationally conjugates arginine onto acceptor proteins, generating Arg/N-degrons and modulating substrate stability and cytoskeletal behavior across yeast, Dictyostelium, and mammalian systems [PMID:2185248, PMID:30586322]. The enzyme transfers Arg from Arg-tRNAArg not only to acidic N-terminal alpha-amino groups but also to internal side-chain carboxylates of Asp and Glu, an unconventional midchain arginylation, and proteome-scale profiling has mapped hundreds of N-terminal and midchain arginylation sites [PMID:24529990, PMID:40855110]. Structurally, ATE1 is a bilobed protein with a GCN5-related N-acetyltransferase (GNAT) fold whose active site lies at the interface between the two domains, which together engage both the acidic substrate N-terminus and the Arg-tRNAArg cosubstrate, the tRNA being wrapped by a long unstructured loop; the apo enzyme dimerizes and substrate selectivity arises from multivalent micromolar-affinity interactions [PMID:35878037, PMID:36087779, PMID:40099869]. A regulatory oxygen-sensitive [Fe-S] cluster binds the dynamic N-terminal domain and couples ATE1 activity to redox/oxygen state, and hemin inhibits arginylation while driving disulfide-mediated oligomerization [PMID:35878037, PMID:36087779, PMID:37010764]. Through arginylation, ATE1 governs actin polymerization and focal-adhesion dynamics, neuronal growth-cone outgrowth coupled to local Ate1 mRNA translation, and myosin II contractility in platelets, where ATE1 loss enhances regulatory light-chain phosphorylation, clot retraction, and thrombus formation [PMID:24293517, PMID:28844905, PMID:30586322]. ATE1 controls the proteasomal turnover of regulator-of-G-protein-signaling substrates RGS7 and RGS5, the latter linking ATE1 to Wnt/beta-catenin signaling and liver-cancer suppression [PMID:33931669, PMID:34158395]. ATE1 also promotes stress-induced cell death, including oxidative-stress-driven mitochondrial translocation that triggers apoptosis, in a manner requiring its catalytic activity [PMID:27685622, PMID:bio_10.1101_2024.11.22.624728]. In cancer, ATE1 can act as a tumor promoter by stabilizing MYC through the ERK/MAPK axis, a function dependent on its arginyltransferase activity [PMID:40898325]. The mammalian Ate1 gene is itself regulated by alternative splicing of mutually exclusive exons 7a/7b governed by long-range intronic RNA structures coupled to RNA Pol II elongation [PMID:33330934].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0016740 transferase activity, GO:0140096 catalytic activity, acting on a protein, GO:0003723 RNA binding
- **localization:** GO:0005829 cytosol, GO:0005739 mitochondrion, GO:0005856 cytoskeleton
- **pathway (Reactome):** R-HSA-392499 Metabolism of proteins, R-HSA-5357801 Programmed Cell Death, R-HSA-8953854 Metabolism of RNA
- **partners:** MYH9, RGS7, RGS5, MYC, LIAT1
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1990 | High | The ATE1 gene of S. cerevisiae encodes an arginyl-tRNA-protein transferase (R-transferase) that catalyzes post-translational conjugation of Arg to the N-termini of acceptor proteins; expression in E. coli confirmed this catalytic activity, and null ate1 mutants lack Arg-transferase activity and cannot degrade N-end rule substrates requiring Nt-arginylation. | PMID:2185248 | The Journal of biological chemistry |
| 2014 | Medium | ATE1 can arginylate internal side-chain carboxylates (Asp and Glu residues) within intact proteins in vivo, in addition to N-terminal alpha-amino groups, demonstrating an unconventional midchain arginylation mechanism. | PMID:24529990 | Chemistry & biology |
| 2022 | High | Crystal structure of Kluyveromyces lactis Ate1 reveals a 58-kDa two-domain R-transferase where both domains together recognize the acidic N-terminal residue of the acceptor substrate and the Arg-tRNAArg cosubstrate (including its 3'-proximal tRNA segment), with the active site located between the two domains; hemin (Fe3+-heme) inhibits Nt-arginylation and induces disulfide-mediated oligomerization of Ate1. | PMID:35878037 | Proceedings of the National Academy of Sciences of the United States of America |
| 2022 | High | Crystal structure of S. cerevisiae ATE1 in the apo form reveals a bilobed protein with a GCN5-related N-acetyltransferase (GNAT) fold; structural and electrostatic analyses identify the domain-domain interface as the catalytic site and tRNA-binding region; the N-terminal domain that binds a regulatory [Fe-S] cluster is dynamic and disordered when metal-free. | PMID:36087779 | Journal of molecular biology |
| 2025 | High | Cryo-EM structure of human ATE1 in complex with Arg-tRNAArg and an Nt-Asp peptide reveals two adjacent binding pockets for the substrate and the tRNA cosubstrate, the tRNA being wrapped by a long unstructured loop; in the apo state ATE1 forms a homodimer; substrate selectivity is achieved through multivalent interactions with Kd values in the micromolar range. | PMID:40099869 | Autophagy |
| 2024 | Medium | Mouse ATE1 contains an intrinsically disordered region (IDR) absent in yeast ATE1; computational and HDX-MS analyses suggest this IDR facilitates complex formation between ATE1 and tRNAArg, adding regulatory complexity not present in the yeast enzyme. | PMID:39642180 | Biochemistry |
| 2023 | Medium | ATE1 binds a regulatory iron-sulfur ([Fe-S]) cluster in its N-terminal domain; the cluster is oxygen-sensitive and functions as an oxygen sensor to regulate ATE1 activity, as it decomposes upon purification in the presence of O2. | PMID:37010764 | Methods in molecular biology |
| 2013 | High | ATE1 co-immunoprecipitates with myosin II from platelet lysates; platelet-specific ATE1 knockout mice show enhanced myosin regulatory light chain phosphorylation at Ser19 (activating myosin), enhanced clot retraction, and enhanced in vivo thrombus formation, placing ATE1-mediated arginylation upstream of myosin II contractility regulation. | PMID:24293517 | Haematologica |
| 2017 | High | ATE1 localizes prominently to neuronal growth cones in addition to cell bodies; Ate1 mRNA contains zipcode-binding sequences that target it to growth cone tips where local translation occurs, co-localizing with arginylated β-actin; Ate1 conditional knockout in the nervous system reduces neurite outgrowth and F-actin levels in growth cones, and decreases doublecortin levels. | PMID:28844905 | Developmental biology |
| 2018 | High | In Dictyostelium discoideum, Ate1 knockout eliminates focal actin adhesion sites at the substrate-attached surface, reduces adhesion, and alters chemotaxis; GFP-Ate1 rapidly relocates to newly forming actin-rich protrusions; mass spectrometry identified four arginylation sites in the major actin isoform plus sites on actin-binding proteins; actin purified from ate1-null cells shows diminished in vitro polymerization. | PMID:30586322 | Molecular biology of the cell |
| 2021 | High | ATE1 facilitates proteasomal degradation of RGS7 in mouse embryonic fibroblasts; conditional Ate1 knockout in the nervous system elevates RGS7 protein levels in retinal ON-bipolar cells, leading to increased light-evoked response sensitivities; RGS7 degradation is abolished in Ate1 KO MEFs but is rapid via the proteasome in wildtype cells. | PMID:33931669 | Scientific reports |
| 2021 | Medium | ATE1 inhibits liver cancer progression by regulating turnover of RGS5, which in turn suppresses Wnt/β-catenin signaling by affecting GSK3-β activity; loss- and gain-of-function assays confirmed RGS5 as a key effector downstream of ATE1. | PMID:34158395 | Molecular cancer research |
| 2016 | Medium | ATE1 promotes cell death and growth arrest in response to oxidative, heat, osmotic stress, heavy metals, and radiation; ATE1 protein levels and arginylation activity increase in wild-type cells under acute stress; ATE1-induced cell death requires its arginylation activity; ATE1 is required to suppress mutation frequency under DNA-damaging conditions in yeast and mammalian cells. | PMID:27685622 | Cell death & disease |
| 2024 | Medium | Mitochondrial translocation of Ate1 is promoted by oxidative stress and is essential for inducing apoptotic cell death; Ate1-induced cell death depends on formation of the mitochondrial permeability transition pore and at least partly on the apoptosis-inducing factor; cytosolic protein degradation pathways (ubiquitin-proteasome, autophagy, ER stress) have negligible impact on Ate1-induced cell death. | PMID:bio_10.1101_2024.11.22.624728 | bioRxiv |
| 2020 | Medium | The Ligand of Ate1 (Liat1) physically interacts with Ate1 and undergoes liquid-liquid phase separation in the nucleolus via an intrinsically disordered N-terminal region; Jumonji Domain Containing 6 (Jmjd6) hydroxylates Liat1 at its poly-K region, inhibiting nucleolar targeting of Liat1. | PMID:33443146 | Proceedings of the National Academy of Sciences of the United States of America |
| 2021 | High | The mammalian Ate1 gene undergoes alternative splicing controlled by mutually exclusive exons 7a/7b; five conserved intronic RNA structural elements (R1-R5) regulate this splicing via competing base-pair interactions (R1/R3 vs R4/R3) and an ultra-long-range R2/R5 RNA structure (~30 kb); disrupting these interactions by mutation or LNA/DNA mixmers abolishes MXE splicing; exon 7a inclusion responds to RNA Pol II slowdown in a manner dependent on the R2/R5 interaction, indicating co-transcriptional regulation. | PMID:33330934 | Nucleic acids research |
| 2021 | Medium | Targeted proteomics found no evidence of Nt-arginylated β-actin (RDDI-) in wildtype cells or NAA80-knockout cells; only a very minor level of Nt-arginylation of cleaved β-actin (DDDI-) was detectable in NAA80-lacking cells but not in wildtype; the final maturation state of β-actin is Nt-acetylation by NAA80, not arginylation by ATE1 under normal conditions. | PMID:34896361 | Journal of molecular biology |
| 2024 | Low | In vitro, human tRNAArg directly binds the RNA recognition motifs (RRMs) of TDP-43, and the same TDP-43 constructs also bind native fungal tRNAPhe; mouse LIAT1 (Ligand of Ate1) binds human tRNAArg in vitro, identifying LIAT1 as an RNA-binding protein relevant to the arginylation machinery. | PMID:39081859 | microPublication biology |
| 2025 | Medium | Using isotopic arginine labeling in an ex vivo ATE1 assay on biological lysates, 235 unique arginylation sites were identified in human proteomes, including both N-terminal and midchain sites; representative sites were validated for biological function. | PMID:40855110 | Nature chemical biology |
| 2022 | Low | ATE1 depletion in melanoma cells reduces viability, migration, and colony formation; AXIN1 is identified as a putative arginylation substrate of ATE1 in melanoma, suggesting ATE1 may regulate AXIN1 function. | PMID:35561126 | FEBS letters |
| 2025 | Medium | ATE1 stabilizes MYC protein in breast cancer cells via ERK-mediated phosphorylation at Ser62; ATE1 depletion impairs MAPK-MYC-CDK6 axis activity, reduces cell cycle progression, and promotes apoptosis; rescue experiments confirmed that ATE1's tumor-promoting activity requires its arginyltransferase catalytic function. | PMID:40898325 | Cell communication and signaling |
| 2024 | Medium | ATE1 mediates arginylation of the Newcastle disease virus haemagglutinin-neuraminidase (HN) protein at its N-terminus; addition of Arg amplifies arginylation of HN, reducing its stability and promoting ubiquitin-mediated proteasomal degradation; ATE1 knockdown and inhibition of ATE1 activity increase HN protein levels. | PMID:39207120 | The Journal of general virology |

## Citations

- PMID:2185248
- PMID:24293517
- PMID:24529990
- PMID:27685622
- PMID:28844905
- PMID:30586322
- PMID:33330934
- PMID:33443146
- PMID:33931669
- PMID:34158395
- PMID:34896361
- PMID:35561126
- PMID:35878037
- PMID:36087779
- PMID:37010764
- PMID:39081859
- PMID:39207120
- PMID:39642180
- PMID:40099869
- PMID:40855110
- PMID:40898325
- PMID:bio_10.1101_2024.11.22.624728
