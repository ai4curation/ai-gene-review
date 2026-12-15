---
provider: asta
model: Asta Scientific Corpus Retrieval
cached: false
start_time: '2026-12-14T22:28:18.629030'
end_time: '2026-12-14T22:28:24.844827'
duration_seconds: 6.22
template_file: templates/gene_research_go_focused.md
template_variables:
  organism: VSIVA
  gene_id: L
  gene_symbol: L
  uniprot_accession: P03523
  protein_description: 'RecName: Full=RNA-directed RNA polymerase L; Short=Protein
    L; AltName: Full=Large structural protein; AltName: Full=Replicase; AltName: Full=Transcriptase;
    Includes: RecName: Full=RNA-directed RNA polymerase; EC=2.7.7.48 {ECO:0000250|UniProtKB:P28887};
    Includes: RecName: Full=GTP phosphohydrolase {ECO:0000305}; EC=3.6.1.- {ECO:0000269|PubMed:18003731};
    Includes: RecName: Full=GDP polyribonucleotidyltransferase {ECO:0000305}; EC=2.7.7.88
    {ECO:0000269|PubMed:26602696, ECO:0000269|PubMed:28053102}; AltName: Full=PRNTase
    {ECO:0000303|PubMed:28053102}; Includes: RecName: Full=mRNA cap methyltransferase
    {ECO:0000305}; AltName: Full=mRNA (guanine-N(7)-)-methyltransferase {ECO:0000303|PubMed:19710136};
    Short=G-N7-MTase {ECO:0000303|PubMed:31354644}; AltName: Full=mRNA (nucleoside-2''-O-)-methyltransferase
    {ECO:0000303|PubMed:19710136}; Short=N1-2''-O-MTase {ECO:0000303|PubMed:31354644};'
  gene_info: Name=L;
  organism_full: Vesicular stomatitis Indiana virus (strain San Juan) (VSIV).
  protein_family: Belongs to the rhabdoviridae protein L family.
  protein_domains: L_methyltransferase_rhabdo. (IPR039530); L_poly_C. (IPR039736);
    Methyltrans_Mon_C. (IPR048398); Methyltrans_Mon_CD. (IPR048397); Mononeg_mRNAcap.
    (IPR026890)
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
- **UniProt Accession:** P03523
- **Protein Description:** RecName: Full=RNA-directed RNA polymerase L; Short=Protein L; AltName: Full=Large structural protein; AltName: Full=Replicase; AltName: Full=Transcriptase; Includes: RecName: Full=RNA-directed RNA polymerase; EC=2.7.7.48 {ECO:0000250|UniProtKB:P28887}; Includes: RecName: Full=GTP phosphohydrolase {ECO:0000305}; EC=3.6.1.- {ECO:0000269|PubMed:18003731}; Includes: RecName: Full=GDP polyribonucleotidyltransferase {ECO:0000305}; EC=2.7.7.88 {ECO:0000269|PubMed:26602696, ECO:0000269|PubMed:28053102}; AltName: Full=PRNTase {ECO:0000303|PubMed:28053102}; Includes: RecName: Full=mRNA cap methyltransferase {ECO:0000305}; AltName: Full=mRNA (guanine-N(7)-)-methyltransferase {ECO:0000303|PubMed:19710136}; Short=G-N7-MTase {ECO:0000303|PubMed:31354644}; AltName: Full=mRNA (nucleoside-2'-O-)-methyltransferase {ECO:0000303|PubMed:19710136}; Short=N1-2'-O-MTase {ECO:0000303|PubMed:31354644};
- **Gene Information:** Name=L;
- **Organism (full):** Vesicular stomatitis Indiana virus (strain San Juan) (VSIV).
- **Protein Family:** Belongs to the rhabdoviridae protein L family.
- **Key Domains:** L_methyltransferase_rhabdo. (IPR039530); L_poly_C. (IPR039736); Methyltrans_Mon_C. (IPR048398); Methyltrans_Mon_CD. (IPR048397); Mononeg_mRNAcap. (IPR026890)

### MANDATORY VERIFICATION STEPS:

1. **Check if the gene symbol "L" matches the protein description above**
2. **Verify the organism is correct:** Vesicular stomatitis Indiana virus (strain San Juan) (VSIV).
3. **Check if protein family/domains align with what you find in literature**
4. **If you find literature for a DIFFERENT gene with the same or similar symbol, STOP**

### If Gene Symbol is Ambiguous or You Cannot Find Relevant Literature:

**DO NOT PROCEED WITH RESEARCH ON A DIFFERENT GENE.** Instead:
- State clearly: "The gene symbol 'L' is ambiguous or literature is limited for this specific protein"
- Explain what you found (e.g., "Found extensive literature on a different gene with the same symbol in a different organism")
- Describe the protein based ONLY on the UniProt information provided above
- Suggest that the protein function can be inferred from domain/family information

### Research Target:

Please provide a comprehensive research report on the gene **L** (gene ID: L, UniProt: P03523) in VSIVA.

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
- Snippets retrieved: 19

## Relevant Papers

### [1] PhosphoSitePlus: a comprehensive resource for investigating the structure and function of experimentally determined post-translational modifications in man and mouse
- Authors: P. Hornbeck, J. Kornhauser, Sasha L. Tkachev, Bin Zhang, E. Skrzypek et al.
- Year: 2011
- Venue: Nucleic Acids Research
- URL: https://www.semanticscholar.org/paper/93e4acf4ba3bca1b379ae8292e73dddb344abd90
- DOI: 10.1093/nar/gkr1122
- PMID: 22135298
- PMCID: 3245126
- Citations: 1664
- Influential citations: 162
- Summary: PhosphoSitePlus (http://www.phosphosite.org) is an open, comprehensive, manually curated and interactive resource for studying experimentally observed post-translational modifications, primarily of human and mouse proteins. It encompasses 1 30 000 non-redundant modification sites, primarily phosphorylation, ubiquitinylation and acetylation. The interface is designed for clarity and ease of navigation. From the home page, users can launch simple or complex searches and browse high-throughput d...
- Evidence snippets:
  - Snippet 1 (score: 0.722)
    > Accession numbers from UniPROT KB, NCBI and Ensembl (24)(25)(26), as well as gene symbols from HGNC (27), are curated for all proteins when possible. Basic protein descriptions include information parsed from UniPROT KB (24), and may include additional information from the literature. Descriptions are updated in bulk occasionally. Gene Ontology (28) annotations are parsed from NCBI (25). Editors assign protein types.

### [2] Undergraduate Bioinformatics Conceptualizing Form and Function on a Molecular Scale
- Authors: P. Kramer, J. Treml
- Year: 2022
- Venue: Midwestern Journal of Undergraduate Sciences
- URL: https://www.semanticscholar.org/paper/58a6af68fc2fd768735d429724ffdd52e16dfb27
- DOI: 10.17161/mjusc.v1i1.18565
- Summary: The following is a walkthrough of a project designed to overcome the lack of sense for proteins as real objects.
- Evidence snippets:
  - Snippet 1 (score: 0.716)
    > i. Click "See more" to view a bar chart containing data on where in the body's tissues the gene is expressed (as determined by RNA sequencing). Save and include this bar chart as the deliverable for this step.
    > II. Universal Protein Research Knowledgebase (UniProtKB) 8 6. UniProt Entry Number
    > i. Follow the UniProt link in the Resources then search for the protein using the NCBI Gene ID ii. Carefully select the result that best matches the gene and organism of interest by clicking on the blue entry number. iii. This page will be used later to gather further details about the protein.
    > III. RCSB Protein Data Bank (PDB) 9 7. RCSB PDB Solved Structure Identifi er i. Follow the RCSB PDB link in the Resources and search for the protein by either the common name or the NCBI Gene ID, making sure to select the organism of interest on the left. ii. You must ensure that your chosen protein has an existing solved structure in this data bank in order to do a mutational analysis in later parts of this exercise.
    > IV. NCBI GenBank 10 8. AA Protein Sequence i. From the NCBI Gene page, go to the "Genomic regions, transcripts, and products" section and then click "GenBank" on the right. Scroll down to the fi rst Coding Sequence "CDS" section and look directly after "/translation=" for the full protein sequence. ii. Sequence needs to be in FASTA Format consisting of '>' followed by a simple name, a return, and then the sequence in one continuous line of text. See "FASTA Formatting" link in Resources.

### [3] Telomere-to-telomere assembly and haplotype analysis of tetraploid Dendrobium officinale illuminate Orchidaceae polyploid evolution and mycorrhizal symbiosis genes
- Authors: Enlian Chen, Jialu Xu, Yuan-Sheng Liu, Yong-Liang Li, Yiping Feng et al.
- Year: 2026
- Venue: bioRxiv
- URL: https://www.semanticscholar.org/paper/b1df798188e8a8909532f07343a1c167e46291b8
- DOI: 10.64898/2026.03.04.709700
- Summary: The telomere-to-telomere (T2T) genome assembly for D. officinale is reported, representing the first T2T reference genome within the Orchidaceae family, and a systematic analysis of the SWEET gene family across the genus Dendrobium revealed that the gene family size is shaped primarily by epiphytic types and environmental factors.
- Evidence snippets:
  - Snippet 1 (score: 0.710)
    > Protein sequences with less than 90% identity were filtered out. The remaining aligned sequences were used for transcript and coding region prediction with miniprot v0.12(68).
    > For de novo prediction, Augustus v3.5(69), Helixer v0.3.4(70), and GeneMark v4.7.1(71) were used to annotate genes based on the repeat-masked D. officinale genome. Augustus was trained using models generated from BUSCO results, Helixer performed cross-species gene prediction using deep learning, and GeneMark employed an unsupervised algorithm that does not require a training set.
    > The results from transcriptome-based, homology-based, and de novo prediction were integrated using EVM v2.1.0. Subsequently, PASA v2.5.3 (72) was utilized to refine the gene models by incorporating transcriptome evidence, correcting exon-intron boundaries, adding UTRs, and modeling alternative splicing events, followed by the removal of extremely short genes and those containing premature stop codons to improve annotation quality. The final gene set was evaluated using BUSCO to assess completeness.
    > Gene function annotation is the process of predicting the function of target proteins by aligning their sequences with known functional protein sequences in databases. The methods for gene function annotation can be divided into two main approaches: the first is based on sequence homology, where the protein sequences of D. officinale are aligned with the UniProt, Nr, GO, and KEGG databases using BLASTP to obtain related functional information and potential involvement in metabolic pathways; The second is based on domain similarity, where the protein sequences of D. officinale were analyzed using InterProScan v5.51 (73) to identify conserved domains, assign protein families, and predict functional site.
    > Non-coding RNAs annotation Non-coding RNAs are RNA molecules that do not encode proteins, including rRNA, tRNA, snRNA, snoRNA, and miRNA, among others. These RNAs perform their biological functions directly after transcription, without the need for translation into proteins.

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
  - Snippet 1 (score: 0.710)
    > 3. Fig. S2B -match/mismatch colours mixed up? (I think match should be teal and mismatch -red?) 4. Line 162-163: Rv1430 is in UniProt (EC 3.1.1.-) and has been present in Uniprot since version 45 of the gene record: https://www.uniprot.org/uniprot/L7N697. I presume you had conducted your literature analysis before the UniProt entry was updated to include the EC code, so maybe you can add the dates when the data was retrieved from UniProt and other databases you used in the Materials and Methods section? 5. Supplementary text, p. 9, first paragraph. I believe that an unrelated fragment of text was copy-pasted into the second sentence of the paragraph ("Many mutations that altered bacterial clearance...") 6. Supplementary text, p. 12, final paragraph. It should be Rv1191, not Rv1191c. Could you also add a short explanation why you believe it should be classified as a cathepsin (what protein did you transfer this annotation from)?
    > Reviewer #3 (Comments for the Author):
    > In this manuscript, Modlin et al., attempt to tackle the problem of assigning functions to ~1700 hypothetical and/or underannotated genes in the Mycobacterium tuberculosis H37Rv (Mtb) genome. Rapid and accurate annotation of microbial genomes is indeed a very critical and under appreciated part of microbial ecophysiology. This step is especially crucial for pathogenic organisms such as Mtb where accurate functional annotation of these hypothetical proteins could unravel mechanisms which could act as drug targets. The authors employed a two-pronged strategy to define a set of these unannotated or under-annotated genes and to then provide possible functions for many of these genes. First, they undertook a large-scale manual curation of literature to assign functions (including EC numbers for enzymatic functions) to ~575 genes.

### [5] Avian Immunome DB: an example of a user-friendly interface for extracting genetic information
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
  - Snippet 1 (score: 0.709)
    > Ever since the advent of commercial next-generation sequencing platforms in the early 2000s with its associated decrease in sequencing costs [1], the number of DNA sequences increased considerably [2]. Generally, these data become publicly accessible in databases provided by projects focussing on different aspects of biological sequence information [3,4]. Ensembl [5] and NCBI [6] for instance, have a strong focus on genome annotation with the help of RNA transcript information while UniProt has a pronounced emphasis on protein-coding genes and biological function of proteins. UniProt's records are either based on manually annotated, non-redundant protein sequences (SwissProt) or on highquality computationally analysed records, which are enriched with automatic annotation (TrEMBL) [7]. Relying on accurate genome annotations and protein descriptions, Gene Ontology (GO) [8,9] categorises gene products and fits them into a computational model of biological systems. Their assignment deploys a controlled vocabulary, so-called GO terms, to link genes and gene products to biological processes, cellular components, or molecular functions.
    > However, genome annotation is not standardised, and each service provider uses their own custom-built annotation pipelines. As a consequence, this often leads to ambiguity in gene names during genome annotation with different gene symbols being given to the same gene or the same gene symbol being given to different, but similar genes. Additionally, since the pre-existing wealth of sequencing information relies on model organisms like human and mouse, there is a strong bias in gene symbols towards those chosen for these species. Particularly for model species, this issue has been partially addressed, for example by the Human Genome Organisation (HUGO) Gene Nomenclature Committee (HGNC) [10], the Vertebrate Gene Nomenclature Committee (VGNC) [11], or the Chicken Gene Nomenclature Consortium [12]. However, this neither guarantees that gene names are harmonised among these consortia, nor does it keep researchers from assigning alternative gene symbols in their annotations, especially when working with non-model species.

### [6] The USDA-ARS Ag100Pest Initiative: High-Quality Genome Assemblies for Agricultural Pest Arthropod Research
- Authors: Anna K. Childers, S. Geib, S. Sim, M. Poelchau, B. Coates et al.
- Year: 2021
- Venue: Insects
- URL: https://www.semanticscholar.org/paper/a33d31da6f5aee18501cfc2332ff50d5b7f23508
- DOI: 10.3390/insects12070626
- PMID: 34357286
- PMCID: 8307976
- Citations: 45
- Influential citations: 3
- Summary: It is shown that the Ag100Pest Initiative will greatly expand the diversity of publicly available arthropod genome assemblies and demonstrate the high quality of preliminary contig assemblies, which should help other researchers attain similarly high-quality assemblies.
- Evidence snippets:
  - Snippet 1 (score: 0.705)
    > Structural annotation refers to the prediction of gene structures on a genome assembly, including the positions of transcripts, exons, introns, coding sequences, and other features [49]. Functional annotation provides information about the gene's biological role(s), for example, gene ontologies [50], pathways, functional domains, and names. Model organism databases can manually assign biological function to genes by accumulating evidence from the scientific literature and structuring it in human and machine-readable formats. In contrast, for non-model organisms such as those in the Ag100Pest Initiative, most, if not all, functional annotation is performed computationally, as (1) gene function in very few genes have been established experimentally for these non-model species, and (2) the capacity for literature-based curation of gene function does not yet exist for these species.
    > Most of the genome assemblies generated by the Ag100Pest project are being annotated using the NCBI eukaryotic annotation pipeline [51]. This pipeline relies on Gnomon [52] for gene prediction and uses genome assembly, RNA sequencing (RNA-Seq) alignments, transcripts, and protein alignments as inputs. The resulting gene predictions are given an accession number and made publicly available. Gene names are assigned based on homology to proteins in SwissProt [53,54]. The NCBI eukaryotic annotation pipeline requires both the genome assembly and associated RNA-Seq evidence to be publicly available in the NCBI's GenBank and Sequence Read Archive, respectively (SRA; see [55]). In the event that an Ag100Pest species lacks sufficient RNA-Seq evidence in SRA, additional data will be generated, as appropriate, and submitted to aid with NCBI gene structure prediction and annotation.
    > NCBI does not currently generate additional functional annotations. Proteins deposited in GenBank or generated by RefSeq should eventually be functionally annotated by UniProt [53].

### [7] Molecular mechanisms underlying response to influenza in grey seals (Halichoerus grypus), a potential wild reservoir
- Authors: Christina M. McCosker, E. Unal, Alayna K. Gigliotti, W. Puryear, J. Runstadler et al.
- Year: 2025
- Venue: Molecular ecology
- URL: https://www.semanticscholar.org/paper/bebb135aae1c1182d098fce839c9a3df0cfb2b21
- DOI: 10.1111/mec.70012
- PMID: 40613337
- PMCID: 12288799
- Citations: 4
- Summary: It is hypothesized that the combination of down‐ and up‐regulated immune gene expression may prevent overstimulation of the immune response, acting as an adaptation in grey seals to resist IAV‐associated mortality.
- Evidence snippets:
  - Snippet 1 (score: 0.696)
    > Top hits were required to have a percent query coverage (QC) ≥ 80 to be used for annotating transcripts. A subsequent blastx search against the Swiss-Prot database (downloaded from NCBI 07/02/2021) for transcripts without a sufficient hit was conducted using the parameters max_target_seqs 2, max_hsps 1, e-value 0.001 and qcov_hsp_perc 80. Genes without a published gene symbol (named 'LOC' + Gene ID in NCBI's database) were assigned a UniProt gene symbol based on the protein annotation listed in the RefSeq entries, when possible. Ultimately, a list of transcript identifiers and gene symbols were compiled into a transcript-to-gene map for subsequent analyses.
    > To further facilitate analyses of gene functions, additional steps were taken to identify the putative function of genes annotated with a symbol that began with 'LOC'. First 'LOC' genes with a protein-coding gene description in NCBI's database were manually assigned the appropriate gene symbol. Transcript sequences of remaining 'LOC' genes were queried through a blastn search against NCBI's nucleotide database (parameters: max target seq = 2, max hsps = 1, evalue = 0.01, perc identity = 90). Results from the blastn search were filtered to exclude hits with query coverage < 90 and hits that included vague terms (e.g., 'uncharacterized', 'genome assembly' and 'chromosome'). Gene symbols were extracted from the first hit for each transcript and assigned as the identity of that gene for genes with only a single transcript with hits or with consistent hits across transcripts. For genes with multiple transcripts that matched different gene symbols, the annotation was manually determined based on the number of transcripts for each gene symbol hit and query coverage/% identity values. For any 'LOC' genes that were identified as a gene already present in the dataset, gene counts were concatenated for further analysis.

### [8] Network pharmacology-guided identification of kinase-mediated vascular signalling targets underlying the antihypertensive potential of Brassica rapa L
- Authors: Dipil Dhondsekar, S. Mandlik, Shrikant S. Nilewar, Deepa S. Mandlik
- Year: 2026
- Venue: In Silico Pharmacology
- URL: https://www.semanticscholar.org/paper/53100ca5f6c98fbfaf367d7e796f37eace709e7b
- DOI: 10.1007/s40203-026-00671-y
- PMID: 42389727
- PMCID: 13319865
- Citations: 2
- Summary: Overall, BRL demonstrates strong multitarget antihypertensive potential, with prioritized lead molecules for further validation, as well as a critical role for kinase-driven vascular signalling.
- Evidence snippets:
  - Snippet 1 (score: 0.691)
    > The UniProt database was used to anticipate and then link the possible phytoconstituent targets to official gene symbols (Bateman et al. 2023). SwissTargetPrediction was used to predict the possible protein targets of the chosen phytoconstituents (Daina et al. 2019), Similarity Ensemble Approach (SEA) databases (Keiser et al. 2007), restricting the organism to Homo sapiens. SwissTargetPrediction possessed the probability threshold set to > 0.7. In order to transform predicted protein IDs into official gene names, the UniProt database was utilised (Bateman et al. 2023). Redundant or non-human targets were discarded to obtain the final list of BRL-associated genes.

### [9] Conserved unique peptide patterns (CUPP) online platform 2.0: implementation of +1000 JGI fungal genomes
- Authors: Kristian Barrett, Cameron J. Hunt, L. Lange, I. Grigoriev, A. Meyer
- Year: 2023
- Venue: Nucleic Acids Research
- URL: https://www.semanticscholar.org/paper/cf508bb4b0c60e0806ee7b9af7440d14c1d31ef2
- DOI: 10.1093/nar/gkad385
- PMID: 37216585
- PMCID: 10320097
- Citations: 13
- Influential citations: 1
- Summary: The new implementation of the CUPP-webserver, https://cupp.info/, now includes all published fungal and algal genomes from the Joint Genome Institute (JGI), genome resources My coCosm and PhycoCosm, dynamically subdivided into motif groups of CAZymes, allowing users to browse the JGI portals for specific predicted functions or specific protein families from genome sequences.
- Evidence snippets:
  - Snippet 1 (score: 0.690)
    > To inspect the transcriptomics result of individual genes, proteins originating from JGI have a hyperlink to a summary page which links to a 'Genome browser' page that displays the predicted gene splicing, including which regions have RNA support (Figure 1 D).
    > Hence, in the protein specific site in the JGI w e bsite under 'To Genome Browser', the current protein (GeneCatalog) can be seen together with se v eral other alternati v e predictions of the gene splicing, which is essential to have correct, for the protein to function naturally (Figure 2 ).
    > As the RNA coverage supports the exon / intron splicing, it is possible to infer whether a particular gene, in this case Table 1. Comparison between the dbCAN webserver, the eggNOG webserver for both family and functional annotation of CAZymes and the updated CUPP-w e bserver using the recommended significance cut-off at 5. The column 'CAZy -All characterized' encompasses all 10784 characterized proteins in the CAZy database used for the training, whereas the 'CAZy -Newly characterized '   a gene such as the one selected in Figure 2 , is more likely to work after heterologous gene expression.
    > To further improve the enzyme selection, all NCBI Genbank accessions were mapped to Uniprot ID to link to the specific Uniprot accession page including the predicted Al-phaFold structures, Go annotations and InterPro annotations and more ( 19 ).

### [10] Working with Worms: Caenorhabditis elegans as a Model Organism
- Authors: P. Meneely, C. Dahlberg, Jacqueline K. Rose
- Year: 2019
- Venue: Current Protocols Essential Laboratory Techniques
- URL: https://www.semanticscholar.org/paper/a7e7665b4cfc67b3e1c04e29a8f86e56c5e12804
- DOI: 10.1002/cpet.35
- Citations: 115
- Influential citations: 3
- Summary: The nematode worm Caenorhabditis elegans has become one of the most widely used and versatile models for nearly all aspects of biological and genomic research.
- Evidence snippets:
  - Snippet 1 (score: 0.688)
    > Current Protocols Essential Laboratory Techniques 1. Choose one of the following gene IDs for your subsequent analysis. Use the entire DNA sequence, including both the uppercase and lowercase letters.
    > C25E10.12 D1022.1 F55A11.3 2. To determine what information is already available on these genes, go to the BLAST website (http://blast.ncbi.nlm.nih.gov/Blast.cgi), enter your sequence and determine the results.
    > 3. The sequences above are the entire unspliced transcripts. Look for the best mRNA/cDNA match for the following questions:
    > a. How far down the list of matches do you need to go in order to find this match? b. C. elegans genes are named with three to four lowercase letters, followed by a dash and one to three numerals. Based on the gene results, what are the names of these genes (Unnamed genes are designated by a longer string of letters and numbers that describe a genes position relative to a short portion of the genome.) c. What is the e-value of the top BLAST hit that you obtained with the gene you chose?
    > 4. From this point forward, choose ONE gene to follow up on.
    > 5. Copy the corresponding Alignment information, accession number, and the description of your BLAST hit below. Locate the information for the following questions.
    > a. If you click on the Sequence ID of your BLAST hit, you will be redirected to the NCBI resource page for that gene. Are there any publications listed for this protein (i.e., has it been studied before)? How could that information be useful for your future studies of this gene? b. What is the predicted protein sequence for your gene (include it below)? Include the number of amino acids in your protein. c. Click on the GeneID link (located under FEATURES within the "gene" description section). What is the gene immediately upstream of your gene? d. Click on "Protein" (right hand link under "Related Information"). You can then use the "Related information" menu to find Conserved Domains. Are there any conserved domains present in your protein? What function does/do it/they serve?

### [11] Discovering and Summarizing Relationships Between Chemicals, Genes, Proteins, and Diseases in PubChem
- Authors: L. Zaslavsky, Tie-Jun Cheng, A. Gindulyte, Si-Qian He, Sunghwan Kim et al.
- Year: 2021
- Venue: Frontiers in Research Metrics and Analytics
- URL: https://www.semanticscholar.org/paper/57b86aef9aae576c2ae4199c0b74971f4c195211
- DOI: 10.3389/frma.2021.689059
- PMID: 34322655
- PMCID: 8311438
- Citations: 26
- Summary: The literature knowledge panels developed and implemented in PubChem help to uncover and summarize important relationships between chemicals, genes, proteins, and diseases by analyzing co-occurrences of terms in biomedical literature abstracts.
- Evidence snippets:
  - Snippet 1 (score: 0.679)
    > We decided to prioritize human genes and proteins. The following strategy has been implemented to resolve gene and protein text entities to the most reasonable gene, protein, or enzyme symbol (corresponding to human, when possible):
    > -Try to find a match among Human Genome Organization (HUGO) Gene Nomenclature Committee (HGNC) names (Braschi et al., 2019;HUGO, 2021);
    > -Try to find a match among names in The IUPHAR/BPS Guide to Pharmacology (Armstrong et al., 2020; IUPHAR/BPS, 2021); -Try to find matches among names in UniProt (Bateman et al., 2017); -Otherwise, try to match to an enzyme name and resolve to an EC number (Bairoch, 2000;Expassy, 2021).
    > In general, it is very difficult and often impossible to distinguish the name of a gene from the name of the protein encoded by that gene. Therefore, gene and protein names are not strictly distinguished from each other but considered as one category. Therefore, the annotations considered in this study can be grouped into three categories: chemicals, genes/proteins, and diseases.

### [12] CRONOS: the cross-reference navigation server
- Authors: B. Waegele, I. Dunger-Kaltenbach, G. Fobo, Corinna Montrone, H. Mewes et al.
- Year: 2008
- Venue: Bioinformatics
- URL: https://www.semanticscholar.org/paper/8c05b3aa0ba01c41ee97c2dc98ea7b5b14ce0e9c
- DOI: 10.1093/bioinformatics/btn590
- PMID: 19010804
- PMCID: 2638938
- Citations: 20
- Summary: CRONOS, a cross-reference server that contains entries from five mammalian organisms presented by major gene and protein information resources, is developed, which shows that the cross-references are highly accurate.
- Evidence snippets:
  - Snippet 1 (score: 0.678)
    > In order to detect gene and protein names which are assigned to products of different genes and thus result in erroneous cross-references, dedicated lists are created for each organism separately. Organism-specific lists are necessary, since terms that are ambiguous in one organism might be explicit in another. For example, ADORA2 is an ambiguous gene name in Homo sapiens but not in mouse, and GALT in mouse but not in H.sapiens.
    > In a first step, ambiguous names within the databases were extracted. If a name occurs in at least two entries describing different genes or proteins (splice variants count as one gene/protein), this particular name is marked as ambiguous and is excluded from the mapping process. In a second step, corresponding gene names occurring in the manually annotated sections of RefSeq as well as in UniProt were analyzed. Entries containing the same gene product name and having a one-to-many or many-to-many relation (e.g. one Swiss-Prot entry maps to many RefSeq entries) were scrutinized for misleading annotation. This process is done manually by inspecting additional information like sequence similarity or functional information about the involved entries. In most of the cases, the exclusion of the ambiguous gene names resulted in correct one-to-one relations.
    > As statistical analysis revealed (Supplementary Material S2) that gene names with less than four letters are exceptionally error-prone, only gene names with at least four letters are kept for mapping purposes. However, gene names with less than four letters can be queried, e.g. a search for the tumor suppressor 'p53' reveals the respective entries with the official gene name 'TP53'. Organism-specific lists of ambiguous gene and protein names are available for download on the CRONOS home page.

### [13] Identifying orthologs with OMA: A primer
- Authors: Monique Zahn-Zabal, C. Dessimoz, N. Glover
- Year: 2020
- Venue: F1000Research
- URL: https://www.semanticscholar.org/paper/3b77eadcdd6979352c81d0876b0ed3a3ef4215d6
- DOI: 10.12688/f1000research.21508.1
- PMID: 32089838
- PMCID: 7014581
- Citations: 41
- Summary: This Primer is organized in two parts and provides all the necessary background information to understand the concepts of orthology, how to infer them and the different subtypes of Orthology in OMA, as well as what types of analyses they should be used for.
- Evidence snippets:
  - Snippet 1 (score: 0.676)
    > Get more information about your gene. After searching for your gene, you will be taken to the gene's page, which provides some external information. You can also find this by clicking on the Information tab. The information for our example gene, which corresponds to the human protein S100 calcium binding protein P, is shown in Figure 5. The information page includes the OMA ID, description, organism, locus, other IDs and cross-reference, domain architectures, and Gene Ontology annotations.

### [14] Effects of 6-Hydroxykaempferol: A Potential Natural Product for Amelioration of Tendon Impairment
- Authors: Tsz N. Mok, Q. He, Xiao-Xi Zhang, Tat-Hang Sin, Hua-Jun Wang et al.
- Year: 2022
- Venue: Frontiers in Pharmacology
- URL: https://www.semanticscholar.org/paper/5051cd4b77d748a62d6efb4ca95e7bcac106c654
- DOI: 10.3389/fphar.2022.919104
- PMID: 35935848
- PMCID: 9354238
- Citations: 5
- Summary: 6-hydroxykaempferol, which reportedly promotes the proliferation of microvascular endothelial cells, is a molecule found in SHT and it is found that it promoted the proliferation and migration of tendon fibroblasts and elevated tendon repair-related gene expression.
- Evidence snippets:
  - Snippet 1 (score: 0.668)
    > The GeneCards (RRID:SCR_002773) database was used to search for reported tendinopathy-related genes by entering keywords of tendon injuries, tendon rupture, tendon healing, and tendon adhesion for target-based drug applications. The potential tendon-healing targets of the active components of SHT matched the potential gene targets of the active ingredients of SHT. According to the UniProt database (https://www.uniprot.org/), the full names of the target proteins were transformed into gene symbols based on the UniProt ID (The UniProt Consortium, 2017) (Figure 1). The database leverages the unique rich combinatorial annotations of GeneCards. The GeneCards database provides direct links to generelated research reagents, such as antibodies, recombinant proteins, DNA clones, and inhibitory RNAs, and lists of gene-related drugs and compounds. GeneCards was used to depict the GeneCards Inferred Functionality Score annotation landscape tool for scoring the functional status of genes (Fishilevich et al., 2016).

### [15] ViralMultiNet: A structure-aware multimodal framework for viral protein function prediction in wastewater surveillance
- Authors: FuGuo Liu, T. Y. Emmy Lai, Wen-Xia Xu, Guo-Dong Li
- Year: 2026
- Venue: PLOS One
- URL: https://www.semanticscholar.org/paper/7d7965ec223f5715675839cb57efdc776d25e216
- DOI: 10.1371/journal.pone.0349393
- PMID: 42234710
- PMCID: 13232823
- Citations: 2
- Summary: ViralMultiNet is a structure-aware multimodal framework that integrates multi-scale k-mer encodings with functional semantic embeddings derived from UniProt annotations that offers a scalable, interpretable solution for viral protein function prediction.
- Evidence snippets:
  - Snippet 1 (score: 0.667)
    > To reduce redundancy while preserving sequence diversity, the 235,441 validated ORFs were subjected to two-stage clustering using VSEARCH v2.21.1: first at 90% sequence identity, then refined at 95% identity. Cluster representatives were aligned against UniProt/Swiss-Prot (release 2024_01) using DIAMOND v2.0.15 in sensitive mode (--sensitive). The initial alignment yielded 62,689 ORFs with putative UniProt matches. For each match, protein names, functional descriptions, and Gene Ontology (GO) terms were extracted for downstream label assignment.
    > 2.1.4. Functional labeling. Functional labels (Enzymatic, Structural, Transport, Other) were assigned to the 62,689 UniProt-mapped ORFs using hierarchical keyword matching against a curated dictionary of 847 functional terms derived from UniProt protein descriptions and Gene Ontology annotations. The classification hierarchy prioritized primary molecular functions:
    > • Enzymatic: Proteins with catalytic activity (GO:0003824), including polymerases, proteases, methyltransferases, and helicases
    > • Structural: Proteins involved in virion assembly and structural maintenance (GO:0019012), including spike, envelope, membrane, and nucleocapsid proteins
    > • Transport: Proteins mediating membrane transport and ion channels (GO:0006810, GO:0015267)
    > • Other: All remaining ORFs, including regulatory proteins, accessory factors, and hypothetical proteins ORFs with ambiguous or conflicting annotations (e.g., proteins with both enzymatic and structural roles) were manually reviewed by two independent annotators, achieving 94.2% inter-annotator agreement (Cohen's κ = 0.92). After removing ambiguous cases, this resulted in 53,575 unique labeled ORF sequences with unambiguous functional assignments.The 'Other' category encompasses a functionally heterogeneous set of accessory proteins with distinct biological roles, as summarized in Table 1 Variants were filtered to retain only those with ≥2% sequence divergence from their corresponding base ORF to ensure meaningful diversity while maintaining functional annotation consistency.

### [16] AgAnimalGenomes: browsers for viewing and manually annotating farm animal genomes
- Authors: D. Triant, Amy T. Walsh, Gabrielle Hartley, B. Petry, Morgan R. Stegemiller et al.
- Year: 2023
- Venue: Mammalian Genome
- URL: https://www.semanticscholar.org/paper/38a969fd5641e503106cb215010f84ea0a271f99
- DOI: 10.1007/s00335-023-10008-1
- PMID: 37460664
- PMCID: 10382368
- Citations: 6
- Summary: This work presents genome visualization and annotation tools to support seven livestock species, available in a new resource called AgAnimalGenomes, and describes the data and search methods available and how to use the provided tools to edit and create new gene models.
- Evidence snippets:
  - Snippet 1 (score: 0.667)
    > As previously described (Triant et al. 2020), once a proteincoding gene annotation is complete, each new or modified isoform should be compared to a well-curated protein sequence database to check for congruency with known proteins. The sequence of an annotation is obtained by right clicking it and selecting Get Sequence. The first choice of database to search is the well-curated UniProtKB/Swissprot database using BLAST at either the UniProt (https:// www. unipr ot. org/ blast) or NCBI website (https:// blast. ncbi. nlm. nih. gov/ Blast. cgi) (Sayers et al. 2023a;UniProt Consortium 2023). If there is no match with a significant e-value (< 1e−05) in UniProtKB/Swissprot, the next database to try is the Model Organisms (landmark) database at NCBI. If that fails, select the RefSeq Proteins database and exclude your organism of interest from the search. Although RefSeq includes computationally predicted and hypothetical proteins, an alignment to a homologous protein from another organism provides support for the annotation. An alignment that covers the full length of both the annotated protein and the database protein sequence suggests the annotation is correct. An alignment that encompasses the full length of an annotated protein sequence but only part of a database protein suggests that the annotation is truncated. You may be able to correct the annotation with additional evidence, but if there is not sufficient evidence the issue can be noted in the Annotation Information Panel under the Comment tab. A partial alignment of an annotated protein to a database protein suggests the annotation has a reading frame shift or was extended incorrectly. Aligning the coding sequence (CDS) to the protein database will reveal whether the problem is due to a reading frame shift. Further annotation editing should be performed to correct the reading frame. If an incorrect extension was due to the merging of two genes, you should edit or redo the annotation. Any unresolved issues should be entered in the Comment section of the Annotation Information Panel.

### [17] A high-quality genome for the slender anole (Anolis apletophallus): an emerging model for field studies of tropical ecology and evolution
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

### [18] Environmental conditions shape the nature of a minimal bacterial genome
- Authors: M. Antczak, M. Michaelis, M. Wass
- Year: 2019
- Venue: Nature Communications
- URL: https://www.semanticscholar.org/paper/64b28caf07b96d57daebe3fc02a074857e62ebc5
- DOI: 10.1038/s41467-019-10837-2
- PMID: 31308405
- PMCID: 6629657
- Citations: 38
- Influential citations: 3
- Summary: The results from state-of-the-art in silico methods for functional annotation and assign functions to 66 of the 149 genes in the genome of the bacterium with the smallest genome generated to date show that the environment shapes the nature of a minimal genome.
- Evidence snippets:
  - Snippet 1 (score: 0.661)
    > A long-term goal of synthetic biology has been the identification of the minimal genome, i.e., the smallest set of genes required to support a living organism. The bacterium with the smallest genome generated to date is based on Mycoplasma mycoides 1 . Its minimal bacterial genome consists of 473 genes including essential genes and a set of genes associated with growth, termed 'quasi-essential' 1 . The minimal genome study assigned function to proteins encoded by the minimal genome by considering matches to existing protein families in the TIGRFAM 2 database, genome context and structural modelling 1 . Proteins were annotated with molecular functions and grouped into 30 biological process categories (including an unclear category, where the biological process was not known). The proteins were further assigned to five classes according to the specificity and confidence of the molecular function annotations that they had been assigned: Equivalog (confident hits to TIGRFAM families), Probable (low confidence match to TIGRFAM families supported by genome context or threading), Putative (multiple sources of evidence but lower confidence), Generic (general functional information identifiable, e.g., DNA binding or membrane protein, but specific function unknown) and Unknown (unable to infer even a general function). The final two confidence classes, Unknown (65 genes) and Generic (84 genes) form the group of genes whose function is unknown. Hence, almost a third (149) of the encoded 473 proteins are of unknown function, which emphasises our limited understanding of biological systems 1 .
    > This lack of functional annotation is not restricted to the minimal bacterial genome. One-third of protein-coding genes from bacterial genomes lack functional annotations 3 . Recent experimental approaches have begun to identify the function of 'hypothetical' proteins of unknown function 4 . However, the continual improvement of high-throughput sequencing methods has resulted in a rapid increase in the number of organisms for which genome sequences are available and the functional annotation of the encoded gene products lags behind 4 . Less than 1% of the 148 million protein sequences in UniProt 5 are annotated with experimentally confirmed functions in the Gene Ontology (GO) 6 (April 2019).

### [19] The biocontrol effects and mechanisms of mycoparasitic Alternaria alternata against Chinese rose powdery mildew
- Authors: Yan-Ping Tang, Ruo-Tian Gao, Chang-Le Ma, Jin Wang, Jing Li
- Year: 2025
- Venue: Frontiers in Microbiology
- URL: https://www.semanticscholar.org/paper/b9f627bbebbb6623346dbe0adf3f09ba9902bbb7
- DOI: 10.3389/fmicb.2025.1598458
- PMID: 40535014
- PMCID: 12174065
- Summary: The whole genome of strain KMR13 is sequences using a combination of second-generation Illumina and third-generation nanopore platforms, and chitinase genes related to mycoparasitism are screened by detecting the expression of the genes at different time periods of sporulation induction.
- Evidence snippets:
  - Snippet 1 (score: 0.659)
    > Functional annotation of genes involves the classification of gene functions and metabolic pathways based on existing databases. This involves the prediction of motifs, structural domains, protein functions, and the metabolic pathways in which they are located. To obtain comprehensive gene function information, we performed gene function annotations of nine databases, including Nr, Pfam, KOG, Uniprot, KEGG, GO, Pathway, Refseq, and Interproscan.

## Notes

- This provider combines `search_papers_by_relevance` with `snippet_search`.
- No synthesis or second-stage model call is performed.

## Citations

1. P. Hornbeck, J. Kornhauser, Sasha L. Tkachev, Bin Zhang, E. Skrzypek et al. (2011). PhosphoSitePlus: a comprehensive resource for investigating the structure and function of experimentally determined post-translational modifications in man and mouse. Nucleic Acids Research. https://www.semanticscholar.org/paper/93e4acf4ba3bca1b379ae8292e73dddb344abd90
2. P. Kramer, J. Treml (2022). Undergraduate Bioinformatics Conceptualizing Form and Function on a Molecular Scale. Midwestern Journal of Undergraduate Sciences. https://www.semanticscholar.org/paper/58a6af68fc2fd768735d429724ffdd52e16dfb27
3. Enlian Chen, Jialu Xu, Yuan-Sheng Liu, Yong-Liang Li, Yiping Feng et al. (2026). Telomere-to-telomere assembly and haplotype analysis of tetraploid Dendrobium officinale illuminate Orchidaceae polyploid evolution and mycorrhizal symbiosis genes. bioRxiv. https://www.semanticscholar.org/paper/b1df798188e8a8909532f07343a1c167e46291b8
4. Samuel J. Modlin, A. Elghraoui, Deepika Gunasekaran, A. Zlotnicki, Nicholas A. Dillon et al. (2021). Structure-Aware Mycobacterium tuberculosis Functional Annotation Uncloaks Resistance, Metabolic, and Virulence Genes. mSystems. https://www.semanticscholar.org/paper/76ff9a62b36b32cc10e46e71ffd4dd90344e4706
5. Ralf C. Mueller, Nicolai Mallig, J. Smith, Lél Eöery, R. Kuo et al. (2020). Avian Immunome DB: an example of a user-friendly interface for extracting genetic information. BMC Bioinformatics. https://www.semanticscholar.org/paper/b894d9ca8ea2d653bf1711a0c67dab71d054487c
6. Anna K. Childers, S. Geib, S. Sim, M. Poelchau, B. Coates et al. (2021). The USDA-ARS Ag100Pest Initiative: High-Quality Genome Assemblies for Agricultural Pest Arthropod Research. Insects. https://www.semanticscholar.org/paper/a33d31da6f5aee18501cfc2332ff50d5b7f23508
7. Christina M. McCosker, E. Unal, Alayna K. Gigliotti, W. Puryear, J. Runstadler et al. (2025). Molecular mechanisms underlying response to influenza in grey seals (Halichoerus grypus), a potential wild reservoir. Molecular ecology. https://www.semanticscholar.org/paper/bebb135aae1c1182d098fce839c9a3df0cfb2b21
8. Dipil Dhondsekar, S. Mandlik, Shrikant S. Nilewar, Deepa S. Mandlik (2026). Network pharmacology-guided identification of kinase-mediated vascular signalling targets underlying the antihypertensive potential of Brassica rapa L. In Silico Pharmacology. https://www.semanticscholar.org/paper/53100ca5f6c98fbfaf367d7e796f37eace709e7b
9. Kristian Barrett, Cameron J. Hunt, L. Lange, I. Grigoriev, A. Meyer (2023). Conserved unique peptide patterns (CUPP) online platform 2.0: implementation of +1000 JGI fungal genomes. Nucleic Acids Research. https://www.semanticscholar.org/paper/cf508bb4b0c60e0806ee7b9af7440d14c1d31ef2
10. P. Meneely, C. Dahlberg, Jacqueline K. Rose (2019). Working with Worms: Caenorhabditis elegans as a Model Organism. Current Protocols Essential Laboratory Techniques. https://www.semanticscholar.org/paper/a7e7665b4cfc67b3e1c04e29a8f86e56c5e12804
11. L. Zaslavsky, Tie-Jun Cheng, A. Gindulyte, Si-Qian He, Sunghwan Kim et al. (2021). Discovering and Summarizing Relationships Between Chemicals, Genes, Proteins, and Diseases in PubChem. Frontiers in Research Metrics and Analytics. https://www.semanticscholar.org/paper/57b86aef9aae576c2ae4199c0b74971f4c195211
12. B. Waegele, I. Dunger-Kaltenbach, G. Fobo, Corinna Montrone, H. Mewes et al. (2008). CRONOS: the cross-reference navigation server. Bioinformatics. https://www.semanticscholar.org/paper/8c05b3aa0ba01c41ee97c2dc98ea7b5b14ce0e9c
13. Monique Zahn-Zabal, C. Dessimoz, N. Glover (2020). Identifying orthologs with OMA: A primer. F1000Research. https://www.semanticscholar.org/paper/3b77eadcdd6979352c81d0876b0ed3a3ef4215d6
14. Tsz N. Mok, Q. He, Xiao-Xi Zhang, Tat-Hang Sin, Hua-Jun Wang et al. (2022). Effects of 6-Hydroxykaempferol: A Potential Natural Product for Amelioration of Tendon Impairment. Frontiers in Pharmacology. https://www.semanticscholar.org/paper/5051cd4b77d748a62d6efb4ca95e7bcac106c654
15. FuGuo Liu, T. Y. Emmy Lai, Wen-Xia Xu, Guo-Dong Li (2026). ViralMultiNet: A structure-aware multimodal framework for viral protein function prediction in wastewater surveillance. PLOS One. https://www.semanticscholar.org/paper/7d7965ec223f5715675839cb57efdc776d25e216
16. D. Triant, Amy T. Walsh, Gabrielle Hartley, B. Petry, Morgan R. Stegemiller et al. (2023). AgAnimalGenomes: browsers for viewing and manually annotating farm animal genomes. Mammalian Genome. https://www.semanticscholar.org/paper/38a969fd5641e503106cb215010f84ea0a271f99
17. R. Pirani, C. Arias, Kristin L. Charles, Albert K. Chung, J. D. Curlis et al. (2023). A high-quality genome for the slender anole (Anolis apletophallus): an emerging model for field studies of tropical ecology and evolution. G3: Genes|Genomes|Genetics. https://www.semanticscholar.org/paper/3856bf1b43601b80987242d1858d505dd3167fd1
18. M. Antczak, M. Michaelis, M. Wass (2019). Environmental conditions shape the nature of a minimal bacterial genome. Nature Communications. https://www.semanticscholar.org/paper/64b28caf07b96d57daebe3fc02a074857e62ebc5
19. Yan-Ping Tang, Ruo-Tian Gao, Chang-Le Ma, Jin Wang, Jing Li (2025). The biocontrol effects and mechanisms of mycoparasitic Alternaria alternata against Chinese rose powdery mildew. Frontiers in Microbiology. https://www.semanticscholar.org/paper/b9f627bbebbb6623346dbe0adf3f09ba9902bbb7