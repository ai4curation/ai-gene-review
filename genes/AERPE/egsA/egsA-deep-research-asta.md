---
provider: asta
model: Asta Scientific Corpus Retrieval
cached: false
start_time: '2026-12-27T18:38:52.834313'
end_time: '2026-12-27T18:38:59.792933'
duration_seconds: 6.96
template_file: templates/gene_research_go_focused.md
template_variables:
  organism: AERPE
  gene_id: egsA
  gene_symbol: egsA
  uniprot_accession: Q9YER2
  protein_description: 'RecName: Full=Glycerol-1-phosphate dehydrogenase [NAD(P)+];
    Short=G1P dehydrogenase; Short=G1PDH; Short=Gro1PDH; EC=1.1.1.261 {ECO:0000269|PubMed:11846799};
    AltName: Full=Enantiomeric glycerophosphate synthase; AltName: Full=sn-glycerol-1-phosphate
    dehydrogenase;'
  gene_info: Name=egsA; OrderedLocusNames=APE_0519.1;
  organism_full: Aeropyrum pernix (strain ATCC 700893 / DSM 11879 / JCM 9820 / NBRC
    100138 / K1).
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
- **UniProt Accession:** Q9YER2
- **Protein Description:** RecName: Full=Glycerol-1-phosphate dehydrogenase [NAD(P)+]; Short=G1P dehydrogenase; Short=G1PDH; Short=Gro1PDH; EC=1.1.1.261 {ECO:0000269|PubMed:11846799}; AltName: Full=Enantiomeric glycerophosphate synthase; AltName: Full=sn-glycerol-1-phosphate dehydrogenase;
- **Gene Information:** Name=egsA; OrderedLocusNames=APE_0519.1;
- **Organism (full):** Aeropyrum pernix (strain ATCC 700893 / DSM 11879 / JCM 9820 / NBRC 100138 / K1).
- **Protein Family:** Belongs to the glycerol-1-phosphate dehydrogenase family.
- **Key Domains:** G1P_dehydrogenase_arc. (IPR023002); G1PDH_N. (IPR032837); Glycerol_DH. (IPR016205); Fe-ADH_2 (PF13685)

### MANDATORY VERIFICATION STEPS:

1. **Check if the gene symbol "egsA" matches the protein description above**
2. **Verify the organism is correct:** Aeropyrum pernix (strain ATCC 700893 / DSM 11879 / JCM 9820 / NBRC 100138 / K1).
3. **Check if protein family/domains align with what you find in literature**
4. **If you find literature for a DIFFERENT gene with the same or similar symbol, STOP**

### If Gene Symbol is Ambiguous or You Cannot Find Relevant Literature:

**DO NOT PROCEED WITH RESEARCH ON A DIFFERENT GENE.** Instead:
- State clearly: "The gene symbol 'egsA' is ambiguous or literature is limited for this specific protein"
- Explain what you found (e.g., "Found extensive literature on a different gene with the same symbol in a different organism")
- Describe the protein based ONLY on the UniProt information provided above
- Suggest that the protein function can be inferred from domain/family information

### Research Target:

Please provide a comprehensive research report on the gene **egsA** (gene ID: egsA, UniProt: Q9YER2) in AERPE.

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
  - Snippet 1 (score: 0.730)
    > The UniProt database (https://www.uniprot.org/) can perform ID mapping on the UniProt ID of each protein to obtain corresponding annotation information, including Entry name, Protein name, Gene name, Organism, and Length.
    > Note: Considering the efficiency and readability of subsequent analysis, users need to convert the ID in the raw data. In this protocol, we choose to convert UniProt ID to Gene Symbol, and when multiple UniProt ID correspond to one Gene Symbol, we can use the make.unique() function to add a serial number to Gene Symbol to make it unique.
    > 7. Group samples by type.

### [2] Avian Immunome DB: an example of a user-friendly interface for extracting genetic information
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
  - Snippet 1 (score: 0.722)
    > Ever since the advent of commercial next-generation sequencing platforms in the early 2000s with its associated decrease in sequencing costs [1], the number of DNA sequences increased considerably [2]. Generally, these data become publicly accessible in databases provided by projects focussing on different aspects of biological sequence information [3,4]. Ensembl [5] and NCBI [6] for instance, have a strong focus on genome annotation with the help of RNA transcript information while UniProt has a pronounced emphasis on protein-coding genes and biological function of proteins. UniProt's records are either based on manually annotated, non-redundant protein sequences (SwissProt) or on highquality computationally analysed records, which are enriched with automatic annotation (TrEMBL) [7]. Relying on accurate genome annotations and protein descriptions, Gene Ontology (GO) [8,9] categorises gene products and fits them into a computational model of biological systems. Their assignment deploys a controlled vocabulary, so-called GO terms, to link genes and gene products to biological processes, cellular components, or molecular functions.
    > However, genome annotation is not standardised, and each service provider uses their own custom-built annotation pipelines. As a consequence, this often leads to ambiguity in gene names during genome annotation with different gene symbols being given to the same gene or the same gene symbol being given to different, but similar genes. Additionally, since the pre-existing wealth of sequencing information relies on model organisms like human and mouse, there is a strong bias in gene symbols towards those chosen for these species. Particularly for model species, this issue has been partially addressed, for example by the Human Genome Organisation (HUGO) Gene Nomenclature Committee (HGNC) [10], the Vertebrate Gene Nomenclature Committee (VGNC) [11], or the Chicken Gene Nomenclature Consortium [12]. However, this neither guarantees that gene names are harmonised among these consortia, nor does it keep researchers from assigning alternative gene symbols in their annotations, especially when working with non-model species.

### [3] LMPD: LIPID MAPS proteome database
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
  - Snippet 1 (score: 0.706)
    > For each record selected from the results summary, all LMPD data relevant to that protein are displayed, with external database IDs linked to their respective resources.
    > Annotations are organized by category: Record Overview, Gene/GO/KEGG Information, UniProt Annotations, and Related Proteins. The record overview contains LMPD_ID, species, description, gene symbols, lipid categories, EC number, molecular weight, sequence length and protein sequence. Gene information includes Entrez Gene ID, chromosome, map location, primary name, primary symbol and alternate names and symbols; Gene Ontology (GO) IDs and descriptions, and KEGG pathway IDs and descriptions. UniProt annotations include primary accession number, entry name and comments such as catalytic activity, enzyme regulation, function and similarity. For related proteins and splice variants, we display source database, database ID, sequence length, and title.

### [4] Mitotic Spindle Proteomics in Chinese Hamster Ovary Cells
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
  - Snippet 1 (score: 0.694)
    > The lists of proteins used for the comparison contain more items than listed previously due to expansion out of gene clusters, for example, to allow the updating and comparison of current HGNC gene symbols. These lists of proteins were compared in Microsoft Excel 2011 using PivotTable.
    > The protein set for the CHO midbody was derived from the accession numbers in Table S1 and Table S2 from Skop et al. [9]. Original accession numbers were updated to more recent UniProt accessions (2/2010), and duplicates from different species or different protein isoforms were removed. The unique UniProt accessions were mapped to gene names using UniProt KB Unimart, UniProt dataset [82], and these gene names were confirmed manually as HGNC symbols using HGNC, with ambiguities checked using BLASTP of the sequence corresponding to the original accession number. Accessions that didn't map successfully in Unimart were manually analyzed using BLASTP against the human RefSeq protein set using sequences from the original accessions, combined with TreeFam.org data for the non-human UniProt accessions. HGNC symbols were updated again on 12/14/2010 before comparison with this paper's protein set.
    > The protein set for the HeLa spindle proteome is derived from the 1121 accession numbers in Sauer et al. supplementary table 1 column 2 [17]. Updating the 1116 UniProt accession numbers and 5 IPI accession numbers from 795 rows required several steps. Most proteins were updated to current UniProt accessions using UniProt retrieve. Duplicates were removed. Sequences for the IPI accession numbers and 16 defunct UniProt accession numbers were recovered from other sources on the web, and BLASTP against the human RefSeq protein set with a cutoff of at least 90% identity was used to update some of these accessions. The unique current UniProt accessions were mapped to HGNC symbols using UniProt ID mapping to HGNC IDs. Biomart, database Ensembl Genes 60, dataset GRCh37.p2 [http://uswest.ensembl.org/biomart/martview/]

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
  - Snippet 1 (score: 0.692)
    > In order to detect gene and protein names which are assigned to products of different genes and thus result in erroneous cross-references, dedicated lists are created for each organism separately. Organism-specific lists are necessary, since terms that are ambiguous in one organism might be explicit in another. For example, ADORA2 is an ambiguous gene name in Homo sapiens but not in mouse, and GALT in mouse but not in H.sapiens.
    > In a first step, ambiguous names within the databases were extracted. If a name occurs in at least two entries describing different genes or proteins (splice variants count as one gene/protein), this particular name is marked as ambiguous and is excluded from the mapping process. In a second step, corresponding gene names occurring in the manually annotated sections of RefSeq as well as in UniProt were analyzed. Entries containing the same gene product name and having a one-to-many or many-to-many relation (e.g. one Swiss-Prot entry maps to many RefSeq entries) were scrutinized for misleading annotation. This process is done manually by inspecting additional information like sequence similarity or functional information about the involved entries. In most of the cases, the exclusion of the ambiguous gene names resulted in correct one-to-one relations.
    > As statistical analysis revealed (Supplementary Material S2) that gene names with less than four letters are exceptionally error-prone, only gene names with at least four letters are kept for mapping purposes. However, gene names with less than four letters can be queried, e.g. a search for the tumor suppressor 'p53' reveals the respective entries with the official gene name 'TP53'. Organism-specific lists of ambiguous gene and protein names are available for download on the CRONOS home page.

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
  - Snippet 1 (score: 0.688)
    > 3. Fig. S2B -match/mismatch colours mixed up? (I think match should be teal and mismatch -red?) 4. Line 162-163: Rv1430 is in UniProt (EC 3.1.1.-) and has been present in Uniprot since version 45 of the gene record: https://www.uniprot.org/uniprot/L7N697. I presume you had conducted your literature analysis before the UniProt entry was updated to include the EC code, so maybe you can add the dates when the data was retrieved from UniProt and other databases you used in the Materials and Methods section? 5. Supplementary text, p. 9, first paragraph. I believe that an unrelated fragment of text was copy-pasted into the second sentence of the paragraph ("Many mutations that altered bacterial clearance...") 6. Supplementary text, p. 12, final paragraph. It should be Rv1191, not Rv1191c. Could you also add a short explanation why you believe it should be classified as a cathepsin (what protein did you transfer this annotation from)?
    > Reviewer #3 (Comments for the Author):
    > In this manuscript, Modlin et al., attempt to tackle the problem of assigning functions to ~1700 hypothetical and/or underannotated genes in the Mycobacterium tuberculosis H37Rv (Mtb) genome. Rapid and accurate annotation of microbial genomes is indeed a very critical and under appreciated part of microbial ecophysiology. This step is especially crucial for pathogenic organisms such as Mtb where accurate functional annotation of these hypothetical proteins could unravel mechanisms which could act as drug targets. The authors employed a two-pronged strategy to define a set of these unannotated or under-annotated genes and to then provide possible functions for many of these genes. First, they undertook a large-scale manual curation of literature to assign functions (including EC numbers for enzymatic functions) to ~575 genes.

### [7] PhosphoSitePlus: a comprehensive resource for investigating the structure and function of experimentally determined post-translational modifications in man and mouse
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
  - Snippet 1 (score: 0.680)
    > Accession numbers from UniPROT KB, NCBI and Ensembl (24)(25)(26), as well as gene symbols from HGNC (27), are curated for all proteins when possible. Basic protein descriptions include information parsed from UniPROT KB (24), and may include additional information from the literature. Descriptions are updated in bulk occasionally. Gene Ontology (28) annotations are parsed from NCBI (25). Editors assign protein types.

### [8] The Surface Proteome of Bovine Unsexed and Sexed Spermatozoa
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
  - Snippet 1 (score: 0.674)
    > The protein sequences were functionally annotated by combining information retrieved from the UniProt database ( [25], accessed on 9 June 2022) and one-to-one fast orthology assignments using the eggNOG-mapper v.2.1.7 tool ( [26], accessed on 9 June 2022), as described in [27]. Briefly, the gene name, protein name, length, Gene Ontology (GO) IDs, and chromosome associated with each protein entry were obtained from UniProt using the retrieve/ID mapping tool. Additionally, gene names, descriptions, and experimentally validated GO IDs were obtained from eggNOG, with consideration given to a taxonomic scope auto-adjusted per query, a minimum hit bit-score of 60, and thresholds of 80% for identity, minimum query coverage, and minimum subject coverage.
    > Out of the 130 detected proteins, 71 (54.6%) had information manually verified by UniProt curators (Supplementary Spreadsheet S1.5). Utilizing the eggNOG-mapper v2.1.7 tool, a total of 122 entries were scanned (Supplementary Spreadsheet S1.6). By combining data from both tools, a total of 123 proteins were characterized with a gene name, and 127 had GO information. However, 2 proteins still lacked information on a descrip-tion, protein, gene, and preferred names. Figure 1 provides a summary of the functional annotation results.
    > tool, a total of 122 entries were scanned (Supplementary Spreadsheet S1.6). By combining data from both tools, a total of 123 proteins were characterized with a gene name, and 127 had GO information. However, 2 proteins still lacked information on a description, protein, gene, and preferred names. Figure 1 provides a summary of the functional annotation results.

### [9] Acid tolerance of lactate-utilizing bacteria of the order Bacteroidales contributes to prevention of ruminal acidosis in goats adapted to a high-concentrate diet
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
  - Snippet 1 (score: 0.662)
    > Genes encoding nLDH, including NAD-depended L-lactate dehydrogenase gene (ldh, K00016) and NAD-depended D-lactate dehydrogenase gene (ldhA, K03778), and genes encoding iLDH, including cytochrome-dependent L-lactate dehydrogenase gene (lldD, K00101), quinone-dependent L-lactate dehydrogenase complex proteins genes (lldE, K18928; lldF, K18929; lldG, K00782), FADdependent D-lactate dehydrogenase gene (dldII, K18930), quinonedependent D-lactate dehydrogenase gene (dld, K03777), and cytochrome-dependent L-lactate dehydrogenase gene (dldH, K00102), were searched for within the metagenome data. Finally, ldh, ldhA, lldEFG and dldII were detected (GA > 0.1 in at least one group) in the data.
    > Available gene sequences of the above four types of LDH were downloaded from UniProt databases and subsequently aligned with corresponding gene sequences detected in this study by using MAFFT v7.486 (Katoh and Standley, 2013). Maximum likelihood trees of each investigated LDH were constructed by means of the GTR model in PhyML v3.0 (Guindon et al., 2010). Taxonomy classifications of these genes were retrieved according to the Kaiju annotation results of co-assembled contigs with these genes.

### [10] In the same cell, the proteome defines cellular state and the transcriptome marks transitions
- Authors: M. Thielert, Enes Ugur, M. Zwiebel, Marc Oeller, C. Diekmann et al.
- Year: 2026
- Venue: bioRxiv
- URL: https://www.semanticscholar.org/paper/10f79a32f16893d7f538117ea24c895bad99321c
- DOI: 10.64898/2026.08.25.746940
- Citations: 2
- Summary: A scalable technology is introduced that quantifies thousands of proteins and transcripts in the same cell, separating RNA from protein by tip-based C18 capture and pairing full-length RNA sequencing with latest-generation mass spectrometry to yield deep proteome and transcriptome from the same cells.
- Evidence snippets:
  - Snippet 1 (score: 0.658)
    > CellenONE index-sorting parameters were also matched to the unique single-cell identifier. To enable feature-level comparison across modalities, transcript symbols were matched to protein groups through UniProt: gene symbols (including recorded synonyms) were mapped to UniProt accessions from the species-specific UniProt ID-mapping table, and each protein group was matched to a transcript when their UniProt accessions and/or curated gene symbols overlapped, with each match assigned a confidence tier (symbol-and-UniProt, UniProt-only, or symbol-only). All subsequent multi-omic analyses were performed on this combined MuData object. Because the geneprotein-group mapping is in some cases not definitive (179 gene symbols match more than one protein group and 323 protein groups match more than one gene symbol) the 4,166 matched gene symbols correspond to 4,350 gene-protein-group pairs. Compared gene-protein pairs vary therefore: per-pair for the correlation and variability comparisons (4,350 pairs, or 4,165 after requiring a finite within-condition CV²; 1,742 when both members are additionally required to be detected in ≥80 % of cells), and per-gene where protein groups are averaged within a gene (3,674 genes with usable pseudotime bins). The 3,627 genes reported as identified in both modalities (Figure S4K) apply additionally a detection filter of ≥10 % of a state's cells in both modalities.
    > Multi-omic analyses: Four correlation metrics were used throughout, which are defined schematically in Figure S3A. mRNA-protein coupling was quantified per gene as the Pearson and Spearman correlation of the paired expression vectors across cells (per-gene correlation) or per cell across gene (per-cell correlation) (see Figure S3A), with p-values corrected for multiple testing by the Benjamini-Hochberg procedure over all tested feature pairs. Matched pairs were additionally ranked by their pooled per-gene correlation and split into deciles; mean transcript and protein abundance were then compared across deciles, and gene-set enrichment along the same ranking was projected onto them to show where each set concentrates.

### [11] Spatiotemporal compartmentalization of hepatic NADH and NADPH metabolism
- Authors: Russell P. Goodman, S. Calvo, V. Mootha
- Year: 2018
- Venue: The Journal of Biological Chemistry
- URL: https://www.semanticscholar.org/paper/d6dd45f171dc4c154c27052e563f529ba7664a79
- DOI: 10.1074/jbc.TM117.000258
- PMID: 29514978
- PMCID: 5961030
- Citations: 112
- Influential citations: 5
- Summary: A bioinformatic survey of the liver finds that the liver expresses 352 known or predicted enzymes composing the hepatic NAD(P)ome, i.e. the union of all predicted enzymes producing or consuming NADP(H) or NAD(H), or using them as a redox co-factor.
- Evidence snippets:
  - Snippet 1 (score: 0.657)
    > Human and mouse RefSeq proteins (release 63) were downloaded from NCBI and mapped to NCBI Gene loci (81). Human and mouse orthologs were assigned via best bidirectional hit (BlastP, Expect Ͻ1e-3) (82). Human genes were linked to enzyme commission (EC) numbers via a union of annotations in KEGG (5/30/2017) (39 -41) and UniProt Description (DE) annotations (2/22/2017) (83). A candidate NAD(P) ϩ list was generated from the union of four methods (see Table S1): 1) identify human enzymes linked to NAD metabolism by first mapping each human gene to a set of EC identifiers and then mapping EC identifiers to KEGG reactions that utilized NAD(P) ϩ (specifically, KEGG chemical identifiers C00003, C00004, C00005, or C00006); 2) identify human protein sequences containing NAD-related binding domains based on PFAM or Interpro (annotated in UniProt), where protein domains with descriptions that contained "NAD" were manually reviewed for inclusion (e.g. "Oxidoreductase NAD-binding domain" and "NAD-dependent epimerase/dehydratase family"); 3) identify human genes associated with NAD, in the Gene Ontology (GO) molecular function database from NCBI (09/ 14/2017), where annotations containing "NAD" were manually reviewed for inclusion; and 4) manual inclusion of all genes related to NAD(P) biosynthesis, subunits of large NAD dehydrogenase complexes (e.g. complex I, BCKD), and cytochromes P450. This candidate list of 540 human genes was manually reviewed to exclude genes with weak evidence, yielding a final list of 426 genes in the human NAD(P)ome. Most of these 426 genes were identified by multiple sources: 335 enzymes were linked to NAD(P) in KEGG; 271 contained NAD-related protein domains; 254 had NAD-related GO annotations; and 29 were added by manual review (see Table S1 for complete details).

