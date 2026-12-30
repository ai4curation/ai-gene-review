---
provider: asta
model: Asta Scientific Corpus Retrieval
cached: false
start_time: '2026-12-25T05:57:17.329560'
end_time: '2026-12-25T05:57:26.919408'
duration_seconds: 9.59
template_file: templates/gene_research_go_focused.md
template_variables:
  organism: human
  gene_id: NPR3
  gene_symbol: NPR3
  uniprot_accession: P17342
  protein_description: 'RecName: Full=Atrial natriuretic peptide receptor 3; AltName:
    Full=Atrial natriuretic peptide clearance receptor; AltName: Full=Atrial natriuretic
    peptide receptor type C; Short=ANP-C; Short=ANPR-C; Short=NPR-C; Flags: Precursor;'
  gene_info: Name=NPR3; Synonyms=ANPRC, C5orf23, NPRC;
  organism_full: Homo sapiens (Human).
  protein_family: Belongs to the ANF receptor family. .
  protein_domains: ANF_lig-bd_rcpt. (IPR001828); ANP_Clearance_Receptor. (IPR052612);
    ANPR/GUC. (IPR001170); Peripla_BP_I. (IPR028082); ANF_receptor (PF01094)
provider_config:
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    query_char_limit: 500
    paper_limit: 50
    snippet_limit: 20
    snippet_paper_limit: 50
    restrict_snippets_to_papers: false
    paper_fields: title,abstract,authors,year,url,venue,journal,tldr,publicationDate,citationCount,influentialCitationCount,externalIds
    publication_date_range: ''
    venues: ''
    inserted_before: ''
citation_count: 19
---

## Question

# Gene Research for Functional Annotation

## ⚠️ CRITICAL: Gene/Protein Identification Context

**BEFORE YOU BEGIN RESEARCH:** You MUST verify you are researching the CORRECT gene/protein. Gene symbols can be ambiguous, especially for less well-characterized genes from non-model organisms.

### Target Gene/Protein Identity (from UniProt):
- **UniProt Accession:** P17342
- **Protein Description:** RecName: Full=Atrial natriuretic peptide receptor 3; AltName: Full=Atrial natriuretic peptide clearance receptor; AltName: Full=Atrial natriuretic peptide receptor type C; Short=ANP-C; Short=ANPR-C; Short=NPR-C; Flags: Precursor;
- **Gene Information:** Name=NPR3; Synonyms=ANPRC, C5orf23, NPRC;
- **Organism (full):** Homo sapiens (Human).
- **Protein Family:** Belongs to the ANF receptor family. .
- **Key Domains:** ANF_lig-bd_rcpt. (IPR001828); ANP_Clearance_Receptor. (IPR052612); ANPR/GUC. (IPR001170); Peripla_BP_I. (IPR028082); ANF_receptor (PF01094)

### MANDATORY VERIFICATION STEPS:

1. **Check if the gene symbol "NPR3" matches the protein description above**
2. **Verify the organism is correct:** Homo sapiens (Human).
3. **Check if protein family/domains align with what you find in literature**
4. **If you find literature for a DIFFERENT gene with the same or similar symbol, STOP**

### If Gene Symbol is Ambiguous or You Cannot Find Relevant Literature:

**DO NOT PROCEED WITH RESEARCH ON A DIFFERENT GENE.** Instead:
- State clearly: "The gene symbol 'NPR3' is ambiguous or literature is limited for this specific protein"
- Explain what you found (e.g., "Found extensive literature on a different gene with the same symbol in a different organism")
- Describe the protein based ONLY on the UniProt information provided above
- Suggest that the protein function can be inferred from domain/family information

### Research Target:

Please provide a comprehensive research report on the gene **NPR3** (gene ID: NPR3, UniProt: P17342) in human.

The research report should be a detailed narrative explaining the function, biological processes, and localization of the gene product. Citations should be given for all claims.

You should prioritize authoritative reviews and primary scientific literature when conducting research. You can supplement
this with annotations you find in gene/protein databases, but these can be outdated or inaccurate.

We are specifically interested in the primary function of the gene - for enzymes, what reaction is catalyzed, and what is the substrate specificity? For transporters, what is the substrate? For structural proteins or adapters, what is the broader structural role? For signaling molecules, what is the role in the pathway.

We are interested in where in or outside the cell the gene product carries out its function.

We are also interested in the signaling or biochemical pathways in which the gene functions. We are less interested in broad pleiotropic effects, except where these elucidate the precise role.

Include evidence where possible. We are interested in both experimental evidence as well as inference from structure, evolution, or bioinformatic analysis. Precise studies should be prioritized over high-throughput, where available.

## Output

# Asta Literature Retrieval: Gene Research for Functional Annotation ⚠️ CRITICAL: Gene/Protein Identification Context BEFORE YOU BEGIN RESEARCH: Y...

This report is retrieval-only and is generated directly from Asta results.

- Papers retrieved: 19
- Snippets retrieved: 20

## Relevant Papers

