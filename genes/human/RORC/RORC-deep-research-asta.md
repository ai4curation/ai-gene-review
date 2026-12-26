---
provider: asta
model: Asta Scientific Corpus Retrieval
cached: false
start_time: '2026-12-25T05:58:00.604229'
end_time: '2026-12-25T05:58:07.766503'
duration_seconds: 7.16
template_file: templates/gene_research_go_focused.md
template_variables:
  organism: human
  gene_id: RORC
  gene_symbol: RORC
  uniprot_accession: P51449
  protein_description: 'RecName: Full=Nuclear receptor ROR-gamma; AltName: Full=Nuclear
    receptor RZR-gamma; AltName: Full=Nuclear receptor subfamily 1 group F member
    3; AltName: Full=RAR-related orphan receptor C; AltName: Full=Retinoid-related
    orphan receptor-gamma;'
  gene_info: Name=RORC; Synonyms=NR1F3, RORG, RZRG;
  organism_full: Homo sapiens (Human).
  protein_family: Belongs to the nuclear hormone receptor family. NR1
  protein_domains: NHR-like_dom_sf. (IPR035500); NR_DBD_ROR. (IPR044101); Nucl_hrmn_rcpt_lig-bd.
    (IPR000536); Nuclear_hrmn_rcpt. (IPR001723); ROR_rcpt. (IPR003079)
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
- **UniProt Accession:** P51449
- **Protein Description:** RecName: Full=Nuclear receptor ROR-gamma; AltName: Full=Nuclear receptor RZR-gamma; AltName: Full=Nuclear receptor subfamily 1 group F member 3; AltName: Full=RAR-related orphan receptor C; AltName: Full=Retinoid-related orphan receptor-gamma;
- **Gene Information:** Name=RORC; Synonyms=NR1F3, RORG, RZRG;
- **Organism (full):** Homo sapiens (Human).
- **Protein Family:** Belongs to the nuclear hormone receptor family. NR1
- **Key Domains:** NHR-like_dom_sf. (IPR035500); NR_DBD_ROR. (IPR044101); Nucl_hrmn_rcpt_lig-bd. (IPR000536); Nuclear_hrmn_rcpt. (IPR001723); ROR_rcpt. (IPR003079)

### MANDATORY VERIFICATION STEPS:

1. **Check if the gene symbol "RORC" matches the protein description above**
2. **Verify the organism is correct:** Homo sapiens (Human).
3. **Check if protein family/domains align with what you find in literature**
4. **If you find literature for a DIFFERENT gene with the same or similar symbol, STOP**

### If Gene Symbol is Ambiguous or You Cannot Find Relevant Literature:

**DO NOT PROCEED WITH RESEARCH ON A DIFFERENT GENE.** Instead:
- State clearly: "The gene symbol 'RORC' is ambiguous or literature is limited for this specific protein"
- Explain what you found (e.g., "Found extensive literature on a different gene with the same symbol in a different organism")
- Describe the protein based ONLY on the UniProt information provided above
- Suggest that the protein function can be inferred from domain/family information

### Research Target:

Please provide a comprehensive research report on the gene **RORC** (gene ID: RORC, UniProt: P51449) in human.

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

### [1] Avian Immunome DB: an example of a user-friendly interface for extracting genetic information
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
  - Snippet 1 (score: 0.707)
    > Ever since the advent of commercial next-generation sequencing platforms in the early 2000s with its associated decrease in sequencing costs [1], the number of DNA sequences increased considerably [2]. Generally, these data become publicly accessible in databases provided by projects focussing on different aspects of biological sequence information [3,4]. Ensembl [5] and NCBI [6] for instance, have a strong focus on genome annotation with the help of RNA transcript information while UniProt has a pronounced emphasis on protein-coding genes and biological function of proteins. UniProt's records are either based on manually annotated, non-redundant protein sequences (SwissProt) or on highquality computationally analysed records, which are enriched with automatic annotation (TrEMBL) [7]. Relying on accurate genome annotations and protein descriptions, Gene Ontology (GO) [8,9] categorises gene products and fits them into a computational model of biological systems. Their assignment deploys a controlled vocabulary, so-called GO terms, to link genes and gene products to biological processes, cellular components, or molecular functions.
    > However, genome annotation is not standardised, and each service provider uses their own custom-built annotation pipelines. As a consequence, this often leads to ambiguity in gene names during genome annotation with different gene symbols being given to the same gene or the same gene symbol being given to different, but similar genes. Additionally, since the pre-existing wealth of sequencing information relies on model organisms like human and mouse, there is a strong bias in gene symbols towards those chosen for these species. Particularly for model species, this issue has been partially addressed, for example by the Human Genome Organisation (HUGO) Gene Nomenclature Committee (HGNC) [10], the Vertebrate Gene Nomenclature Committee (VGNC) [11], or the Chicken Gene Nomenclature Consortium [12]. However, this neither guarantees that gene names are harmonised among these consortia, nor does it keep researchers from assigning alternative gene symbols in their annotations, especially when working with non-model species.

