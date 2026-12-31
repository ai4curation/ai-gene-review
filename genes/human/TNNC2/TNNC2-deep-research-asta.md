---
provider: asta
model: Asta Scientific Corpus Retrieval
cached: false
start_time: '2026-12-25T05:57:07.365336'
end_time: '2026-12-25T05:57:21.179850'
duration_seconds: 13.81
template_file: templates/gene_research_go_focused.md
template_variables:
  organism: human
  gene_id: TNNC2
  gene_symbol: TNNC2
  uniprot_accession: P02585
  protein_description: 'RecName: Full=Troponin C, skeletal muscle;'
  gene_info: Name=TNNC2;
  organism_full: Homo sapiens (Human).
  protein_family: Belongs to the troponin C family. .
  protein_domains: CALM/Myosin/TropC-like. (IPR050230); EF-hand-dom_pair. (IPR011992);
    EF_Hand_1_Ca_BS. (IPR018247); EF_hand_dom. (IPR002048); EF-hand_7 (PF13499)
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
citation_count: 20
---

## Question

# Gene Research for Functional Annotation

## ⚠️ CRITICAL: Gene/Protein Identification Context

**BEFORE YOU BEGIN RESEARCH:** You MUST verify you are researching the CORRECT gene/protein. Gene symbols can be ambiguous, especially for less well-characterized genes from non-model organisms.

### Target Gene/Protein Identity (from UniProt):
- **UniProt Accession:** P02585
- **Protein Description:** RecName: Full=Troponin C, skeletal muscle;
- **Gene Information:** Name=TNNC2;
- **Organism (full):** Homo sapiens (Human).
- **Protein Family:** Belongs to the troponin C family. .
- **Key Domains:** CALM/Myosin/TropC-like. (IPR050230); EF-hand-dom_pair. (IPR011992); EF_Hand_1_Ca_BS. (IPR018247); EF_hand_dom. (IPR002048); EF-hand_7 (PF13499)

### MANDATORY VERIFICATION STEPS:

1. **Check if the gene symbol "TNNC2" matches the protein description above**
2. **Verify the organism is correct:** Homo sapiens (Human).
3. **Check if protein family/domains align with what you find in literature**
4. **If you find literature for a DIFFERENT gene with the same or similar symbol, STOP**

### If Gene Symbol is Ambiguous or You Cannot Find Relevant Literature:

**DO NOT PROCEED WITH RESEARCH ON A DIFFERENT GENE.** Instead:
- State clearly: "The gene symbol 'TNNC2' is ambiguous or literature is limited for this specific protein"
- Explain what you found (e.g., "Found extensive literature on a different gene with the same symbol in a different organism")
- Describe the protein based ONLY on the UniProt information provided above
- Suggest that the protein function can be inferred from domain/family information

### Research Target:

Please provide a comprehensive research report on the gene **TNNC2** (gene ID: TNNC2, UniProt: P02585) in human.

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

- Papers retrieved: 20
- Snippets retrieved: 20

## Relevant Papers

