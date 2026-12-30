---
provider: asta
model: Asta Scientific Corpus Retrieval
cached: false
start_time: '2026-12-27T18:38:37.618897'
end_time: '2026-12-27T18:38:44.519014'
duration_seconds: 6.9
template_file: templates/gene_research_go_focused.md
template_variables:
  organism: METTH
  gene_id: egsA
  gene_symbol: egsA
  uniprot_accession: P72010
  protein_description: 'RecName: Full=Glycerol-1-phosphate dehydrogenase [NAD(P)+];
    Short=G1P dehydrogenase; Short=G1PDH; EC=1.1.1.261; AltName: Full=Enantiomeric
    glycerophosphate synthase; AltName: Full=sn-glycerol-1-phosphate dehydrogenase;'
  gene_info: Name=egsA; OrderedLocusNames=MTH_610;
  organism_full: Methanothermobacter thermautotrophicus (strain ATCC 29096 / DSM 1053
    / JCM 10044 / NBRC 100330 / Delta H) (Methanobacterium thermoautotrophicum).
  protein_family: Belongs to the glycerol-1-phosphate dehydrogenase family.
  protein_domains: G1P_dehydrogenase_arc. (IPR023002); G1PDH_N. (IPR032837); Glycerol_DH.
    (IPR016205); Fe-ADH_2 (PF13685)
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
- **UniProt Accession:** P72010
- **Protein Description:** RecName: Full=Glycerol-1-phosphate dehydrogenase [NAD(P)+]; Short=G1P dehydrogenase; Short=G1PDH; EC=1.1.1.261; AltName: Full=Enantiomeric glycerophosphate synthase; AltName: Full=sn-glycerol-1-phosphate dehydrogenase;
- **Gene Information:** Name=egsA; OrderedLocusNames=MTH_610;
- **Organism (full):** Methanothermobacter thermautotrophicus (strain ATCC 29096 / DSM 1053 / JCM 10044 / NBRC 100330 / Delta H) (Methanobacterium thermoautotrophicum).
- **Protein Family:** Belongs to the glycerol-1-phosphate dehydrogenase family.
- **Key Domains:** G1P_dehydrogenase_arc. (IPR023002); G1PDH_N. (IPR032837); Glycerol_DH. (IPR016205); Fe-ADH_2 (PF13685)

### MANDATORY VERIFICATION STEPS:

1. **Check if the gene symbol "egsA" matches the protein description above**
2. **Verify the organism is correct:** Methanothermobacter thermautotrophicus (strain ATCC 29096 / DSM 1053 / JCM 10044 / NBRC 100330 / Delta H) (Methanobacterium thermoautotrophicum).
3. **Check if protein family/domains align with what you find in literature**
4. **If you find literature for a DIFFERENT gene with the same or similar symbol, STOP**

### If Gene Symbol is Ambiguous or You Cannot Find Relevant Literature:

**DO NOT PROCEED WITH RESEARCH ON A DIFFERENT GENE.** Instead:
- State clearly: "The gene symbol 'egsA' is ambiguous or literature is limited for this specific protein"
- Explain what you found (e.g., "Found extensive literature on a different gene with the same symbol in a different organism")
- Describe the protein based ONLY on the UniProt information provided above
- Suggest that the protein function can be inferred from domain/family information

### Research Target:

Please provide a comprehensive research report on the gene **egsA** (gene ID: egsA, UniProt: P72010) in METTH.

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