### [2] Structure-Aware Mycobacterium tuberculosis Functional Annotation Uncloaks Resistance, Metabolic, and Virulence Genes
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
  - Snippet 1 (score: 0.693)
    > 3. Fig. S2B -match/mismatch colours mixed up? (I think match should be teal and mismatch -red?) 4. Line 162-163: Rv1430 is in UniProt (EC 3.1.1.-) and has been present in Uniprot since version 45 of the gene record: https://www.uniprot.org/uniprot/L7N697. I presume you had conducted your literature analysis before the UniProt entry was updated to include the EC code, so maybe you can add the dates when the data was retrieved from UniProt and other databases you used in the Materials and Methods section? 5. Supplementary text, p. 9, first paragraph. I believe that an unrelated fragment of text was copy-pasted into the second sentence of the paragraph ("Many mutations that altered bacterial clearance...") 6. Supplementary text, p. 12, final paragraph. It should be Rv1191, not Rv1191c. Could you also add a short explanation why you believe it should be classified as a cathepsin (what protein did you transfer this annotation from)?
    > Reviewer #3 (Comments for the Author):
    > In this manuscript, Modlin et al., attempt to tackle the problem of assigning functions to ~1700 hypothetical and/or underannotated genes in the Mycobacterium tuberculosis H37Rv (Mtb) genome. Rapid and accurate annotation of microbial genomes is indeed a very critical and under appreciated part of microbial ecophysiology. This step is especially crucial for pathogenic organisms such as Mtb where accurate functional annotation of these hypothetical proteins could unravel mechanisms which could act as drug targets. The authors employed a two-pronged strategy to define a set of these unannotated or under-annotated genes and to then provide possible functions for many of these genes. First, they undertook a large-scale manual curation of literature to assign functions (including EC numbers for enzymatic functions) to ~575 genes.
  - Snippet 2 (score: 0.645)
    > (I think match should be teal and mismatch -red?)
    > The legend was previously mismatched with the labels. This has been corrected in the new uploaded figure . 4. Line 162-163: Rv1430 is in UniProt (EC 3.1.1.-) and has been present in Uniprot since version 45 of the gene record: https://www.uniprot.org/uniprot/L7N697. I presume you had conducted your literature analysis before the UniProt entry was updated to include the EC code, so maybe you can add the dates when the data was retrieved from UniProt and other databases you used in the Materials and Methods section?
    > The reviewer's presumption is correct; we had stated the date of data retrieval in the caption of Table 1, but we agree it should instead be stated centrally in the Methods. We have now added it to the Methods section as well, for clarity (Lines 696-700) 5. Supplementary text, p. 9, first paragraph. I believe that an unrelated fragment of text was copypasted into the second sentence of the paragraph ("Many mutations that altered bacterial clearance...")
    > We thank the reviewer for catching this accidental insertion. We have now removed the spurious fragment.
    > 6. Supplementary text, p. 12, final paragraph. It should be Rv1191, not Rv1191c. Could you also add a short explanation why you believe it should be classified as a cathepsin (what protein did you transfer this annotation from)?
    > We have removed this speculation in the revised submission.
    > Reviewer #3 (Comments for the Author):
    > In this manuscript, Modlin et al., attempt to tackle the problem of assigning functions to ~1700 hypothetical and/or under-annotated genes in the Mycobacterium tuberculosis H37Rv (Mtb) genome. Rapid and accurate annotation of microbial genomes is indeed a very critical and under appreciated part of microbial ecophysiology. This step is especially crucial for pathogenic organisms such as Mtb where accurate functional annotation of these hypothetical proteins could unravel mechanisms which could act as drug targets.

### [3] The nuclear receptor gene family in the Pacific oyster, Crassostrea gigas, contains a novel subfamily group
- Authors: Susanne Vogeler, T. Galloway, B. Lyons, T. Bean
- Year: 2014
- Venue: BMC Genomics
- URL: https://www.semanticscholar.org/paper/29e50baac3d14631249a6bd08600c8f22a547b7d
- DOI: 10.1186/1471-2164-15-369
- PMID: 24885009
- PMCID: 4070562
- Citations: 96
- Influential citations: 2
- Summary: Fifty-three nuclear receptor sequences were mined from the genome of the Pacific oyster, Crassostrea gigas, containing a highly diverse set of nuclear receptors including a novel NR1 group, which provides important information on presence and evolution of this transcription factor superfamily in invertebrates.
- Evidence snippets:
  - Snippet 1 (score: 0.686)
    > Identification of nuclear receptors in C. gigas genome Putative C. gigas NR sequences were identified through a local combination of tBLASTn and BLASTp searches of genome, CDS and protein databases using the published Pacific oyster genome [48]. The protein sequences (full length sequences, isolated DBD regions and isolated LBD regions) of the 48 H. sapiens and 21 D. melanogaster NRs were downloaded from GenBank and were used as templates for interrogating the C. gigas databases. The DBD (zf-C4) and LBD (hormone_rec) of identified putative oyster NRs were verified by using Pfam (Pfam 26.0) [140] and in addition annotated by using the Conserved Domain Database at NCBI [141]. A BLASTp search using the conserved domains and the full length sequences against the non-redundant (nr) Metazoan protein database at NCBI was used for a first characterization of the putative nuclear receptors.
    > Nomenclature of the putative C. gigas nuclear receptors was based on phylogenetic analyses using conserved domains and sequence similarities of full length sequences to the NRs from H. sapiens and D. melanogaster. Genes were classified to nuclear receptor subfamily groups based on the nomenclature guidelines [13], if a single representative was identified. For groups, which include several representatives, the nomenclature name of the closest orthologs were given or listed with the Greek suffix α-δ. Nuclear receptors, which showed similarities to two or more NR subfamily groups, were named after all group names. Nuclear receptors, which could not be assigned to a NR subfamily group or for which sequence could not be resolved, were labelled as CgNHRs.

### [4] CellPhoneDB: inferring cell–cell communication from combined expression of multi-subunit ligand–receptor complexes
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
  - Snippet 1 (score: 0.684)
    > CellPhoneDB stores ligand-receptor interactions, as well as other properties of the interacting partners, including their subunit architecture and gene and protein identifiers. To create the content of the database, four main .csv data files are required: gene_input.csv, protein_input.csv, complex_input.csv and interaction_input.csv (Fig. 4).
    > gene_input Mandatory fields are 'gene_name', 'uniprot', 'hgnc_symbol' and 'ensembl'. This file is critical for establishing the link between the scRNA-seq data and the interaction pairs stored at the protein level. It includes the following gene and protein identifiers: (i) gene name ('gene_name'), (ii) UniProt identifier ('uniprot'), (iii) HUGO Nomenclature Committee (HGNC) symbol ('hgnc_symbol') and (iv) gene Ensembl identifier (ENSG) ('ensembl'). To create this file, lists of linked proteins and gene identifiers are downloaded from UniProt and merged using gene names. Several rules need to be considered when merging the files • UniProt annotation prevails over the gene Ensembl annotation when the same gene Ensembl identifier points toward different UniProt identifiers. • UniProt and Ensembl lists are also merged by their UniProt identifier, but this information is used only when the UniProt or Ensembl identifier is missing in the original list merged by gene name. • If the same gene name points toward different HGNC symbols, only the HGNC symbol matching the gene name annotation is considered. • Only one HLA isoform is considered in our interaction analysis, and it is stored in a manually HLA-curated list of genes, named HLA_curated.
    > protein_input Mandatory fields are 'uniprot' and 'protein_name'.

