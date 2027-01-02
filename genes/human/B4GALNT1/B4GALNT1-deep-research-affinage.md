---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/B4GALNT1
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q00973
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 15
citation_count: 15
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for B4GALNT1 (human)

## Current model (mechanistic narrative)

B4GALNT1 encodes GM2 synthase, a Golgi glycosyltransferase that catalyzes the committed second step of complex ganglioside biosynthesis by transferring N-acetylgalactosamine onto GM3 and GD3, and loss of its function causes complete failure to make GM2 and downstream complex gangliosides with predictable accumulation of the GM3 precursor in affected patients [PMID:24103911, PMID:35775650]. Loss-of-function and disease-associated missense, splice-site, and frameshift variants abolish or near-abolish catalytic activity in cell-free and patient-cell assays, establishing this biosynthetic role as the molecular basis of a hereditary spastic paraplegia phenotype [PMID:30521973, PMID:35775650, PMID:39145292]. Crystal structures of the human homodimer show that the enzyme dynamically remodels its substrate-binding site during catalysis and uses hydrophobic surface loops to insert into the lipid bilayer for access to its lipid substrates, since mutating these loops to polar residues cripples lipid-substrate processing [PMID:40593514]. Beyond ganglioside synthesis, B4GALNT1 acts as a driver of tumor progression across multiple cancers: it stabilizes BACE1 against lysosomal degradation in a manner requiring cellular ganglioside biosynthesis rather than exogenous ganglioside addition [PMID:27687691], directly binds integrin ITGB1 to block its proteasomal degradation and activate FAK/AKT signaling [PMID:37965158], and signals through JNK/c-Jun/Slug and p38/JNK/HES4/SPP1 axes to promote migration, invasion, metastasis, and remodelling of the tumor immune microenvironment [PMID:33367717, PMID:39616302]. Its transcription is positively controlled by a p300/SMAD2/4 axis that concurrently degrades the repressor SP1 [PMID:bio_10.1101_2025.09.16.676212]. In the nervous system, reduced ganglioside content drives a Parkinson's-like phenotype in B4galnt1-haploinsufficient mice that is rescued by GM1 oligosaccharide [PMID:31852959], while the same synthase is the upstream source of toxic GM2 accumulation in a Tay-Sachs disease model [PMID:41803330].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0016740 transferase activity
- **localization:** GO:0005794 Golgi apparatus
- **pathway (Reactome):** R-HSA-1430728 Metabolism, R-HSA-162582 Signal Transduction
- **partners:** ITGB1, BACE1
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2013 | High | B4GALNT1 encodes GM2 synthase, the enzyme that catalyzes the second step in complex ganglioside biosynthesis. Mutations in B4GALNT1 result in absence of GM2 and predictable accumulation of its precursor GM3 in affected patients, establishing B4GALNT1 as essential for this biosynthetic step. | PMID:24103911 | Brain : a journal of neurology |
| 2018 | High | Mutant B4GALNT1 proteins from hereditary spastic paraplegia patients show near-complete or complete loss of enzymatic activity, as measured by cell-free in vitro enzyme assays and flow cytometry of GM2 expression in transfected cells. A 67 kDa protein band is produced by wild-type and most missense mutants, but premature termination or frameshift mutations abolish this. | PMID:30521973 | Neuroscience |
| 2016 | Medium | Expression of B4GALNT1 (introducing GM2/GD2/GM1 production) in human melanoma cells suppresses lysosomal degradation of BACE1 protein, leading to increased BACE1 accumulation in lipid rafts and enhanced β-site cleavage of APP. Exogenous addition of gangliosides did not recapitulate this effect, indicating the mechanism requires cellular ganglioside biosynthesis rather than membrane insertion. | PMID:27687691 | Scientific reports |
| 2020 | Medium | B4GALNT1 overexpression in GM2/GD2-negative melanoma cells (SH4), confirmed by HPLC to produce GM2/GD2, enhances anchorage-independent growth and cell motility in vitro, and promotes tumorigenesis and angiogenesis in vivo in NOD/Scid/IL2Rγ-null mice. RNA-Seq implicated periostin as a potential downstream mediator of angiogenesis and anchorage-independent growth. | PMID:31988291 | Scientific reports |
| 2021 | Medium | B4GALNT1 promotes LUAD cell migration, invasion, and tumor metastasis in mice through activation of the JNK/c-Jun/Slug signaling pathway, and this effect requires its enzymatic activity. | PMID:33367717 | Carcinogenesis |
| 2022 | Medium | Novel splice-site and missense (p.Arg519Pro) variants in B4GALNT1 cause loss of GM2 synthase function with no synthesis of GM2 or downstream complex gangliosides, as confirmed in patient-derived fibroblasts and cell models. | PMID:35775650 | American journal of medical genetics. Part A |
| 2024 | Medium | The B4GALNT1 variant p.Asp313Asn impairs binding to donor substrate UDP-GalNAc based on structural prediction, and in vitro enzyme assay confirms this variant protein has no GM2 synthase activity. Additional population variants with perturbed subcellular localization or <10% residual enzyme activity were identified. T cells from the patient lacked activation-induced ganglioside expression (cholera toxin binding). | PMID:39145292 | Frontiers in neuroscience |
| 2020 | Medium | Aminoglycoside treatment induces or enhances readthrough of premature termination codons (PTCs) in mutant B4GALNT1 genes (M4 and M2 variants), resulting in increased full-length protein production and restored GM2 expression, as demonstrated by immunoblotting and flow cytometry. AGC sequences flanking the PTC in M4 are critical for readthrough efficiency. | PMID:32282910 | Journal of biochemistry |
| 2023 | Medium | B4GALNT1 directly interacts (by co-immunoprecipitation) with the β subunit of integrin α2β1 (ITGB1), inhibiting its ubiquitin-independent proteasomal degradation, and also upregulates the integrin ligand THBS4, together resulting in activation of FAK and AKT signaling to promote HCC stemness and progression. | PMID:37965158 | JHEP reports : innovation in hepatology |
| 2025 | High | Crystal structures of human homodimeric B4GALNT1 reveal dynamic remodelling of the substrate binding site during catalysis. Hydrophobic surface loops flanking the active site can insert into the lipid bilayer, enabling access to lipid substrates; mutation of these loops from hydrophobic to polar residues severely compromises processing of lipid substrates. Molecular dynamics simulations support the membrane insertion mechanism. | PMID:40593514 | Nature communications |
| 2025 | Medium | Human recombinant B4GALNT1 was expressed and purified; its enzymatic activity was characterized in vitro using defined substrates, and selected synthetic compounds were shown to inhibit its activity. Protein modeling and substrate docking informed structural features relevant to catalysis and inhibitor design. | PMID:40942141 | Molecules (Basel, Switzerland) |
| 2024 | Medium | B4GALNT1 increases phosphorylation of HES4 via p38/JNK signaling in HCC tumor cells, elevating HES4 transcriptional activity, which upregulates SPP1 secretion, reshaping the tumor immune microenvironment by modulating tumor-associated macrophages (TAMs) and Th2 cells. Silencing B4GALNT1 enhanced anti-PD-1 efficacy in a mouse model. | PMID:39616302 | Molecular biomedicine |
| 2019 | Medium | The Parkinson's disease phenotype of B4galnt1+/- mice (reduced ganglioside content) is rescued by systemic administration of GM1 oligosaccharide, which reaches the brain and restores nigral tyrosine hydroxylase expression, striatal neurotransmitter levels, and reduces abnormal α-synuclein content, indicating the neurological phenotype results from reduced neuronal ganglioside content and loss of GM1 oligosaccharide interactions with membrane proteins. | PMID:31852959 | Scientific reports |
| 2026 | Medium | Triple knockout of Hexa, Neu3, and B4Galnt1 in mice prevents GM2 ganglioside accumulation (confirmed by molecular biology and immunohistochemistry), alleviates neuroinflammation and neuronal death, and extends lifespan by more than 18 months compared to Hexa/Neu3 double-knockout mice, establishing B4Galnt1 as the upstream synthase responsible for GM2 accumulation in this Tay-Sachs disease model. | PMID:41803330 | Neuromolecular medicine |
| 2025 | Medium | The histone acetyltransferase p300 acts as a pivotal positive regulator of B4GALNT1 (GM2 synthase) transcription: p300 causes acetylation-mediated degradation of the transcriptional repressor SP1 while simultaneously activating SMAD2/4 to directly promote B4GALNT1 gene transcription. This p300-SMAD-SP1 regulatory axis was identified by dCas9-based promoter proteome profiling and validated by p300 knockout, knockdown, and overexpression. | PMID:bio_10.1101_2025.09.16.676212 | bioRxiv |

## Citations

- PMID:24103911
- PMID:27687691
- PMID:30521973
- PMID:31852959
- PMID:31988291
- PMID:32282910
- PMID:33367717
- PMID:35775650
- PMID:37965158
- PMID:39145292
- PMID:39616302
- PMID:40593514
- PMID:40942141
- PMID:41803330
- PMID:bio_10.1101_2025.09.16.676212