### [1] Natriuretic Peptides in Post-mortem Brain Tissue and Cerebrospinal Fluid of Non-demented Humans and Alzheimer’s Disease Patients
- Authors: Simin Mahinrad, M. Bulk, I. V. van der Velpen, A. Mahfouz, W. V. van Roon-Mom et al.
- Year: 2018
- Venue: Frontiers in Neuroscience
- URL: https://www.semanticscholar.org/paper/ba75fe064335ff1190465b74a0c6f765367629a8
- DOI: 10.3389/fnins.2018.00864
- PMID: 30534047
- PMCID: 6275179
- Citations: 23
- Influential citations: 1
- Summary: The results showed that NP and NPR genes were ubiquitously expressed throughout the brain in healthy humans and were present in various cellular structures including in neurons, astrocyte-like structures, and cerebral vessels in both AD patients and non-demented controls.
- Evidence snippets:
  - Snippet 1 (score: 0.795)
    > intracellular concentration of cyclic guanosine monophosphate which is the main mediator of the biological activities of NP. NPR-C is a clearance receptor. ANP, atrial natriuretic peptide; BNP, brain natriuretic peptide; NPR-A, natriuretic peptide receptor A; NPR-C, natriuretic peptide receptor C; GTP, guanosine triphosphate; cGMP, cyclic guanosine monophosphate.
    > protein, Gene ID 4882) and natriuretic peptide receptor 3 (NPR3, encodes NPR-C protein, Gene ID 4883).
  - Snippet 2 (score: 0.762)
    > To investigate the gene expression of NP and NPR in the brain, we used BrainScope (Huisman et al., 2017). 1 BrainScope is a web-portal for visual analysis of gene expression in the brain of healthy humans, based on data from the Allen Human Brain Atlas (Hawrylycz et al., 2012;Hawrylycz et al., 2015). 2 The Allen Human Brain Atlas provides the mRNA expression of about 20,000 genes using six healthy adult donors (age range 24 to 57 years). Gene expression was measured with a customized micro-array chip using ∼3,700 samples taken from anatomically annotated regions of the brain. From this data, BrainScope uses 105 expression values per gene corresponding to anatomically annotated brain regions that were sampled for all the six donors. The expression values were averaged to provide a single expression value for each sample across the individuals (Huisman et al., 2017). Accordingly, we used BrainScope to explore the expression of the following genes: natriuretic peptide A (NPPA, encodes ANP protein, Gene ID 4878), natriuretic peptide B (NPPB, encodes BNP protein, Gene ID 4879), natriuretic peptide C (NPPC, encodes CNP protein, Gene ID 4880), natriuretic peptide receptor 1 (NPR1, encodes NPR-A protein, Gene ID 4881), natriuretic peptide receptor 2 (NPR2, encodes NPR-B FIGURE 1 | Schematic presentation of the ligand preference of natriuretic peptide receptors. Natriuretic peptides bind to three transmembrane receptors, namely NPR-A, NPR-B, and NPR-C. ANP and BNP bind to NPR-A; CNP binds to NPR-B and all the NP (ANP, BNP, and CNP) bind to NPR-C. Activation of the NPR increases the intracellular concentration of cyclic guanosine monophosphate which is the main mediator of the biological activities of NP. NPR-C is a clearance receptor. ANP, atrial natriuretic peptide; BNP, brain natriuretic peptide; NPR-A, natriuretic peptide

### [2] OpenProt 2.0 builds a path to the functional characterization of alternative proteins
- Authors: Sebastien Leblanc, F. Yala, Nicolas Provencher, Jean-François Lucier, Maxime Lévesque et al.
- Year: 2023
- Venue: Nucleic Acids Research
- URL: https://www.semanticscholar.org/paper/28dae7bc0d9fcd718dae3a32c084b621b875b9b4
- DOI: 10.1093/nar/gkad1050
- PMID: 37956315
- PMCID: 10767855
- Citations: 55
- Influential citations: 5
- Summary: Improvements in this update are largely the result of user feedback and include the prediction of structure, subcellular localization, and intrinsic disorder, using cutting-edge algorithms based on machine learning techniques.
- Evidence snippets:
  - Snippet 1 (score: 0.766)
    > The search query can include a gene name, a protein, or a transcript accession from UniProt, RefSeq NCBI, Ensembl, or OpenProt. When searching for a gene name, the search results page displays all proteins associated with this gene, including the proteins already annotated in UniProt, RefSeq, and Ensembl, as well as AltProts and novel isoforms predicted by OpenProt. Proteins are sorted according to experimental evidence and transcripts that encode more than one protein for which a certain level of evidence is available are marked by an icon to indicate their likely multi-coding status (Figure 4 A). The level of evidence required for each protein is at least 2 unique peptides detected in the MS dataset or 1 peptide plus one detection in a Ribo-seq dataset. From the search results page a details page displaying the functional annotations for each protein can be accessed. Figure 4 B shows the summary tab of the details page for protein A0A823ADP9, previously annotated by OpenProt with the accession ID IP_243680 and now annotated by UniProtKB. Thus, protein A0A823ADP9 is a second reference protein coded by the FUS gene.

### [3] Proteomic Analysis of Urine from California Sea Lions (Zalophus californianus): A Resource for Urinary Biomarker Discovery
- Authors: B. Neely, K. Prager, A. Bland, Christine Fontaine, F. Gulland et al.
- Year: 2018
- Venue: Journal of proteome research
- URL: https://www.semanticscholar.org/paper/3b540119a3b93439707d4158978fc3535a1152bf
- DOI: 10.1101/336867
- PMID: 30113852
- PMCID: 7607554
- Citations: 19
- Influential citations: 1
- Summary: This study represents a foundation from which to explore the clinical use of urinary protein markers in California sea lions, and found that urinary proteins associated with the renin-angiotensin system were depressed, including neprilysin.
- Evidence snippets:
  - Snippet 1 (score: 0.722)
    > Leptospirosis associated with renal failure leads to a hypernatremic state in sea lions, therefore we extracted information regarding natriuretic proteins from the urine data for description. The following natriuretic proteins were identified: guanylin (HGNC gene symbol GUCA2A), uroguanylin (alternative name, guanylate cyclase activator 2B; HGNC gene symbol GUCA2B), C-type natriuretic peptide (HGNC gene symbol NPPC), natriuretic peptides A (HGNC gene symbol NPPA), and natriuretic peptides B (HGNC gene symbol NPPB). Only guanylin was significantly elevated in sea lions from the Lepto group.

### [4] Structure-Aware Mycobacterium tuberculosis Functional Annotation Uncloaks Resistance, Metabolic, and Virulence Genes
- Authors: Samuel J. Modlin, A. Elghraoui, Deepika Gunasekaran, A. Zlotnicki, Nicholas A. Dillon et al.
- Year: 2021
- Venue: mSystems
- URL: https://www.semanticscholar.org/paper/76ff9a62b36b32cc10e46e71ffd4dd90344e4706
- DOI: 10.1128/mSystems.00673-21
- PMID: 34726489
- PMCID: 8562490
- Citations: 18
- Summary: This work systematically updates the functional genome annotation of Mycobacterium tuberculosis virulent type strain H37Rv and identifies hundreds of high-confidence candidates for mechanisms of antibiotic resistance, virulence factors, and basic metabolism and other functions key in clinical and basic tuberculosis research.
- Evidence snippets:
  - Snippet 1 (score: 0.699)
    > 3. Fig. S2B -match/mismatch colours mixed up? (I think match should be teal and mismatch -red?) 4. Line 162-163: Rv1430 is in UniProt (EC 3.1.1.-) and has been present in Uniprot since version 45 of the gene record: https://www.uniprot.org/uniprot/L7N697. I presume you had conducted your literature analysis before the UniProt entry was updated to include the EC code, so maybe you can add the dates when the data was retrieved from UniProt and other databases you used in the Materials and Methods section? 5. Supplementary text, p. 9, first paragraph. I believe that an unrelated fragment of text was copy-pasted into the second sentence of the paragraph ("Many mutations that altered bacterial clearance...") 6. Supplementary text, p. 12, final paragraph. It should be Rv1191, not Rv1191c. Could you also add a short explanation why you believe it should be classified as a cathepsin (what protein did you transfer this annotation from)?
    > Reviewer #3 (Comments for the Author):
    > In this manuscript, Modlin et al., attempt to tackle the problem of assigning functions to ~1700 hypothetical and/or underannotated genes in the Mycobacterium tuberculosis H37Rv (Mtb) genome. Rapid and accurate annotation of microbial genomes is indeed a very critical and under appreciated part of microbial ecophysiology. This step is especially crucial for pathogenic organisms such as Mtb where accurate functional annotation of these hypothetical proteins could unravel mechanisms which could act as drug targets. The authors employed a two-pronged strategy to define a set of these unannotated or under-annotated genes and to then provide possible functions for many of these genes. First, they undertook a large-scale manual curation of literature to assign functions (including EC numbers for enzymatic functions) to ~575 genes.

### [5] A Transcriptomics-Based Meta-Analysis Combined With Machine Learning Identifies a Secretory Biomarker Panel for Diagnosis of Pancreatic Adenocarcinoma
- Authors: Indu Khatri, M. Bhasin
- Year: 2020
- Venue: Frontiers in Genetics
- URL: https://www.semanticscholar.org/paper/eb10b7870de33bc3ed39b63f51754fec17b111ef
- DOI: 10.3389/fgene.2020.572284
- PMID: 33133160
- PMCID: 7511758
- Citations: 24
- Influential citations: 2
- Summary: The 9-gene classifier can not only clearly discriminate between better and poor survivors but can also precisely discriminate PDAC from chronic pancreatitis, and thus will also facilitate risk stratification upon validation in clinical trials.
- Evidence snippets:
  - Snippet 1 (score: 0.693)
    > To identify a non-invasive predictor based on genes with secretory potential, we selected genes that had signal peptide for secretory proteins with no transmembrane segments (noTM).
    > The Biomart package in R (Durinck et al., 2005) with quering the gene symbols to SignalP database facilitated the analysis. The Ensembl Biomart database enables users to retrieve a vast diversity of annotation data for specific organisms. After loading the library, one can connect to either public BioMart databases (Ensembl, COSMIC, Uniprot, HGNC, Gramene, Wormbase and dbSNP mapped to Ensembl) or local installations of these. One set of functions can be used to annotate identifiers such as Affymetrix, RefSeq and Entrez-Gene, with information such as gene symbol, chromosomal coordinates, OMIM and Gene Ontology or vice-versa.

### [6] Improving GENCODE reference gene annotation using a high-stringency proteogenomics workflow
- Authors: J. Wright, Jonathan M. Mudge, H. Weisser, M. Barzine, J. Gonzalez et al.
- Year: 2016
- Venue: Nature Communications
- URL: https://www.semanticscholar.org/paper/0dff06b049c051ca69130a83e27e96b1fa7d79ef
- DOI: 10.1038/ncomms11778
- PMID: 27250503
- PMCID: 4895710
- Citations: 75
- Influential citations: 4
- Summary: A priority annotation score to rank identifications is proposed and how proteogenomics evidence can be interpreted and what additional information substantiates protein-coding potential for annotation is suggested.
- Evidence snippets:
  - Snippet 1 (score: 0.687)
    > iological and biomedical research relies on complete accurate and consistent annotation of genes and their products. However, identifying and annotating functional elements in the human genome is a persistent challenge. Despite intensive study, especially in identifying protein-coding genes, our understanding of the genome is far from complete, particularly with regard to non-coding RNAs, alternatively spliced transcripts and regulatory sequences. The GENCODE consortium is carrying out the annotation of all gene features in the reference human genome 1 . The annotation combines computational analysis, targeted experimental evidence and manual curation approaches to produce high-accuracy genome annotations for protein-coding genes, long non-coding RNAs (lncRNA) and pseudogenes. The reference gene set produced by GENCODE is the default gene set available in Ensembl.
    > A key goal of genome annotation is to describe a complete list of protein-coding genes. For many genes, confirmation of coding potential and the definition of the exact gene structure are not trivial 2 . Automated algorithms utilize comparative genomics methods such as phyloCSF 3 to score transcript-coding potential while annotation groups incorporate antibody tagging 4 and mass spectrometry [5][6][7] proteogenomic experiments. GENCODE release (V22) contains only 19,814 protein-coding genes, decreasing from over 20,600 protein-coding loci in release V7. This fundamental refinement can mainly be attributed to improved comparative and proteomics analysis methods that have indicated transcripts with poor coding potential for removal from the reference gene set. 8 igh-quality peptides from large-scale proteomics experiments confirm coding potential, especially for genes and transcripts where there is little other supporting evidence 9,10 . Proteomics experiments only identify a fraction of detectable peptides. A peptide may not be detected if it is not amenable to the methods used or if the corresponding protein is not expressed in detectable quantities in the tissue type analysed. This means that while reliably identified peptides verify protein-coding potential, the lack of corresponding peptides does not prove a transcript is not translated.

### [7] Structure of the bovine atrial natriuretic peptide receptor (type C) gene.
- Authors: T. Saheki, Takeshi Mizuno, T. Iwata, Yasuyoshi Saito, Toru Nagasawa et al.
- Year: 1991
- Venue: The Journal of biological chemistry
- URL: https://www.semanticscholar.org/paper/1e4ecc10e304c17297470b79ef7d39e26eb74148
- DOI: 10.1016/s0021-9258(18)99136-2
- PMID: 1645726
- Citations: 26
- Influential citations: 1
- Summary: Structural features suggest that the organization of the ANP receptor gene reflects the domain structure of the receptor, which appears to exist as a single copy in the haploid genome.
- Evidence snippets:
  - Snippet 1 (score: 0.678)
    > The bovine gene encoding the type C atrial natriuretic peptide (ANP) receptor was isolated and characterized. The gene appears to exist as a single copy in the haploid genome and is comprised of eight exons distributed over more than 85 kilobases. The transcription start site was identified by primer extension and ribonuclease protection assay. A "TATA" box-like sequence was found just upstream of the start site (at position -32); however, no CAAT box was apparent. Exon boundaries of the ANP receptor gene correlated well with the functional domain boundaries of the receptor protein; for example, exon 1 contains coding information for a large proportion of the ANP-binding domain and the transmembrane and cytoplasmic domains are encoded by separate exons, namely by exon 7 and exon 8, respectively. These structural features suggest that the organization of the ANP receptor gene reflects the domain structure of the receptor.

### [8] Natriuretic Peptide Receptor-3 Gene (NPR3) Nonsynonymous Polymorphism Results in Significant Reduction in Protein Expression Because of Accelerated Degradation
- Authors: N. Pereira, D. Lin, Linda L. Pelleymounter, I. Moon, Gail A. Stilling et al.
- Year: 2013
- Venue: Circulation. Cardiovascular genetics
- URL: https://www.semanticscholar.org/paper/dc2efc084d78b54b3c3e6562f70a6a9e997f422f
- DOI: 10.1161/CIRCGENETICS.112.964742
- PMID: 23493048
- PMCID: 3685298
- Citations: 16
- Summary: Multiple novel NPR3 genetic polymorphisms were identified in 3 ethnic groups, and structural modeling confirmed that the Arg146 variant protein was not compatible with wild-type conformation and could result in protein misfolding or instability.
- Evidence snippets:
  - Snippet 1 (score: 0.671)
    > Natriuretic Peptide Receptor-3 Gene (NPR3) Nonsynonymous Polymorphism Results in Significant Reduction in Protein Expression Because of Accelerated Degradation

### [9] Midregional pro-atrial natriuretic peptide, an important member of the natriuretic peptide family: potential role in diagnosis and prognosis of cardiovascular disease
- Authors: Karolina Idzikowska, Marzenna Zielińska
- Year: 2018
- Venue: The Journal of International Medical Research
- URL: https://www.semanticscholar.org/paper/5f5302f5f20c9dde67aac67b07edfb8fa19aef90
- DOI: 10.1177/0300060518786907
- PMID: 30027789
- PMCID: 6134641
- Citations: 33
- Summary: The aim of this study was to elucidate the wide roles of MR-proANP, which can be analyzed because of the development of a new sandwich immunoassay, and to determine the possible diagnostic and prognostic implications of Mr-pro ANP on cardiovascular disease and other disorders.
- Evidence snippets:
  - Snippet 1 (score: 0.668)
    > Guanylyl cyclase receptors. Natriuretic peptides act by affecting membrane receptors on the surface of target cells. There are three types of these receptors: natriuretic peptide receptor (NPR)-A, NPR-B, and NPR-C. NPR-A shows the highest binding affinity to ANP with lower affinity to BNP and CNP, whereas NPR-B binds mainly CNP and to a lesser extent to ANP and BNP. The highest expression of the NPR-A gene can be found in the heart, blood vessels, kidneys, adrenal glands, and lungs, whereas the NPR-B gene is mainly expressed in the brain. 1 NPR-A and NPR-B are transmembrane proteins that belong to the family of guanylate cyclase-associated receptors. After ligand binding by the receptor, guanosine triphosphate is converted to cyclic guanosine monophosphate, starting the signal cascade in the cell that translates into the physiological effects of natriuretic peptides. 1 triuretic peptide clearance receptor. NPR-C is regarded as the elimination receptor because its main action is removal of natriuretic peptides from the blood circulation (the ligand-NPR-C complex is subjected to internalization and degradation). Natriuretic peptides can also be removed by neutral endopeptidase, which is present in the blood vessels and kidneys. 1 The action of ANP at cells is presented in Figure 3.

### [10] CellPhoneDB: inferring cell–cell communication from combined expression of multi-subunit ligand–receptor complexes
- Authors: M. Efremova, M. Vento-Tormo, S. Teichmann, R. Vento-Tormo
- Year: 2020
- Venue: Nature Protocols
- URL: https://www.semanticscholar.org/paper/6a3b3e4a2eebc3fad3b03ee6d8228264247abbc8
- DOI: 10.1038/s41596-020-0292-x
- PMID: 32103204
- Citations: 3113
- Influential citations: 358
- Summary: The structure and content of CellPhoneDB is outlined, procedures for inferring cell–cell communication networks from single-cell RNA sequencing data are provided and a practical step-by-step guide to help implement the protocol is presented.
- Evidence snippets:
  - Snippet 1 (score: 0.666)
    > CellPhoneDB stores ligand-receptor interactions, as well as other properties of the interacting partners, including their subunit architecture and gene and protein identifiers. To create the content of the database, four main .csv data files are required: gene_input.csv, protein_input.csv, complex_input.csv and interaction_input.csv (Fig. 4).
    > gene_input Mandatory fields are 'gene_name', 'uniprot', 'hgnc_symbol' and 'ensembl'. This file is critical for establishing the link between the scRNA-seq data and the interaction pairs stored at the protein level. It includes the following gene and protein identifiers: (i) gene name ('gene_name'), (ii) UniProt identifier ('uniprot'), (iii) HUGO Nomenclature Committee (HGNC) symbol ('hgnc_symbol') and (iv) gene Ensembl identifier (ENSG) ('ensembl'). To create this file, lists of linked proteins and gene identifiers are downloaded from UniProt and merged using gene names. Several rules need to be considered when merging the files • UniProt annotation prevails over the gene Ensembl annotation when the same gene Ensembl identifier points toward different UniProt identifiers. • UniProt and Ensembl lists are also merged by their UniProt identifier, but this information is used only when the UniProt or Ensembl identifier is missing in the original list merged by gene name. • If the same gene name points toward different HGNC symbols, only the HGNC symbol matching the gene name annotation is considered. • Only one HLA isoform is considered in our interaction analysis, and it is stored in a manually HLA-curated list of genes, named HLA_curated.
    > protein_input Mandatory fields are 'uniprot' and 'protein_name'.

### [11] Integrative Bioinformatics Analysis of Proteins Associated with the Cardiorenal Syndrome
- Authors: Irmgard Mühlberger, Konrad Moenks, Andreas Bernthaler, Christine Jandrasits, B. Mayer et al.
- Year: 2010
- Venue: International Journal of Nephrology
- URL: https://www.semanticscholar.org/paper/2e8d68d406bf7c3869ffb739a2c7b74c8468c558
- DOI: 10.4061/2011/809378
- PMID: 21188212
- PMCID: 3003974
- Citations: 8
- Summary: An integrated analysis of identified features pinpointed a protein interaction network involving mediators of hemodynamic change and an accumulation of features associated with the endothelin and VEGF signaling pathway that may function as novel therapeutic targets.
- Evidence snippets:
  - Snippet 1 (score: 0.666)
    > In this work, we provide a comprehensive list of genes/proteins associated with the cardiorenal syndrome identified on the basis of a literature mining approach. On the basis of 825 articles identified in the context of CRS, 280 unique genes could be identified and were further characterized with respect to molecular function, biological processes, cellular pathways, subcellular location, tissue-specific expression, as well as on the level of protein interaction networks. The most frequently reported genes are involved in blood pressure regulating systems, particularly in the reninangiotensin system (REN, AGT, ACE), as well as in the antagonistic natriuretic peptide system (NPPA, NPPB). Enriched molecular functions include "receptor binding" and "receptor activity". Of special note in this context are again players of the natriuretic peptide system, namely, the two ligands NPPA and NPPB and its receptor NPR3. Tissuespecific expression patterns of these molecules showed that NPPA and NPPB are mainly expressed in the heart, whereas their receptor NPR3 is highly expressed in kidney tissue, suggesting that this regulatory system is part of the cross-talk between the kidney and the cardiovascular system.

### [12] A high-quality genome for the slender anole (Anolis apletophallus): an emerging model for field studies of tropical ecology and evolution
- Authors: R. Pirani, C. Arias, Kristin L. Charles, Albert K. Chung, J. D. Curlis et al.
- Year: 2023
- Venue: G3: Genes|Genomes|Genetics
- URL: https://www.semanticscholar.org/paper/3856bf1b43601b80987242d1858d505dd3167fd1
- DOI: 10.1093/g3journal/jkad248
- PMID: 37875105
- PMCID: 10755174
- Citations: 6
- Influential citations: 1
- Summary: This new reference genome for the slender anole is one of the most complete genomes of any anole assembled to date and should facilitate deeper studies of slender anole evolution, as well as broader scale comparative genomic studies of both mainland and island species.
- Evidence snippets:
  - Snippet 1 (score: 0.663)
    > MAKER, SNAP, and AUGUSTUS (with intron-exon boundary hints provided from RNA-seq) were then used to predict genes in the repeat-masked reference genome. To help guide the prediction process, Swiss-Prot peptide sequences from the UniProt database were downloaded and used in conjunction with the protein sequences from A. carolinensis, L. agilis, and Z. vivipara to generate peptide evidence in the MAKER pipeline. Only genes that were predicted by both SNAP and AUGUSTUS were retained in the final gene sets. To assess the quality of gene prediction, Annotation Edit Distance (AED) scores were generated for each of the predicted genes as part of the MAKER pipeline. Fourth, we curated the genome manually, during which we verified and corrected a preselected list of genes. We preselected genes that are biologically relevant for our focal species and our current research, such as arginyl-tRNA synthetase (RARS), heat shock protein family (HSP40), heat shock protein family A (HSP70), and the heat shock protein 90 (HSP90). Lastly, genes were further characterized for their putative function by performing a BLAST search of the peptide sequences against the UniProt database. tRNA were predicted using the software tRNAscan-SE (version 2.05).

### [13] Avian Immunome DB: an example of a user-friendly interface for extracting genetic information
- Authors: Ralf C. Mueller, Nicolai Mallig, J. Smith, Lél Eöery, R. Kuo et al.
- Year: 2020
- Venue: BMC Bioinformatics
- URL: https://www.semanticscholar.org/paper/b894d9ca8ea2d653bf1711a0c67dab71d054487c
- DOI: 10.1186/s12859-020-03764-3
- PMID: 33176685
- PMCID: 7661159
- Citations: 7
- Summary: The Avian Immunome DB (Avimm) for easy gene property extraction as exemplified by avian immune genes is presented and described, which contains 1170 distinct avian immune genes with canonical gene symbols and 612 synonyms across 363 bird species.
- Evidence snippets:
  - Snippet 1 (score: 0.659)
    > Ever since the advent of commercial next-generation sequencing platforms in the early 2000s with its associated decrease in sequencing costs [1], the number of DNA sequences increased considerably [2]. Generally, these data become publicly accessible in databases provided by projects focussing on different aspects of biological sequence information [3,4]. Ensembl [5] and NCBI [6] for instance, have a strong focus on genome annotation with the help of RNA transcript information while UniProt has a pronounced emphasis on protein-coding genes and biological function of proteins. UniProt's records are either based on manually annotated, non-redundant protein sequences (SwissProt) or on highquality computationally analysed records, which are enriched with automatic annotation (TrEMBL) [7]. Relying on accurate genome annotations and protein descriptions, Gene Ontology (GO) [8,9] categorises gene products and fits them into a computational model of biological systems. Their assignment deploys a controlled vocabulary, so-called GO terms, to link genes and gene products to biological processes, cellular components, or molecular functions.
    > However, genome annotation is not standardised, and each service provider uses their own custom-built annotation pipelines. As a consequence, this often leads to ambiguity in gene names during genome annotation with different gene symbols being given to the same gene or the same gene symbol being given to different, but similar genes. Additionally, since the pre-existing wealth of sequencing information relies on model organisms like human and mouse, there is a strong bias in gene symbols towards those chosen for these species. Particularly for model species, this issue has been partially addressed, for example by the Human Genome Organisation (HUGO) Gene Nomenclature Committee (HGNC) [10], the Vertebrate Gene Nomenclature Committee (VGNC) [11], or the Chicken Gene Nomenclature Consortium [12]. However, this neither guarantees that gene names are harmonised among these consortia, nor does it keep researchers from assigning alternative gene symbols in their annotations, especially when working with non-model species.

### [14] Genetic Ablation and Guanylyl Cyclase/Natriuretic Peptide Receptor-A: Impact on the Pathophysiology of Cardiovascular Dysfunction
- Authors: K. Pandey
- Year: 2019
- Venue: International Journal of Molecular Sciences
- URL: https://www.semanticscholar.org/paper/f4196e5e5d46ce18a6263c487619babe1e890b8d
- DOI: 10.3390/ijms20163946
- PMID: 31416126
- PMCID: 6721781
- Citations: 23
- Influential citations: 1
- Summary: This review describes how Npr1 gene targeting in mice has contributed to knowledge of the roles of NPs and NPRs in dose-dependently regulating hypertension and cardiovascular events, thus generating the notion that certain alleles can confer resistance to hypertension and heart disease.
- Evidence snippets:
  - Snippet 1 (score: 0.655)
    > ANP, atrial natriuretic peptide; BNP, brain natriuretic peptide; CNP, C-type natriuretic peptide; LBD, ligand binding domain; TMD, transmembrane domain; JMD, juxtamembrane domain; KHD, kinase like homology domain; DD, dimerization domain; GCD, guanylyl cyclase catalytic domain; IP 3 , inositol trisphosphate; PKG, cGMP-dependent protein kinase or protein kinase G; PDE, phosphodiesterase; CNG, gated-ion channel; MAPKs, mitogen-activated protein kinase; NF-κB, nuclear factor kappa B.
    > Gaining insight into the intricacies of the ANP-BNP/NPRA/cGMP signaling system is of pivotal importance for understanding both receptor biology and the pathology of disease conditions arising from abnormal hormone-receptor interplay. It has been demonstrated that binding of ANP and BNP to the extracellular ligand-binding domain of NPRA causes a conformational change, thereby transmitting the signal to the intracellular carboxyl-terminal GC catalytic region, which produces second-messenger cGMP from substrate GTP in target cells and tissues [16,25,30]. Earlier studies focused on elucidating the biochemical and molecular nature of the function of GC-A/NPRA [10,[38][39][40]. Both cultured cells in vitro and gene-targeted (gene-knockout and gene-duplication) mouse models in vivo have been used to gain understanding of the NPs and their receptors to delineate their normal and abnormal control of pathophysiological processes in hypertension and cardiovascular disease states. Although there has been a strong focus on the functional roles of ANP, BNP, and NPRA in cardiovascular, endocrine, and renal homeostasis, in-depth studies are still needed to identify their potential molecular targets in cardiovascular diseases states. It is expected that ongoing and future studies on natriuretic peptides and their receptors will provide with new therapeutic targets and novel loci for the control and treatment of hypertension, cardiovascular events, and neurological dysfunction.

### [15] Borrelia burgdorferi-Induced Changes in the Class II Self-Immunopeptidome Displayed on HLA-DR Molecules Expressed by Dendritic Cells
- Authors: Maria G. Gutierrez-Hoffmann, Robert N. O'Meally, R. Cole, E. Tiniakou, E. Darrah et al.
- Year: 2020
- Venue: Frontiers in Medicine
- URL: https://www.semanticscholar.org/paper/9645f7a92e18697b3d0a6bb689bdb1f1e5efb488
- DOI: 10.3389/fmed.2020.00568
- PMID: 33043033
- PMCID: 7524959
- Citations: 11
- Influential citations: 1
- Summary: Findings reveal that the HLA-DR-bound self-immunopeptidome presented by mo-DCs is dynamic in nature and changes with activation state reflective of cellular function, which is relevant to basic understanding of pathogen-induced changes in monocyte-derived dendritic cell function, and the mechanisms involved in infection-induced autoimmune illnesses such as Lyme arthritis.
- Evidence snippets:
  - Snippet 1 (score: 0.652)
    > We used DAVID's functional annotation tool to cluster parent proteins identified from all donors and all stimulation conditions into biologically similar terms (16,17). Accordingly, unique RefSeq protein accession numbers for identified source proteins were converted into UniProt accession identifiers that were categorized into shared cellular compartments and biological processes (15). First, we analyzed those 2,460 proteins that were common peptide sources in all conditions (Figure 4).
    > Conversion of these 2,460 protein identifiers to gene annotations added redundancy to the listing as a result of protein isoforms. Consequently, we removed all duplicate genes and analyzed 1,852 unique gene identifiers. Binning of gene sets into cellular compartments resulted in 18 functional annotation clusters (Figure 5A). Top clusters were enriched with genes found in extracellular vesicles or exosomes; cell-cell adherens or anchoring junctions; focal adhesions; cytoplasmic, membranebound vesicles; membrane regions, microdomains or rafts; and integral and intrinsic components of the lumenal side of the endoplasmic reticulum membrane. Similar settings were used for clustering of gene sets into biological processes, yielding 186 functional annotation clusters (Figure 5B). Top clusters in this enrichment analysis included antigen processing and presentation; interspecies interaction between organisms or multi-organism cellular processes; antigen processing and presentation of peptide or polysaccharide antigen via MHC class II, movement of cell or subcellular components; immune response-regulating signaling pathways; catabolic processes; and establishment of protein localization or protein transport. Notably, enriched cellular compartments reflect the biological processes commonly taking place inside the cell. For example, antigen processing and presentation of peptides, which takes place in cytoplasmic, membrane-bound vesicles and with molecules that are integral components of the lumenal side of the endoplasmic reticulum membrane, was the top biological process among all donors and all stimuli. These results strongly suggest that common biological processes in mo-DCs require extensive cellular membrane involvement from numerous compartments.

### [16] The Guanylyl Cyclase-deficient Mouse Defines Differential Pathways of Natriuretic Peptide Signaling*
- Authors: M. J. Lopez, D. Garbers, M. Kuhn
- Year: 1997
- Venue: The Journal of Biological Chemistry
- URL: https://www.semanticscholar.org/paper/0e08a55f5a96761d237be8dea35878859939cc30
- DOI: 10.1074/jbc.272.37.23064
- PMID: 9287305
- Citations: 98
- Influential citations: 5
- Summary: Two natriuretic peptides (ANP, BNP) act through GC-A whereas another (CNP) acts through another receptor to regulate blood pressure, suggesting that this peptide acted through a receptor other thanGC-A.
- Evidence snippets:
  - Snippet 1 (score: 0.649)
    > Three peptides of similar structure have been named natriuretic peptides: atrial natriuretic peptide (ANP), 1 B-type natriuretic peptide (BNP), and C-type natriuretic peptide (CNP). The three peptides are characterized by a 17-amino acid disulfide ring which contains a number of invariant amino acids (1,2). Synthesis of the peptides occurs in various regions of the body, but ANP and BNP appear to be synthesized principally in the heart and to circulate, whereas CNP is not found in appreciable amounts in the blood and, therefore, may act locally (2). Members of the guanylyl cyclase family (the ANP clearance receptor is considered a truncated member) appear to represent the receptors for these peptides (1,2). These plasma membrane forms of guanylyl cyclase are predicted to contain highly conserved intracellular protein kinase-like and cyclase catalytic domains, a single transmembrane segment, and a more variable extracellular ligand-binding domain. ANP and BNP bind with highest affinity to guanylyl cyclase-A (GC-A) and CNP with highest affinity to guanylyl cyclase-B (GC-B) (3)(4)(5)(6)(7). In addition to these cyclases, the receptor for heat-stable enterotoxins (8) and four presumed orphan cyclase receptors have been discovered in the mammal (9 -11, 13). 2 Recently, Yu et al. (14) have found at least 29 guanylyl cyclase sequences in Caenorhabditis elegans, many of which are expressed in sensory neurons, and thus guanylyl cyclases other than GC-A or GC-B, which can mediate the actions of the 17-amino acid natriuretic peptide-like structures, may exist. Gene disruption offers one potential powerful method by which to address the functions of a particular receptor, and here we make use of a mouse genetic model where the GC-A gene is disrupted.

### [17] An Evidence-Grounded Research Assistant for Functional Genomics and Drug Target Assessment
- Authors: K. Sokolova, Dmitri Kosenkov, Keerthana Nallamotu, Sanketh Vedula, Daniil Sokolov et al.
- Year: 2025
- Venue: bioRxiv
- URL: https://www.semanticscholar.org/paper/f0e30abe5851db793b59fe0d3ce41c67124f3d96
- DOI: 10.64898/2025.12.30.697073
- PMID: 41502944
- PMCID: 12773016
- Citations: 5
- Summary: Alvessa is introduced, an evidence-grounded agentic research assistant designed around verifiability that substantially improves accuracy relative to general-purpose language models and performs comparably to coding-centric agents while producing fully traceable outputs.
- Evidence snippets:
  - Snippet 1 (score: 0.641)
    > Extract gene symbols and drug names from the message, but only if they appear verbatim in the input. Reply with a dictionary of entities, without any additional text. It must be a valid JSON object with two keys: drugs and genes.
    > Example question: Is HER2 or PTEN a drug target of neratinib in breast cancer? Example answer: ```json{"genes": ["HER2", "PTEN"], "drugs": ["neratinib"]} ``` Example invalid answers: 'Found these { "genes"...}', 'The drugs are neratinib...', 'I do not see any genes here.' ["extract_entities", "gencode_gene_node", "query_gwas_by_gene", "variant_annotations", "sei", "expectosc_predictions_agent", "remap_crm_agent"] 2. Variant pathogenicity:
    > ["extract_entities", "query_gwas_by_gene", "variant_annotations", "alphamissense"] 3. Gene-level functional annotation:
    > ["extract_entities", "gencode_gene_node", "humanbase_functions", "uniprot_base", "reactome", "Summarize_bioGRID_GO", "uniprot_gwas", 'clinvar_gene_node'] 4. Protein structure, visualization and druggability:
    > ["extract_entities", "prot", "chembl", "drug_central", "MSigDB"] 5. Protein-protein interactions and gene function questions summaries: ["extract_entities", "Summarize_bioGRID_GO", "Summarize_GO", "AllianceOfGenomes"] 6. Specific protein-protein interactions and gene function questions:

### [18] Genetic and environmental determinants of diastolic heart function
- Authors: M. Thanaj, J. Mielke, K. McGurk, Wenjia Bai, Nicolò Savioli et al.
- Year: 2021
- Venue: Nature cardiovascular research
- URL: https://www.semanticscholar.org/paper/110384fe30248047a51fb873046a400589aad19b
- DOI: 10.1038/s44161-022-00048-2
- PMID: 35479509
- PMCID: 7612636
- Citations: 57
- Influential citations: 3
- Summary: A causal relationship between genetically determined ventricular stiffness and incident heart failure is found and insights are generated into the genetic and environmental factors influencing diastolic function that are relevant for identifying causal relationships and potential tractable targets.
- Evidence snippets:
  - Snippet 1 (score: 0.640)
    > Variant annotation: Summary information for the 9 loci identified using the full dataset is presented in Table 1 (further information can be found in Supplementary Material, Supplementary Fig 5 and Supplementary Table 1). The closest gene to each locus is depicted, with further variant to gene mapping presented as the "likely gene" given by evidence of a functional effect on a gene (details in Supplementary Material), additional heart-related phenotype associations, or a previously reported mechanism linking the gene to diastolic function. Through this approach we were able to highlight several structural genes associated with diastolic function that also have a known role in myocardial contractility (e.g. TTN, PLN, GJA1), and in the functional maintenance and stress-response of the cytoskeleton (eg FHOD3, BAG3) 16 . Moreover, we were also able to identify a novel link between the NPR3 locus and left atrial volume. The signal co-localizes with a previously discovered association with blood pressure traits (systolic, diastolic and mean arterial blood pressure). The C-allele of the lead SNP (rs1173727) at this locus increases NPR3 expression, and is associated with increased blood pressure and LAVmax i , and a nominally significant increase in risk of heart failure (Supplementary Material). The NPR3 gene encodes the C-type natriuretic peptide receptor, which has a high tractability score (Table 1), making it an attractive therapeutic target. NPR3 accounts for almost 95% of the natriuretic peptide receptor (NP) population 17 . It binds all 3 members of the natriuretic peptide pathways, natriuretic peptides A, B and C (ANP, BNP and CNP) and has been ascribed both a clearance role for these peptides, regulating their circulating levels, and a signalling role for CNP 18 .

### [19] CLIPPER 2.0: Peptide-Level Annotation and Data Analysis for Positional Proteomics
- Authors: K. Kalogeropoulos, Aleksander Moldt Haack, E. Madzharova, Antea Di Lorenzo, Rawad Hanna et al.
- Year: 2023
- Venue: Molecular & Cellular Proteomics : MCP
- URL: https://www.semanticscholar.org/paper/90329be19638904b3da8dfbd110af6711d5ee642
- DOI: 10.1016/j.mcpro.2024.100781
- PMID: 38703894
- PMCID: 11192779
- Citations: 11
- Influential citations: 1
- Summary: A computational tool, CLIPPER 2.0, that builds on prior algorithms developed for MS-based protein termini analysis, facilitating peptide level annotation and data analysis, and enables fast and automated database information retrieval, statistical and network analysis, as well as visualization of terminomic datasets.
- Evidence snippets:
  - Snippet 1 (score: 0.639)
    > Annotation of cleavage environment and protein information CLIPPER 2.0 takes in the peptide report from supported proteomics database search engines, without a need for the protein table (Suppl. Fig 1). To annotate the peptides sequences, our algorithm matches the protein accession to a uniprot entry, searches the protein sequence for the peptide, and annotates the peptide location, as well as the cleavage environment.
    > Beyond the cleavage annotation, we also retrieve general information for the protein, in particular gene name, description, and protein length. Notably, CLIPPER 2.0 utilizes the information available in the Uniprot entry to match and annotate the cleavage with known processing events, such as signal, transit, or propeptide removal, allowing classification of unknown sites as neo N-termini.

## Notes

- This provider combines `search_papers_by_relevance` with `snippet_search`.
- No synthesis or second-stage model call is performed.

## Citations

1. Simin Mahinrad, M. Bulk, I. V. van der Velpen, A. Mahfouz, W. V. van Roon-Mom et al. (2018). Natriuretic Peptides in Post-mortem Brain Tissue and Cerebrospinal Fluid of Non-demented Humans and Alzheimer’s Disease Patients. Frontiers in Neuroscience. https://www.semanticscholar.org/paper/ba75fe064335ff1190465b74a0c6f765367629a8
2. Sebastien Leblanc, F. Yala, Nicolas Provencher, Jean-François Lucier, Maxime Lévesque et al. (2023). OpenProt 2.0 builds a path to the functional characterization of alternative proteins. Nucleic Acids Research. https://www.semanticscholar.org/paper/28dae7bc0d9fcd718dae3a32c084b621b875b9b4
3. B. Neely, K. Prager, A. Bland, Christine Fontaine, F. Gulland et al. (2018). Proteomic Analysis of Urine from California Sea Lions (Zalophus californianus): A Resource for Urinary Biomarker Discovery. Journal of proteome research. https://www.semanticscholar.org/paper/3b540119a3b93439707d4158978fc3535a1152bf
4. Samuel J. Modlin, A. Elghraoui, Deepika Gunasekaran, A. Zlotnicki, Nicholas A. Dillon et al. (2021). Structure-Aware Mycobacterium tuberculosis Functional Annotation Uncloaks Resistance, Metabolic, and Virulence Genes. mSystems. https://www.semanticscholar.org/paper/76ff9a62b36b32cc10e46e71ffd4dd90344e4706
5. Indu Khatri, M. Bhasin (2020). A Transcriptomics-Based Meta-Analysis Combined With Machine Learning Identifies a Secretory Biomarker Panel for Diagnosis of Pancreatic Adenocarcinoma. Frontiers in Genetics. https://www.semanticscholar.org/paper/eb10b7870de33bc3ed39b63f51754fec17b111ef
6. J. Wright, Jonathan M. Mudge, H. Weisser, M. Barzine, J. Gonzalez et al. (2016). Improving GENCODE reference gene annotation using a high-stringency proteogenomics workflow. Nature Communications. https://www.semanticscholar.org/paper/0dff06b049c051ca69130a83e27e96b1fa7d79ef
7. T. Saheki, Takeshi Mizuno, T. Iwata, Yasuyoshi Saito, Toru Nagasawa et al. (1991). Structure of the bovine atrial natriuretic peptide receptor (type C) gene.. The Journal of biological chemistry. https://www.semanticscholar.org/paper/1e4ecc10e304c17297470b79ef7d39e26eb74148
8. N. Pereira, D. Lin, Linda L. Pelleymounter, I. Moon, Gail A. Stilling et al. (2013). Natriuretic Peptide Receptor-3 Gene (NPR3) Nonsynonymous Polymorphism Results in Significant Reduction in Protein Expression Because of Accelerated Degradation. Circulation. Cardiovascular genetics. https://www.semanticscholar.org/paper/dc2efc084d78b54b3c3e6562f70a6a9e997f422f
9. Karolina Idzikowska, Marzenna Zielińska (2018). Midregional pro-atrial natriuretic peptide, an important member of the natriuretic peptide family: potential role in diagnosis and prognosis of cardiovascular disease. The Journal of International Medical Research. https://www.semanticscholar.org/paper/5f5302f5f20c9dde67aac67b07edfb8fa19aef90
10. M. Efremova, M. Vento-Tormo, S. Teichmann, R. Vento-Tormo (2020). CellPhoneDB: inferring cell–cell communication from combined expression of multi-subunit ligand–receptor complexes. Nature Protocols. https://www.semanticscholar.org/paper/6a3b3e4a2eebc3fad3b03ee6d8228264247abbc8
11. Irmgard Mühlberger, Konrad Moenks, Andreas Bernthaler, Christine Jandrasits, B. Mayer et al. (2010). Integrative Bioinformatics Analysis of Proteins Associated with the Cardiorenal Syndrome. International Journal of Nephrology. https://www.semanticscholar.org/paper/2e8d68d406bf7c3869ffb739a2c7b74c8468c558
12. R. Pirani, C. Arias, Kristin L. Charles, Albert K. Chung, J. D. Curlis et al. (2023). A high-quality genome for the slender anole (Anolis apletophallus): an emerging model for field studies of tropical ecology and evolution. G3: Genes|Genomes|Genetics. https://www.semanticscholar.org/paper/3856bf1b43601b80987242d1858d505dd3167fd1
13. Ralf C. Mueller, Nicolai Mallig, J. Smith, Lél Eöery, R. Kuo et al. (2020). Avian Immunome DB: an example of a user-friendly interface for extracting genetic information. BMC Bioinformatics. https://www.semanticscholar.org/paper/b894d9ca8ea2d653bf1711a0c67dab71d054487c
14. K. Pandey (2019). Genetic Ablation and Guanylyl Cyclase/Natriuretic Peptide Receptor-A: Impact on the Pathophysiology of Cardiovascular Dysfunction. International Journal of Molecular Sciences. https://www.semanticscholar.org/paper/f4196e5e5d46ce18a6263c487619babe1e890b8d
15. Maria G. Gutierrez-Hoffmann, Robert N. O'Meally, R. Cole, E. Tiniakou, E. Darrah et al. (2020). Borrelia burgdorferi-Induced Changes in the Class II Self-Immunopeptidome Displayed on HLA-DR Molecules Expressed by Dendritic Cells. Frontiers in Medicine. https://www.semanticscholar.org/paper/9645f7a92e18697b3d0a6bb689bdb1f1e5efb488
16. M. J. Lopez, D. Garbers, M. Kuhn (1997). The Guanylyl Cyclase-deficient Mouse Defines Differential Pathways of Natriuretic Peptide Signaling*. The Journal of Biological Chemistry. https://www.semanticscholar.org/paper/0e08a55f5a96761d237be8dea35878859939cc30
17. K. Sokolova, Dmitri Kosenkov, Keerthana Nallamotu, Sanketh Vedula, Daniil Sokolov et al. (2025). An Evidence-Grounded Research Assistant for Functional Genomics and Drug Target Assessment. bioRxiv. https://www.semanticscholar.org/paper/f0e30abe5851db793b59fe0d3ce41c67124f3d96
18. M. Thanaj, J. Mielke, K. McGurk, Wenjia Bai, Nicolò Savioli et al. (2021). Genetic and environmental determinants of diastolic heart function. Nature cardiovascular research. https://www.semanticscholar.org/paper/110384fe30248047a51fb873046a400589aad19b
19. K. Kalogeropoulos, Aleksander Moldt Haack, E. Madzharova, Antea Di Lorenzo, Rawad Hanna et al. (2023). CLIPPER 2.0: Peptide-Level Annotation and Data Analysis for Positional Proteomics. Molecular & Cellular Proteomics : MCP. https://www.semanticscholar.org/paper/90329be19638904b3da8dfbd110af6711d5ee642