### [5] CRONOS: the cross-reference navigation server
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
  - Snippet 1 (score: 0.682)
    > In order to detect gene and protein names which are assigned to products of different genes and thus result in erroneous cross-references, dedicated lists are created for each organism separately. Organism-specific lists are necessary, since terms that are ambiguous in one organism might be explicit in another. For example, ADORA2 is an ambiguous gene name in Homo sapiens but not in mouse, and GALT in mouse but not in H.sapiens.
    > In a first step, ambiguous names within the databases were extracted. If a name occurs in at least two entries describing different genes or proteins (splice variants count as one gene/protein), this particular name is marked as ambiguous and is excluded from the mapping process. In a second step, corresponding gene names occurring in the manually annotated sections of RefSeq as well as in UniProt were analyzed. Entries containing the same gene product name and having a one-to-many or many-to-many relation (e.g. one Swiss-Prot entry maps to many RefSeq entries) were scrutinized for misleading annotation. This process is done manually by inspecting additional information like sequence similarity or functional information about the involved entries. In most of the cases, the exclusion of the ambiguous gene names resulted in correct one-to-one relations.
    > As statistical analysis revealed (Supplementary Material S2) that gene names with less than four letters are exceptionally error-prone, only gene names with at least four letters are kept for mapping purposes. However, gene names with less than four letters can be queried, e.g. a search for the tumor suppressor 'p53' reveals the respective entries with the official gene name 'TP53'. Organism-specific lists of ambiguous gene and protein names are available for download on the CRONOS home page.