### [12] KlinkPPI: Single Point of Access to Protein-Protein Interactions Across Databases
- Authors: Ahmad Lutfi, Sukrit Dang, Robert Warneke, Lutz Fischer, J. Rappsilber
- Year: 2026
- Venue: bioRxiv
- URL: https://www.semanticscholar.org/paper/eca10a7c69be47729504f5df3ccd660dd62a4381
- DOI: 10.64898/2026.08.02.742057
- Summary: KlinkPPI is a web server that retrieves, compares and exports PPI evidence from STRING, BioGRID, IntAct, CORUM, HuRI and Predictomes from a single query, and deliberately does not merge heterogeneous confidence scores, nor collapse functional associations, complex co-membership, binary interactions and structural predictions into a single consensus network.
- Evidence snippets:
  - Snippet 1 (score: 0.654)
    > KlinkPPI accepts UniProtKB accessions, NCBI Gene identifiers, Ensembl identifiers and gene names. Non-UniProt identifiers are mapped to UniProtKB through the UniProt identifier-mapping API, with the supplied taxonomy identifier used to restrict the mapping where available. When the user does not specify an organism, the taxonomy identifier is obtained from the resolved UniProtKB entry. UniProtKB was selected as the principal query identifier because it provides extensive cross-references between protein, gene and organism-specific identifier systems.
    > Gene-name searches were performed against the UniProtKB search service using both the submitted gene name and the selected taxonomy identifier. Candidate entries were ranked by exact agreement with the reported gene symbols, followed by UniProt review status and accession. The user can therefore distinguish between multiple proteins associated with the same or similar gene names before performing the PPI search.
    > For HuRI queries, UniProtKB accessions were additionally mapped to Ensembl gene identifiers using the Ensembl cross-references provided in the corresponding UniProtKB entry. When no UniProtKB mapping was available for a HuRI interactor, the original Ensembl identifier was retained. This avoids discarding interactions merely because a cross-reference is unavailable. Ensembl provides complementary gene-centred annotation and identifier mapping across supported genomes. Species names were normalized independently of protein identifiers. User-provided names were converted to a case-insensitive normalized representation and compared with scientific names, common names and database-specific aliases. Ambiguous species names produced candidate suggestions rather than being assigned automatically. The resolved NCBI taxonomy identifier was subsequently used to determine which PPI resources support the selected organism.

