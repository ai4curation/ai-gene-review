---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2027-01-01T21:21:50.702935'
end_time: '2027-01-01T21:59:58.294284'
duration_seconds: 2287.59
template_file: templates/gene_research_go_focused.md
template_variables:
  organism: human
  gene_id: RFX5
  gene_symbol: RFX5
  uniprot_accession: P48382
  protein_description: 'RecName: Full=DNA-binding protein RFX5; AltName: Full=Regulatory
    factor X 5;'
  gene_info: Name=RFX5;
  organism_full: Homo sapiens (Human).
  protein_family: Belongs to the RFX family. {ECO:0000255|PROSITE-
  protein_domains: DNA-bd_RFX. (IPR003150); RFX-like. (IPR039779); RFX5_C. (IPR029298);
    WH-like_DNA-bd_sf. (IPR036388); WH_DNA-bd_sf. (IPR036390)
provider_config:
  timeout: 3600
  max_retries: 3
  parameters:
    allowed_domains: []
    max_iterations: 5
    use_hypotheses: false
    investigation_mode: autonomous
    poll_interval: 30
    timeout: 7200
    save_artifacts: true
    artifact_max_bytes: 5242880
citation_count: 46
artifact_count: 17
artifact_sources:
  openscientist_artifacts_zip: 17
artifacts:
- filename: final_report.html
  path: RFX5-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: RFX5-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: RFX5-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: RFX5-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: RFX5-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: RFX5-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: RFX5-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: RFX5-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: RFX5-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: RFX5-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: RFX5-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: RFX5-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: RFX5-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: RFX5-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: RFX5-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_7.json
  path: RFX5-deep-research-openscientist_artifacts/provenance_plot_7.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_7.png
  path: RFX5-deep-research-openscientist_artifacts/provenance_plot_7.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
---

## Question

# Gene Research for Functional Annotation

## ⚠️ CRITICAL: Gene/Protein Identification Context

**BEFORE YOU BEGIN RESEARCH:** You MUST verify you are researching the CORRECT gene/protein. Gene symbols can be ambiguous, especially for less well-characterized genes from non-model organisms.

### Target Gene/Protein Identity (from UniProt):
- **UniProt Accession:** P48382
- **Protein Description:** RecName: Full=DNA-binding protein RFX5; AltName: Full=Regulatory factor X 5;
- **Gene Information:** Name=RFX5;
- **Organism (full):** Homo sapiens (Human).
- **Protein Family:** Belongs to the RFX family. {ECO:0000255|PROSITE-
- **Key Domains:** DNA-bd_RFX. (IPR003150); RFX-like. (IPR039779); RFX5_C. (IPR029298); WH-like_DNA-bd_sf. (IPR036388); WH_DNA-bd_sf. (IPR036390)

### MANDATORY VERIFICATION STEPS:

1. **Check if the gene symbol "RFX5" matches the protein description above**
2. **Verify the organism is correct:** Homo sapiens (Human).
3. **Check if protein family/domains align with what you find in literature**
4. **If you find literature for a DIFFERENT gene with the same or similar symbol, STOP**

### If Gene Symbol is Ambiguous or You Cannot Find Relevant Literature:

**DO NOT PROCEED WITH RESEARCH ON A DIFFERENT GENE.** Instead:
- State clearly: "The gene symbol 'RFX5' is ambiguous or literature is limited for this specific protein"
- Explain what you found (e.g., "Found extensive literature on a different gene with the same symbol in a different organism")
- Describe the protein based ONLY on the UniProt information provided above
- Suggest that the protein function can be inferred from domain/family information

### Research Target:

Please provide a comprehensive research report on the gene **RFX5** (gene ID: RFX5, UniProt: P48382) in human.

The research report should be a detailed narrative explaining the function, biological processes, and localization of the gene product. Citations should be given for all claims.

You should prioritize authoritative reviews and primary scientific literature when conducting research. You can supplement
this with annotations you find in gene/protein databases, but these can be outdated or inaccurate.

We are specifically interested in the primary function of the gene - for enzymes, what reaction is catalyzed, and what is the substrate specificity? For transporters, what is the substrate? For structural proteins or adapters, what is the broader structural role? For signaling molecules, what is the role in the pathway.

We are interested in where in or outside the cell the gene product carries out its function.

We are also interested in the signaling or biochemical pathways in which the gene functions. We are less interested in broad pleiotropic effects, except where these elucidate the precise role.

Include evidence where possible. We are interested in both experimental evidence as well as inference from structure, evolution, or bioinformatic analysis. Precise studies should be prioritized over high-throughput, where available.

## Output

# RFX5 (UniProt P48382, *Homo sapiens*): function, biological processes and localization

## Summary

RFX5 is the sequence-specific DNA-binding subunit of the regulatory factor X (RFX) complex, a nuclear heterotrimer of two RFX5 molecules, one RFXAP and one RFXANK. Its molecular job is to recognise the X1 box of the SXY module, a conserved cis-regulatory cassette (S box, X1 box, X2 box, Y box) found in the promoters of all MHC class II genes, in MHC class I genes, and in accessory genes of the antigen presentation pathway such as *CD74*, *B2M* and *TAP1*. RFX5 is not an enzyme, not a transporter and not a signalling kinase. It is a DNA-binding anchor: once positioned on the X1 box, and stabilised there by CREB/ATF1 at the adjacent X2 box and by NF-Y at the Y box, it creates a protein surface onto which the NLR-family coactivators CIITA (MHC class II) and NLRC5 (MHC class I) dock. Neither coactivator binds DNA on its own, so RFX5 occupancy is the step that determines whether they reach the promoter at all.

The evidence for this assignment is unusually direct. RFX5 was cloned by functional complementation of an MHC class II deficient B cell line, where a single cDNA restored X-box binding activity and expression of all endogenous MHC class II genes ([PMID: 7744245](https://pubmed.ncbi.nlm.nih.gov/7744245/)). Biophysics shows that monomeric RFX5 binds X-box DNA 1:1 and drives promoter recognition, while RFXAP and RFXANK add specificity ([PMID: 15461447](https://pubmed.ncbi.nlm.nih.gov/15461447/)). Its DNA binding is autoinhibited by segments flanking the winged-helix domain, and both partners are needed to release it ([PMID: 18723135](https://pubmed.ncbi.nlm.nih.gov/18723135/)). Structures define the two assembly surfaces: an antiparallel coiled coil in the RFX5 N terminus that captures RFXAP ([PMID: 20732328](https://pubmed.ncbi.nlm.nih.gov/20732328/)), and a PxLPxI/L motif at residues 173-178 read by the RFXANK ankyrin repeats in a tumbler-lock mode ([PMID: 22649097](https://pubmed.ncbi.nlm.nih.gov/22649097/)). Biallelic loss of RFX5 in humans causes MHC class II deficiency (bare lymphocyte syndrome), one of four complementation groups that share a single clinical phenotype ([PMID: 25001848](https://pubmed.ncbi.nlm.nih.gov/25001848/), [PMID: 38996837](https://pubmed.ncbi.nlm.nih.gov/38996837/)).

Two computational analyses run here add quantitative support and one informative negative. Across eight vertebrate orthologs, the winged-helix DNA-binding domain (residues 92-168) is 32.6 percentage points more conserved than the rest of the protein (Wilcoxon signed-rank, one-sided, W = 36.0, n = 8, p = 0.0039), and the 6-residue RFXANK-docking motif is invariant from human to opossum. The function-carrying surfaces are the constrained ones. Against that, scanning 30 human promoters with the JASPAR RFX5 position weight matrix failed to separate MHC genes from housekeeping controls (full palindrome: U = 73, p = 0.345, rank-biserial r = 0.11), and the RFX5 motif is 0.97-0.99 correlated with those of RFX1, RFX2 and RFX3. Target selection is therefore a property of the complete SXY arrangement and of partner cooperativity, not of the motif read by RFX5 alone.

## Identity verification

<i class="fa-solid fa-circle-check"></i> The target is unambiguous. A live query of the UniProt REST API returned accession **P48382**, UniProtKB ID **RFX5_HUMAN**, gene name **RFX5**, organism *Homo sapiens* (taxon 9606), 616 amino acids, 65.3 kDa. The entry annotates an RFX-type winged-helix DNA-binding domain at residues 92-168, matching the InterPro entries supplied in the brief (IPR003150 DNA-bd_RFX; IPR036388 and IPR036390 winged-helix superfamily; IPR029298 RFX5_C). Subcellular location is given as nucleus, tissue specificity as ubiquitous, and disease links as MHC class II deficiency 3 (MHC2D3) and 5 (MHC2D5).

The literature recovered under the symbol "RFX5" describes this same protein throughout: the DNA-binding subunit of the RFX complex that controls MHC transcription and whose loss causes bare lymphocyte syndrome. No competing human or non-human gene shares the symbol in a way that could confuse the search. There is no ambiguity, so the research proceeded on P48382 directly.

{{figure:plot_1.png|caption=Domain architecture of human RFX5 (P48382, 616 aa) drawn from the UniProt feature table. The RFX-type winged-helix DNA-binding domain spans residues 92-168, the N-terminal dimerization region 25-90 contains the leucine-rich segment at 62-66, and the RFXANK-binding PxLPxI/L motif sits at 173-178. Long disordered stretches occupy 1-29, 252-314 and 391-616.}}

## Key findings

### <i class="fa-solid fa-dna"></i> RFX5 supplies the DNA-binding activity of the RFX complex

The complex is a heterotrimer by analytical ultracentrifugation, and isothermal titration calorimetry gives a dissociation constant of 25 nM for the RFX5-RFXAP interaction, at least an order of magnitude tighter than RFXAP-RFXANK. Fluorescence anisotropy assigns promoter recognition to RFX5, with monomeric RFX5 binding X-box DNA at 1:1 stoichiometry, while RFXAP and RFXANK contribute specificity to the assembled complex ([PMID: 15461447](https://pubmed.ncbi.nlm.nih.gov/15461447/)). Static light scattering and chemical cross-linking define the composition as 2:1:1 RFX5:RFXAP:RFXANK, which can associate with a second RFX5 dimer through an RFX5 oligomerization domain to give 4:1:1, suggesting a DNA looping arrangement ([PMID: 17279624](https://pubmed.ncbi.nlm.nih.gov/17279624/)). The isolated RFX5 DNA-binding domain binds X-box DNA in an entropy-driven, enthalpy-favorable manner and also binds RFXANK directly with an apparent Kd of 128 nM, without RFXAP present ([PMID: 20637319](https://pubmed.ncbi.nlm.nih.gov/20637319/)).

Free RFX5 does not bind DNA well. Electrophoretic mobility shift assays show that domains flanking the DNA-binding domain inhibit binding, and that both RFXAP and RFXB (RFXANK) are required to overcome inhibition by both flanking segments; a single RFX complex occupies the proximal regulatory region of the MHC class II promoter ([PMID: 18723135](https://pubmed.ncbi.nlm.nih.gov/18723135/)). Partner subunits are allosteric activators of RFX5 DNA binding. This is why loss of any one of the three subunits abolishes X-box occupancy in patients, even though only RFX5 touches the DNA.

### <i class="fa-solid fa-circle-check"></i> RFX5 is a bipartite protein: an assembly/DNA module and an activation module

Structure-function dissection separates two regions with distinct essential roles. The conserved N-terminal region is required for association with RFXANK and RFXAP, for assembly of the complex in vivo and in vitro, and for binding of the complex to the X box, but it is not sufficient to activate MHC class II expression. That requires an additional C-terminal domain, which mediates cooperative binding between the RFX complex and NF-Y at the Y box ([PMID: 10779326](https://pubmed.ncbi.nlm.nih.gov/10779326/)). Mutagenesis across the RFX genes showed that transactivation depends on a region of RFX5, and that RFX5 contacts CIITA through a proline-rich domain ([PMID: 10938133](https://pubmed.ncbi.nlm.nih.gov/10938133/)).

Both assembly surfaces have been solved. NMR of the RFX5(N)₂-RFXAP(C) module shows that the central helices of two RFX5 N-terminal molecules form an antiparallel coiled coil, with flanking helices packing perpendicularly so the dimer is shaped like a staple; RFXAP(C) folds into a V-shaped two-helix element packed inside. Leucines in the RFX5 leucine-rich region 62-LYLYLQL-68 contribute to both the dimer interface (Leu64, Leu68) and the RFX5-RFXAP interface (Leu62, Leu66) ([PMID: 20732328](https://pubmed.ncbi.nlm.nih.gov/20732328/)). The second surface is a short linear motif: the middle three ankyrin repeats of RFXANK each recognise one residue of the RFX5 PxLPxI/L motif in a tumbler-lock binding mode, and three disease-causing RFXANK mutations affect residues critical for RFX5 binding ([PMID: 22649097](https://pubmed.ncbi.nlm.nih.gov/22649097/)).

### <i class="fa-solid fa-circle-check"></i> The same complex serves MHC class I through NLRC5

RFX5 is not limited to class II. ChIP-sequencing in *Rfx5*-/- cells demonstrated a strict requirement for RFX5 in recruiting NLRC5, and *Rfx5*-knockout mice phenocopy *Nlrc5* deficiency for defective MHC class I expression. Human B cell lines lacking RFX5, RFXAP or RFXANK all show impaired MHC class I. De novo motif discovery showed that the SXY consensus occupied by NLRC5 in vivo diverges from the one occupied by CIITA, and those sequence differences determine preferential occupancy, with the S box conferring NLRC5 specificity. The two coactivators are therefore non-redundant despite sharing the same DNA-binding enhanceosome ([PMID: 25811463](https://pubmed.ncbi.nlm.nih.gov/25811463/)). In developing hippocampus, RFX and CREB1 binding to the X1 and X2 boxes is required for NLRC5-mediated MHC class I induction, and NLRC5 co-immunoprecipitates with RFX5 and RFXANK ([PMID: 31549732](https://pubmed.ncbi.nlm.nih.gov/31549732/)).

### <i class="fa-solid fa-chart-line"></i> Cooperativity, not affinity, produces stable occupancy

X2BP was purified to homogeneity from B cell nuclear extracts and consists of two polypeptides of 120 kDa and 46 kDa; the 120 kDa protein cross-links to an X-box probe under UV, and the 46 kDa subunit cross-reacts with anti-rat CREB antibodies in Western and supershift assays. Purified X2BP bound at the X2 box interacts with purified RFX at the adjacent X1 box, and this interaction increases the DNA-binding half-life of RFX from 5 minutes to at least 60 minutes ([PMID: 7594590](https://pubmed.ncbi.nlm.nih.gov/7594590/)). The X2 box itself is homologous to TRE/CRE elements and is required for B cell expression and interferon-gamma induction of MHC class II genes. A greater than twelvefold extension of residence time is the quantitative content of the word "enhanceosome": RFX5 binds transiently on its own and is clamped in place by its neighbours, CREB/ATF1 on one side and NF-Y on the other.

### <i class="fa-solid fa-microscope"></i> RFX5 works on chromatin and protects promoters from methylation

Cryo-EM of an RFX5-nucleosome complex shows the extended DNA-binding domain (eDBD) bound at superhelical location +2, contacting both nucleosomal DNA and histones. Relative to a free nucleosome, the eDBD causes localised distortion of the bound DNA gyre and detachment of the adjacent gyre, consistent with increased DNA accessibility; RFX5 is reported as the only RFX family member that binds nucleosomes and induces nucleosome remodeling in vivo ([PMID: 40744500](https://pubmed.ncbi.nlm.nih.gov/40744500/)).

The functional consequence appears in complementation experiments. *HLA-DOA* was reactivated by complementing CIITA-deficient but not RFX-deficient B cells. DNA methylation was present at the *HLA-DOA*, *HLA-DRA* and *HLA-DQB* promoters in RFX-deficient B cells and fibroblasts but absent from CIITA-deficient B cells and fibroblasts and from wild-type fibroblasts (which lack CIITA), and methylation was reversed by restoring RFX function ([PMID: 19620312](https://pubmed.ncbi.nlm.nih.gov/19620312/)). RFX5 keeps MHC class II promoters in an unmethylated, competent state in cells that express no CIITA and therefore no MHC class II mRNA. Consistent with a stably bound platform, FRAP shows decreased RFX5 mobility as the enhanceosome is stabilised following trichostatin A treatment ([PMID: 16452299](https://pubmed.ncbi.nlm.nih.gov/16452299/)).

### <i class="fa-solid fa-circle-check"></i> Localization: nuclear function, ordered cytoplasmic pre-assembly

Mutagenesis combined with a yeast heterologous reporter system identified specific nuclear localization signals in both RFX5 and RFXAP that direct nuclear translocation and MHC class II expression, plus a nuclear export signal in the RFXAP N terminus. RFX-B (RFXANK) was poorly localized to the nucleus and no specific NLS was found in it. RFX5 could import an RFXAP NLS mutant but had no effect on RFX-B import, indicating that RFX5 and RFXAP assemble before nuclear import while RFX-B joins only after the subunits enter the nucleus ([PMID: 15210800](https://pubmed.ncbi.nlm.nih.gov/15210800/)). The NMR work supports the same order: two RFX5 molecules and one RFXAP molecule assemble in the cytoplasm before nuclear localization, mediated by the RFX5 N-terminal dimerization domain and the RFXAP C-terminal domain ([PMID: 20732328](https://pubmed.ncbi.nlm.nih.gov/20732328/)).

Nuclear localization is conserved and has structure. In zebrafish, Rfx5 is exclusively nuclear and assembles into distinct foci; the AT-hook motif mediates localization and two low-complexity regions are required for foci formation ([PMID: 41796697](https://pubmed.ncbi.nlm.nih.gov/41796697/)). The red-spotted grouper ortholog is a typical nuclear protein ([PMID: 35051562](https://pubmed.ncbi.nlm.nih.gov/35051562/)), and nuclear localization of human RFX5 protein was confirmed independently in megakaryocytic cells derived from CD34+ progenitors ([PMID: 18252802](https://pubmed.ncbi.nlm.nih.gov/18252802/)).

### <i class="fa-solid fa-circle-xmark"></i> Negative result: X-box motif strength does not identify RFX5 targets

Two independent scans reject the hypothesis that RFX5 targets can be recognised from motif content in the proximal promoter.

First, the motif itself is not private to RFX5. JASPAR CORE vertebrate profiles for RFX1-RFX5 were compared by best-offset ungapped Pearson correlation over aligned PWM columns. RFX5 (MA0510.3, consensus GTTGCCATGGcAAC) correlates at r = 0.98 with RFX1 (MA0509.3), r = 0.99 with RFX2 (MA0600.3) and r = 0.97 with RFX3 (MA0798.3). Only the divergent paralog RFX4 (MA0799.3, GTTGCttaGCAAC) stands apart, at r = 0.52. The family shares a 76-residue DNA-binding domain ([PMID: 14701801](https://pubmed.ncbi.nlm.nih.gov/14701801/)), and other RFX members bind X boxes in the *DYX1C1*, *DCDC2* and *KIAA0319* promoters in reporter and EMSA assays ([PMID: 27451412](https://pubmed.ncbi.nlm.nih.gov/27451412/)).

{{figure:plot_2.png|caption=JASPAR CORE vertebrate motifs for RFX1 to RFX5 compared by best-offset ungapped Pearson correlation. The RFX5 profile MA0510.3 is 0.97 to 0.99 correlated with RFX1, RFX2 and RFX3 and only 0.52 with the divergent paralog RFX4, so the core palindromic X box cannot encode MHC-specific targeting by RFX5.}}

Second, the motif does not pick out MHC promoters. Ensembl GRCh38 promoter windows (-400 to +100 and -500 to +100 around the annotated transcript start) were retrieved for 11 MHC class II and accessory genes, 7 MHC class I and related genes, and 12 housekeeping controls, then scanned on both strands with the MA0510.3 log-odds matrix (maximum score 24.91 bits). Best-hit scores did not separate the groups.

| Comparison | Scored element | MHC median | Housekeeping median | Mann-Whitney U | p | rank-biserial r |
|---|---|---|---|---|---|---|
| MHC class II vs housekeeping | full palindrome | -1.91 | -3.46 | 73 | 0.345 | 0.11 |
| MHC class I vs housekeeping | full palindrome | -3.46 | -3.46 | 43 | 0.484 | 0.02 |
| MHC class II vs housekeeping | GTTGCC half site | 6.59 | 7.12 | 68 | 0.463 | 0.03 |
| MHC class I vs housekeeping | GTTGCC half site | 8.92 | 7.12 | 50 | 0.247 | 0.20 |

Every promoter scored far below the maximum (mean fraction of maximum score: MHC-II -0.061, MHC-I -0.096, housekeeping -0.076). The strongest half site in the entire panel belonged to a housekeeping control, *VCP* (GTTACCA, 0.92 of maximum). The result is a clean negative and it is consistent with the experimental mechanism: MHC X1 boxes are degenerate relative to the palindromic RFX consensus, and occupancy in vivo is built from the composite SXY module, obligate heterotrimerisation, and cooperativity with CREB/ATF1 and NF-Y.

{{figure:plot_3.png|caption=Best RFX5 PWM (MA0510.3) log-odds score per promoter for 11 MHC class II and accessory genes, 7 MHC class I and related genes, and 12 housekeeping controls, scanned over -400 to +100 around the annotated transcript start. The groups overlap completely (MHC class II vs housekeeping, Mann-Whitney U = 73, p = 0.345).}}

{{figure:plot_4.png|caption=Rescoring the same promoters with the isolated GTTGCC half site (maximum 12.48 bits) also fails to separate the groups. The highest-scoring half site in the panel belongs to the housekeeping gene VCP.}}

### <i class="fa-solid fa-circle-check"></i> The DNA-binding domain is the most constrained part of the protein

Human RFX5 was aligned by global Needleman-Wunsch (BLOSUM62, gap open -11, extend -1, implemented in numpy) against eight vertebrate orthologs retrieved from UniProt.

| Region | Mean identity to human (%) |
|---|---|
| Winged-helix DBD (92-168) | 90.2 |
| PxLPxI/L motif (173-178) | 87.5 |
| N-terminal dimerization (25-90) | 79.6 |
| Full length | 61.7 |
| Mid region (180-390) | 59.9 |
| C-terminal region (391-616) | 48.1 |

| Species | Accession | Full length | DBD | Rest of protein |
|---|---|---|---|---|
| *Sus scrofa* | F1ST00 | 87.8 | 100.0 | 86.1 |
| *Bos taurus* | E1BGG6 | 87.5 | 100.0 | 85.7 |
| *Mus musculus* | Q9JL61 | 78.4 | 98.7 | 75.5 |
| *Monodelphis domestica* | F7DAR8 | 67.9 | 96.1 | 63.8 |
| *Gallus gallus* | A0A8V1AGJ3 | 48.4 | 87.0 | 42.9 |
| *Anolis carolinensis* | A0A803SWQ8 | 44.6 | 80.5 | 39.5 |
| *Xenopus tropicalis* | A4IHN3 | 40.9 | 81.8 | 35.1 |
| *Danio rerio* | A0AC58I036 | 38.3 | 77.9 | 32.7 |

The DBD exceeds the rest of the protein in every ortholog, by a mean of 32.6 percentage points (Wilcoxon signed-rank, one-sided, W = 36.0, n = 8, p = 0.0039). It holds at 77.9 percent identity in zebrafish while the remainder has fallen to 32.7 percent, and is 100.0 percent identical in pig and cow. The 6-residue PxLPxI/L motif is invariant from human to opossum and retains 4 of 6 residues in zebrafish. The poorly conserved mid and C-terminal regions coincide with the disordered segments annotated in UniProt (252-314, 391-616) and with the activation and NF-Y cooperativity functions. Selection holds the DNA-reading module and the partner-docking motif fixed and lets the activation surfaces drift.

{{figure:plot_5.png|caption=Percent identity to human RFX5 by region for the reviewed mouse ortholog Q9JL61, by global Needleman-Wunsch alignment. The winged-helix DNA-binding domain is 98.7 percent identical and the PxLPxI/L motif 100 percent identical, against 69.5 percent across the C-terminal region.}}

{{figure:plot_6.png|caption=Smoothed per-residue conservation of human RFX5 across eight vertebrate orthologs (21-residue window), with domain spans shaded and reported MHC class II deficiency alleles marked. The conservation peak coincides with the winged-helix domain at 92-168 and the PxLPxI/L motif at 173-178, while the reported patient truncations R239X and R283Tfs*6 fall in the faster-evolving region downstream.}}

### <i class="fa-solid fa-heart-pulse"></i> Human genetics: biallelic loss is a fatal combined immunodeficiency

Mutations in *CIITA*, *RFXANK*, *RFX5* and *RFXAP* define four complementation groups (A, B, C, D) of MHC class II deficiency, all producing the same clinical picture ([PMID: 25001848](https://pubmed.ncbi.nlm.nih.gov/25001848/)). In a 35-patient multicenter cohort across 12 Turkish centers, *RFXANK* was mutated in 9 patients and *RFX5* in 8, ahead of *CIITA* (4) and *RFXAP* (2). Five patients shared the *RFX5* founder allele c.616G>C. Patients with *RFXANK* mutations presented and were diagnosed later than those with *RFX5* mutations (p = 0.0008 and p = 0.0006) with greater diagnostic delay (p = 0.020). Overall survival was 28.6 percent ([PMID: 38996837](https://pubmed.ncbi.nlm.nih.gov/38996837/)).

Individual alleles map the protein. An infant detected by TREC-based newborn screening for SCID carried homozygous *RFX5* c.715C>T (p.R239X) with undetectable HLA-DR, severe CD4 lymphopenia and an inverted CD4/CD8 ratio, and was treated successfully by transplantation ([PMID: 30084052](https://pubmed.ncbi.nlm.nih.gov/30084052/)). A 9-month-old girl with absent tonsils, no thymic shadow and absent HLA-DR on B cells carried homozygous c.848_849del (p.R283Tfs*6) ([PMID: 37470959](https://pubmed.ncbi.nlm.nih.gov/37470959/)). An Egyptian cohort of 10 patients from 9 families included 3 with *RFX5* mutations, among them the then-unreported c.116+1G>A and c.715C>T ([PMID: 30170160](https://pubmed.ncbi.nlm.nih.gov/30170160/)). Five Indian patients carried novel mutations in *RFXAP*, *RFX5* and *CIITA* and were clinically indistinguishable from one another despite the genetic heterogeneity ([PMID: 29527204](https://pubmed.ncbi.nlm.nih.gov/29527204/)).

<i class="fa-solid fa-lightbulb"></i> The positions are informative. R239X, R283Tfs*6 and the c.616G>C founder allele all lie C-terminal to the winged-helix domain and to the PxLPxI/L motif, in the faster-evolving mid region. A truncation that leaves the DNA-binding module intact still abolishes HLA-DR expression. That is exactly what the bipartite architecture predicts: an intact DBD is insufficient because the downstream region carries transactivation, CIITA contact and NF-Y cooperativity.

### <i class="fa-solid fa-circle-check"></i> Mouse genetics separates the constitutive and inducible arms

*RFX5*-/- mice retain MHC class II expression in thymic medulla, on mature dendritic cells and on activated B cells, unlike CIITA-deficient mice which essentially lack MHC class II. They nevertheless develop severe immunodeficiency from absence of MHC class II in the thymic cortex, failure of positive selection of CD4+ T cells, and absence of MHC class II on resting B cells and on resident or IFN-gamma-activated macrophages ([PMID: 9491996](https://pubmed.ncbi.nlm.nih.gov/9491996/)). In both RFX5- and CIITA-deficient mice, residual MHC class II on professional antigen-presenting cells supports activation of adoptively transferred T helper cells, and transplantation of wild-type thymic epithelium restores endogenous Th cell development, Th-dependent antibody responses and immunity to cytomegalovirus. Analysis of CIITA/RFX5 double-deficient animals showed that the residual inducible MHC class II expression is genetically independent of the known promoter complex, and revealed a repressive function of the RFX complex in the absence of CIITA ([PMID: 16254146](https://pubmed.ncbi.nlm.nih.gov/16254146/)).

The thymic epithelium rescue localises the disease mechanism to defective antigen presentation, not to a T cell-intrinsic defect. The repressive activity, read alongside the protection from DNA methylation, indicates the RFX complex holds silent MHC promoters in a defined poised state rather than acting only as an activator.

### <i class="fa-solid fa-dna"></i> Somatic loss in cancer, and viral attack on the same node

Screening HLA class II regulatory genes for coding microsatellites in microsatellite-instability-high (MSI-H) colorectal cancers identified *RFX5* mutations in 9 of 34 cases (26.9 percent) against *CIITA* in 1 of 34 (2.9 percent). *RFX5* mutations were associated with absent or faint HLA class II antigen expression (p = 0.006, Fisher exact test), and transfection with wild-type *RFX5* was sufficient to restore interferon-gamma-inducible HLA class II expression in the *RFX5*-mutant line HDC108 ([PMID: 20013806](https://pubmed.ncbi.nlm.nih.gov/20013806/)). The rescue shows the defect is cell-autonomous and that RFX5 is the limiting component.

<i class="fa-solid fa-virus"></i> A virus independently identifies the same control point. KSHV latency-associated nuclear antigen (LANA) binds all three RFX subunits in vivo, most strongly RFXAP in vitro, and disrupts the association of CIITA with the MHC class II enhanceosome. MHC class II protein levels fall in KSHV-infected and in LANA-expressing B cells, and LANA reduces HLA promoter reporter activity ([PMID: 25740990](https://pubmed.ncbi.nlm.nih.gov/25740990/)). A pathogen that needs to avoid CD4 T cells attacks the DNA-bound RFX platform, which places RFX occupancy upstream of CIITA recruitment as the rate-limiting step.

### <i class="fa-solid fa-scale-balanced"></i> A secondary architectural activity at non-MHC loci

RFX5 also behaves as a chromatin architectural factor. CRISPR deletion of *RFX5* in HEC-1-B cells increased expression of *Pcdha6*, *Pcdha12* and *Pcdhac2*; ChIP-nexus showed increased CTCF and RAD21 binding across the *Pcdha* cluster after RFX5 loss; and QHR-4C showed a significant increase in long-distance chromatin interactions between the HS5-1 enhancer and its target promoters ([PMID: 32952112](https://pubmed.ncbi.nlm.nih.gov/32952112/)). In *RFX5*-knockout A375 melanoma cells studied with RNA-seq, ChIP-seq, ATAC-seq, QHR-4C and Hi-C, RFX5 binds promoters and enhancers, co-localizes with CTCF, RAD21 and H3K27ac, maintains chromatin accessibility and preserves loop strength. Deletion altered expression of about 2,000 genes, reduced CTCF/RAD21 occupancy and promoter accessibility at downregulated genes, weakened enhancer-promoter contacts at oncogenic loci while permitting inappropriate long-range enhancer interactions at upregulated genes, and globally diminished loop strength with only mild effects on TAD insulation and compartmentalization ([PMID: 42177279](https://pubmed.ncbi.nlm.nih.gov/42177279/)). *KDM4A* is a validated direct target: RFX5 binds its promoter by ChIP-PCR and activates it by luciferase assay, and KDM4A overexpression rescues the growth inhibition caused by *RFX5* deletion in hepatocellular carcinoma cells ([PMID: 32883983](https://pubmed.ncbi.nlm.nih.gov/32883983/)). Genome-wide, RFX5 co-associates with NF-Y at arrays of well-spaced CCAAT boxes, frequently without a canonical RFX site of its own ([PMID: 26896797](https://pubmed.ncbi.nlm.nih.gov/26896797/)). CIITA ChIP-seq maps 843 binding intervals over 442 genes, 95 percent outside the MHC and 60 percent not associated with RFX5 binding ([PMID: 25366989](https://pubmed.ncbi.nlm.nih.gov/25366989/)).

These activities are real but secondary to the genetically validated primary function. They are reported here because the research brief asks for the precise role and de-emphasises broad pleiotropy, and because the insulator-like behaviour is consistent with the nucleosome-destabilising activity of the eDBD seen by cryo-EM.

## Mechanistic model

RFX5 converts a short stretch of promoter DNA into a coactivator landing pad. The steps are ordered and each has direct evidence.

```dot
digraph rfx5 {
  rankdir=TB;
  "RFX5 x2 + RFXAP\n(cytoplasm, coiled coil,\n62-LYLYLQL-68)" -> "Nuclear import\nvia RFX5 and RFXAP NLSs";
  "Nuclear import\nvia RFX5 and RFXAP NLSs" -> "RFXANK joins\n(PxLPxI/L 173-178,\nankyrin tumbler lock)";
  "RFXANK joins\n(PxLPxI/L 173-178,\nankyrin tumbler lock)" -> "Autoinhibition relieved";
  "Autoinhibition relieved" -> "RFX binds X1 box\nof SXY module";
  "RFX binds X1 box\nof SXY module" -> "CREB/ATF1 at X2\nNF-Y at Y box";
  "CREB/ATF1 at X2\nNF-Y at Y box" -> "Residence half-life\n5 min to >60 min";
  "Residence half-life\n5 min to >60 min" -> "CIITA recruited\n(MHC class II)";
  "Residence half-life\n5 min to >60 min" -> "NLRC5 recruited\n(MHC class I, B2M, TAP1)";
  "CIITA recruited\n(MHC class II)" -> "HLA-DR, DQ, DP, CD74\ntranscription";
  "NLRC5 recruited\n(MHC class I, B2M, TAP1)" -> "HLA-A, B, C, E, F\ntranscription";
  "RFX binds X1 box\nof SXY module" -> "Nucleosome engaged\nat SHL +2, gyre distorted";
  "Nucleosome engaged\nat SHL +2, gyre distorted" -> "Promoters kept\nunmethylated and poised";
  "RFX binds X1 box\nof SXY module" -> "Repression when\nCIITA absent" [style=dashed];
}
```

The division of labour inside the protein maps onto this chain. Residues 25-90 build the complex, 92-168 read the DNA, 173-178 dock RFXANK, and the regions beyond 180 carry transactivation, CIITA contact and NF-Y cooperativity. The conservation measurement matches: the parts that do molecular recognition are nearly fixed across 450 million years of vertebrate evolution, and the parts that do activation are free to drift.

{{figure:plot_7.png|caption=Consolidated model. Panel A shows the SXY module with RFX5 dimer plus RFXAP and RFXANK on the X1 box, CREB1 at X2 and NF-Y at the Y box, forming the platform that recruits CIITA at class II promoters and NLRC5 at class I promoters. Panel B lists each claim in the model with the evidence type and primary source, including the two analyses run in this investigation.}}

The table below maps each claim to the evidence class that supports it.

| Claim | Evidence type | Observation | Source |
|---|---|---|---|
| RFX5 is the DNA-binding subunit | Biophysics | Monomeric RFX5 binds X box 1:1; Kd(RFX5-RFXAP) 25 nM; 2:1:1 trimer | [15461447](https://pubmed.ncbi.nlm.nih.gov/15461447/), [17279624](https://pubmed.ncbi.nlm.nih.gov/17279624/) |
| Binding is autoinhibited | EMSA | Flanking domains block binding; RFXAP + RFXANK relieve it | [18723135](https://pubmed.ncbi.nlm.nih.gov/18723135/) |
| RFXANK reads a short motif | Crystal structure | Ankyrin groove reads PxLPxI/L; 3 patient alleles hit this surface | [22649097](https://pubmed.ncbi.nlm.nih.gov/22649097/) |
| RFX5(N)₂-RFXAP(C) core | NMR | Antiparallel coiled coil; 62-LYLYLQL-68 critical | [20732328](https://pubmed.ncbi.nlm.nih.gov/20732328/) |
| Two separable modules | Deletion mapping | N-terminal assembles and binds DNA; C-terminal cooperates with NF-Y | [10779326](https://pubmed.ncbi.nlm.nih.gov/10779326/) |
| CIITA docking | Mutagenesis | RFX5 proline-rich domain contacts CIITA | [10938133](https://pubmed.ncbi.nlm.nih.gov/10938133/) |
| Required for MHC class I | ChIP-seq, mouse KO | NLRC5 recruitment needs RFX5; *Rfx5*-/- phenocopies *Nlrc5*-/- | [25811463](https://pubmed.ncbi.nlm.nih.gov/25811463/) |
| Acts on nucleosomal DNA | Cryo-EM | eDBD at SHL +2, distorts bound gyre, detaches adjacent gyre | [40744500](https://pubmed.ncbi.nlm.nih.gov/40744500/) |
| Protects from DNA methylation | Bisulfite, complementation | Methylation in RFX-deficient but not CIITA-deficient cells, reversed by RFX | [19620312](https://pubmed.ncbi.nlm.nih.gov/19620312/) |
| Stabilised by CREB at X2 | Purified factor kinetics | Half-life 5 min to >60 min | [7594590](https://pubmed.ncbi.nlm.nih.gov/7594590/) |
| Nuclear, ordered assembly | NLS mapping | RFX5 imports RFXAP but not RFX-B | [15210800](https://pubmed.ncbi.nlm.nih.gov/15210800/) |
| Non-redundant in vivo | Human genetics | Biallelic loss: no HLA-DR, CD4 lymphopenia, 28.6% survival | [38996837](https://pubmed.ncbi.nlm.nih.gov/38996837/), [30084052](https://pubmed.ncbi.nlm.nih.gov/30084052/) |
| DBD is the conserved core | This work, 8 orthologs | DBD 90.2% vs rest 57.6%; +32.6 pp, Wilcoxon p = 0.0039 | this report |
| Targets not motif-encoded | This work, 30 promoters | MHC II vs housekeeping U = 73, p = 0.345, r = 0.11 | this report |

## Evidence base

The 71 papers reviewed fall into seven groups, weighted toward precise experiments as the brief requested.

**Discovery and disease definition.** RFX5 was cloned by complementing a patient B cell line, which restored X-box binding and all endogenous MHC class II genes ([PMID: 7744245](https://pubmed.ncbi.nlm.nih.gov/7744245/)). Reviews of the bare lymphocyte syndrome place RFX5 in its regulatory context ([PMID: 11244040](https://pubmed.ncbi.nlm.nih.gov/11244040/), [PMID: 11258423](https://pubmed.ncbi.nlm.nih.gov/11258423/), [PMID: 25001848](https://pubmed.ncbi.nlm.nih.gov/25001848/)).

**Biochemistry and stoichiometry.** Analytical ultracentrifugation, ITC and fluorescence anisotropy ([PMID: 15461447](https://pubmed.ncbi.nlm.nih.gov/15461447/)); light scattering and cross-linking ([PMID: 17279624](https://pubmed.ncbi.nlm.nih.gov/17279624/)); EMSA dissection of autoinhibition ([PMID: 18723135](https://pubmed.ncbi.nlm.nih.gov/18723135/)); direct measurement on the isolated DBD ([PMID: 20637319](https://pubmed.ncbi.nlm.nih.gov/20637319/)); folding-upon-binding of RFXAP ([PMID: 19274739](https://pubmed.ncbi.nlm.nih.gov/19274739/)); assembly hierarchy from patient mutations ([PMID: 10825209](https://pubmed.ncbi.nlm.nih.gov/10825209/)).

**Structures.** NMR of RFX5(N)₂-RFXAP(C) ([PMID: 20732328](https://pubmed.ncbi.nlm.nih.gov/20732328/)); crystal structure of the ankyrin tumbler lock reading PxLPxI/L ([PMID: 22649097](https://pubmed.ncbi.nlm.nih.gov/22649097/)); cryo-EM of the RFX5 eDBD on a nucleosome ([PMID: 40744500](https://pubmed.ncbi.nlm.nih.gov/40744500/)).

**Enhanceosome assembly and coactivator recruitment.** Domain mapping of RFX5 activation and NF-Y cooperativity ([PMID: 10779326](https://pubmed.ncbi.nlm.nih.gov/10779326/)); RFX5-CIITA interaction through a proline-rich domain ([PMID: 10938133](https://pubmed.ncbi.nlm.nih.gov/10938133/)); CIITA recruitment requiring nuclear extract beyond the isolated factors ([PMID: 12663676](https://pubmed.ncbi.nlm.nih.gov/12663676/)); CIITA leucine-rich repeats required for in vivo promoter binding ([PMID: 11003667](https://pubmed.ncbi.nlm.nih.gov/11003667/)); purified X2BP/CREB extending RFX residence time ([PMID: 7594590](https://pubmed.ncbi.nlm.nih.gov/7594590/)); NLRC5 at MHC class I ([PMID: 25811463](https://pubmed.ncbi.nlm.nih.gov/25811463/), [PMID: 31549732](https://pubmed.ncbi.nlm.nih.gov/31549732/)); RFXANK function in the context of chromatin ([PMID: 16166641](https://pubmed.ncbi.nlm.nih.gov/16166641/)).

**Localization.** NLS and NES mapping across all three subunits ([PMID: 15210800](https://pubmed.ncbi.nlm.nih.gov/15210800/)); cytoplasmic pre-assembly ([PMID: 20732328](https://pubmed.ncbi.nlm.nih.gov/20732328/)); conserved nuclear localization and foci in zebrafish ([PMID: 41796697](https://pubmed.ncbi.nlm.nih.gov/41796697/)) and grouper ([PMID: 35051562](https://pubmed.ncbi.nlm.nih.gov/35051562/)); independent confirmation in human megakaryocytic cells ([PMID: 18252802](https://pubmed.ncbi.nlm.nih.gov/18252802/)).

**Genetics.** Mouse knockout phenotype ([PMID: 9491996](https://pubmed.ncbi.nlm.nih.gov/9491996/)) and the thymic epithelium rescue with the CIITA-independent repressive function ([PMID: 16254146](https://pubmed.ncbi.nlm.nih.gov/16254146/)); human cohorts ([PMID: 38996837](https://pubmed.ncbi.nlm.nih.gov/38996837/), [PMID: 30170160](https://pubmed.ncbi.nlm.nih.gov/30170160/), [PMID: 29527204](https://pubmed.ncbi.nlm.nih.gov/29527204/)) and individual cases ([PMID: 30084052](https://pubmed.ncbi.nlm.nih.gov/30084052/), [PMID: 37470959](https://pubmed.ncbi.nlm.nih.gov/37470959/)); lentiviral complementation as a diagnostic ([PMID: 12498778](https://pubmed.ncbi.nlm.nih.gov/12498778/)); somatic loss in MSI-H colorectal cancer ([PMID: 20013806](https://pubmed.ncbi.nlm.nih.gov/20013806/)); viral antagonism ([PMID: 25740990](https://pubmed.ncbi.nlm.nih.gov/25740990/)).

**Papers that qualify the model.** Three findings bound the claim that RFX5 and CIITA act only together. CIITA ChIP-seq maps 843 intervals over 442 genes with 95 percent outside the MHC and 60 percent not associated with RFX5 binding ([PMID: 25366989](https://pubmed.ncbi.nlm.nih.gov/25366989/)). RFX5 co-associates with NF-Y at CCAAT arrays often without a canonical RFX site ([PMID: 26896797](https://pubmed.ncbi.nlm.nih.gov/26896797/)). CIITA/RFX5 double-deficient mice retain an inducible MHC class II pathway that is genetically independent of the known promoter complex ([PMID: 16254146](https://pubmed.ncbi.nlm.nih.gov/16254146/)). Taken together, these mean the RFX5-CIITA axis is the dominant but not the only route to MHC class II expression, and that RFX5 occupancy extends beyond the classical X box.

## Supported and refuted hypotheses

| Hypothesis | Status | Basis |
|---|---|---|
| RFX5 is the DNA-anchoring subunit of an enhanceosome, not a standalone activator | <i class="fa-solid fa-circle-check"></i> Supported | 1:1 X-box binding by monomeric RFX5; autoinhibition relieved by partners; separate C-terminal activation module; CIITA and NLRC5 both require RFX5 |
| The DNA-binding domain and RFXANK-docking motif are the most constrained regions | <i class="fa-solid fa-circle-check"></i> Supported | DBD exceeds rest of protein by 32.6 pp across 8 orthologs, Wilcoxon p = 0.0039; PxLPxI/L invariant to opossum |
| RFX5 is a general SXY-module factor, not class-II-specific | <i class="fa-solid fa-circle-check"></i> Supported | *Rfx5*-/- blocks NLRC5 recruitment and phenocopies *Nlrc5*-/- for MHC class I |
| RFX5 functions in the nucleus after cytoplasmic pre-assembly with RFXAP | <i class="fa-solid fa-circle-check"></i> Supported | NLS/NES mapping; RFX5 imports RFXAP but not RFX-B; conserved nuclear foci |
| RFX5 target promoters can be identified by X-box motif strength | <i class="fa-solid fa-circle-xmark"></i> Refuted | Full palindrome p = 0.345, r = 0.11; half site p = 0.463, r = 0.03; best half site in panel is a housekeeping gene |
| The RFX5 motif is distinct from its paralogs | <i class="fa-solid fa-circle-xmark"></i> Refuted | r = 0.97-0.99 against RFX1, RFX2, RFX3 |
| RFX5 is only an activator | <i class="fa-solid fa-scale-balanced"></i> Mixed | CIITA/RFX5 double-deficient mice reveal a repressive function of the RFX complex when CIITA is absent |

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> The promoter scan used 30 genes, the Ensembl canonical gene start as a proxy for the true transcription start site, and a JASPAR profile derived from ChIP-seq data that may be dominated by palindromic sites shared with RFX1-RFX3. With n = 30 the test excludes a large motif-strength effect but not a small one, and it says nothing about distal or intronic SXY modules.

<i class="fa-solid fa-triangle-exclamation"></i> The conservation analysis used one canonical sequence per species, a mix of reviewed (P48382, Q9JL61) and unreviewed entries, and pairwise rather than multiple alignment. Identity estimates in the fast-evolving C-terminal region are approximate, and a misannotated isoform in any unreviewed entry would inflate apparent divergence outside the DBD. The direction of the result is secure because the DBD exceeds the rest of the protein in all 8 orthologs without exception.

<i class="fa-solid fa-circle-question"></i> No structure exists of the complete RFX trimer bound to an intact SXY module together with CIITA or NLRC5, so the geometry of coactivator handoff is inferred from separate binary structures and from deletion mapping.

<i class="fa-solid fa-circle-question"></i> Whether the nucleosome-binding activity seen by cryo-EM makes RFX5 a genuine pioneer factor at closed MHC promoters in living cells is untested. The cryo-EM work used a reconstituted nucleosome and the eDBD fragment, not full-length RFX5 in a complex on native chromatin.

<i class="fa-solid fa-circle-question"></i> The repressive function of the RFX complex in CIITA-deficient cells has no assigned mechanism. Whether it involves recruitment of a corepressor, simple occlusion of the promoter, or the methylation-protection activity operating in reverse is unknown.

<i class="fa-solid fa-circle-question"></i> The relationship between the MHC function and the architectural function is unresolved. Whether the insulator-like behaviour at *Pcdha* and in A375 melanoma uses the same DNA-binding surface and the same trimeric complex, or a different RFX5-containing assembly, has not been tested.

<i class="fa-solid fa-triangle-exclamation"></i> The cancer and chromatin-architecture work rests on knockout cell lines (HEC-1-B, A375, HepG2) and on ENCODE/TCGA correlation. These are high-throughput or single-line results, weaker than the complementation and patient genetics that support the MHC function.

## Proposed follow-up experiments

<i class="fa-solid fa-flask"></i> **Separation-of-function alleles.** Build RFX5 variants that disrupt the PxLPxI/L motif (173-178) or the DNA-binding surface individually, knock them into a patient-derived RFX5-null B cell line, and measure HLA-DR restoration by flow cytometry alongside ChIP-qPCR for RFX5, CIITA and NLRC5 at *HLA-DRA*, *HLA-A* and *CD74*. This would test directly whether DNA binding and RFXANK docking can be uncoupled.

<i class="fa-solid fa-microscope"></i> **Cryo-EM of the full platform.** Reconstitute RFX5₂-RFXAP-RFXANK on a nucleosome wrapping an intact SXY module, with and without CIITA, and with and without CREB1 and NF-Y. The immediate question is whether CIITA contacts RFX5 alone or bridges RFX5, NF-Y and CREB1 simultaneously.

<i class="fa-solid fa-dna"></i> **Pioneer test.** Induce RFX5 in an RFX5-null cell line carrying a methylated, nucleosome-occluded *HLA-DRA* promoter and follow ATAC-seq, MNase-seq and bisulfite sequencing over hours. If RFX5 is a pioneer factor, accessibility should precede demethylation and precede CIITA recruitment.

<i class="fa-solid fa-magnifying-glass"></i> **Dissect the repressive function.** Perform RFX5 IP-mass spectrometry in CIITA-deficient versus CIITA-sufficient B cells to identify partners present only when the activator is absent, and test candidate corepressors by targeted knockdown with MHC class II readout.

<i class="fa-solid fa-chart-column"></i> **Widen the motif test.** Replace the 30-promoter scan with a genome-wide comparison of RFX5 ChIP-seq peaks against matched unbound sites carrying equally strong X boxes, scoring the full SXY spacing (S-X1-X2-Y) rather than the X box alone. The prediction from this work is that spacing and the presence of X2 and Y elements, not X1 score, will discriminate bound from unbound.

<i class="fa-solid fa-heart-pulse"></i> **Genotype-phenotype in patients.** The Turkish cohort found earlier presentation for RFX5 than for RFXANK mutations (p = 0.0008). Pooling the published RFX5 alleles (c.616G>C, c.715C>T, c.848_849del, c.116+1G>A) and testing each for residual transactivation in a complementation assay would establish whether leaky alleles explain the milder cases reported for CIITA and RFX5 ([PMID: 14574520](https://pubmed.ncbi.nlm.nih.gov/14574520/), [PMID: 11466404](https://pubmed.ncbi.nlm.nih.gov/11466404/)).


## Artifacts

- [OpenScientist final report](RFX5-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](RFX5-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](RFX5-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](RFX5-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](RFX5-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](RFX5-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](RFX5-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](RFX5-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](RFX5-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](RFX5-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](RFX5-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](RFX5-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](RFX5-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](RFX5-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](RFX5-deep-research-openscientist_artifacts/provenance_plot_6.png)
- [OpenScientist plot 7](RFX5-deep-research-openscientist_artifacts/provenance_plot_7.json)
![OpenScientist plot 7](RFX5-deep-research-openscientist_artifacts/provenance_plot_7.png)

## Citations

1. PMID:7744245
2. PMID:15461447
3. PMID:18723135
4. PMID:20732328
5. PMID:22649097
6. PMID:25001848
7. PMID:38996837
8. PMID:17279624
9. PMID:20637319
10. PMID:10779326
11. PMID:10938133
12. PMID:25811463
13. PMID:31549732
14. PMID:7594590
15. PMID:40744500
16. PMID:19620312
17. PMID:16452299
18. PMID:15210800
19. PMID:41796697
20. PMID:35051562
21. PMID:18252802
22. PMID:14701801
23. PMID:27451412
24. PMID:30084052
25. PMID:37470959
26. PMID:30170160
27. PMID:29527204
28. PMID:9491996
29. PMID:16254146
30. PMID:20013806
31. PMID:25740990
32. PMID:32952112
33. PMID:42177279
34. PMID:32883983
35. PMID:26896797
36. PMID:25366989
37. PMID:11244040
38. PMID:11258423
39. PMID:19274739
40. PMID:10825209
41. PMID:12663676
42. PMID:11003667
43. PMID:16166641
44. PMID:12498778
45. PMID:14574520
46. PMID:11466404