### [1] Protocol for identifying and comparing molecular prognosis subtypes of IgAN using R
- Authors: Juan Wang, Yi Liu, Xi-Zhao Chen, Man-Sheng Li, Yunping Zhu
- Year: 2024
- Venue: STAR Protocols
- URL: https://www.semanticscholar.org/paper/6794ab2424155d4a65b28cd139731c21d4d37aa2
- DOI: 10.1016/j.xpro.2024.103138
- PMID: 38878284
- PMCID: 11234001
- Summary: A general workflow for identifying and comparing molecular subtypes of disease using proteomics data using R software is presented and steps for data preprocessing, feature selection, determination of subtypes, and functional interpretation of subtypes are described.
- Evidence snippets:
  - Snippet 1 (score: 0.781)
    > The UniProt database (https://www.uniprot.org/) can perform ID mapping on the UniProt ID of each protein to obtain corresponding annotation information, including Entry name, Protein name, Gene name, Organism, and Length.
    > Note: Considering the efficiency and readability of subsequent analysis, users need to convert the ID in the raw data. In this protocol, we choose to convert UniProt ID to Gene Symbol, and when multiple UniProt ID correspond to one Gene Symbol, we can use the make.unique() function to add a serial number to Gene Symbol to make it unique.
    > 7. Group samples by type.

### [2] LMPD: LIPID MAPS proteome database
- Authors: Dawn Cotter, Andreia Maer, C. Guda, Brian Saunders, S. Subramaniam
- Year: 2005
- Venue: Nucleic Acids Research
- URL: https://www.semanticscholar.org/paper/265c37b45326b7927e396484751e84e4aeff92d5
- DOI: 10.1093/nar/gkj122
- PMID: 16381922
- PMCID: 1347484
- Citations: 95
- Influential citations: 2
- Summary: The initial release of the LIPID MAPS Proteome Database contains 2959 records, representing human and mouse proteins involved in lipid metabolism, and this LMPD protein list was enhanced with annotations from UniProt, EntrezGene, ENZYME, GO, KEGG and other public resources.
- Evidence snippets:
  - Snippet 1 (score: 0.733)
    > For each record selected from the results summary, all LMPD data relevant to that protein are displayed, with external database IDs linked to their respective resources.
    > Annotations are organized by category: Record Overview, Gene/GO/KEGG Information, UniProt Annotations, and Related Proteins. The record overview contains LMPD_ID, species, description, gene symbols, lipid categories, EC number, molecular weight, sequence length and protein sequence. Gene information includes Entrez Gene ID, chromosome, map location, primary name, primary symbol and alternate names and symbols; Gene Ontology (GO) IDs and descriptions, and KEGG pathway IDs and descriptions. UniProt annotations include primary accession number, entry name and comments such as catalytic activity, enzyme regulation, function and similarity. For related proteins and splice variants, we display source database, database ID, sequence length, and title.

### [3] Avian Immunome DB: an example of a user-friendly interface for extracting genetic information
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
  - Snippet 1 (score: 0.719)
    > Ever since the advent of commercial next-generation sequencing platforms in the early 2000s with its associated decrease in sequencing costs [1], the number of DNA sequences increased considerably [2]. Generally, these data become publicly accessible in databases provided by projects focussing on different aspects of biological sequence information [3,4]. Ensembl [5] and NCBI [6] for instance, have a strong focus on genome annotation with the help of RNA transcript information while UniProt has a pronounced emphasis on protein-coding genes and biological function of proteins. UniProt's records are either based on manually annotated, non-redundant protein sequences (SwissProt) or on highquality computationally analysed records, which are enriched with automatic annotation (TrEMBL) [7]. Relying on accurate genome annotations and protein descriptions, Gene Ontology (GO) [8,9] categorises gene products and fits them into a computational model of biological systems. Their assignment deploys a controlled vocabulary, so-called GO terms, to link genes and gene products to biological processes, cellular components, or molecular functions.
    > However, genome annotation is not standardised, and each service provider uses their own custom-built annotation pipelines. As a consequence, this often leads to ambiguity in gene names during genome annotation with different gene symbols being given to the same gene or the same gene symbol being given to different, but similar genes. Additionally, since the pre-existing wealth of sequencing information relies on model organisms like human and mouse, there is a strong bias in gene symbols towards those chosen for these species. Particularly for model species, this issue has been partially addressed, for example by the Human Genome Organisation (HUGO) Gene Nomenclature Committee (HGNC) [10], the Vertebrate Gene Nomenclature Committee (VGNC) [11], or the Chicken Gene Nomenclature Consortium [12]. However, this neither guarantees that gene names are harmonised among these consortia, nor does it keep researchers from assigning alternative gene symbols in their annotations, especially when working with non-model species.

### [4] PhosphoSitePlus: a comprehensive resource for investigating the structure and function of experimentally determined post-translational modifications in man and mouse
- Authors: P. Hornbeck, J. Kornhauser, Sasha L. Tkachev, Bin Zhang, E. Skrzypek et al.
- Year: 2011
- Venue: Nucleic Acids Research
- URL: https://www.semanticscholar.org/paper/93e4acf4ba3bca1b379ae8292e73dddb344abd90
- DOI: 10.1093/nar/gkr1122
- PMID: 22135298
- PMCID: 3245126
- Citations: 1669
- Influential citations: 163
- Summary: PhosphoSitePlus (http://www.phosphosite.org) is an open, comprehensive, manually curated and interactive resource for studying experimentally observed post-translational modifications, primarily of human and mouse proteins. It encompasses 1 30 000 non-redundant modification sites, primarily phosphorylation, ubiquitinylation and acetylation. The interface is designed for clarity and ease of navigation. From the home page, users can launch simple or complex searches and browse high-throughput d...
- Evidence snippets:
  - Snippet 1 (score: 0.693)
    > Accession numbers from UniPROT KB, NCBI and Ensembl (24)(25)(26), as well as gene symbols from HGNC (27), are curated for all proteins when possible. Basic protein descriptions include information parsed from UniPROT KB (24), and may include additional information from the literature. Descriptions are updated in bulk occasionally. Gene Ontology (28) annotations are parsed from NCBI (25). Editors assign protein types.

### [5] Mitotic Spindle Proteomics in Chinese Hamster Ovary Cells
- Authors: Mary Kate Bonner, Daniel S. Poole, Tao Xu, Ali Sarkeshik, J. Yates et al.
- Year: 2011
- Venue: PLoS ONE
- URL: https://www.semanticscholar.org/paper/8a46e242e657489c1933c76e06a37618f7d1901f
- DOI: 10.1371/journal.pone.0020489
- PMID: 21647379
- PMCID: 3103581
- Citations: 50
- Influential citations: 3
- Summary: This work reports the first proteomic study of the mitotic spindle from Chinese Hamster Ovary (CHO) cells and identifies proteins that are unique to the CHO spindle.
- Evidence snippets:
  - Snippet 1 (score: 0.691)
    > The lists of proteins used for the comparison contain more items than listed previously due to expansion out of gene clusters, for example, to allow the updating and comparison of current HGNC gene symbols. These lists of proteins were compared in Microsoft Excel 2011 using PivotTable.
    > The protein set for the CHO midbody was derived from the accession numbers in Table S1 and Table S2 from Skop et al. [9]. Original accession numbers were updated to more recent UniProt accessions (2/2010), and duplicates from different species or different protein isoforms were removed. The unique UniProt accessions were mapped to gene names using UniProt KB Unimart, UniProt dataset [82], and these gene names were confirmed manually as HGNC symbols using HGNC, with ambiguities checked using BLASTP of the sequence corresponding to the original accession number. Accessions that didn't map successfully in Unimart were manually analyzed using BLASTP against the human RefSeq protein set using sequences from the original accessions, combined with TreeFam.org data for the non-human UniProt accessions. HGNC symbols were updated again on 12/14/2010 before comparison with this paper's protein set.
    > The protein set for the HeLa spindle proteome is derived from the 1121 accession numbers in Sauer et al. supplementary table 1 column 2 [17]. Updating the 1116 UniProt accession numbers and 5 IPI accession numbers from 795 rows required several steps. Most proteins were updated to current UniProt accessions using UniProt retrieve. Duplicates were removed. Sequences for the IPI accession numbers and 16 defunct UniProt accession numbers were recovered from other sources on the web, and BLASTP against the human RefSeq protein set with a cutoff of at least 90% identity was used to update some of these accessions. The unique current UniProt accessions were mapped to HGNC symbols using UniProt ID mapping to HGNC IDs. Biomart, database Ensembl Genes 60, dataset GRCh37.p2 [http://uswest.ensembl.org/biomart/martview/]

### [6] Structure-Aware Mycobacterium tuberculosis Functional Annotation Uncloaks Resistance, Metabolic, and Virulence Genes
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
  - Snippet 1 (score: 0.690)
    > 3. Fig. S2B -match/mismatch colours mixed up? (I think match should be teal and mismatch -red?) 4. Line 162-163: Rv1430 is in UniProt (EC 3.1.1.-) and has been present in Uniprot since version 45 of the gene record: https://www.uniprot.org/uniprot/L7N697. I presume you had conducted your literature analysis before the UniProt entry was updated to include the EC code, so maybe you can add the dates when the data was retrieved from UniProt and other databases you used in the Materials and Methods section? 5. Supplementary text, p. 9, first paragraph. I believe that an unrelated fragment of text was copy-pasted into the second sentence of the paragraph ("Many mutations that altered bacterial clearance...") 6. Supplementary text, p. 12, final paragraph. It should be Rv1191, not Rv1191c. Could you also add a short explanation why you believe it should be classified as a cathepsin (what protein did you transfer this annotation from)?
    > Reviewer #3 (Comments for the Author):
    > In this manuscript, Modlin et al., attempt to tackle the problem of assigning functions to ~1700 hypothetical and/or underannotated genes in the Mycobacterium tuberculosis H37Rv (Mtb) genome. Rapid and accurate annotation of microbial genomes is indeed a very critical and under appreciated part of microbial ecophysiology. This step is especially crucial for pathogenic organisms such as Mtb where accurate functional annotation of these hypothetical proteins could unravel mechanisms which could act as drug targets. The authors employed a two-pronged strategy to define a set of these unannotated or under-annotated genes and to then provide possible functions for many of these genes. First, they undertook a large-scale manual curation of literature to assign functions (including EC numbers for enzymatic functions) to ~575 genes.

### [7] The Surface Proteome of Bovine Unsexed and Sexed Spermatozoa
- Authors: P. Pinto-Pinho, J. Quelhas, F. Impens, Sara Dufour, D. Van Haver et al.
- Year: 2025
- Venue: Animals : an Open Access Journal from MDPI
- URL: https://www.semanticscholar.org/paper/66496158140e8f55a2c2ca8965bd298300ce9ab0
- DOI: 10.3390/ani15040484
- PMID: 40002966
- PMCID: 11852025
- Citations: 3
- Summary: Differences in surface proteins between X- and Y-chromosome-bearing bovine spermatozoa are explored to identify potential targets for sperm sexing by LC-MS/MS analysis, with 5 transmembrane proteins showing promise as markers for X-sperm.
- Evidence snippets:
  - Snippet 1 (score: 0.684)
    > The protein sequences were functionally annotated by combining information retrieved from the UniProt database ( [25], accessed on 9 June 2022) and one-to-one fast orthology assignments using the eggNOG-mapper v.2.1.7 tool ( [26], accessed on 9 June 2022), as described in [27]. Briefly, the gene name, protein name, length, Gene Ontology (GO) IDs, and chromosome associated with each protein entry were obtained from UniProt using the retrieve/ID mapping tool. Additionally, gene names, descriptions, and experimentally validated GO IDs were obtained from eggNOG, with consideration given to a taxonomic scope auto-adjusted per query, a minimum hit bit-score of 60, and thresholds of 80% for identity, minimum query coverage, and minimum subject coverage.
    > Out of the 130 detected proteins, 71 (54.6%) had information manually verified by UniProt curators (Supplementary Spreadsheet S1.5). Utilizing the eggNOG-mapper v2.1.7 tool, a total of 122 entries were scanned (Supplementary Spreadsheet S1.6). By combining data from both tools, a total of 123 proteins were characterized with a gene name, and 127 had GO information. However, 2 proteins still lacked information on a descrip-tion, protein, gene, and preferred names. Figure 1 provides a summary of the functional annotation results.
    > tool, a total of 122 entries were scanned (Supplementary Spreadsheet S1.6). By combining data from both tools, a total of 123 proteins were characterized with a gene name, and 127 had GO information. However, 2 proteins still lacked information on a description, protein, gene, and preferred names. Figure 1 provides a summary of the functional annotation results.

### [8] CRONOS: the cross-reference navigation server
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

### [9] Discovering and Summarizing Relationships Between Chemicals, Genes, Proteins, and Diseases in PubChem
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
  - Snippet 1 (score: 0.675)
    > We decided to prioritize human genes and proteins. The following strategy has been implemented to resolve gene and protein text entities to the most reasonable gene, protein, or enzyme symbol (corresponding to human, when possible):
    > -Try to find a match among Human Genome Organization (HUGO) Gene Nomenclature Committee (HGNC) names (Braschi et al., 2019;HUGO, 2021);
    > -Try to find a match among names in The IUPHAR/BPS Guide to Pharmacology (Armstrong et al., 2020; IUPHAR/BPS, 2021); -Try to find matches among names in UniProt (Bateman et al., 2017); -Otherwise, try to match to an enzyme name and resolve to an EC number (Bairoch, 2000;Expassy, 2021).
    > In general, it is very difficult and often impossible to distinguish the name of a gene from the name of the protein encoded by that gene. Therefore, gene and protein names are not strictly distinguished from each other but considered as one category. Therefore, the annotations considered in this study can be grouped into three categories: chemicals, genes/proteins, and diseases.

### [10] Acid tolerance of lactate-utilizing bacteria of the order Bacteroidales contributes to prevention of ruminal acidosis in goats adapted to a high-concentrate diet
- Authors: Zhongyan Lu, Lingmeng Kong, Sheng-Hao Ren, J. Aschenbach, Hong Shen
- Year: 2023
- Venue: Animal Nutrition
- URL: https://www.semanticscholar.org/paper/b9b3a1ffa5d51c9225e5043f74473d80e3a94d8d
- DOI: 10.1016/j.aninu.2023.05.006
- PMID: 37397354
- PMCID: 10314236
- Citations: 10
- Summary: The rapid accumulation of organic acids, particularly lactate, has been suggested as the main cause of ruminal acidosis (RA) for ruminants fed high-concentrate diets. Previous research has shown that a gradual shift from low-to high-concentrate diets within 4 to 5 weeks effectively reduces the risk for RA. However, the mechanisms remain unknown. In this study, 20 goats were randomly allocated into four groups (n = 5) and fed with a diet containing a weekly increasing concentrate portion of 20...
- Evidence snippets:
  - Snippet 1 (score: 0.670)
    > Genes encoding nLDH, including NAD-depended L-lactate dehydrogenase gene (ldh, K00016) and NAD-depended D-lactate dehydrogenase gene (ldhA, K03778), and genes encoding iLDH, including cytochrome-dependent L-lactate dehydrogenase gene (lldD, K00101), quinone-dependent L-lactate dehydrogenase complex proteins genes (lldE, K18928; lldF, K18929; lldG, K00782), FADdependent D-lactate dehydrogenase gene (dldII, K18930), quinonedependent D-lactate dehydrogenase gene (dld, K03777), and cytochrome-dependent L-lactate dehydrogenase gene (dldH, K00102), were searched for within the metagenome data. Finally, ldh, ldhA, lldEFG and dldII were detected (GA > 0.1 in at least one group) in the data.
    > Available gene sequences of the above four types of LDH were downloaded from UniProt databases and subsequently aligned with corresponding gene sequences detected in this study by using MAFFT v7.486 (Katoh and Standley, 2013). Maximum likelihood trees of each investigated LDH were constructed by means of the GTR model in PhyML v3.0 (Guindon et al., 2010). Taxonomy classifications of these genes were retrieved according to the Kaiju annotation results of co-assembled contigs with these genes.

### [11] Cucurbit Genomics Database (CuGenDB): a central portal for comparative and functional genomics of cucurbit crops
- Authors: Yi Zheng, Shan Wu, Yang Bai, Hong-He Sun, C. Jiao et al.
- Year: 2018
- Venue: Nucleic Acids Research
- URL: https://www.semanticscholar.org/paper/a7bb1e82b8172252d79ee35170dfe038c4b17d78
- DOI: 10.1093/nar/gky944
- PMID: 30321383
- PMCID: 6324010
- Citations: 198
- Influential citations: 9
- Summary: The Cucurbit Genomics Database has been developed using the Tripal toolkit and two new tools have been developed, a ‘SyntenyViewer’ to view genome synteny between different cucurbit species and an ‘RNA-Seq’ module to analyze and visualize gene expression profiles.
- Evidence snippets:
  - Snippet 1 (score: 0.662)
    > The submenu provides links to a pathway database, a genome browser, an FTP site for downloading genome and gene sequences and annotations, and bioinformatics tools such as BLAST, batch query and basic search functions.
    > A total of 265 334 protein-coding genes have been predicted from these 10 genomes and included in the database. A standard and unified procedure has been developed to comprehensively annotate predicted protein-coding genes. First, protein sequences of the predicted genes are compared against the GenBank non-redundant protein (nr), UniProt (TrEMBL and SwissProt), and Arabidopsis protein databases using the BLAST program with an E-value cutoff of 1e-4. The protein sequences are further compared against the InterPro database using InterProScan (21) to identify functional protein domains. The BLAST results D1130 Nucleic Acids Research, 2019, Vol. 47, Database issue against the nr database and the identified InterPro domains are fed to the Blast2GO program (22) for assigning gene ontology (GO) terms to protein-coding genes, and the BLAST results against the UniProt and Arabidopsis protein databases are loaded into the AHRD program (https: //github.com/groupschoof/AHRD) to assign concise, informative and precise functional descriptions of genes. The top BLAST hits (homologs), GO terms and InterPro domains assigned to each of the protein-coding genes have been imported into CuGenDB using Tripal Analysis Extension Modules (16). The functional descriptions generated by AHRD are loaded into the database using an inhouse Perl script. Each gene has a detailed feature page in the database that contains all the related sequence and annotation information; the gene feature page is divided into different sections based on the content types (Figure 1).

### [12] Identifying orthologs with OMA: A primer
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
  - Snippet 1 (score: 0.659)
    > Get more information about your gene. After searching for your gene, you will be taken to the gene's page, which provides some external information. You can also find this by clicking on the Information tab. The information for our example gene, which corresponds to the human protein S100 calcium binding protein P, is shown in Figure 5. The information page includes the OMA ID, description, organism, locus, other IDs and cross-reference, domain architectures, and Gene Ontology annotations.

### [13] BeanGPT: a domain-specific retrieval-augmented generation system for Phaseolus vulgaris research
- Authors: Kiarash Mirkamandari, M. Yoosefzadeh-Najafabadi
- Year: 2026
- Venue: Plant Methods
- URL: https://www.semanticscholar.org/paper/d15613a35c91ecfcdb7d03c7c75147be6cdc3c8e
- DOI: 10.1186/s13007-026-01575-w
- PMID: 42471690
- PMCID: 13663222
- Summary: Beta testing demonstrated strong retrieval relevance, low response latency, reliable gene verification, and high citation precision, indicating that domain-grounded RAG can improve accuracy and usability for Phaseolus vulgaris research.
- Evidence snippets:
  - Snippet 1 (score: 0.656)
    > The National Center for Biotechnology Information (NCBI) maintains a comprehensive gene database with 16,326 species, including Phaseolus vulgaris [18]. Each gene entry contains: -Official gene symbol (e.g., Phvul.001G189200) -Synonyms and alternative names -Chromosomal location (chromosome 1, position 45,123,456) -Functional description -Crossreferences to sequence databases, publications, and pathways NCBI Gene data for Phaseolus vulgaris encompasses several thousand annotated genes derived from the reference genome assembly (P. vulgaris v2.0, GenBank: GCF_000499845.2) [19].
    > UniProt protein database UniProt provides curated protein sequence and functional information for proteins across all organisms. The UniProt Knowledgebase (Uni-ProtKB) contains two sections: (1) Swiss-Prot: Manually curated, high-quality annotations, and (2) TrEMBL: Automatically annotated entries from genomic and transcriptomic data [20]. For Phaseolus vulgaris, UniProt contains thousands of protein entries with sequence data, domain annotations, post-translational modifications, and functional characterizations.

### [14] Demographic History and Genetic Diversity of Rātā Moehau (Metrosideros bartlettii; Myrtaceae), a Critically Endangered Aotearoa New Zealand Endemic Tree
- Authors: J. M. Prebble, N. Forsdick, Duckchul Park, Alexander J. F. Verry, Emma Simpkins et al.
- Year: 2026
- Venue: Ecology and Evolution
- URL: https://www.semanticscholar.org/paper/9ea02822a091a1e4a56f4154f48da78804635d8a
- DOI: 10.1002/ece3.73352
- PMID: 42007276
- PMCID: 13084152
- Summary: Using demographic reconstruction, a long‐term decline in population size over the past 1 million years was inferred and cultivated individuals were found to have reduced diversity compared with wild individuals.
- Evidence snippets:
  - Snippet 1 (score: 0.652)
    > The protein sequence FASTA was assessed for completeness against the eudicots_odb10 with compleasm v0.2.6 in protein mode. We ran all vs. all sequence alignments with BLAST v2.16.0 to confirm that transposable elements in the reference assembly had been adequately masked.
    > We used blastp in DIAMOND v2. 1.10 (Buchfink et al. 2021) to align annotated proteins to gene models in the UniProtKB database in sensitive mode with a maximum e-value of 0.00001. The hit with the highest bitscore was retained for each transcript sequence and then UniProt accession IDs were passed to the UniProt ID-mapping webtool (www. unipr ot. org/ id-mapping) to gather functional annotation data (product descriptions and Gene Ontology (GO) terms). We also used InterProScan v5.66-98.0 (Jones et al. 2014) to identify protein domains from the PFAM database and obtain corresponding GO terms. We merged the repeat and gene annotation GFFs and appended the cleaned, combined functional annotation information for transcript sequences.

### [15] WormBase 2024: status and transitioning to Alliance infrastructure
- Authors: P. Sternberg, K. V. Van Auken, Qing-Hua Wang, Adam J. Wright, K. Yook et al.
- Year: 2024
- Venue: Genetics
- URL: https://www.semanticscholar.org/paper/dcfce02a58655b0872a8265f5c85dbbd94957294
- DOI: 10.1093/genetics/iyae050
- PMID: 38573366
- PMCID: 11075546
- Citations: 240
- Influential citations: 13
- Summary: The current state of WormBase as well as progress and plans for moving core WormBase infrastructure to the Alliance of Genome Resources (the Alliance) are discussed.
- Evidence snippets:
  - Snippet 1 (score: 0.651)
    > Of the 19,984 protein-coding genes in C. elegans, 10,838 have a name/gene symbol (e.g. lin-12). Gene naming is largely investigator-initiated, with a request to WormBase through genenames@wormbase.org ; this will continue with C. elegans content in the Alliance. The gene symbol, which is formatted in lowercase and italics, communicates information about the gene based on mutant phenotype, functional criteria, orthology, or homology. To make genes easily recognizable to non-elegans researchers, the current preference is to name genes with human orthologs after the human gene if characterized. Gene name stability and formatting are important to avoid confusion in the literature and to facilitate searches of other databases that use the C. elegans gene symbols (e.g. UniProt) and text mining. However, occasionally names have been changed because of incorrect orthology or not supported by functional studies from the community. Names have also been changed based on requests from multiple community members (e.g. daf-21 renamed as hsp-90). To avoid name changes and to have the published name used in databases, researchers should contact WormBase prior to manuscript submission; the most common issue is that the requested name is already in use in C. elegans or another model organism for a nonhomologous gene product. Over the past 10 years, the community has averaged 180 new gene names per year, often with a corresponding publication, increasing knowledge about our favorite organism. More information about C. elegans-specific nomenclature can be found at https://wormbase.org/about/ userguide/nomenclature.

### [16] Genomics 2 Proteins portal: a resource and discovery tool for linking genetic screening outputs to protein sequences and structures
- Authors: Seulki Kwon, Jordan F. Safer, D. T. Nguyen, D. Hoksza, P. May et al.
- Year: 2024
- Venue: Nature Methods
- URL: https://www.semanticscholar.org/paper/1b9a044e2ff642360af0e90c45de3ceea25e176e
- DOI: 10.1038/s41592-024-02409-0
- PMID: 39294369
- PMCID: 11466821
- Citations: 13
- Summary: The Genomics 2 Proteins portal is an open-source tool for proteome-wide linking of human genetic variants to protein sequences and structures and serves as a discovery tool to hypothesize the structure–function relationship between natural or synthetic variations and their molecular phenotypes.
- Evidence snippets:
  - Snippet 1 (score: 0.650)
    > We integrated public databases focusing on genes, transcripts and proteins to build an API for seamless mapping of identifiers for genes, transcripts, protein sequences and structures, referred to as the G2P3D API (Fig. 1). The HGNC 22 maintains a curated online repository (https:// www.genenames.org/) of approved genes and their unique symbols and names for human loci. The Ensembl genome browser (http://useast. ensembl.org/) 23 offers access to a wide range of genomic annotations. UniProtKB (https://www.uniprot.org/) 21 provides the most current data on protein sequences and functions. These databases each specialize in different aspects of biology and are regularly updated; thus, there would be situations where gene symbols annotated in UniProtKB have been changed or withdrawn in the HGNC, and UniProtKB IDs annotated in the Ensembl browser have been obsolete in the latest release of UniProtKB. To address this issue, G2P3D API has integrated UniProtKB, Ensembl and HGNC to ensure it captures the most comprehensive and up-to-date information on genes, transcripts and proteins.
    > First, we obtained a list of all human proteins from UniProtKB/ Swiss-Prot (indexed by UniProt Accession or UniProtAC) and their corresponding HGNC IDs. Then, we retrieved gene symbols for each protein from HGNC with the provided HGNC ID. Subsequently, all Ensembl and RefSeq transcript identifiers and corresponding UniProtKB protein isoform identifiers were obtained via the Mart View API from Ensembl BioMart 56 for the human reference genome GRCh38. These data were processed to map each gene symbol (HGNC) to its encoded UniPro-tAC and then each protein isoform to its corresponding Ensembl and RefSeq transcript when available from Ensembl.

### [17] Hymenoptera Genome Database: integrating genome annotations in HymenopteraMine
- Authors: C. Elsik, A. Tayal, Colin M. Diesh, D. Unni, Marianne L. Emery et al.
- Year: 2015
- Venue: Nucleic Acids Research
- URL: https://www.semanticscholar.org/paper/f3050b6d6a0a45db7ad78d972e5c014195a3abf0
- DOI: 10.1093/nar/gkv1208
- PMID: 26578564
- PMCID: 4702858
- Citations: 115
- Influential citations: 6
- Summary: An update of the HGD, a model organism database for insect species of the order Hymenoptera (ants, bees and wasps), which maintains genomic data for 9 bee species, 10 ant species and 1 wasp, including the versions of genome and annotation data sets published by the genome sequencing consortiums and those provided by NCBI.
- Evidence snippets:
  - Snippet 1 (score: 0.649)
    > HymenopteraMine provides a report for each entity in the database. Each report is divided into sections including 'Summary', 'Gene', 'Gene Expression', 'Protein', 'Function', 'Homology', 'Others' or a subset of those categories, depending on the identifier searched. For example, searching a protein identifier would provide sections relevant to proteins. Each section of the report provides information in the form of a table that can be customized and downloaded in various formats. The Summary section of a Gene Report provides gene identifiers, symbols, description, organism, chromosome, strand and other identifiers such as aliases (identifiers from previous OGS versions) and database cross references. The Transcripts section provides information about the gene model (transcripts, exons, coding sequences) and gives a visual representation of the gene model highlighting the structure of the gene. Users can download FASTA-formatted sequences for each type of feature provided in the gene model section. Links are provided to JBrowse and to NCBI gene pages, when applicable. Transcript identifiers are linked to Transcript Reports, which include a Gene Expression section that provides raw read counts, normalized read counts, FPKM and RPKM values for RNAseq data with SRA metadata. The Protein section of the Gene Report includes protein name, accession and length. The protein name/accession numbers are linked to Protein Reports, with more information including protein family, GO annotations, InterPro domains, related publications, protein features, and curated notes from UniProt describing tissue specificity, function and developmental stages. The Function section provides GO annotation with evidence codes from the Biological Process, Molecular Function and Cellular Component ontologies. Clicking on the symbols to the right of each GO term leads to the directed acyclic graph showing all parents and children of the term, developed using the BioJS DAG Viewer (50). Clicking on a GO term provides a report for that term, a list of genes annotated with that term and tables showing relationships to other GO terms. The Homologue sec-tion lists homologues in other hymenopteran species and Drosophila melanogaster. The 'Other' section provides publications and a list of overlapping features.

### [18] Possible Novel Sulfolipid Utilization Pathway in Giant Clams and Other Aquatic Invertebrates: Implications for Photosymbiosis and Sulfur Cycling
- Authors: Taiga Uchida, H. Yamashita, Go Shimada, E. Shoguchi, C. Shinzato
- Year: 2026
- Venue: bioRxiv
- URL: https://www.semanticscholar.org/paper/fc2752dcc39243be40916b466681cc4f02dc7927
- DOI: 10.64898/2026.02.11.705467
- Summary: Results suggest that in aquatic invertebrates, SQase functions as a digestive enzyme for algal-derived sulfolipids and that photosymbiotic bivalves have expanded its deployment to tissues specialized for symbiosis.
- Evidence snippets:
  - Snippet 1 (score: 0.647)
    > In the search of gene models, several sequences showed similarity to Pseudomonas putida sulfoquinovose 1-dehydrogenase (UniProt accession: P0DOV5). However, all of these sequences were annotated as dehydrogenases/reductases, distinct from sulfoquinovose 1dehydrogenase, based on SwissProt BLAST annotations (Table S3). In the search against the genome sequence, all significant hits corresponded to protein-coding regions. With the exception of one gene annotated as an ADP-ribosylation factor, all other hits were annotated as dehydrogenases/reductases distinct from sulfoquinovose 1-dehydrogenase, based on SwissProt BLAST annotations (Table S4).

### [19] GeneTools – application for functional annotation and statistical hypothesis testing
- Authors: V. Beisvåg, Frode K. R. Jünge, Hallgeir Bergum, Lars Jølsum, S. Lydersen et al.
- Year: 2006
- Venue: BMC Bioinformatics
- URL: https://www.semanticscholar.org/paper/1d9e0c2f67acd5bf64c659f1f3f8624325b6be8a
- DOI: 10.1186/1471-2105-7-470
- PMID: 17062145
- PMCID: 1630634
- Citations: 108
- Influential citations: 11
- Summary: GeneTools is the first "all in one" annotation tool, providing users with a rapid extraction of highly relevant gene annotation data for e.g. thousands of genes or clones at once.
- Evidence snippets:
  - Snippet 1 (score: 0.641)
    > The database enables searching by gene symbols/names, GenBank accession numbers, UniGene cluster IDs, Swiss-Prot entry names and several unique clone IDs (IMAGE clone IDs, University of Iowa clone IDs, Operon oligo IDs, TAIR IDs and a subset of selected Affymetrix and Agilent IDs).
    > The names and symbols of genes/proteins may be highly ambiguous [20]. We therefore recommend using primary gene IDs, like GeneBank accession numbers or specific probe IDs when querying the database. However, if gene names or symbols are used, caution is advised because only official names/symbols associated with UniProt knowledgebase will be recognized. The underlying database is updated on a weekly basis with annotation information from several external databases including UniGene, Swiss-Prot, Entrez Gene and GO. User data are submitted to the database as text files of gene reporters and analysis of the annotation data can be performed through three user interfaces: the NMC Annotation Tool, the GO Annotator Tool and eGOn. Analysis results and annotation data can be exported in various formats.

### [20] Characterization of hydrocarbon degrading microorganisms from Glycine max and Zea mays phytoremediated crude oil contaminated soil
- Authors: K. Njoku, E. Ude, Temitope O. Jegede, Omotoyosi Z. Adeyanju, P. Iheme
- Year: 2022
- Venue: Environmental Analysis, Health and Toxicology
- URL: https://www.semanticscholar.org/paper/23e8f824b5091e8e314a9cd83e42ac8ca252fed8
- DOI: 10.5620/eaht.2022008
- PMID: 35878916
- PMCID: 9314210
- Citations: 7
- Summary: Findings show that G. max and Z. mays in association with bacteria can enhance ecosystem restoration of crude oil contaminated soil.
- Evidence snippets:
  - Snippet 1 (score: 0.640)
    > The annotated microorganism's genomes using FGENESB and GENESCAN are shown in Table 2. All data were predicted genes using FGENESB and GENESCAN from the gene sequence of the organisms.
    > The predicted potential genes and proteins using FGENESB are shown in Table 3 while Table 4 shows the predicted potential peptides in microbial genomes using GENESCAN. Several genes and their proteins were found. Annotation using GENESCAN showed the presence of single protein coding gene sequence in all the organisms identified. All the organisms have genes coding for the enzyme Erythrose-4-phosphate dehydrogenase that functions to remove toxic substances, except for A. niger in which a new protein was identified. Dehydrogenase belongs to the group of oxidoreductases that oxidize a substrate by reducing an electron acceptor, usually NAD⁺/ NADP⁺ or a flavin coenzyme such as FAD or FMN [39]. These enzymes are largely responsible for the degradation of toxic substances.

## Notes

- This provider combines `search_papers_by_relevance` with `snippet_search`.
- No synthesis or second-stage model call is performed.

## Citations

1. Juan Wang, Yi Liu, Xi-Zhao Chen, Man-Sheng Li, Yunping Zhu (2024). Protocol for identifying and comparing molecular prognosis subtypes of IgAN using R. STAR Protocols. https://www.semanticscholar.org/paper/6794ab2424155d4a65b28cd139731c21d4d37aa2
2. Dawn Cotter, Andreia Maer, C. Guda, Brian Saunders, S. Subramaniam (2005). LMPD: LIPID MAPS proteome database. Nucleic Acids Research. https://www.semanticscholar.org/paper/265c37b45326b7927e396484751e84e4aeff92d5
3. Ralf C. Mueller, Nicolai Mallig, J. Smith, Lél Eöery, R. Kuo et al. (2020). Avian Immunome DB: an example of a user-friendly interface for extracting genetic information. BMC Bioinformatics. https://www.semanticscholar.org/paper/b894d9ca8ea2d653bf1711a0c67dab71d054487c
4. P. Hornbeck, J. Kornhauser, Sasha L. Tkachev, Bin Zhang, E. Skrzypek et al. (2011). PhosphoSitePlus: a comprehensive resource for investigating the structure and function of experimentally determined post-translational modifications in man and mouse. Nucleic Acids Research. https://www.semanticscholar.org/paper/93e4acf4ba3bca1b379ae8292e73dddb344abd90
5. Mary Kate Bonner, Daniel S. Poole, Tao Xu, Ali Sarkeshik, J. Yates et al. (2011). Mitotic Spindle Proteomics in Chinese Hamster Ovary Cells. PLoS ONE. https://www.semanticscholar.org/paper/8a46e242e657489c1933c76e06a37618f7d1901f
6. Samuel J. Modlin, A. Elghraoui, Deepika Gunasekaran, A. Zlotnicki, Nicholas A. Dillon et al. (2021). Structure-Aware Mycobacterium tuberculosis Functional Annotation Uncloaks Resistance, Metabolic, and Virulence Genes. mSystems. https://www.semanticscholar.org/paper/76ff9a62b36b32cc10e46e71ffd4dd90344e4706
7. P. Pinto-Pinho, J. Quelhas, F. Impens, Sara Dufour, D. Van Haver et al. (2025). The Surface Proteome of Bovine Unsexed and Sexed Spermatozoa. Animals : an Open Access Journal from MDPI. https://www.semanticscholar.org/paper/66496158140e8f55a2c2ca8965bd298300ce9ab0
8. B. Waegele, I. Dunger-Kaltenbach, G. Fobo, Corinna Montrone, H. Mewes et al. (2008). CRONOS: the cross-reference navigation server. Bioinformatics. https://www.semanticscholar.org/paper/8c05b3aa0ba01c41ee97c2dc98ea7b5b14ce0e9c
9. L. Zaslavsky, Tie-Jun Cheng, A. Gindulyte, Si-Qian He, Sunghwan Kim et al. (2021). Discovering and Summarizing Relationships Between Chemicals, Genes, Proteins, and Diseases in PubChem. Frontiers in Research Metrics and Analytics. https://www.semanticscholar.org/paper/57b86aef9aae576c2ae4199c0b74971f4c195211
10. Zhongyan Lu, Lingmeng Kong, Sheng-Hao Ren, J. Aschenbach, Hong Shen (2023). Acid tolerance of lactate-utilizing bacteria of the order Bacteroidales contributes to prevention of ruminal acidosis in goats adapted to a high-concentrate diet. Animal Nutrition. https://www.semanticscholar.org/paper/b9b3a1ffa5d51c9225e5043f74473d80e3a94d8d
11. Yi Zheng, Shan Wu, Yang Bai, Hong-He Sun, C. Jiao et al. (2018). Cucurbit Genomics Database (CuGenDB): a central portal for comparative and functional genomics of cucurbit crops. Nucleic Acids Research. https://www.semanticscholar.org/paper/a7bb1e82b8172252d79ee35170dfe038c4b17d78
12. Monique Zahn-Zabal, C. Dessimoz, N. Glover (2020). Identifying orthologs with OMA: A primer. F1000Research. https://www.semanticscholar.org/paper/3b77eadcdd6979352c81d0876b0ed3a3ef4215d6
13. Kiarash Mirkamandari, M. Yoosefzadeh-Najafabadi (2026). BeanGPT: a domain-specific retrieval-augmented generation system for Phaseolus vulgaris research. Plant Methods. https://www.semanticscholar.org/paper/d15613a35c91ecfcdb7d03c7c75147be6cdc3c8e
14. J. M. Prebble, N. Forsdick, Duckchul Park, Alexander J. F. Verry, Emma Simpkins et al. (2026). Demographic History and Genetic Diversity of Rātā Moehau (Metrosideros bartlettii; Myrtaceae), a Critically Endangered Aotearoa New Zealand Endemic Tree. Ecology and Evolution. https://www.semanticscholar.org/paper/9ea02822a091a1e4a56f4154f48da78804635d8a
15. P. Sternberg, K. V. Van Auken, Qing-Hua Wang, Adam J. Wright, K. Yook et al. (2024). WormBase 2024: status and transitioning to Alliance infrastructure. Genetics. https://www.semanticscholar.org/paper/dcfce02a58655b0872a8265f5c85dbbd94957294
16. Seulki Kwon, Jordan F. Safer, D. T. Nguyen, D. Hoksza, P. May et al. (2024). Genomics 2 Proteins portal: a resource and discovery tool for linking genetic screening outputs to protein sequences and structures. Nature Methods. https://www.semanticscholar.org/paper/1b9a044e2ff642360af0e90c45de3ceea25e176e
17. C. Elsik, A. Tayal, Colin M. Diesh, D. Unni, Marianne L. Emery et al. (2015). Hymenoptera Genome Database: integrating genome annotations in HymenopteraMine. Nucleic Acids Research. https://www.semanticscholar.org/paper/f3050b6d6a0a45db7ad78d972e5c014195a3abf0
18. Taiga Uchida, H. Yamashita, Go Shimada, E. Shoguchi, C. Shinzato (2026). Possible Novel Sulfolipid Utilization Pathway in Giant Clams and Other Aquatic Invertebrates: Implications for Photosymbiosis and Sulfur Cycling. bioRxiv. https://www.semanticscholar.org/paper/fc2752dcc39243be40916b466681cc4f02dc7927
19. V. Beisvåg, Frode K. R. Jünge, Hallgeir Bergum, Lars Jølsum, S. Lydersen et al. (2006). GeneTools – application for functional annotation and statistical hypothesis testing. BMC Bioinformatics. https://www.semanticscholar.org/paper/1d9e0c2f67acd5bf64c659f1f3f8624325b6be8a
20. K. Njoku, E. Ude, Temitope O. Jegede, Omotoyosi Z. Adeyanju, P. Iheme (2022). Characterization of hydrocarbon degrading microorganisms from Glycine max and Zea mays phytoremediated crude oil contaminated soil. Environmental Analysis, Health and Toxicology. https://www.semanticscholar.org/paper/23e8f824b5091e8e314a9cd83e42ac8ca252fed8