### [13] Molecular mechanisms underlying response to influenza in grey seals (Halichoerus grypus), a potential wild reservoir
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
  - Snippet 1 (score: 0.654)
    > Top hits were required to have a percent query coverage (QC) ≥ 80 to be used for annotating transcripts. A subsequent blastx search against the Swiss-Prot database (downloaded from NCBI 07/02/2021) for transcripts without a sufficient hit was conducted using the parameters max_target_seqs 2, max_hsps 1, e-value 0.001 and qcov_hsp_perc 80. Genes without a published gene symbol (named 'LOC' + Gene ID in NCBI's database) were assigned a UniProt gene symbol based on the protein annotation listed in the RefSeq entries, when possible. Ultimately, a list of transcript identifiers and gene symbols were compiled into a transcript-to-gene map for subsequent analyses.
    > To further facilitate analyses of gene functions, additional steps were taken to identify the putative function of genes annotated with a symbol that began with 'LOC'. First 'LOC' genes with a protein-coding gene description in NCBI's database were manually assigned the appropriate gene symbol. Transcript sequences of remaining 'LOC' genes were queried through a blastn search against NCBI's nucleotide database (parameters: max target seq = 2, max hsps = 1, evalue = 0.01, perc identity = 90). Results from the blastn search were filtered to exclude hits with query coverage < 90 and hits that included vague terms (e.g., 'uncharacterized', 'genome assembly' and 'chromosome'). Gene symbols were extracted from the first hit for each transcript and assigned as the identity of that gene for genes with only a single transcript with hits or with consistent hits across transcripts. For genes with multiple transcripts that matched different gene symbols, the annotation was manually determined based on the number of transcripts for each gene symbol hit and query coverage/% identity values. For any 'LOC' genes that were identified as a gene already present in the dataset, gene counts were concatenated for further analysis.

### [14] Comprehensive and quantitative proteomic analyses of zebrafish plasma reveals conserved protein profiles between genders and between zebrafish and human
- Authors: Cai-Xia Li, Xing-Fei Tan, T. Lim, Qing-Song Lin, Z. Gong
- Year: 2016
- Venue: Scientific Reports
- URL: https://www.semanticscholar.org/paper/bb3e9d9f8369343f2eef37d6169e100fa7232a90
- DOI: 10.1038/srep24329
- PMID: 27071722
- PMCID: 4829857
- Citations: 73
- Influential citations: 3
- Summary: The current study provided a valuable dataset for future evaluation of plasma proteins in zebrafish and shares significant similarities with human plasma proteome, in particular in top abundant proteins including apolipoproteins and complements.
- Evidence snippets:
  - Snippet 1 (score: 0.653)
    > Data analysis and biological interpretation. Gene ontology (GO) annotation for proteins detected was retrieved using Software Tool for Rapid Annotation of Proteins (STRAP, version 1.5) 68 , which extracts information from UniProt databases. Protein accessions were mapped to respective Entrez Gene IDs (GIs) and human homologous gene symbols, if available, by searching against NCBI database. Human orthologs were taken as the homologous proteins whenever available (~50%, including ~30% one-to-one ortholog pairs). When orthologs were not established, the respective homologous human genes in NCBI HomoloGene were used. Database for Annotation, Visualization and Integrated Discovery (DAVID) was used for functional annotation analysis including GO enrichment and tissue expression 69,70 . Ingenuity Pathway Analysis (IPA) was used for annotation and biological interpretation. For SWATH analysis, two-tailed heteroscedastic t-test was performed and gender-biased proteins were defined as the ones that met two criteria: p < 0.05 and fold change (FC) > 2.

### [15] Genomics 2 Proteins portal: a resource and discovery tool for linking genetic screening outputs to protein sequences and structures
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
  - Snippet 1 (score: 0.653)
    > We integrated public databases focusing on genes, transcripts and proteins to build an API for seamless mapping of identifiers for genes, transcripts, protein sequences and structures, referred to as the G2P3D API (Fig. 1). The HGNC 22 maintains a curated online repository (https:// www.genenames.org/) of approved genes and their unique symbols and names for human loci. The Ensembl genome browser (http://useast. ensembl.org/) 23 offers access to a wide range of genomic annotations. UniProtKB (https://www.uniprot.org/) 21 provides the most current data on protein sequences and functions. These databases each specialize in different aspects of biology and are regularly updated; thus, there would be situations where gene symbols annotated in UniProtKB have been changed or withdrawn in the HGNC, and UniProtKB IDs annotated in the Ensembl browser have been obsolete in the latest release of UniProtKB. To address this issue, G2P3D API has integrated UniProtKB, Ensembl and HGNC to ensure it captures the most comprehensive and up-to-date information on genes, transcripts and proteins.
    > First, we obtained a list of all human proteins from UniProtKB/ Swiss-Prot (indexed by UniProt Accession or UniProtAC) and their corresponding HGNC IDs. Then, we retrieved gene symbols for each protein from HGNC with the provided HGNC ID. Subsequently, all Ensembl and RefSeq transcript identifiers and corresponding UniProtKB protein isoform identifiers were obtained via the Mart View API from Ensembl BioMart 56 for the human reference genome GRCh38. These data were processed to map each gene symbol (HGNC) to its encoded UniPro-tAC and then each protein isoform to its corresponding Ensembl and RefSeq transcript when available from Ensembl.

### [16] A Molecular-Level Landscape of Diet-Gut Microbiome Interactions: Toward Dietary Interventions Targeting Bacterial Genes
- Authors: Y. Ni, Jun Li, G. Panagiotou
- Year: 2015
- Venue: mBio
- URL: https://www.semanticscholar.org/paper/90b3f8c523cdb7f2f4ce2b96debb894e7da1451e
- DOI: 10.1128/mBio.01263-15
- PMID: 26507230
- PMCID: 4626853
- Citations: 32
- Summary: It is demonstrated that a detailed knowledge of the phytochemical composition of food could add to the understanding of observed changes in functionality and activity of the gut microbiota, and a systematic analysis of the interactions between the small molecules present in the authors' diet and the gut bacterial proteome holds great potential for designing dietary interventions to improve human health.
- Evidence snippets:
  - Snippet 1 (score: 0.652)
    > P11169) were the most downregulated genes in the list. The results (Fig. 2B; see Table S3 in the supplemental material) also show that the majority of the phytochemical targets with the highest fold change in gene expression activity participate in metabolic enzymatic reactions, such as the acetyl coenzyme A (acetyl-CoA) acetyltransferase (UniProt accession no. Q9BWD1) and aldehyde dehydrogenase (UniProt accession no. P47895). In the list with the most up-or downregulated genes, there are also several genes with "auxiliary" functions such as ATP binding (UniProt accession no. P61221), potentially playing a regulatory role in response to dietary intake. Phosphopyruvate hydratase (UniProt accession no. P06733) and alcohol dehydrogenase (UniProt accession no. P11766) are the enzymes interacting with the highest number of compounds within up-or downregulated gene lists, respectively. However, what also caught our attention in this list is that neither the number of compounds nor number of foods targeting gut-bacterial proteins can be used as an indicator for the observed fold changes in gene expression activity level.
    > Next, we investigated the differences between DE and non-DE phytochemical targets, both from a chemical and biological perspective, in an attempt to understand why some of the food targets will show a significant difference in gene expression levels while others will not. First, the chemical features of the compounds were used to examine whether the DE and non-DE proteins could be distinguished. From the principal component analysis (PCA) based on the chemical descriptors of the 99 compounds, no clear separation can be observed between compounds targeting DE proteins and non-DE proteins (data not shown). In addition, the strength of the compound-protein interactions (based on bioactivity data retrieved from the ChEMBL database) was compared between DE and non-DE target groups using a set of compounds that target proteins from both groups.

### [17] Discovering and Summarizing Relationships Between Chemicals, Genes, Proteins, and Diseases in PubChem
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
  - Snippet 1 (score: 0.651)
    > We decided to prioritize human genes and proteins. The following strategy has been implemented to resolve gene and protein text entities to the most reasonable gene, protein, or enzyme symbol (corresponding to human, when possible):
    > -Try to find a match among Human Genome Organization (HUGO) Gene Nomenclature Committee (HGNC) names (Braschi et al., 2019;HUGO, 2021);
    > -Try to find a match among names in The IUPHAR/BPS Guide to Pharmacology (Armstrong et al., 2020; IUPHAR/BPS, 2021); -Try to find matches among names in UniProt (Bateman et al., 2017); -Otherwise, try to match to an enzyme name and resolve to an EC number (Bairoch, 2000;Expassy, 2021).
    > In general, it is very difficult and often impossible to distinguish the name of a gene from the name of the protein encoded by that gene. Therefore, gene and protein names are not strictly distinguished from each other but considered as one category. Therefore, the annotations considered in this study can be grouped into three categories: chemicals, genes/proteins, and diseases.

### [18] Identifying orthologs with OMA: A primer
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
  - Snippet 1 (score: 0.650)
    > Get more information about your gene. After searching for your gene, you will be taken to the gene's page, which provides some external information. You can also find this by clicking on the Information tab. The information for our example gene, which corresponds to the human protein S100 calcium binding protein P, is shown in Figure 5. The information page includes the OMA ID, description, organism, locus, other IDs and cross-reference, domain architectures, and Gene Ontology annotations.

### [19] Text-mining and information-retrieval services for molecular biology
- Authors: Martin Krallinger, A. Valencia
- Year: 2005
- Venue: Genome Biology
- URL: https://www.semanticscholar.org/paper/558a2745d6e1ac99f77dde88d62566237bd3cfad
- DOI: 10.1186/gb-2005-6-7-224
- PMID: 15998455
- PMCID: 1175978
- Citations: 238
- Influential citations: 1
- Summary: A range of text-mining applications have been developed recently that will improve access to knowledge for biologists and database annotators.
- Evidence snippets:
  - Snippet 1 (score: 0.648)
    > Biological research is name-centered: proteins are referred to in free text by their names or symbols rather than using the unambiguous identifiers provided by annotation databases (such as SwissProt accession numbers [16]). Identifying mentions of proteins and genes unambiguously within free text is a fundamental step for the later extraction of functional attributes of these entities. Unfortunately this is a difficult process, partly because of the complex nature and usage of gene and protein names. Genes and proteins may be referred to in free text in a range of different ways: as full names (for example, porin), as symbols (the Saccharomyces cerevisiae gene POR1), and also through typographical variants (POR-1). Many genes also have several synonyms (such as OMP2 for POR1), or the gene name may be ambiguous [17] and refer to words that also have a different meanings depending on the context (for example, big brain, the full name for the Drosophila melanogaster gene bib, could also be an anatomical description). Furthermore, it has been suggested that errors in gene names might be introduced automatically by certain applications in bioinformatics [18].
    > In the NLP field, the identification of entities in free text is known as named-entity recognition (NER). To identify biological entities such as genes, proteins and drugs automatically and unambiguously within free text, over 50 information-extraction and text-mining tools have recently been implemented, and two community-wide evaluations have been carried out [19,20]. The top left of Figure 1 shows nine existing NER applications for biology that are provided via an online server or are directly downloadable. Note that the average recovery of biological entities from free text by 15 NER tools was 80%, and the results had an accuracy of 80% [21]; these figures are significantly lower than in the case of entities found in documents from fields such as economics, which demonstrates the complex nature of protein names.
    > Proteins and genes are characterized within biological databases through unique identifiers; each identifier is associated with its corresponding protein or nucleotide sequence and functional descriptions.

### [20] WormBase 2024: status and transitioning to Alliance infrastructure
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
  - Snippet 1 (score: 0.647)
    > Of the 19,984 protein-coding genes in C. elegans, 10,838 have a name/gene symbol (e.g. lin-12). Gene naming is largely investigator-initiated, with a request to WormBase through genenames@wormbase.org ; this will continue with C. elegans content in the Alliance. The gene symbol, which is formatted in lowercase and italics, communicates information about the gene based on mutant phenotype, functional criteria, orthology, or homology. To make genes easily recognizable to non-elegans researchers, the current preference is to name genes with human orthologs after the human gene if characterized. Gene name stability and formatting are important to avoid confusion in the literature and to facilitate searches of other databases that use the C. elegans gene symbols (e.g. UniProt) and text mining. However, occasionally names have been changed because of incorrect orthology or not supported by functional studies from the community. Names have also been changed based on requests from multiple community members (e.g. daf-21 renamed as hsp-90). To avoid name changes and to have the published name used in databases, researchers should contact WormBase prior to manuscript submission; the most common issue is that the requested name is already in use in C. elegans or another model organism for a nonhomologous gene product. Over the past 10 years, the community has averaged 180 new gene names per year, often with a corresponding publication, increasing knowledge about our favorite organism. More information about C. elegans-specific nomenclature can be found at https://wormbase.org/about/ userguide/nomenclature.

## Notes

- This provider combines `search_papers_by_relevance` with `snippet_search`.
- No synthesis or second-stage model call is performed.

## Citations

1. Juan Wang, Yi Liu, Xi-Zhao Chen, Man-Sheng Li, Yunping Zhu (2024). Protocol for identifying and comparing molecular prognosis subtypes of IgAN using R. STAR Protocols. https://www.semanticscholar.org/paper/6794ab2424155d4a65b28cd139731c21d4d37aa2
2. Ralf C. Mueller, Nicolai Mallig, J. Smith, Lél Eöery, R. Kuo et al. (2020). Avian Immunome DB: an example of a user-friendly interface for extracting genetic information. BMC Bioinformatics. https://www.semanticscholar.org/paper/b894d9ca8ea2d653bf1711a0c67dab71d054487c
3. Dawn Cotter, Andreia Maer, C. Guda, Brian Saunders, S. Subramaniam (2005). LMPD: LIPID MAPS proteome database. Nucleic Acids Research. https://www.semanticscholar.org/paper/265c37b45326b7927e396484751e84e4aeff92d5
4. Mary Kate Bonner, Daniel S. Poole, Tao Xu, Ali Sarkeshik, J. Yates et al. (2011). Mitotic Spindle Proteomics in Chinese Hamster Ovary Cells. PLoS ONE. https://www.semanticscholar.org/paper/8a46e242e657489c1933c76e06a37618f7d1901f
5. B. Waegele, I. Dunger-Kaltenbach, G. Fobo, Corinna Montrone, H. Mewes et al. (2008). CRONOS: the cross-reference navigation server. Bioinformatics. https://www.semanticscholar.org/paper/8c05b3aa0ba01c41ee97c2dc98ea7b5b14ce0e9c
6. Samuel J. Modlin, A. Elghraoui, Deepika Gunasekaran, A. Zlotnicki, Nicholas A. Dillon et al. (2021). Structure-Aware Mycobacterium tuberculosis Functional Annotation Uncloaks Resistance, Metabolic, and Virulence Genes. mSystems. https://www.semanticscholar.org/paper/76ff9a62b36b32cc10e46e71ffd4dd90344e4706
7. P. Hornbeck, J. Kornhauser, Sasha L. Tkachev, Bin Zhang, E. Skrzypek et al. (2011). PhosphoSitePlus: a comprehensive resource for investigating the structure and function of experimentally determined post-translational modifications in man and mouse. Nucleic Acids Research. https://www.semanticscholar.org/paper/93e4acf4ba3bca1b379ae8292e73dddb344abd90
8. P. Pinto-Pinho, J. Quelhas, F. Impens, Sara Dufour, D. Van Haver et al. (2025). The Surface Proteome of Bovine Unsexed and Sexed Spermatozoa. Animals : an Open Access Journal from MDPI. https://www.semanticscholar.org/paper/66496158140e8f55a2c2ca8965bd298300ce9ab0
9. Zhongyan Lu, Lingmeng Kong, Sheng-Hao Ren, J. Aschenbach, Hong Shen (2023). Acid tolerance of lactate-utilizing bacteria of the order Bacteroidales contributes to prevention of ruminal acidosis in goats adapted to a high-concentrate diet. Animal Nutrition. https://www.semanticscholar.org/paper/b9b3a1ffa5d51c9225e5043f74473d80e3a94d8d
10. M. Thielert, Enes Ugur, M. Zwiebel, Marc Oeller, C. Diekmann et al. (2026). In the same cell, the proteome defines cellular state and the transcriptome marks transitions. bioRxiv. https://www.semanticscholar.org/paper/10f79a32f16893d7f538117ea24c895bad99321c
11. Russell P. Goodman, S. Calvo, V. Mootha (2018). Spatiotemporal compartmentalization of hepatic NADH and NADPH metabolism. The Journal of Biological Chemistry. https://www.semanticscholar.org/paper/d6dd45f171dc4c154c27052e563f529ba7664a79
12. Ahmad Lutfi, Sukrit Dang, Robert Warneke, Lutz Fischer, J. Rappsilber (2026). KlinkPPI: Single Point of Access to Protein-Protein Interactions Across Databases. bioRxiv. https://www.semanticscholar.org/paper/eca10a7c69be47729504f5df3ccd660dd62a4381
13. Christina M. McCosker, E. Unal, Alayna K. Gigliotti, W. Puryear, J. Runstadler et al. (2025). Molecular mechanisms underlying response to influenza in grey seals (Halichoerus grypus), a potential wild reservoir. Molecular ecology. https://www.semanticscholar.org/paper/bebb135aae1c1182d098fce839c9a3df0cfb2b21
14. Cai-Xia Li, Xing-Fei Tan, T. Lim, Qing-Song Lin, Z. Gong (2016). Comprehensive and quantitative proteomic analyses of zebrafish plasma reveals conserved protein profiles between genders and between zebrafish and human. Scientific Reports. https://www.semanticscholar.org/paper/bb3e9d9f8369343f2eef37d6169e100fa7232a90
15. Seulki Kwon, Jordan F. Safer, D. T. Nguyen, D. Hoksza, P. May et al. (2024). Genomics 2 Proteins portal: a resource and discovery tool for linking genetic screening outputs to protein sequences and structures. Nature Methods. https://www.semanticscholar.org/paper/1b9a044e2ff642360af0e90c45de3ceea25e176e
16. Y. Ni, Jun Li, G. Panagiotou (2015). A Molecular-Level Landscape of Diet-Gut Microbiome Interactions: Toward Dietary Interventions Targeting Bacterial Genes. mBio. https://www.semanticscholar.org/paper/90b3f8c523cdb7f2f4ce2b96debb894e7da1451e
17. L. Zaslavsky, Tie-Jun Cheng, A. Gindulyte, Si-Qian He, Sunghwan Kim et al. (2021). Discovering and Summarizing Relationships Between Chemicals, Genes, Proteins, and Diseases in PubChem. Frontiers in Research Metrics and Analytics. https://www.semanticscholar.org/paper/57b86aef9aae576c2ae4199c0b74971f4c195211
18. Monique Zahn-Zabal, C. Dessimoz, N. Glover (2020). Identifying orthologs with OMA: A primer. F1000Research. https://www.semanticscholar.org/paper/3b77eadcdd6979352c81d0876b0ed3a3ef4215d6
19. Martin Krallinger, A. Valencia (2005). Text-mining and information-retrieval services for molecular biology. Genome Biology. https://www.semanticscholar.org/paper/558a2745d6e1ac99f77dde88d62566237bd3cfad
20. P. Sternberg, K. V. Van Auken, Qing-Hua Wang, Adam J. Wright, K. Yook et al. (2024). WormBase 2024: status and transitioning to Alliance infrastructure. Genetics. https://www.semanticscholar.org/paper/dcfce02a58655b0872a8265f5c85dbbd94957294