### [1] Network Pharmacology Strategy to Investigate the Pharmacological Mechanism of Siwu Decoction on Primary Dysmenorrhea and Molecular Docking Verification
- Authors: Dandan Jiang, Xiao-Yan Wang, Li-Jun Tian, Yufeng Zhang
- Year: 2021
- Venue: Evidence-Based Complementary and Alternative Medicine
- URL: https://www.semanticscholar.org/paper/a988f7ac9c6972b6424c652f84e752f580a2ac82
- DOI: 10.1155/2021/6662247
- Citations: 4
- Summary: The pharmacological mechanisms of Siwu decoction (SWD) that act on primary dysmenorrhea (PDM) were investigated, and the active compounds in the SWD for treating PDM were further verified.
- Evidence snippets:
  - Snippet 1 (score: 0.836)
    > Data on the genes that are targeted by the active compounds were also retrieved from the TCMSP. In the search format "homo sapiens" was chosen, and we imported the target genes into the Universal Protein Resource (UniProt) knowledge base, an extensive and high-quality online source that contains information regarding annotation data and protein sequences (http://www.uniprot.org/) [13]. en, the human official gene symbols of these target genes were identified, and they were also considered as the proportion of target genes of SWD that are active.

### [2] CRONOS: the cross-reference navigation server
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
  - Snippet 1 (score: 0.834)
    > In order to detect gene and protein names which are assigned to products of different genes and thus result in erroneous cross-references, dedicated lists are created for each organism separately. Organism-specific lists are necessary, since terms that are ambiguous in one organism might be explicit in another. For example, ADORA2 is an ambiguous gene name in Homo sapiens but not in mouse, and GALT in mouse but not in H.sapiens.
    > In a first step, ambiguous names within the databases were extracted. If a name occurs in at least two entries describing different genes or proteins (splice variants count as one gene/protein), this particular name is marked as ambiguous and is excluded from the mapping process. In a second step, corresponding gene names occurring in the manually annotated sections of RefSeq as well as in UniProt were analyzed. Entries containing the same gene product name and having a one-to-many or many-to-many relation (e.g. one Swiss-Prot entry maps to many RefSeq entries) were scrutinized for misleading annotation. This process is done manually by inspecting additional information like sequence similarity or functional information about the involved entries. In most of the cases, the exclusion of the ambiguous gene names resulted in correct one-to-one relations.
    > As statistical analysis revealed (Supplementary Material S2) that gene names with less than four letters are exceptionally error-prone, only gene names with at least four letters are kept for mapping purposes. However, gene names with less than four letters can be queried, e.g. a search for the tumor suppressor 'p53' reveals the respective entries with the official gene name 'TP53'. Organism-specific lists of ambiguous gene and protein names are available for download on the CRONOS home page.

### [3] Protocol for identifying and comparing molecular prognosis subtypes of IgAN using R
- Authors: Juan Wang, Yi Liu, Xi-Zhao Chen, Man-Sheng Li, Yunping Zhu
- Year: 2024
- Venue: STAR Protocols
- URL: https://www.semanticscholar.org/paper/6794ab2424155d4a65b28cd139731c21d4d37aa2
- DOI: 10.1016/j.xpro.2024.103138
- PMID: 38878284
- PMCID: 11234001
- Summary: A general workflow for identifying and comparing molecular subtypes of disease using proteomics data using R software is presented and steps for data preprocessing, feature selection, determination of subtypes, and functional interpretation of subtypes are described.
- Evidence snippets:
  - Snippet 1 (score: 0.832)
    > The UniProt database (https://www.uniprot.org/) can perform ID mapping on the UniProt ID of each protein to obtain corresponding annotation information, including Entry name, Protein name, Gene name, Organism, and Length.
    > Note: Considering the efficiency and readability of subsequent analysis, users need to convert the ID in the raw data. In this protocol, we choose to convert UniProt ID to Gene Symbol, and when multiple UniProt ID correspond to one Gene Symbol, we can use the make.unique() function to add a serial number to Gene Symbol to make it unique.
    > 7. Group samples by type.

### [4] Analysis of the Efficacy and Pharmacological Mechanisms of Action of Zhenren Yangzang Decoction on Ulcerative Colitis Using Meta-Analysis and Network Pharmacology
- Authors: Guo-Sheng Xing, Yufeng Zhang, Xin-Lin Wu, Hua Wang, Yan Liu et al.
- Year: 2021
- Venue: Evidence-based Complementary and Alternative Medicine : eCAM
- URL: https://www.semanticscholar.org/paper/e84c6d0cbbbbe10636a2e3af4be6083d35356e96
- DOI: 10.1155/2021/4512755
- PMID: 34992665
- PMCID: 8727130
- Citations: 1
- Summary: The findings demonstrate the effectiveness and safety of ZRYZD for the treatment of UC and provide insight into the underlying pharmacological mechanisms of action.
- Evidence snippets:
  - Snippet 1 (score: 0.829)
    > e corresponding target genes of the active compounds were also retrieved from the TCMSP. Setting the search format as "homo sapiens," the target genes were imported into the UniProt Knowledgebase, a comprehensive resource for protein sequences and annotation data (https://www.uniprot.org/) [18]. en, the human official gene symbols were identified and were considered the active target genes of ZRYZD.

### [5] Identifying orthologs with OMA: A primer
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
  - Snippet 1 (score: 0.818)
    > Get more information about your gene. After searching for your gene, you will be taken to the gene's page, which provides some external information. You can also find this by clicking on the Information tab. The information for our example gene, which corresponds to the human protein S100 calcium binding protein P, is shown in Figure 5. The information page includes the OMA ID, description, organism, locus, other IDs and cross-reference, domain architectures, and Gene Ontology annotations.

### [6] Network Pharmacology-Based Strategy to Investigate the Pharmacological Mechanisms of Ginkgo biloba Extract for Aging
- Authors: Yanfei Liu, Yue Liu, Wan-Tong Zhang, Ming-Yue Sun, Wei-Liang Weng et al.
- Year: 2020
- Venue: Evidence-based Complementary and Alternative Medicine : eCAM
- URL: https://www.semanticscholar.org/paper/fadeff691eb41dff82e019cc3d38b846fdc605c4
- DOI: 10.1155/2020/8508491
- PMID: 32802136
- PMCID: 7403930
- Citations: 9
- Summary: The study found that flavonoids (quercetin, luteolin, and kaempferol) and beta-sitosterol and the top eight candidate targets, namely, PTGS2, PPARG, DPP4, GSK3B, CCNA2, AR, MAPK14, and ESR1, were selected as the main therapeutic targets of EGb.
- Evidence snippets:
  - Snippet 1 (score: 0.813)
    > e validated target proteins of the active components were obtained from the TCMSP database. e target protein name of the active ingredient was converted to the standard target gene name through the UniProt Knowledge Base (UniProtKB, http://www. uniprot.org/). e UniProtKB is the central hub for the collection of functional information on proteins, with accurate, consistent, and rich annotation. e target protein names were inputted into UniProtKB, with the organism restricted to "Homo sapiens," eventually gaining the official symbol.

### [7] Molecular Mechanism of the Effect of Huanglian Jiedu Decoction on Type 2 Diabetes Mellitus Based on Network Pharmacology and Molecular Docking
- Authors: Bei Yin, Yiming Bi, Guanjie Fan, Yaqing Xia
- Year: 2020
- Venue: Journal of Diabetes Research
- URL: https://www.semanticscholar.org/paper/03ed599223924bed15750b43422903c013884445
- DOI: 10.1155/2020/5273914
- PMID: 33134394
- PMCID: 7593729
- Citations: 71
- Influential citations: 4
- Summary: GO and KEGG analysis showed that HLJDD may play an important role in treating T2DM and its complications by synergistically regulating many biological processes and pathways which participated in signaling transduction, inflammatory response, apoptotic process, and vascular processes.
- Evidence snippets:
  - Snippet 1 (score: 0.809)
    > Targets. Thereafter, we undertook a search for targets that corresponding to the active components of HLJDD obtained from the TCMSP. Use UniProt database to convert all target proteins into corresponding gene symbols with "Homo sapiens" species to standardize gene names and organisms, which prevents overannotation of similar proteins [9]. Finally, the information of compound targets was obtained.

### [8] CardioGraph: a platform to study variations associated with familiar cardiopathies
- Authors: A. García S., Mireia Costa, A. Perez, Ó. Pastor
- Year: 2023
- Venue: BMC Medical Informatics and Decision Making
- URL: https://www.semanticscholar.org/paper/5ca90d26a32af50bc9b0a0cc18c10328fac1722a
- DOI: 10.1186/s12911-024-02700-2
- PMID: 39434095
- PMCID: 11494761
- Citations: 2
- Summary: CardioGraph identifies and annotates the consequence of variations and provides contextual information regarding which heart structures, pathways, and biological processes are potentially affected by those variations.
- Evidence snippets:
  - Snippet 1 (score: 0.807)
    > Once the data model was defined, we instantiated it to represent the genomics knowledge associated with cardiomyopathies, channelopathies, and genetic aortic disorders. Such knowledge was obtained using two kinds of resources: i) well-known genomic databases and ii) scientific literature.
    > First, the following genomic databases were consulted: NCBI Gene, Uniprot [17], Reactome [18], and KEGG [19]. NCBI Gene [20] is a database from the National Center for Biotechnology Information containing information about genes. The database's web search function was used to look for information about a each gene. The query employed follows the structure "Homo Sapiens [gene symbol]", where Homo Sapiens represents the species of interest (e.g., human), and the gene symbol symbol (e.g., TTN) represents the common symbol of the gene we want to learn about. This query was run manually each time information about a gene was needed.
    > Uniprot [17] is a comprehensive database of sequence and functional data about proteins. Following the same approach as in the NCBI Gene database, a query was performed in the database's web search function to obtain information about a protein of interest. The queries performed follow the structure "(taxonomy_id:9606) AND (gene:[gene symbol])", where taxonomy_id:9606 specifies we are interested in the human species, and the gene symbol represents the symbol of the gene that codifies for the protein of interest. Again, the query was manually executed each time information about a protein was required.
    > Finally, both Reactome [18] and KEGG [19] are databases containing information about pathways and the proteins and entities participating in them. In reactome, we used the web search service to obtain all the pathways in which a certain protein participates. Specifically, each search was performed using the Uniprot protein identifier (e.g., Q8WZ42 for the TTN gene), which can be obtained directly from the Uniprot database when obtaining the information about the protein of interest. In the KEGG case, we perform a search by gene symbol.

### [9] Network pharmacology-based strategic prediction and target identification of apocarotenoids and carotenoids from standardized Kashmir saffron (Crocus sativus L.) extract against polycystic ovary syndrome
- Authors: Anshul Tiwari, Siddharth J Modi, A. Girme, L. Hingorani
- Year: 2023
- Venue: Medicine
- URL: https://www.semanticscholar.org/paper/3e3253804574634d1968a0fd5b65dd1674bff6c6
- DOI: 10.1097/MD.0000000000034514
- PMID: 37565925
- PMCID: 10419424
- Citations: 3
- Summary: A network pharmacology-based method to determine the potential therapeutic pathways of phytoconstituents of UHPLC-PDA standardized stigma-based Crocus sativus extract for the management of PCOS revealed that the apocarotenoids and carotenoidal could act on various targets to regulate multiple pathways related to PCOS.
- Evidence snippets:
  - Snippet 1 (score: 0.806)
    > The target protein name of the active ingredient was converted to the standard target gene name using the UniProt Knowledge Base (UniProtKB). UniProt KB is the central hub for the collection of functional information on proteins, with accurate, consistent, and rich annotation. The target protein names were uploaded into UniProtKB, with the organism restricted to "Homo sapiens," eventually gaining the official symbol. The potential targets obtained from the UniproKB are depicted in Figures 3 and 4.

### [10] Avian Immunome DB: an example of a user-friendly interface for extracting genetic information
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
  - Snippet 1 (score: 0.804)
    > Ever since the advent of commercial next-generation sequencing platforms in the early 2000s with its associated decrease in sequencing costs [1], the number of DNA sequences increased considerably [2]. Generally, these data become publicly accessible in databases provided by projects focussing on different aspects of biological sequence information [3,4]. Ensembl [5] and NCBI [6] for instance, have a strong focus on genome annotation with the help of RNA transcript information while UniProt has a pronounced emphasis on protein-coding genes and biological function of proteins. UniProt's records are either based on manually annotated, non-redundant protein sequences (SwissProt) or on highquality computationally analysed records, which are enriched with automatic annotation (TrEMBL) [7]. Relying on accurate genome annotations and protein descriptions, Gene Ontology (GO) [8,9] categorises gene products and fits them into a computational model of biological systems. Their assignment deploys a controlled vocabulary, so-called GO terms, to link genes and gene products to biological processes, cellular components, or molecular functions.
    > However, genome annotation is not standardised, and each service provider uses their own custom-built annotation pipelines. As a consequence, this often leads to ambiguity in gene names during genome annotation with different gene symbols being given to the same gene or the same gene symbol being given to different, but similar genes. Additionally, since the pre-existing wealth of sequencing information relies on model organisms like human and mouse, there is a strong bias in gene symbols towards those chosen for these species. Particularly for model species, this issue has been partially addressed, for example by the Human Genome Organisation (HUGO) Gene Nomenclature Committee (HGNC) [10], the Vertebrate Gene Nomenclature Committee (VGNC) [11], or the Chicken Gene Nomenclature Consortium [12]. However, this neither guarantees that gene names are harmonised among these consortia, nor does it keep researchers from assigning alternative gene symbols in their annotations, especially when working with non-model species.

### [11] The Preliminary Study on the Mechanism about Piperine Regulating the Knee Osteoarthritis Based on Network Pharmacological Methods
- Authors: Haotong Zhang, Lianshun Wang, Xiao-Na Liu, Yixin Cao, Tingqi Zhao et al.
- Year: 2020
- Venue: ChemRxiv
- URL: https://www.semanticscholar.org/paper/5560990cd34dfc8ed701fe56e7e64731c23ebdd7
- DOI: 10.26434/chemrxiv.12388997
- Citations: 1
- Summary: Piper longum L can regulate the progression of knee osteoarthritis (KOA) by its active ingredient piperine, which can affect the expression of PPARG and MAPK1 proteins, and PPAR g and MAPk1 proteins have endogenous interactions.
- Evidence snippets:
  - Snippet 1 (score: 0.798)
    > Since the targets retrieved may have irregular names or contain proteins or genes from different species, all of the target information collected at each step mentioned above has been done with the normative approach. The specific method is as follows: Using the UniProtKB search function in the UniProt database (http://www.uniprot.org/), and importing the protein name and limit the species to humans (Homo sapiens), we gave all the retrieved proteins their official names (Official Symbol) and extracted the standard gene names 18 . We got the right target information by database retrieval and transformation 19 .

### [12] Discovering and Summarizing Relationships Between Chemicals, Genes, Proteins, and Diseases in PubChem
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
  - Snippet 1 (score: 0.796)
    > We decided to prioritize human genes and proteins. The following strategy has been implemented to resolve gene and protein text entities to the most reasonable gene, protein, or enzyme symbol (corresponding to human, when possible):
    > -Try to find a match among Human Genome Organization (HUGO) Gene Nomenclature Committee (HGNC) names (Braschi et al., 2019;HUGO, 2021);
    > -Try to find a match among names in The IUPHAR/BPS Guide to Pharmacology (Armstrong et al., 2020; IUPHAR/BPS, 2021); -Try to find matches among names in UniProt (Bateman et al., 2017); -Otherwise, try to match to an enzyme name and resolve to an EC number (Bairoch, 2000;Expassy, 2021).
    > In general, it is very difficult and often impossible to distinguish the name of a gene from the name of the protein encoded by that gene. Therefore, gene and protein names are not strictly distinguished from each other but considered as one category. Therefore, the annotations considered in this study can be grouped into three categories: chemicals, genes/proteins, and diseases.

### [13] Unraveling the mechanism of malancao in treating ulcerative colitis: A multi-omics approach
- Authors: Xing-Long Huang, Lu-Na Wu, Qin Huang, Yue Zhou, Lei Qing et al.
- Year: 2024
- Venue: World Journal of Clinical Cases
- URL: https://www.semanticscholar.org/paper/ddcd69c136e1bb32150f80a4964b69775739a0a7
- DOI: 10.12998/wjcc.v12.i17.3105
- PMID: 38898844
- PMCID: 11185383
- Citations: 3
- Summary: Ultra-high-performance liquid chromatography coupled with exactive mass spectrometry, network pharmacology, molecular docking, and gene microarray analysis is leveraged to discern the bioactive constituents and the potential mechanism of action of MLC in UC management, suggesting that MLC may help alleviate intestinal inflammation in UC, restore abnormal lipid accumulation, and regulate the expression levels of core proteins in the intestine.
- Evidence snippets:
  - Snippet 1 (score: 0.795)
    > The active compound target prediction function in the TCMSP database was utilized to search for the relevant targets of the active ingredients in MLC.The UniProt database (https://www.uniprot.org/)was employed to convert all target proteins into gene symbols corresponding to the "Homo sapiens" species, standardizing gene names and biological information to prevent over-annotation of similar protein targets.

### [14] Safety first: input screening for protein design tools
- Authors: P. Palmer, Nicole A. Teran, N. Wheeler, Jaime M. Yassif
- Year: 2026
- Venue: bioRxiv
- URL: https://www.semanticscholar.org/paper/edae65675c331d38f41426ea5d392083d0a46152
- DOI: 10.64898/2026.08.04.740855
- Citations: 1
- Summary: A new screening method for AI-enabled protein binder design tools that provides a foundation for proportionate safeguards for biological AI models that reduce misuse risks while preserving their benefits for legitimate research and demonstrates a concrete proof of principle that can be generalized to other protein design tools and biological AI models.
- Evidence snippets:
  - Snippet 1 (score: 0.791)
    > We downloaded the human reference proteome from UniProt (Homo sapiens, NCBI taxonomy ID 9606) on August 27th, 2025. It contains 205,205 protein entries: 20,420 reviewed (Swiss-Prot) and 184,785 unreviewed (TrEMBL). We used the full set, including unreviewed entries, to classify human targets of concern as comprehensively as possible.
    > We defined eight categories. For each, we assembled a reference set of human proteins from a curated source and labelled every proteome entry that matched that reference set. Matching was by shared UniProt accession, by gene symbol, or by Gene Ontology annotation, depending on the source. Note: the specific sources are omitted for biosecurity reasons. For the Gene Ontology categories, we counted a protein as a match if its UniProt GO annotations contained the target term or any of its descendant terms retrieved from the Gene Ontology. Annotations propagate across isoforms: every entry sharing a gene with a flagged protein receives the same label, which is why the counts are at the proteoform level rather than the gene level.

### [15] Network pharmacology- and molecular docking-based exploration of the molecular mechanism underlying Jianpi Yiwei Recipe treatment of gastric cancer
- Authors: Peng Chen, Huan-Yu Wu
- Year: 2024
- Venue: World Journal of Gastrointestinal Oncology
- URL: https://www.semanticscholar.org/paper/e443646ac4c9b1279858936d666dcd66993fe816
- DOI: 10.4251/wjgo.v16.i7.2988
- PMID: 39072163
- PMCID: 11271781
- Citations: 5
- Influential citations: 1
- Summary: Jianpi Yiwei Recipe plays a therapeutic role in GC through multiple components, targets, and pathways and form a basis for follow-up exploration of Jianpi Yiwei Recipe in the treatment of GC.
- Evidence snippets:
  - Snippet 1 (score: 0.785)
    > After obtaining effective active components from relevant TCMs, we used TCMSP to obtain their corresponding targets, sorted the data, and deleted repetitive and unidentified components. The targets were imported into the UniProt database (https://www.uniprot.org/) one by one. Target protein names (official symbol) and UniProt ID numbers were retrieved, with retrieval condition Organism: Homo sapiens (Human). Unverified target genes were removed during the research.

### [16] Extraction of Oleic Acid from Animals Oil and Its Anti-inflammatory Effect on Network Pharmacology
- Authors: Jiu-Wang Yu, Lu Wang, Jiang Ding, Lan Wu
- Year: 2021
- Venue: Iranian Journal of Science and Technology, Transactions A: Science
- URL: https://www.semanticscholar.org/paper/5f9e20834a04fe00a6126af58f30f76570a70a2e
- DOI: 10.1007/s40995-021-01168-3
- Citations: 2
- Summary: The results of molecular docking showed that oleic acid, a major component of animals oil, could influence the regulatory functions of TNF, NGF, IL6, IL1B, Jun, and CDK1, which suggests that animals oil can regulate the development of inflammation through its active ingredient.
- Evidence snippets:
  - Snippet 1 (score: 0.785)
    > Because the retrieved targets may have irregular names or contain proteins or genes from different species, the target information needs to be standardized after each step of target collection. The specific methods are as follows: use uniprotkb search function in UniProt database, input protein name and define the species as human (Homo sapiens), correct all the retrieved proteins to their official names (official symbols) and extract the standard gene names, and obtain the correct target information through database retrieval and transformation (Shaik et al. 2016).

### [17] Quercetin suppresses the progression of HBV-associated hepatocellular carcinoma by modulating the EGFR signaling pathway
- Authors: Zhi-Juan Wang, Jin-Zhen Huang, Dan-Ping Huang, Rui An, G. Tong et al.
- Year: 2026
- Venue: PLOS One
- URL: https://www.semanticscholar.org/paper/6b0cfd558138de3f216f8288ea8dccf197e51e23
- DOI: 10.1371/journal.pone.0350584
- PMID: 42284354
- PMCID: 13262952
- Citations: 3
- Summary: In vivo investigations, complemented by control studies using EGFR inhibitors, further validate that quercetin exerts its anti-tumor effects against HBV-HCC through specific targeting of EGFR and the suppression of the EMT program.
- Evidence snippets:
  - Snippet 1 (score: 0.779)
    > Using 'Hepatocellular Carcinoma' as the search term and restricting results to Homo sapiens genes, we systematically screened three major databases: GeneCards (https://www.genecards.org/), the Therapeutic Target Database (TTD; https://db.idrblab.net/ttd/), and Online Mendelian Inheritance in Man (OMIM; https://www.omim.org/). Subsequently, the identified candidate genes were standardized using the UniProt database (https://www.uniprot.org/) by converting all target proteins to their corresponding gene symbols and confirming species as Homo sapiens, thereby ensuring standardized gene nomenclature and avoiding over-annotation of homologous proteins. For targets derived from the GeneCards database, a three-step median filtering based on Relevance score was applied to exclude low-relevance candidates before merging with targets from TTD and OMIM.

### [18] Europe PMC annotated full-text corpus for gene/proteins, diseases and organisms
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
  - Snippet 1 (score: 0.772)
    > Examples are for illustrative purposes only and specific to each case, hence not all the entities are shown and highlighted. RED: Gene/Protein BLUE: Disease GREEN: Organism a. Biomedical concepts Gene/Protein: Annotations could be specific gene/protein names or classes/family names of gene/proteins. In particular, very broad concepts like "protein", "gene", "enzyme", "receptors", "kinase", "cytokine", "transcription regulators/factors" are out of the scope of annotations. However, family/subtype names of those concepts are considered for the annotations, such as "amylolytic enzyme", "antioxidant enzyme", "map kinase p38", because these terms narrow the concepts to specific families of gene/protein, enzyme.
    > Annotators can refer to Uniprot and Protein Ontology.

### [19] Genetic variation of putative myokine signaling is dominated by biological sex and sex hormones
- Authors: L. Vélez, Cassandra Van, T. Moore, Zhen-Qi Zhou, Casey D. Johnson et al.
- Year: 2022
- Venue: eLife
- URL: https://www.semanticscholar.org/paper/4010e6a0075cce6dcecc1e00ed385a5d2176356c
- DOI: 10.7554/eLife.76887
- PMID: 35416774
- PMCID: 9094747
- Citations: 32
- Influential citations: 2
- Summary: A survey of genetic correlations focused on myokine gene regulation, muscle cell composition, cross-tissue signaling, and interactions with genetic sex in humans provides a population genetics framework for inferring muscle signaling to metabolic tissues in humans.
- Evidence snippets:
  - Snippet 1 (score: 0.763)
    > To determine which genes encode proteins known to be secreted as myokines, gene lists were accessed from the Universal Protein Resource which has compiled literature annotations terms for secretion (The UniProt Consortium, 2021). Specifically, the query terms to access these lists were: locations:(location:"Secreted [SL-0243]" type:component) AND organism:"Homo sapiens (Human) [9,606]" where 3666 total entries were found.

### [20] Interaction between piperine and genes associated with sciatica and its mechanism based on molecular docking technology and network pharmacology
- Authors: Jiu-Wang Yu, Hong-Wei Yuan, Li-Dao Bao, Leng-Ge Si
- Year: 2020
- Venue: Molecular Diversity
- URL: https://www.semanticscholar.org/paper/00245ab3e429ab39c110852afbc4d8498db3ed37
- DOI: 10.1007/s11030-020-10055-9
- PMID: 32130644
- PMCID: 7870775
- Citations: 26
- Influential citations: 1
- Summary: The results showed that Piper longum L. can regulate the development of sciatica and affect the expressions of PPARG and NF-kB1 through its active ingredient piperine, and there is endogenous interaction between PPARg and NF -kB1.
- Evidence snippets:
  - Snippet 1 (score: 0.762)
    > Because the retrieved targets may have irregular names, contain proteins and genes from different species, the target information needs to be standardized after each step of target collection. The specific methods are as follows: UniprotKB search function is adopted in UniProt database (https ://www. unipr ot.org/), and protein name is input and restricted to human (Homo sapiens). All retrieved proteins are corrected to official symbol and standard gene names are extracted, and correct target information is obtained through data base search and transformation [26].

## Notes

- This provider combines `search_papers_by_relevance` with `snippet_search`.
- No synthesis or second-stage model call is performed.

## Citations

1. Dandan Jiang, Xiao-Yan Wang, Li-Jun Tian, Yufeng Zhang (2021). Network Pharmacology Strategy to Investigate the Pharmacological Mechanism of Siwu Decoction on Primary Dysmenorrhea and Molecular Docking Verification. Evidence-Based Complementary and Alternative Medicine. https://www.semanticscholar.org/paper/a988f7ac9c6972b6424c652f84e752f580a2ac82
2. B. Waegele, I. Dunger-Kaltenbach, G. Fobo, Corinna Montrone, H. Mewes et al. (2008). CRONOS: the cross-reference navigation server. Bioinformatics. https://www.semanticscholar.org/paper/8c05b3aa0ba01c41ee97c2dc98ea7b5b14ce0e9c
3. Juan Wang, Yi Liu, Xi-Zhao Chen, Man-Sheng Li, Yunping Zhu (2024). Protocol for identifying and comparing molecular prognosis subtypes of IgAN using R. STAR Protocols. https://www.semanticscholar.org/paper/6794ab2424155d4a65b28cd139731c21d4d37aa2
4. Guo-Sheng Xing, Yufeng Zhang, Xin-Lin Wu, Hua Wang, Yan Liu et al. (2021). Analysis of the Efficacy and Pharmacological Mechanisms of Action of Zhenren Yangzang Decoction on Ulcerative Colitis Using Meta-Analysis and Network Pharmacology. Evidence-based Complementary and Alternative Medicine : eCAM. https://www.semanticscholar.org/paper/e84c6d0cbbbbe10636a2e3af4be6083d35356e96
5. Monique Zahn-Zabal, C. Dessimoz, N. Glover (2020). Identifying orthologs with OMA: A primer. F1000Research. https://www.semanticscholar.org/paper/3b77eadcdd6979352c81d0876b0ed3a3ef4215d6
6. Yanfei Liu, Yue Liu, Wan-Tong Zhang, Ming-Yue Sun, Wei-Liang Weng et al. (2020). Network Pharmacology-Based Strategy to Investigate the Pharmacological Mechanisms of Ginkgo biloba Extract for Aging. Evidence-based Complementary and Alternative Medicine : eCAM. https://www.semanticscholar.org/paper/fadeff691eb41dff82e019cc3d38b846fdc605c4
7. Bei Yin, Yiming Bi, Guanjie Fan, Yaqing Xia (2020). Molecular Mechanism of the Effect of Huanglian Jiedu Decoction on Type 2 Diabetes Mellitus Based on Network Pharmacology and Molecular Docking. Journal of Diabetes Research. https://www.semanticscholar.org/paper/03ed599223924bed15750b43422903c013884445
8. A. García S., Mireia Costa, A. Perez, Ó. Pastor (2023). CardioGraph: a platform to study variations associated with familiar cardiopathies. BMC Medical Informatics and Decision Making. https://www.semanticscholar.org/paper/5ca90d26a32af50bc9b0a0cc18c10328fac1722a
9. Anshul Tiwari, Siddharth J Modi, A. Girme, L. Hingorani (2023). Network pharmacology-based strategic prediction and target identification of apocarotenoids and carotenoids from standardized Kashmir saffron (Crocus sativus L.) extract against polycystic ovary syndrome. Medicine. https://www.semanticscholar.org/paper/3e3253804574634d1968a0fd5b65dd1674bff6c6
10. Ralf C. Mueller, Nicolai Mallig, J. Smith, Lél Eöery, R. Kuo et al. (2020). Avian Immunome DB: an example of a user-friendly interface for extracting genetic information. BMC Bioinformatics. https://www.semanticscholar.org/paper/b894d9ca8ea2d653bf1711a0c67dab71d054487c
11. Haotong Zhang, Lianshun Wang, Xiao-Na Liu, Yixin Cao, Tingqi Zhao et al. (2020). The Preliminary Study on the Mechanism about Piperine Regulating the Knee Osteoarthritis Based on Network Pharmacological Methods. ChemRxiv. https://www.semanticscholar.org/paper/5560990cd34dfc8ed701fe56e7e64731c23ebdd7
12. L. Zaslavsky, Tie-Jun Cheng, A. Gindulyte, Si-Qian He, Sunghwan Kim et al. (2021). Discovering and Summarizing Relationships Between Chemicals, Genes, Proteins, and Diseases in PubChem. Frontiers in Research Metrics and Analytics. https://www.semanticscholar.org/paper/57b86aef9aae576c2ae4199c0b74971f4c195211
13. Xing-Long Huang, Lu-Na Wu, Qin Huang, Yue Zhou, Lei Qing et al. (2024). Unraveling the mechanism of malancao in treating ulcerative colitis: A multi-omics approach. World Journal of Clinical Cases. https://www.semanticscholar.org/paper/ddcd69c136e1bb32150f80a4964b69775739a0a7
14. P. Palmer, Nicole A. Teran, N. Wheeler, Jaime M. Yassif (2026). Safety first: input screening for protein design tools. bioRxiv. https://www.semanticscholar.org/paper/edae65675c331d38f41426ea5d392083d0a46152
15. Peng Chen, Huan-Yu Wu (2024). Network pharmacology- and molecular docking-based exploration of the molecular mechanism underlying Jianpi Yiwei Recipe treatment of gastric cancer. World Journal of Gastrointestinal Oncology. https://www.semanticscholar.org/paper/e443646ac4c9b1279858936d666dcd66993fe816
16. Jiu-Wang Yu, Lu Wang, Jiang Ding, Lan Wu (2021). Extraction of Oleic Acid from Animals Oil and Its Anti-inflammatory Effect on Network Pharmacology. Iranian Journal of Science and Technology, Transactions A: Science. https://www.semanticscholar.org/paper/5f9e20834a04fe00a6126af58f30f76570a70a2e
17. Zhi-Juan Wang, Jin-Zhen Huang, Dan-Ping Huang, Rui An, G. Tong et al. (2026). Quercetin suppresses the progression of HBV-associated hepatocellular carcinoma by modulating the EGFR signaling pathway. PLOS One. https://www.semanticscholar.org/paper/6b0cfd558138de3f216f8288ea8dccf197e51e23
18. Xiao Yang, Shyamasree Saha, A. Venkatesan, S. Tirunagari, Vid Vartak et al. (2023). Europe PMC annotated full-text corpus for gene/proteins, diseases and organisms. Scientific Data. https://www.semanticscholar.org/paper/fcd1d26d443a982ea79e1351bfaf791209e7c74d
19. L. Vélez, Cassandra Van, T. Moore, Zhen-Qi Zhou, Casey D. Johnson et al. (2022). Genetic variation of putative myokine signaling is dominated by biological sex and sex hormones. eLife. https://www.semanticscholar.org/paper/4010e6a0075cce6dcecc1e00ed385a5d2176356c
20. Jiu-Wang Yu, Hong-Wei Yuan, Li-Dao Bao, Leng-Ge Si (2020). Interaction between piperine and genes associated with sciatica and its mechanism based on molecular docking technology and network pharmacology. Molecular Diversity. https://www.semanticscholar.org/paper/00245ab3e429ab39c110852afbc4d8498db3ed37