### [6] Molecular mechanisms underlying response to influenza in grey seals (Halichoerus grypus), a potential wild reservoir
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
  - Snippet 1 (score: 0.673)
    > Top hits were required to have a percent query coverage (QC) ≥ 80 to be used for annotating transcripts. A subsequent blastx search against the Swiss-Prot database (downloaded from NCBI 07/02/2021) for transcripts without a sufficient hit was conducted using the parameters max_target_seqs 2, max_hsps 1, e-value 0.001 and qcov_hsp_perc 80. Genes without a published gene symbol (named 'LOC' + Gene ID in NCBI's database) were assigned a UniProt gene symbol based on the protein annotation listed in the RefSeq entries, when possible. Ultimately, a list of transcript identifiers and gene symbols were compiled into a transcript-to-gene map for subsequent analyses.
    > To further facilitate analyses of gene functions, additional steps were taken to identify the putative function of genes annotated with a symbol that began with 'LOC'. First 'LOC' genes with a protein-coding gene description in NCBI's database were manually assigned the appropriate gene symbol. Transcript sequences of remaining 'LOC' genes were queried through a blastn search against NCBI's nucleotide database (parameters: max target seq = 2, max hsps = 1, evalue = 0.01, perc identity = 90). Results from the blastn search were filtered to exclude hits with query coverage < 90 and hits that included vague terms (e.g., 'uncharacterized', 'genome assembly' and 'chromosome'). Gene symbols were extracted from the first hit for each transcript and assigned as the identity of that gene for genes with only a single transcript with hits or with consistent hits across transcripts. For genes with multiple transcripts that matched different gene symbols, the annotation was manually determined based on the number of transcripts for each gene symbol hit and query coverage/% identity values. For any 'LOC' genes that were identified as a gene already present in the dataset, gene counts were concatenated for further analysis.

### [7] Gene Characterization Index: Assessing the Depth of Gene Annotation
- Authors: Danielle Kemmer, R. Podowski, D. Yusuf, J. Brumm, W. Cheung et al.
- Year: 2008
- Venue: PLoS ONE
- URL: https://www.semanticscholar.org/paper/19a19f827fdaff81964052e66dad8331241a5a2e
- DOI: 10.1371/journal.pone.0001440
- PMID: 18213364
- PMCID: 2194620
- Citations: 12
- Influential citations: 1
- Summary: Applying the Gene Characterization Index to genes within pharmaceutically relevant classes, it confirmed known drug targets as high-scoring genes and revealed potentially interesting novel targets with low characterization indexes.
- Evidence snippets:
  - Snippet 1 (score: 0.671)
    > In a second assessment of model performance, we showed that GCI annotation levels correlated well with Gene Ontology terms of molecular function, with no correlations observed for the biological process and cellular component categories. This observation revealed that GCI scores, which are based on specific gene attributes, referred to unambiguous cellular functions such as binding, receptor, transporter or enzyme activities rather than higherranking biological processes or cellular components of a gene's activity. It also became apparent that the level of functional annotation captured by the GCI scoring model increasingly paralleled GO molecular function hierarchies the deeper a gene's functional characterization reached.
    > Applying the GCI to 3 major protein families of current drug targets, we presented each family's overall annotation status and pointed to potential candidates for further investigation within these highly ''druggable'' gene classes. Most likely due to their great sequence diversity rendering homology searches across species more difficult, the sequencing of the human genome had revealed many new GPCRs. In our survey, this gene class produced the largest fraction of weakly characterized genes leaving ample opportunity for further investigations. The small protein family of nuclear receptors, to the contrary, displayed less room for development with the majority of genes deeply characterized, possibly due to their small number and easy accessibility compared to membrane-bound receptors. Even though both families of ionchannel genes lacked genes remaining at the very low end of the characterization scale, there still was prospect of novel therapeutic applications owing to hitherto untargeted subunits of target protein complexes and family members regulating protein structure. Given that over 50% of current drugs target G protein-coupled receptors, nuclear receptors and ion channels and that the majority of new drugs target precedent domains, to tap the full potential of these families by highlighting any neglect may be important for the advancement of therapeutic approaches by small molecule drugs.
    > As opposed to the common belief that corporate interest had a negative impact on scientific progress in particular through the filing of patents on genes and gene-derived sequences, we observed that patenting did not hamper gene characterization.

### [8] RM2Target v2.0: an updated database for the target genes of writers, erasers, and readers of RNA modifications
- Authors: Xiaoqiong Bao, Qi Jiang, Wei-Xuan Chen, Hui-Qin Li, Xuan Li et al.
- Year: 2025
- Venue: Nucleic Acids Research
- URL: https://www.semanticscholar.org/paper/15dbf5509222f17a624912633aa05cc9183fcc70
- DOI: 10.1093/nar/gkaf1206
- PMID: 41206768
- PMCID: 12807602
- Citations: 9
- Influential citations: 1
- Summary: The new RM2Target v2.0 will serve as a foundational resource for exploring RNA epitranscriptomic regulation, enabling investigations into cross-talk among modifications, underlying molecular mechanisms, and disease connections, thereby facilitating both basic research and translational applications in RNA epigenetics.
- Evidence snippets:
  - Snippet 1 (score: 0.670)
    > To obtain basic information on WERs and their target genes, such as official gene symbols, gene IDs, gene types, and genomic locations, gene annotations were downloaded from the GENCODE project [ 44 ] for human and mouse, and from NCBI [ 45 ] and Ensembl [ 46 ] for the other species. Genomic locations were extracted from the corresponding GTF annotation files. Gene symbols were primarily standardized based on the NCBI Gene database [ 45 ] for mRNAs and lncRNAs, GtR-NAdb [ 47 ] for tRNAs, miRbase [ 48 ] for microRNAs, and cir-cBase [ 49 ] for circRNAs. Deprecated or substituted versions of genes were filtered out. The LiftOver [ 50 ] program was employed to convert and unify genomic coordinates across different genome assembly versions.
    > The functional descriptions of WERs were compiled based on the UniProt database [ 51 ] and further supplemented with evidence from relevant publications, with particular emphasis on their functions as RNA modification regulatory proteins.

### [9] Europe PMC annotated full-text corpus for gene/proteins, diseases and organisms
- Authors: Xiao Yang, Shyamasree Saha, A. Venkatesan, S. Tirunagari, Vid Vartak et al.
- Year: 2023
- Venue: Scientific Data
- URL: https://www.semanticscholar.org/paper/fcd1d26d443a982ea79e1351bfaf791209e7c74d
- DOI: 10.1101/2023.02.20.529292
- PMID: 37857688
- PMCID: 10587067
- Citations: 19
- Influential citations: 1
- Summary: A human-annotated full-text corpus for biomedical entities, comprising 300 full-text open-access research articles, is developed, describing the corpus and details how to access and reuse this open community resource.
- Evidence snippets:
  - Snippet 1 (score: 0.668)
    > Examples are for illustrative purposes only and specific to each case, hence not all the entities are shown and highlighted. RED: Gene/Protein BLUE: Disease GREEN: Organism a. Biomedical concepts Gene/Protein: Annotations could be specific gene/protein names or classes/family names of gene/proteins. In particular, very broad concepts like "protein", "gene", "enzyme", "receptors", "kinase", "cytokine", "transcription regulators/factors" are out of the scope of annotations. However, family/subtype names of those concepts are considered for the annotations, such as "amylolytic enzyme", "antioxidant enzyme", "map kinase p38", because these terms narrow the concepts to specific families of gene/protein, enzyme.
    > Annotators can refer to Uniprot and Protein Ontology.

### [10] Protocol for analysis of plasma proteomes from patients with hepatocellular carcinoma receiving combination therapy
- Authors: Z. Pan, Ling Du, Feng Liu
- Year: 2024
- Venue: STAR Protocols
- URL: https://www.semanticscholar.org/paper/1632ed4453801a085e45bc15fbeccd9d47313c04
- DOI: 10.1016/j.xpro.2024.103308
- PMID: 39321025
- PMCID: 11462194
- Citations: 1
- Summary: Plasma shows distinct metabolomic and proteomic signatures in response to combination therapy with lenvatinib and anti-programmed death-1 (PD-1) antibody in treating hepatocellular carcinoma (HCC) and a protocol for analyzing plasma proteomes from patients with HCC is presented.
- Evidence snippets:
  - Snippet 1 (score: 0.665)
    > The above commands list the methods to retrieve gene symbols (like UniProt: MASP2), UniProt entry names (like UniProt: MASP2_HUMAN), and protein UniProt accession number (like UniProt: O00187). We use gene symbols for enrichment analysis.
    > 25. Enrichment analysis using R package UniprotR. Note: The functional enrichment analysis of the differential proteins is performed using R package UniprotR. 16 In our paper, we utilized the online functional enrichment analysis tool Metascape. 25 However, there is no R version of Metascape. Another R package, clusterProfiler, is commonly used in enrichment analysis. 10 Since clusterProfiler only supports ENTREZ ID, protein accession numbers or protein names must be converted into ENTREZ ID using ID transformation R packages, such as org.Hs.eg.db (https://bioconductor.org/packages/ release/data/annotation/html/org.Hs.eg.db.html), biomaRt, 26 or gconvert function in g:pro-filer2. 27 It is important to note, however, that not all protein accessions or protein names can be successfully connected to ENTREZ IDs using these tools. Interestingly, UniprotR is ideally suited for proteomics results due to its ability to use all accession numbers or protein names for enrichment analysis.
    > Note: The figures will write into a single PDF file in current directory.
    > Note: In some instances, functional enrichment analysis may not yield significant results. See problem 4.

### [11] Multiple model species selection for transcriptomics analysis of non-model organisms
- Authors: Tun-Wen Pai, Kuan Li, Cing-Han Yang, Chin-hwa Hu, Han-Jia Lin et al.
- Year: 2018
- Venue: BMC Bioinformatics
- URL: https://www.semanticscholar.org/paper/110be4fb3dd4a35e32df8f6ec7f467b8860f84c5
- DOI: 10.1186/s12859-018-2278-z
- PMID: 30367568
- PMCID: 6101069
- Citations: 13
- Summary: This work proposed a novel approach for finding the most effective reference model species through taxonomic associations and ultra-conserved orthologous (UCO) gene comparisons among species and showed that the proposed system indeed provides superior performance by selecting appropriate multiple species for transcriptomic analysis compared to traditional approaches.
- Evidence snippets:
  - Snippet 1 (score: 0.664)
    > For effective and efficient gene functional analysis in this study, a total of 291 eukaryotic reference model species were verified and selected from the Kyoto Encyclopedia of Genes and Genomes (KEGG) [14], Universal Protein Resource (UniProt) [15], and NCBI RefSeq [16] databases simultaneously. These 291 selected species possess comprehensive gene annotations for functional enrichment analysis. The NCBI RefSeq database contains non-redundant, well-annotated, and curated information for genomic DNA, RNA, and protein sequences, and genomes in RefSeq are copies of selected assembled genomes available in GenBank. This annotated information from RefSeq can be accessed through the BLAST, Entrez, and NCBI FTP sites. In order to utilize functional information from the biological pathway and GO annotations, initial integration with both the KEGG and UniProt databases was performed in advance. We collected all annotated genes and corresponding pathway information for differential expression analysis, in particular for the 291 selected model species. In other words, we collected corresponding GO annotations from UniProt and functional molecular interaction relationships from KEGG. The UniProt database is a freely accessible website that provides comprehensive protein sequences and corresponding high-quality, curated functional annotations. Therefore, we retrieved gene information including the protein ID, gene ID, and corresponding GO annotations for the 291 selected model species from UniProt in advance. The downloaded information from these two databases was integrated by mapping the information to protein IDs and gene IDs indexed by the RefSeq database. We also downloaded the NCBI Taxonomy database, which contains almost all species appearing in the NCBI database and the detailed corresponding positions of these species within the phylogenetic tree. Lineage information for all organisms in this database allows users to select appropriate reference species from among the 291 reference model species. The NCBI Taxonomy database is the standard nomenclature and classification repository for the INSDC, comprising the GenBank, ENA (EMBL), and DDBJ databases [17]. It includes the names and taxonomic lineages of species based on either nucleotide or protein sequences collected in the INSDC databases.

### [12] Gene Discovery through Transcriptome Sequencing for the Invasive Mussel Limnoperna fortunei
- Authors: Marcela Uliano-Silva, Juliana A. Americo, R. Brindeiro, F. Dondero, F. Prosdocimi et al.
- Year: 2014
- Venue: PLoS ONE
- URL: https://www.semanticscholar.org/paper/6e168d6898550dc5793d4b1606efdb9c7e9caaed
- DOI: 10.1371/journal.pone.0102973
- PMID: 25047650
- PMCID: 4105566
- Citations: 54
- Influential citations: 4
- Summary: The presence of toll-like receptors gives a first insight into an immune system that could be more complex than previously assumed and may be involved in the prevention of disease and extinction when population densities are high and the apparent lack of special adaptations to extremely low O2 levels is a target worth pursuing for the development of a molecular control approach.
- Evidence snippets:
  - Snippet 1 (score: 0.656)
    > BLAST analysis returned significant similarities (e-value cutoff , = 10 25 ) with other protein-coding genes for a small fraction of assembled genes. Table 3 reports the results obtained against the three major protein databases, UNIPROT, NCBI non redundant (nr) and eggNOG. UNIPROT more frequent BLAST hits were against human sequences (16%), Mus musculus (15%), Ratus novergicus (9%) and Drosophila melanogaster (5%). The reproducibility of results in different databases highlights the robustness of the analysis. However, almost 71% of unigenes were not annotated in BLAST searches with protein sequences from the NCBI nr database (FASTA sequences and the annotation text file can be downloaded at http://goo.gl/DZt7K8). We identified several key genes for gene-environment relationships such as cytochrome P450, proteins involved in the toll-like receptors signaling pathway, glutathione S-transferase (GST), gammaglutamil-transpeptidase (GGT) and adhesive proteins Mepf1 (9 unigenes) and Mepf2 (103 unigenes) (Table S2 in supporting information presents the KEGG Orthology identifiers (KO) and the unigenes IDs). For a more straightforward analysis, Table 4 shows the quantity of unigenes annotated as cellular defensesrelated genes through BLAST searches against C. gigas protein sequences (Table S5 presents L. fortunei IDs for genes in Table 4).
    > A total of 3,612 L. fortunei unigenes were classified into 20 of 24 functional categories at eggNOG database (Figure 2). KO identifiers were assigned to 2,579 unigenes, indicating involvement in 292 different pathways (Table S2). These sequences could be assigned to specific KEGG classes: 39.8% to genetic information processing (GIP); 34.3% to metabolism (with enzymes being the most abundant subcategory, 368 unigenes) and 11.5% to Signaling and cellular processes, including cytoskeleton proteins and transporters.

### [13] Nuclear Orphan Receptors Regulate Transcription of the Gene for the Human Luteinizing Hormone Receptor*
- Authors: Y. Zhang, M. Dufau
- Year: 2000
- Venue: The Journal of Biological Chemistry
- URL: https://www.semanticscholar.org/paper/22fb6d2c341b1bf1a9cc087861ddc600a6703d2a
- DOI: 10.1074/jbc.275.4.2763
- PMID: 10644740
- Citations: 61
- Summary: Recognition of a common cognate site by the proteins with antagonistic functions implies that a net regulation of the hLHR gene may result from the relative availability of repressors and activator in a physiological state.
- Evidence snippets:
  - Snippet 1 (score: 0.653)
    > Isolation of Nuclear Receptors through Binding to the hLHR Promoter in Yeast-The yeast one-hybrid system was employed to identify regulatory proteins that specifically bind to the hLHR promoter via the direct-repeat motif. A target sequence containing tandem hs1, hs2, and adjacent sequences (designated as HS) was used to screen a human placenta cDNA library. Nine His ϩ and LacZ ϩ dual positive clones were selected from 3.5 million yeast transformants and then verified by restored His ϩ /LacZ ϩ phenotypes in the subsequent several rounds of transformation into wild-type reporter strain (see "Materials and Methods"). Sequence analysis of the nine positive clones followed by a search in the GenBank identified three human nuclear orphan receptors and two human retinoid acid receptors. Two clones with different lengths of 5Ј-and 3Ј-flanking regions encoded the full-length EAR2 receptor. Three clones corresponded to the EAR3/COUP-TFI orphan receptor; one of these was full-length, and the others were identical clones lacking 11 amino acids at the N terminus. The third gene was identified as the full-length orphan receptor TR4 in two clones. The other two clones that corresponded to RAR␣ and RXR␤ receptors were N-terminus-truncated forms lacking 110 amino acids and 38 amino acids, respectively.
    > These results suggested that multiple proteins recognized the same HS region, and this was confirmed in binding selectivity assays. A mutant yeast reporter strain in which the direct-repeat motif was disrupted through mutation of the hs1 site (m1) was established. The cDNAs corresponding to the five receptors were transformed into this mutant strain. The complete lack of growth (data not shown) of the transformants in histidine-deficient plates confirmed that we had cloned EAR2, EAR3/COUP-TFI, TR4, and RAR␣ and RXR␤ through their specific binding to the direct-repeat motif of the hLHR gene promoter.
    > Characterization of the Binding Specificity of the Nuclear Orphan Receptors for the hLHR Promoter in Vitro-The nuclear orphan receptors EAR2, EAR3/COUP-TFI, and TR4 belong to the same RAR/TR/orphan receptor subfamily within the nuclear receptor superfamily.

### [14] Large-scale gene function analysis with PANTHER Classification System
- Authors: H. Mi, A. Muruganujan, J. Casagrande, P. Thomas
- Year: 2013
- Venue: Nature protocols
- URL: https://www.semanticscholar.org/paper/c258d0814ac16455fa48f752c22b3bd4bdce03c1
- DOI: 10.1038/nprot.2013.092
- PMID: 23868073
- PMCID: 6519453
- Citations: 2430
- Influential citations: 190
- Summary: This protocol provides a detailed description of how to analyze genome-wide experimental data with the PANTHER classification system, and redesigned the website interface to improve both user experience and the system's analytical capability.
- Evidence snippets:
  - Snippet 1 (score: 0.653)
    > This tool returns the results as a gene list webpage (Fig. 5). The page displays all the IDs from the uploaded gene list and their mapped PANTHER sequence IDs, as well as ontology and pathway terms. The page contains the following information (Fig. 5).
    > Gene ID. This is the identifier for genes in the PANTHER library. The format is as follows: organism|gene database source = gene id|protein database source = protein id. For example, HUMAN|ENSEMBL = ENSG00000111262|UniProtKB = Q09470 is a human sequence; the gene sequence is from ENSEMBL with id ENSG00000111262 and the protein sequence is from UniProt with id Q09470. Mapped IDs. IDs from the uploaded gene list that are mapped to the gene ids in the first column. Gene Name/Gene Symbol. The Entrez gene definition and gene symbol.
    > PANTHER Family/Subfamily. The name and identifier of the PANTHER family or subfamily where the gene in the first column is in. GO Molecular Function, Biological Process and Cellular Component. These are GO terms from PANTHER GO slim (GO slim is a subset of GO terms that gives a broad overview of the GO ontology) describing the function of the gene product. PANTHER Protein Class. This is a PANTHER index term describing protein classes.
    > Pathway. Pathway and pathway components that are linked to the PANTHER subfamily in column 4. The subfamily is linked to the pathway component when at least one of its member genes is associated with the component directly by manual curation.
    > Species. The organism of the gene in column 1.
    > Once you reach the gene list page, you can make the following changes to view the results. Sort the list. The list can always be sorted by clicking on any of the underlined column names. A yellow triangle appears in front of the column name that you choose to sort. The orientation of the triangle indicates whether the sort is ascending or descending. Customize columns. You can click on the 'x' button next to the column names to collapse the column.
    > Converting a list to another list type. Select the genes you want to convert by clicking the checkboxes. The default is for all genes in the list. Saving the list.

### [15] Developmental effects of sulfated thyroid hormones in sea urchin skeletogenesis suggest activation of non-canonical thyroid hormone signaling pathway
- Authors: Katherine Tieman, Andreas Heyland
- Year: 2025
- Venue: Frontiers in Endocrinology
- URL: https://www.semanticscholar.org/paper/54a7ca1d4a54adcccc1ac35f5ae14be069100c14
- DOI: 10.3389/fendo.2025.1648899
- PMID: 40917358
- PMCID: 12408288
- Citations: 2
- Summary: STHs have a developmental function in sea urchin skeletogenesis, likely mediated by the αPβG integrin rather than the NTHR, and highlights the importance of non-canonical TH signaling in invertebrate development, encouraging further exploration of TH pathways in non-chordate animals.
- Evidence snippets:
  - Snippet 1 (score: 0.649)
    > BLAST searches using the human receptor sequences were performed on the UniProt database (29) to identify orthologs to the human receptors from selected species, to verify gene annotations, and obtain sequence similarity percentages. To further confirm that the identified receptors are true orthologs, we used the OMA browser (https://omabrowser.org/oma/home/) to cross-check receptors within the Hierarchical Orthologous Groups (HOG) category, which clusters genes based on inferred orthologous relationships (30). This verification step provided additional confidence in the evolutionary relationships of the receptors used in further modeling analyses. For H. sapiens avb3 we used proteins P06756 (av) and P05106 (b3). For sea urchin aPbG we used proteins Q9U6S1 (aP) and P92163 (bG). FASTA sequences for the following receptors were obtained from UniProt

### [16] Identifying orthologs with OMA: A primer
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
  - Snippet 1 (score: 0.645)
    > Get more information about your gene. After searching for your gene, you will be taken to the gene's page, which provides some external information. You can also find this by clicking on the Information tab. The information for our example gene, which corresponds to the human protein S100 calcium binding protein P, is shown in Figure 5. The information page includes the OMA ID, description, organism, locus, other IDs and cross-reference, domain architectures, and Gene Ontology annotations.

### [17] An embedding-based framework enables statistical testing of gene-set function hypotheses inferred by large language models
- Authors: Yan-Hao Tan, Li-Ju Wang, Tianyuzhou Liang, Ying-Ju Lai, Chien-Hung Shih et al.
- Year: 2026
- Venue: Nature Communications
- URL: https://www.semanticscholar.org/paper/4ee3e30c14f90463927180ad11f99b48d0a234f4
- DOI: 10.1038/s41467-026-75972-z
- PMID: 42669697
- PMCID: 13526818
- Citations: 1
- Summary: An embedding-based statistical framework is developed that transforms gene and function descriptions into vector representations, enabling statistical testing of gene-gene and gene-function relationships and quantitative prioritization of de novo functional hypotheses inferred by LLMs.
- Evidence snippets:
  - Snippet 1 (score: 0.643)
    > This study focused on human protein-coding genes because they represent the most well-annotated portion of the genome, with reliable functional summaries, and are typically the primary focus of functional annotation analyses. We obtained functional summaries of individual genes from three widely used databases: (1) NCBI Gene 32 , which curates descriptions from multiple sources such as RefSeq under the "Summary" field, (2) Alliance of Genome Resources 33 , where descriptions are generated from structured gene data such as ontology terms and ortholog sets under the "Automated Description" field, and (3) UniProt 34 , which focuses on protein-level functions under the "Function" field. The NCBI database was accessed using its API, Entrez Programming Utilities (E-utilities), while descriptions from Alliance of Genome Resources and UniProt were directly downloaded from their respective databases. The number of genes retrieved from each database was 18,753 from NCBI, 18,600 from Alliance of Genome Resources, and 16,343 from UniProt, with 16,329 genes shared across all three databases. We preprocessed the gene descriptions to remove irrelevant information, such as source attribution found in NCBI descriptions (e.g., "[provided by RefSeq, Jul 2008]"). After preprocessing, each gene name was combined with its corresponding functional summary and input into the embedding models to generate gene embeddings.
    > We also generated de novo gene descriptions using an RAG approach. For each gene, we first retrieved the 100 most relevant sentences from PubMed and PubMed Central via the LitSense 35 API using biological context-specific queries: "function of 'gene symbol'", "'gene symbol' pathway association", "'gene symbol' transcriptional response", "'gene symbol' disease association". The numbers of genes under each biological context were 18,723, 18,723, 18,288, and 18,548, respectively. To restrict the temporal scope of knowledge and ensure controlled evaluation, we filtered the retrieved sentences to retain only those from publications published in or before October 2023, consistent with the versions of curated gene databases used in this study.

### [18] Genome assembly variation and its implications for gene discovery in nematode species
- Authors: Grace M. Mariene, J. Wasmuth
- Year: 2024
- Venue: bioRxiv
- URL: https://www.semanticscholar.org/paper/559336e5d83dfc01da0e1e53641f3d557afea303
- DOI: 10.1101/2024.02.26.582167
- PMID: 39832614
- Citations: 1
- Summary: It is demonstrated that assembly variations can significantly affect gene family composition, with notable differences in critical gene families like cyp, gst, ugt, and nhr, which emphasizes the imperative for continuous refinement of genomic resources.
- Evidence snippets:
  - Snippet 1 (score: 0.642)
    > Members of the Cytochrome P450 (CYP), Glutathione S-transferase (GST), UDP-glucuronosyltransferase (UGT) and nuclear hormone receptors (NHR) gene families were identified by comparing each assembly's predicted gene models against the full C. elegans gene models using BLASTP (Altschul et al., 1990;Camacho et al., 2009;Boratyn et al., 2012). The top hit of each gene model was selected and the gene class annotation from WormBase Parasite (release 17) (Howe et al., 2017) used to identify the gene family members. In each species and for every gene family, we used OrthoFinder2 (Emms & Kelly, 2019), (with parameters set to -S blast, otherwise default) to detect homologs and cluster them with the C. elegans proteins. We then computed the percentage differences between the minimum and maximum counts of gene models and the members of the CYP, GST, UGT and NHR gene families predicted in all the assemblies used in the study.

### [19] ZINC 15 – Ligand Discovery for Everyone
- Authors: T. Sterling, J. Irwin
- Year: 2015
- Venue: Journal of Chemical Information and Modeling
- URL: https://www.semanticscholar.org/paper/21a68c997cf5db910bb49a22be64b8165b773835
- DOI: 10.1021/acs.jcim.5b00559
- PMID: 26479676
- PMCID: 4658288
- Citations: 3244
- Influential citations: 228
- Summary: A suite of ligand annotation, purchasability, target, and biology association tools, incorporated into ZINC and meant for investigators who are not computer specialists, offer new analysis tools that are easy for nonspecialists yet with few limitations for experts.
- Evidence snippets:
  - Snippet 1 (score: 0.639)
    > We process activity annotations for molecular targets, not for whole organisms. We normalized pKi, IC50, EC50, AC50, and pIC50 to a single standard pKi value, which we rounded to two decimal places. 108 We filtered out data flagged with the data_validity_comment field indicating possible problems in the source document. We associate compounds annotated for protein complexes to each of the genes involved in that complex. Two common areas of biology where multigene complexes are observed is for the cell surface receptor integrins and the ligand-gated ion channels such as the nicotinic acetylcholine receptor. For instance, integrin VLA-1 is an alpha-1/beta-1 heterodimer of two genes, ITGA1 and ITGB1, respectively. Likewise, nAChRs such as (alpha-3)2(beta-4)3 is a heteropentamer of two genes CHRNA3 and CHRNB4, respectively. In such cases, compounds annotated for the complex are associated with each of the constituent genes. For single proteins, we used Uniprot gene symbols 109 based on the Uniprot accession codes in ChEMBL. Orthologs in the TrEMBL part of Uniprot often did not have assigned gene symbols, in which case we used the Uniprot accession code as a provisional gene name.
    > Major Classes and Subclasses. We assigned target classes and subclasses based on the first two subfields of the protein_class field of the protein_classification table of ChEMBL. In this version of ZINC there are 42 subclasses grouped into 15 major target classes: membrane receptor, ion channel, transporter, transcription factor, enzyme, epigenetic, and 9 other catch-all classes for the few cases when none of these fit.
    > Fingerprints. We computed 512 bit fingerprints using the Morgan algorithm with radius 2 as implemented in RDKit. Stereoisomers and some very near neighbors have identical fingerprints, resulting in approximately 50% fewer fingerprints than substances, on average. We grouped fingerprints into three classes, interesting, current, and benched for faster searching.

## Notes

- This provider combines `search_papers_by_relevance` with `snippet_search`.
- No synthesis or second-stage model call is performed.

## Citations

1. Ralf C. Mueller, Nicolai Mallig, J. Smith, Lél Eöery, R. Kuo et al. (2020). Avian Immunome DB: an example of a user-friendly interface for extracting genetic information. BMC Bioinformatics. https://www.semanticscholar.org/paper/b894d9ca8ea2d653bf1711a0c67dab71d054487c
2. Samuel J. Modlin, A. Elghraoui, Deepika Gunasekaran, A. Zlotnicki, Nicholas A. Dillon et al. (2021). Structure-Aware Mycobacterium tuberculosis Functional Annotation Uncloaks Resistance, Metabolic, and Virulence Genes. mSystems. https://www.semanticscholar.org/paper/76ff9a62b36b32cc10e46e71ffd4dd90344e4706
3. Susanne Vogeler, T. Galloway, B. Lyons, T. Bean (2014). The nuclear receptor gene family in the Pacific oyster, Crassostrea gigas, contains a novel subfamily group. BMC Genomics. https://www.semanticscholar.org/paper/29e50baac3d14631249a6bd08600c8f22a547b7d
4. M. Efremova, M. Vento-Tormo, S. Teichmann, R. Vento-Tormo (2020). CellPhoneDB: inferring cell–cell communication from combined expression of multi-subunit ligand–receptor complexes. Nature Protocols. https://www.semanticscholar.org/paper/6a3b3e4a2eebc3fad3b03ee6d8228264247abbc8
5. B. Waegele, I. Dunger-Kaltenbach, G. Fobo, Corinna Montrone, H. Mewes et al. (2008). CRONOS: the cross-reference navigation server. Bioinformatics. https://www.semanticscholar.org/paper/8c05b3aa0ba01c41ee97c2dc98ea7b5b14ce0e9c
6. Christina M. McCosker, E. Unal, Alayna K. Gigliotti, W. Puryear, J. Runstadler et al. (2025). Molecular mechanisms underlying response to influenza in grey seals (Halichoerus grypus), a potential wild reservoir. Molecular ecology. https://www.semanticscholar.org/paper/bebb135aae1c1182d098fce839c9a3df0cfb2b21
7. Danielle Kemmer, R. Podowski, D. Yusuf, J. Brumm, W. Cheung et al. (2008). Gene Characterization Index: Assessing the Depth of Gene Annotation. PLoS ONE. https://www.semanticscholar.org/paper/19a19f827fdaff81964052e66dad8331241a5a2e
8. Xiaoqiong Bao, Qi Jiang, Wei-Xuan Chen, Hui-Qin Li, Xuan Li et al. (2025). RM2Target v2.0: an updated database for the target genes of writers, erasers, and readers of RNA modifications. Nucleic Acids Research. https://www.semanticscholar.org/paper/15dbf5509222f17a624912633aa05cc9183fcc70
9. Xiao Yang, Shyamasree Saha, A. Venkatesan, S. Tirunagari, Vid Vartak et al. (2023). Europe PMC annotated full-text corpus for gene/proteins, diseases and organisms. Scientific Data. https://www.semanticscholar.org/paper/fcd1d26d443a982ea79e1351bfaf791209e7c74d
10. Z. Pan, Ling Du, Feng Liu (2024). Protocol for analysis of plasma proteomes from patients with hepatocellular carcinoma receiving combination therapy. STAR Protocols. https://www.semanticscholar.org/paper/1632ed4453801a085e45bc15fbeccd9d47313c04
11. Tun-Wen Pai, Kuan Li, Cing-Han Yang, Chin-hwa Hu, Han-Jia Lin et al. (2018). Multiple model species selection for transcriptomics analysis of non-model organisms. BMC Bioinformatics. https://www.semanticscholar.org/paper/110be4fb3dd4a35e32df8f6ec7f467b8860f84c5
12. Marcela Uliano-Silva, Juliana A. Americo, R. Brindeiro, F. Dondero, F. Prosdocimi et al. (2014). Gene Discovery through Transcriptome Sequencing for the Invasive Mussel Limnoperna fortunei. PLoS ONE. https://www.semanticscholar.org/paper/6e168d6898550dc5793d4b1606efdb9c7e9caaed
13. Y. Zhang, M. Dufau (2000). Nuclear Orphan Receptors Regulate Transcription of the Gene for the Human Luteinizing Hormone Receptor*. The Journal of Biological Chemistry. https://www.semanticscholar.org/paper/22fb6d2c341b1bf1a9cc087861ddc600a6703d2a
14. H. Mi, A. Muruganujan, J. Casagrande, P. Thomas (2013). Large-scale gene function analysis with PANTHER Classification System. Nature protocols. https://www.semanticscholar.org/paper/c258d0814ac16455fa48f752c22b3bd4bdce03c1
15. Katherine Tieman, Andreas Heyland (2025). Developmental effects of sulfated thyroid hormones in sea urchin skeletogenesis suggest activation of non-canonical thyroid hormone signaling pathway. Frontiers in Endocrinology. https://www.semanticscholar.org/paper/54a7ca1d4a54adcccc1ac35f5ae14be069100c14
16. Monique Zahn-Zabal, C. Dessimoz, N. Glover (2020). Identifying orthologs with OMA: A primer. F1000Research. https://www.semanticscholar.org/paper/3b77eadcdd6979352c81d0876b0ed3a3ef4215d6
17. Yan-Hao Tan, Li-Ju Wang, Tianyuzhou Liang, Ying-Ju Lai, Chien-Hung Shih et al. (2026). An embedding-based framework enables statistical testing of gene-set function hypotheses inferred by large language models. Nature Communications. https://www.semanticscholar.org/paper/4ee3e30c14f90463927180ad11f99b48d0a234f4
18. Grace M. Mariene, J. Wasmuth (2024). Genome assembly variation and its implications for gene discovery in nematode species. bioRxiv. https://www.semanticscholar.org/paper/559336e5d83dfc01da0e1e53641f3d557afea303
19. T. Sterling, J. Irwin (2015). ZINC 15 – Ligand Discovery for Everyone. Journal of Chemical Information and Modeling. https://www.semanticscholar.org/paper/21a68c997cf5db910bb49a22be64b8165b773835