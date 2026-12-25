---
provider: asta
model: Asta Scientific Corpus Retrieval
cached: false
start_time: '2026-12-25T06:26:12.849693'
end_time: '2026-12-25T06:26:19.528588'
duration_seconds: 6.68
template_file: templates/gene_research_go_focused.md
template_variables:
  organism: human
  gene_id: FICD
  gene_symbol: FICD
  uniprot_accession: Q9BVA6
  protein_description: 'RecName: Full=Protein adenylyltransferase FICD {ECO:0000305};
    EC=2.7.7.108 {ECO:0000269|PubMed:19362538, ECO:0000269|PubMed:25435325, ECO:0000269|PubMed:25601083};
    AltName: Full=AMPylator FICD {ECO:0000305}; AltName: Full=De-AMPylase FICD {ECO:0000250|UniProtKB:A0A061I403};
    EC=3.1.4.- {ECO:0000250|UniProtKB:A0A061I403}; AltName: Full=FIC domain-containing
    protein {ECO:0000303|PubMed:25435325}; AltName: Full=Huntingtin yeast partner
    E {ECO:0000303|PubMed:25435325, ECO:0000303|PubMed:9700202}; AltName: Full=Huntingtin-interacting
    protein 13; Short=HIP-13; AltName: Full=Huntingtin-interacting protein E {ECO:0000303|PubMed:25435325,
    ECO:0000303|PubMed:9700202};'
  gene_info: Name=FICD {ECO:0000312|HGNC:HGNC:18416}; Synonyms=HIP13, HYPE {ECO:0000303|PubMed:25435325,
    ECO:0000303|PubMed:9700202}; ORFNames=UNQ3041/PRO9857;
  organism_full: Homo sapiens (Human).
  protein_family: Belongs to the fic family. .
  protein_domains: Fido. (IPR003812); Fido-like_dom_sf. (IPR036597); Fido_containing.
    (IPR040198); TPR-like_helical_dom_sf. (IPR011990); TPR_rpt. (IPR019734)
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
- **UniProt Accession:** Q9BVA6
- **Protein Description:** RecName: Full=Protein adenylyltransferase FICD {ECO:0000305}; EC=2.7.7.108 {ECO:0000269|PubMed:19362538, ECO:0000269|PubMed:25435325, ECO:0000269|PubMed:25601083}; AltName: Full=AMPylator FICD {ECO:0000305}; AltName: Full=De-AMPylase FICD {ECO:0000250|UniProtKB:A0A061I403}; EC=3.1.4.- {ECO:0000250|UniProtKB:A0A061I403}; AltName: Full=FIC domain-containing protein {ECO:0000303|PubMed:25435325}; AltName: Full=Huntingtin yeast partner E {ECO:0000303|PubMed:25435325, ECO:0000303|PubMed:9700202}; AltName: Full=Huntingtin-interacting protein 13; Short=HIP-13; AltName: Full=Huntingtin-interacting protein E {ECO:0000303|PubMed:25435325, ECO:0000303|PubMed:9700202};
- **Gene Information:** Name=FICD {ECO:0000312|HGNC:HGNC:18416}; Synonyms=HIP13, HYPE {ECO:0000303|PubMed:25435325, ECO:0000303|PubMed:9700202}; ORFNames=UNQ3041/PRO9857;
- **Organism (full):** Homo sapiens (Human).
- **Protein Family:** Belongs to the fic family. .
- **Key Domains:** Fido. (IPR003812); Fido-like_dom_sf. (IPR036597); Fido_containing. (IPR040198); TPR-like_helical_dom_sf. (IPR011990); TPR_rpt. (IPR019734)

### MANDATORY VERIFICATION STEPS:

1. **Check if the gene symbol "FICD" matches the protein description above**
2. **Verify the organism is correct:** Homo sapiens (Human).
3. **Check if protein family/domains align with what you find in literature**
4. **If you find literature for a DIFFERENT gene with the same or similar symbol, STOP**

### If Gene Symbol is Ambiguous or You Cannot Find Relevant Literature:

**DO NOT PROCEED WITH RESEARCH ON A DIFFERENT GENE.** Instead:
- State clearly: "The gene symbol 'FICD' is ambiguous or literature is limited for this specific protein"
- Explain what you found (e.g., "Found extensive literature on a different gene with the same symbol in a different organism")
- Describe the protein based ONLY on the UniProt information provided above
- Suggest that the protein function can be inferred from domain/family information

### Research Target:

Please provide a comprehensive research report on the gene **FICD** (gene ID: FICD, UniProt: Q9BVA6) in human.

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

### [1] Phase-separating fusion proteins drive cancer by dysregulating transcription through ectopic condensates
- Authors: N. Farahi, T. Lázár, P. Tompa, B. Mészáros, R. Pancsa
- Year: 2023
- Venue: bioRxiv
- URL: https://www.semanticscholar.org/paper/57a63e3228a18d5d68d54eb8303eeb7c0ae29da6
- DOI: 10.1101/2023.09.20.558425
- Summary: It is found that proteins initiating LLPS are frequently implicated in somatic cancers, even surpassing their involvement in neurodegeneration, and protein regions driving condensate formation show an increased association with DNA- or chromatin-binding domains of transcription regulators within OFPs, indicating a common molecular mechanism underlying several soft tissue sarcomas and hematologic malignancies.
- Evidence snippets:
  - Snippet 1 (score: 0.830)
    > We defined the subcellular localization for each protein in the human proteome by integrating data from Gene Ontology annotations in UniProt (GOA), UniProt annotations, the Human Transmembrane Proteome (HTP) 121 , MatrixDB 122 , and MatrisomeDB 123 . We divided the UniProt and the Gene Ontology annotations (GOA) into tier 1 (more reliable) and tier 2 (less reliable) annotations, depending on the attached evidence codes. For UniProt, annotations with the evidence codes ECO:0000269 or ECO:0000305 are considered as tier 1, while annotations with evidence codes ECO:0000250, ECO:0000255, or ECO:0000303 are tier 2. For Gene Ontology, annotations with evidence codes IDA, IMP, IPI, IGI, EXP, IBA, IKR, TAS, NAS, IC, or ND are tier 1, while annotations with evidence codes HDA, ISS, ISA, RCA, ISO, ISM, IGC, or IEA are tier 2. Based on these, each protein was assigned exactly one broad localization. It was considered to be a transmembrane protein (TMP), if it is assigned the 'integral component of membrane (GO:0016021)' GO term in tier 1 GOA annotations, or it is annotated as a TMP in HTP with a confidence score over 85, or is annotated in HTP as a TMP with a confidence score above 50 and is also annotated as a TMP in GOA (either tier).

### [2] Phase-separating fusion proteins drive cancer by upsetting transcription regulation
- Authors: N. Farahi, T. Lázár, P. Tompa, B. Mészáros, R. Pancsa
- Year: 2025
- Venue: Genome Biology
- URL: https://www.semanticscholar.org/paper/54d550a595352429b7ad7fdab681cd564170f566
- DOI: 10.1186/s13059-025-03787-0
- PMID: 41039633
- PMCID: 12492527
- Citations: 3
- Summary: It is found that proteins initiating LLPS are frequently implicated in somatic cancers, even surpassing their involvement in neurodegeneration, and data shows that cancer-driving LLPS scaffolds tend to be potent oncogenes, giving rise to dominant phenotypes and lacking targeting options by current FDA-approved drugs.
- Evidence snippets:
  - Snippet 1 (score: 0.827)
    > We defined the subcellular localization for each protein in the human proteome by integrating data from Gene Ontology annotations [55] in UniProt (GOA), UniProt annotations [61], the human transmembrane proteome (HTP) [130], MatrixDB [131], and MatrisomeDB [132]. We divided the UniProt and the Gene Ontology annotations (GOA) into tier 1 (more reliable) and tier 2 (less reliable) annotations, depending on the attached evidence codes. For UniProt, annotations with the evidence codes ECO:0000269 or ECO:0000305 are considered tier 1, while annotations with evidence codes ECO:0000250, ECO:0000255, or ECO:0000303 are tier 2. For Gene Ontology, annotations with evidence codes IDA, IMP, IPI, IGI, EXP, IBA, IKR, TAS, NAS, IC, or ND are tier 1, while annotations with evidence codes HDA, ISS, ISA, RCA, ISO, ISM, IGC, or IEA are tier 2.
    > Based on these, each protein was assigned exactly one broad localization. It was considered to be a transmembrane protein (TMP) if it is assigned the "integral component of membrane (GO:0016021)" GO term in tier 1 GOA annotations, it is annotated as a TMP in HTP with a confidence score over 85, or it is annotated in HTP as a TMP with a confidence score above 50 and is also annotated as a TMP in GOA (either tier).

### [3] VirProtRAG: Literature-grounded viral protein function annotation with retrieval-augmented generation
- Authors: Jiao-Jiao Guan, Jia-Yu Shang, Cheng Peng, Yan-Ni Sun
- Year: 2026
- Venue: bioRxiv
- URL: https://www.semanticscholar.org/paper/2f46f2b474600cdef3038432c50028f679298d36
- DOI: 10.64898/2026.07.03.736267
- Summary: VirProtRAG is a viral protein function annotation framework that integrates information retrieval with evidence-grounded knowledge generation and substantially improves recall and ranking of biologically relevant publications, helping ground LLM outputs in traceable literature evidence.
- Evidence snippets:
  - Snippet 1 (score: 0.778)
    > We downloaded all viral protein entries (taxonomy ID: 10239) from UniProtKB/Swiss-Prot. For each entry, we collected the following metadata fields: Entry ID, Protein Names, Gene Names, Gene names (primary), Gene names (synonym), Organism, and the corresponding Function [CC] annotation.
    > Each Function [CC] block consists of one or more free-text sentences, typically accompanied by bibliographic references and evidence codes that specify the provenance and reliability of each functional statement. These codes span a spectrum from direct experimental support (ECO:0000269), author-derived statements in literature without experimental validation (ECO:0000303), and curator inference based on scientific reasoning (ECO:0000305), to sequence-based functional propagation from a characterized homolog (ECO:0000250) or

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
  - Snippet 1 (score: 0.770)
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
  - Snippet 1 (score: 0.762)
    > Ever since the advent of commercial next-generation sequencing platforms in the early 2000s with its associated decrease in sequencing costs [1], the number of DNA sequences increased considerably [2]. Generally, these data become publicly accessible in databases provided by projects focussing on different aspects of biological sequence information [3,4]. Ensembl [5] and NCBI [6] for instance, have a strong focus on genome annotation with the help of RNA transcript information while UniProt has a pronounced emphasis on protein-coding genes and biological function of proteins. UniProt's records are either based on manually annotated, non-redundant protein sequences (SwissProt) or on highquality computationally analysed records, which are enriched with automatic annotation (TrEMBL) [7]. Relying on accurate genome annotations and protein descriptions, Gene Ontology (GO) [8,9] categorises gene products and fits them into a computational model of biological systems. Their assignment deploys a controlled vocabulary, so-called GO terms, to link genes and gene products to biological processes, cellular components, or molecular functions.
    > However, genome annotation is not standardised, and each service provider uses their own custom-built annotation pipelines. As a consequence, this often leads to ambiguity in gene names during genome annotation with different gene symbols being given to the same gene or the same gene symbol being given to different, but similar genes. Additionally, since the pre-existing wealth of sequencing information relies on model organisms like human and mouse, there is a strong bias in gene symbols towards those chosen for these species. Particularly for model species, this issue has been partially addressed, for example by the Human Genome Organisation (HUGO) Gene Nomenclature Committee (HGNC) [10], the Vertebrate Gene Nomenclature Committee (VGNC) [11], or the Chicken Gene Nomenclature Consortium [12]. However, this neither guarantees that gene names are harmonised among these consortia, nor does it keep researchers from assigning alternative gene symbols in their annotations, especially when working with non-model species.

### [6] Protocol for identifying and comparing molecular prognosis subtypes of IgAN using R
- Authors: Juan Wang, Yi Liu, Xi-Zhao Chen, Man-Sheng Li, Yunping Zhu
- Year: 2024
- Venue: STAR Protocols
- URL: https://www.semanticscholar.org/paper/6794ab2424155d4a65b28cd139731c21d4d37aa2
- DOI: 10.1016/j.xpro.2024.103138
- PMID: 38878284
- PMCID: 11234001
- Summary: A general workflow for identifying and comparing molecular subtypes of disease using proteomics data using R software is presented and steps for data preprocessing, feature selection, determination of subtypes, and functional interpretation of subtypes are described.
- Evidence snippets:
  - Snippet 1 (score: 0.753)
    > The UniProt database (https://www.uniprot.org/) can perform ID mapping on the UniProt ID of each protein to obtain corresponding annotation information, including Entry name, Protein name, Gene name, Organism, and Length.
    > Note: Considering the efficiency and readability of subsequent analysis, users need to convert the ID in the raw data. In this protocol, we choose to convert UniProt ID to Gene Symbol, and when multiple UniProt ID correspond to one Gene Symbol, we can use the make.unique() function to add a serial number to Gene Symbol to make it unique.
    > 7. Group samples by type.

### [7] Cyclin A triggers Mitosis either via the Greatwall kinase pathway or Cyclin B
- Authors: N. Hégarat, Adrijana Crncec, Maria F. Suarez Peredo Rodriguez, Fabio Echegaray-Iturra, Yan Gu et al.
- Year: 2020
- Venue: The EMBO Journal
- URL: https://www.semanticscholar.org/paper/12a26e478baebbbff726fb0e1c78968d58abdf60
- DOI: 10.15252/embj.2020104419
- PMID: 32350921
- PMCID: 7265243
- Citations: 71
- Influential citations: 5
- Summary: This work identifies how cyclin A, cyclin B and Greatwall kinase coordinate mitotic progression by increasing levels of Cdk1‐dependent substrate phosphorylation, and identifies a distinct subset of mitotic Cdk 1 substrates that are essential to complete cell division.
- Evidence snippets:
  - Snippet 1 (score: 0.751)
    > Outliers were analysed for biological process ontology. Annotations were extracted from the Gene Ontology database using QuickGO. Only qualifier ECO:0000269 experimental evidence used in manual assertion was considered. Biological process ontology verified by direct assay or mutant phenotype from Uniprot database was used to complement the protein classification.

### [8] Metastatic tumor cells in bone marrow differ from paired neuroblastoma tumor and contain subsets with therapy-resistant characteristics
- Authors: C. Hochheuser, Arjan Boltjes, K. Keller, S. Tol, M. van de Mheen et al.
- Year: 2024
- Venue: bioRxiv
- URL: https://www.semanticscholar.org/paper/6fc1c99c4919cd41656eef13d151b98e6e5eb661
- DOI: 10.1101/2024.09.13.612231
- Citations: 1
- Summary: DTCs that are particularly challenging to target are characterized, offering new avenues for developing therapeutic strategies designed to target all subpopulations within the highly complex metastatic site, thereby preventing the development of drug-resistant clones.
- Evidence snippets:
  - Snippet 1 (score: 0.739)
    > Ensemble IDs of genes were used as input in the IDmapping tool of the UniProt database (https://www.uniprot.org/id-mapping/). The "Subcellular location [CC]" column was included in the output and served as the variable for selecting genes whose protein products were annotated as localized to the plasma membrane based on experimental evidence (ECO:0000269), in addition to genes that are known to encode cell adhesion molecules or receptors (Table S5).

### [9] LMPD: LIPID MAPS proteome database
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

### [10] Network pharmacology-based strategic prediction and target identification of apocarotenoids and carotenoids from standardized Kashmir saffron (Crocus sativus L.) extract against polycystic ovary syndrome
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
  - Snippet 1 (score: 0.733)
    > The target protein name of the active ingredient was converted to the standard target gene name using the UniProt Knowledge Base (UniProtKB). UniProt KB is the central hub for the collection of functional information on proteins, with accurate, consistent, and rich annotation. The target protein names were uploaded into UniProtKB, with the organism restricted to "Homo sapiens," eventually gaining the official symbol. The potential targets obtained from the UniproKB are depicted in Figures 3 and 4.

### [11] Text-mining and information-retrieval services for molecular biology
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
  - Snippet 1 (score: 0.731)
    > Biological research is name-centered: proteins are referred to in free text by their names or symbols rather than using the unambiguous identifiers provided by annotation databases (such as SwissProt accession numbers [16]). Identifying mentions of proteins and genes unambiguously within free text is a fundamental step for the later extraction of functional attributes of these entities. Unfortunately this is a difficult process, partly because of the complex nature and usage of gene and protein names. Genes and proteins may be referred to in free text in a range of different ways: as full names (for example, porin), as symbols (the Saccharomyces cerevisiae gene POR1), and also through typographical variants (POR-1). Many genes also have several synonyms (such as OMP2 for POR1), or the gene name may be ambiguous [17] and refer to words that also have a different meanings depending on the context (for example, big brain, the full name for the Drosophila melanogaster gene bib, could also be an anatomical description). Furthermore, it has been suggested that errors in gene names might be introduced automatically by certain applications in bioinformatics [18].
    > In the NLP field, the identification of entities in free text is known as named-entity recognition (NER). To identify biological entities such as genes, proteins and drugs automatically and unambiguously within free text, over 50 information-extraction and text-mining tools have recently been implemented, and two community-wide evaluations have been carried out [19,20]. The top left of Figure 1 shows nine existing NER applications for biology that are provided via an online server or are directly downloadable. Note that the average recovery of biological entities from free text by 15 NER tools was 80%, and the results had an accuracy of 80% [21]; these figures are significantly lower than in the case of entities found in documents from fields such as economics, which demonstrates the complex nature of protein names.
    > Proteins and genes are characterized within biological databases through unique identifiers; each identifier is associated with its corresponding protein or nucleotide sequence and functional descriptions.

### [12] The Surface Proteome of Bovine Unsexed and Sexed Spermatozoa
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
  - Snippet 1 (score: 0.718)
    > The protein sequences were functionally annotated by combining information retrieved from the UniProt database ( [25], accessed on 9 June 2022) and one-to-one fast orthology assignments using the eggNOG-mapper v.2.1.7 tool ( [26], accessed on 9 June 2022), as described in [27]. Briefly, the gene name, protein name, length, Gene Ontology (GO) IDs, and chromosome associated with each protein entry were obtained from UniProt using the retrieve/ID mapping tool. Additionally, gene names, descriptions, and experimentally validated GO IDs were obtained from eggNOG, with consideration given to a taxonomic scope auto-adjusted per query, a minimum hit bit-score of 60, and thresholds of 80% for identity, minimum query coverage, and minimum subject coverage.
    > Out of the 130 detected proteins, 71 (54.6%) had information manually verified by UniProt curators (Supplementary Spreadsheet S1.5). Utilizing the eggNOG-mapper v2.1.7 tool, a total of 122 entries were scanned (Supplementary Spreadsheet S1.6). By combining data from both tools, a total of 123 proteins were characterized with a gene name, and 127 had GO information. However, 2 proteins still lacked information on a descrip-tion, protein, gene, and preferred names. Figure 1 provides a summary of the functional annotation results.
    > tool, a total of 122 entries were scanned (Supplementary Spreadsheet S1.6). By combining data from both tools, a total of 123 proteins were characterized with a gene name, and 127 had GO information. However, 2 proteins still lacked information on a description, protein, gene, and preferred names. Figure 1 provides a summary of the functional annotation results.

### [13] Discovering and Summarizing Relationships Between Chemicals, Genes, Proteins, and Diseases in PubChem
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
  - Snippet 1 (score: 0.712)
    > We decided to prioritize human genes and proteins. The following strategy has been implemented to resolve gene and protein text entities to the most reasonable gene, protein, or enzyme symbol (corresponding to human, when possible):
    > -Try to find a match among Human Genome Organization (HUGO) Gene Nomenclature Committee (HGNC) names (Braschi et al., 2019;HUGO, 2021);
    > -Try to find a match among names in The IUPHAR/BPS Guide to Pharmacology (Armstrong et al., 2020; IUPHAR/BPS, 2021); -Try to find matches among names in UniProt (Bateman et al., 2017); -Otherwise, try to match to an enzyme name and resolve to an EC number (Bairoch, 2000;Expassy, 2021).
    > In general, it is very difficult and often impossible to distinguish the name of a gene from the name of the protein encoded by that gene. Therefore, gene and protein names are not strictly distinguished from each other but considered as one category. Therefore, the annotations considered in this study can be grouped into three categories: chemicals, genes/proteins, and diseases.

### [14] CRONOS: the cross-reference navigation server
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
  - Snippet 1 (score: 0.710)
    > In order to detect gene and protein names which are assigned to products of different genes and thus result in erroneous cross-references, dedicated lists are created for each organism separately. Organism-specific lists are necessary, since terms that are ambiguous in one organism might be explicit in another. For example, ADORA2 is an ambiguous gene name in Homo sapiens but not in mouse, and GALT in mouse but not in H.sapiens.
    > In a first step, ambiguous names within the databases were extracted. If a name occurs in at least two entries describing different genes or proteins (splice variants count as one gene/protein), this particular name is marked as ambiguous and is excluded from the mapping process. In a second step, corresponding gene names occurring in the manually annotated sections of RefSeq as well as in UniProt were analyzed. Entries containing the same gene product name and having a one-to-many or many-to-many relation (e.g. one Swiss-Prot entry maps to many RefSeq entries) were scrutinized for misleading annotation. This process is done manually by inspecting additional information like sequence similarity or functional information about the involved entries. In most of the cases, the exclusion of the ambiguous gene names resulted in correct one-to-one relations.
    > As statistical analysis revealed (Supplementary Material S2) that gene names with less than four letters are exceptionally error-prone, only gene names with at least four letters are kept for mapping purposes. However, gene names with less than four letters can be queried, e.g. a search for the tumor suppressor 'p53' reveals the respective entries with the official gene name 'TP53'. Organism-specific lists of ambiguous gene and protein names are available for download on the CRONOS home page.

### [15] Screening of amphipathic helices identifies features linked to inner nuclear membrane properties
- Authors: Shok-En Lee, Anabel-Lise Le Roux, Marc Goudge, Mira Mors, Stefano Vanni et al.
- Year: 2026
- Venue: Nature Communications
- URL: https://www.semanticscholar.org/paper/bb936cb2bf8258accd5c2905e7c770bf25aa0201
- DOI: 10.1038/s41467-026-75561-0
- PMID: 42675032
- PMCID: 13530154
- Citations: 3
- Summary: Sensing lipid packing defects and a minor electrostatic contribution governs amphipathic helix binding, with links to nuclear responses to mechanical stimuli, defines AH features that promote INM association, with implications for nucleo-mechanical responses.
- Evidence snippets:
  - Snippet 1 (score: 0.709)
    > For secondary curation, UniProt subcellular localization annotations were retrieved via API for the candidate NE protein list (405 proteins after consolidation and removal of redundancies). Proteins were classified as NE-or ER-associated if they met all of the following criteria: (i) localization annotations included nuclear or ER-related terms (including NM, NE, nuclear lamina, nuclear pore complex, ER, ER membrane, ER-Golgi intermediate compartment, or ER lumen); (ii) annotations were supported by manually curated evidence codes (ECO:0000269, ECO:0000305, ECO:0000250, ECO:0000255, ECO:0000312, or ECO:0007744); and (iii) annotations were not solely derived from any of the five NE proteomics studies (PMIDs: 12958361, 20693407, 20876400, 22990521, 31142202), to avoid circularity. ER localization was included because NE proteins frequently exhibit ER pools, and some ER proteins access the INM, and UniProt annotations and proteomics datasets were treated as complementary sources.
    > Finally, proteins were classified as NE-associated if they met either of the following criteria: (i) presence in two or more NE proteomics datasets, or (ii) presence in a single dataset together with independent support from either Human Protein Atlas nuclear localization or UniProt-derived NE/ER localization.
    > Processing and integration of MemBrain predictions. MemBrain prediction results for 11,759 proteins across multiple organisms were downloaded from the MemBrain database 49 . Custom Python scripts were used for processing 102 . Protein/gene names and organism information were retrieved via the UniProt API, and lineage information was used to restrict the dataset to metazoans. Non-human proteins were mapped to human proteins by matching gene names, as described above for NE proteome datasets. The resulting MemBrain-derived protein list was merged with the curated NE protein list using UniProt IDs as the unique identifier.
    > Candidate AHs were assessed using a combination of computational and manual criteria.

### [16] xHMMER3x2: Utilizing HMMER3’s speed and HMMER2’s sensitivity and specificity in the glocal alignment mode for improved large-scale protein domain annotation
- Authors: Choon-Kong Yap, B. Eisenhaber, F. Eisenhaber, Wing-Cheong Wong
- Year: 2016
- Venue: Biology Direct
- URL: https://www.semanticscholar.org/paper/3917d42970bb4572b152bba81aae0c0a2b3b3341
- DOI: 10.1186/s13062-016-0163-0
- PMID: 27894340
- PMCID: 5126834
- Citations: 6
- Influential citations: 1
- Summary: The xHMMER3x2 workflow allows large-scale domain annotation speed to be drastically improved over HMMER2 without compromising for domain-detection with regard to sensitivity and sequence-to-domain alignment incompleteness.
- Evidence snippets:
  - Snippet 1 (score: 0.703)
    > Over the past decade, the OMICs frenzy from arrays to sequencing has swarmed genomic research with voluminous amount of data and elucidated lists of candidate genes/ proteins. Yet, many of these genes/proteins remained not well-understood in relation to the observed phenotype. The major gap to our full understanding stems from our lack in complete gene/protein functions which, in turn, impedes researchers from assembling the sets of biomolecular mechanisms that can sufficiently explain the observed phenotype in these OMICs experiments; the knowledge of gene/protein functions is a premise necessary for delivering the big promises in personalized medicine.
    > Despite so, experimental characterization of gene/protein function still receives insufficient attention nowadays. This can be attested by the dwindling number of characterized genes/proteins reported over the past decade. Sadly, one can expect this number to continue to grow at a slow rate.
    > On this basis, the only viable approach is to computationally transfer function annotation of the well-studied gene/ protein sequences to the less-studied or novel ones for functional hints. Implicitly, this entails that these in-silico function annotations must always be kept consistent regardless of the revisions made to function annotation databases or associated software tools used during the computations.

### [17] Safety first: input screening for protein design tools
- Authors: P. Palmer, Nicole A. Teran, N. Wheeler, Jaime M. Yassif
- Year: 2026
- Venue: bioRxiv
- URL: https://www.semanticscholar.org/paper/edae65675c331d38f41426ea5d392083d0a46152
- DOI: 10.64898/2026.08.04.740855
- Citations: 1
- Summary: A new screening method for AI-enabled protein binder design tools that provides a foundation for proportionate safeguards for biological AI models that reduce misuse risks while preserving their benefits for legitimate research and demonstrates a concrete proof of principle that can be generalized to other protein design tools and biological AI models.
- Evidence snippets:
  - Snippet 1 (score: 0.701)
    > We downloaded the human reference proteome from UniProt (Homo sapiens, NCBI taxonomy ID 9606) on August 27th, 2025. It contains 205,205 protein entries: 20,420 reviewed (Swiss-Prot) and 184,785 unreviewed (TrEMBL). We used the full set, including unreviewed entries, to classify human targets of concern as comprehensively as possible.
    > We defined eight categories. For each, we assembled a reference set of human proteins from a curated source and labelled every proteome entry that matched that reference set. Matching was by shared UniProt accession, by gene symbol, or by Gene Ontology annotation, depending on the source. Note: the specific sources are omitted for biosecurity reasons. For the Gene Ontology categories, we counted a protein as a match if its UniProt GO annotations contained the target term or any of its descendant terms retrieved from the Gene Ontology. Annotations propagate across isoforms: every entry sharing a gene with a flagged protein receives the same label, which is why the counts are at the proteoform level rather than the gene level.

### [18] PhosphoSitePlus: a comprehensive resource for investigating the structure and function of experimentally determined post-translational modifications in man and mouse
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
  - Snippet 1 (score: 0.698)
    > Accession numbers from UniPROT KB, NCBI and Ensembl (24)(25)(26), as well as gene symbols from HGNC (27), are curated for all proteins when possible. Basic protein descriptions include information parsed from UniPROT KB (24), and may include additional information from the literature. Descriptions are updated in bulk occasionally. Gene Ontology (28) annotations are parsed from NCBI (25). Editors assign protein types.

### [19] In the same cell, the proteome defines cellular state and the transcriptome marks transitions
- Authors: M. Thielert, Enes Ugur, M. Zwiebel, Marc Oeller, C. Diekmann et al.
- Year: 2026
- Venue: bioRxiv
- URL: https://www.semanticscholar.org/paper/10f79a32f16893d7f538117ea24c895bad99321c
- DOI: 10.64898/2026.08.25.746940
- Citations: 2
- Summary: A scalable technology is introduced that quantifies thousands of proteins and transcripts in the same cell, separating RNA from protein by tip-based C18 capture and pairing full-length RNA sequencing with latest-generation mass spectrometry to yield deep proteome and transcriptome from the same cells.
- Evidence snippets:
  - Snippet 1 (score: 0.698)
    > CellenONE index-sorting parameters were also matched to the unique single-cell identifier. To enable feature-level comparison across modalities, transcript symbols were matched to protein groups through UniProt: gene symbols (including recorded synonyms) were mapped to UniProt accessions from the species-specific UniProt ID-mapping table, and each protein group was matched to a transcript when their UniProt accessions and/or curated gene symbols overlapped, with each match assigned a confidence tier (symbol-and-UniProt, UniProt-only, or symbol-only). All subsequent multi-omic analyses were performed on this combined MuData object. Because the geneprotein-group mapping is in some cases not definitive (179 gene symbols match more than one protein group and 323 protein groups match more than one gene symbol) the 4,166 matched gene symbols correspond to 4,350 gene-protein-group pairs. Compared gene-protein pairs vary therefore: per-pair for the correlation and variability comparisons (4,350 pairs, or 4,165 after requiring a finite within-condition CV²; 1,742 when both members are additionally required to be detected in ≥80 % of cells), and per-gene where protein groups are averaged within a gene (3,674 genes with usable pseudotime bins). The 3,627 genes reported as identified in both modalities (Figure S4K) apply additionally a detection filter of ≥10 % of a state's cells in both modalities.
    > Multi-omic analyses: Four correlation metrics were used throughout, which are defined schematically in Figure S3A. mRNA-protein coupling was quantified per gene as the Pearson and Spearman correlation of the paired expression vectors across cells (per-gene correlation) or per cell across gene (per-cell correlation) (see Figure S3A), with p-values corrected for multiple testing by the Benjamini-Hochberg procedure over all tested feature pairs. Matched pairs were additionally ranked by their pooled per-gene correlation and split into deciles; mean transcript and protein abundance were then compared across deciles, and gene-set enrichment along the same ranking was projected onto them to show where each set concentrates.

### [20] PROTGOAT : Improved automated protein function predictions using Protein Language Models
- Authors: Ming-Chua Zong, Adarsh Rajesh, Sanju Sinha, P. Adams
- Year: 2024
- Venue: bioRxiv
- URL: https://www.semanticscholar.org/paper/e86cd2c5e29214bcf879ebdd0e885bad3270dee0
- DOI: 10.1101/2024.04.01.587572
- Citations: 11
- Summary: An ensemble method called PROTGOAT is developed based on embeddings extracted from multiple and diverse pre-trained PLMs and existing text information about the protein in published literature that outperforms most current state-of-the-art methods.
- Evidence snippets:
  - Snippet 1 (score: 0.697)
    > We used protein GO annotations (Swiss-Prot) from the then latest version of UniProtKB that was available from https://www.uniprot.org/help/downloads on 3 May 2023. We narrowed down the GO terms associated with each protein in our training dataset by selecting only those that were derived from experimental results (evidence code ECO:0000269, ECO:0000314, ECO:0000353, ECO:0000315, ECO:0000316, ECO:0000270), high throughput assays (evidence code ECO:0006056, ECO:0007005, ECO:0007001, ECO:0007003, ECO:0007007), annotated with traceable author statement (evidence code ECO:0000303), or inferred by curator (evidence code ECO:0000305).
    > Many GO terms within the training set are labeled on proteins without the necessary parental GO terms being annotated for the same protein. In our training set we added annotations for every GO label up to the root for each domain. Relationships between GO terms were obtained from https://purl.obolibrary.org/obo/go/go-basic.obo, with parental GO terms defined as GO terms that encompass

## Notes

- This provider combines `search_papers_by_relevance` with `snippet_search`.
- No synthesis or second-stage model call is performed.

## Citations

1. N. Farahi, T. Lázár, P. Tompa, B. Mészáros, R. Pancsa (2023). Phase-separating fusion proteins drive cancer by dysregulating transcription through ectopic condensates. bioRxiv. https://www.semanticscholar.org/paper/57a63e3228a18d5d68d54eb8303eeb7c0ae29da6
2. N. Farahi, T. Lázár, P. Tompa, B. Mészáros, R. Pancsa (2025). Phase-separating fusion proteins drive cancer by upsetting transcription regulation. Genome Biology. https://www.semanticscholar.org/paper/54d550a595352429b7ad7fdab681cd564170f566
3. Jiao-Jiao Guan, Jia-Yu Shang, Cheng Peng, Yan-Ni Sun (2026). VirProtRAG: Literature-grounded viral protein function annotation with retrieval-augmented generation. bioRxiv. https://www.semanticscholar.org/paper/2f46f2b474600cdef3038432c50028f679298d36
4. Samuel J. Modlin, A. Elghraoui, Deepika Gunasekaran, A. Zlotnicki, Nicholas A. Dillon et al. (2021). Structure-Aware Mycobacterium tuberculosis Functional Annotation Uncloaks Resistance, Metabolic, and Virulence Genes. mSystems. https://www.semanticscholar.org/paper/76ff9a62b36b32cc10e46e71ffd4dd90344e4706
5. Ralf C. Mueller, Nicolai Mallig, J. Smith, Lél Eöery, R. Kuo et al. (2020). Avian Immunome DB: an example of a user-friendly interface for extracting genetic information. BMC Bioinformatics. https://www.semanticscholar.org/paper/b894d9ca8ea2d653bf1711a0c67dab71d054487c
6. Juan Wang, Yi Liu, Xi-Zhao Chen, Man-Sheng Li, Yunping Zhu (2024). Protocol for identifying and comparing molecular prognosis subtypes of IgAN using R. STAR Protocols. https://www.semanticscholar.org/paper/6794ab2424155d4a65b28cd139731c21d4d37aa2
7. N. Hégarat, Adrijana Crncec, Maria F. Suarez Peredo Rodriguez, Fabio Echegaray-Iturra, Yan Gu et al. (2020). Cyclin A triggers Mitosis either via the Greatwall kinase pathway or Cyclin B. The EMBO Journal. https://www.semanticscholar.org/paper/12a26e478baebbbff726fb0e1c78968d58abdf60
8. C. Hochheuser, Arjan Boltjes, K. Keller, S. Tol, M. van de Mheen et al. (2024). Metastatic tumor cells in bone marrow differ from paired neuroblastoma tumor and contain subsets with therapy-resistant characteristics. bioRxiv. https://www.semanticscholar.org/paper/6fc1c99c4919cd41656eef13d151b98e6e5eb661
9. Dawn Cotter, Andreia Maer, C. Guda, Brian Saunders, S. Subramaniam (2005). LMPD: LIPID MAPS proteome database. Nucleic Acids Research. https://www.semanticscholar.org/paper/265c37b45326b7927e396484751e84e4aeff92d5
10. Anshul Tiwari, Siddharth J Modi, A. Girme, L. Hingorani (2023). Network pharmacology-based strategic prediction and target identification of apocarotenoids and carotenoids from standardized Kashmir saffron (Crocus sativus L.) extract against polycystic ovary syndrome. Medicine. https://www.semanticscholar.org/paper/3e3253804574634d1968a0fd5b65dd1674bff6c6
11. Martin Krallinger, A. Valencia (2005). Text-mining and information-retrieval services for molecular biology. Genome Biology. https://www.semanticscholar.org/paper/558a2745d6e1ac99f77dde88d62566237bd3cfad
12. P. Pinto-Pinho, J. Quelhas, F. Impens, Sara Dufour, D. Van Haver et al. (2025). The Surface Proteome of Bovine Unsexed and Sexed Spermatozoa. Animals : an Open Access Journal from MDPI. https://www.semanticscholar.org/paper/66496158140e8f55a2c2ca8965bd298300ce9ab0
13. L. Zaslavsky, Tie-Jun Cheng, A. Gindulyte, Si-Qian He, Sunghwan Kim et al. (2021). Discovering and Summarizing Relationships Between Chemicals, Genes, Proteins, and Diseases in PubChem. Frontiers in Research Metrics and Analytics. https://www.semanticscholar.org/paper/57b86aef9aae576c2ae4199c0b74971f4c195211
14. B. Waegele, I. Dunger-Kaltenbach, G. Fobo, Corinna Montrone, H. Mewes et al. (2008). CRONOS: the cross-reference navigation server. Bioinformatics. https://www.semanticscholar.org/paper/8c05b3aa0ba01c41ee97c2dc98ea7b5b14ce0e9c
15. Shok-En Lee, Anabel-Lise Le Roux, Marc Goudge, Mira Mors, Stefano Vanni et al. (2026). Screening of amphipathic helices identifies features linked to inner nuclear membrane properties. Nature Communications. https://www.semanticscholar.org/paper/bb936cb2bf8258accd5c2905e7c770bf25aa0201
16. Choon-Kong Yap, B. Eisenhaber, F. Eisenhaber, Wing-Cheong Wong (2016). xHMMER3x2: Utilizing HMMER3’s speed and HMMER2’s sensitivity and specificity in the glocal alignment mode for improved large-scale protein domain annotation. Biology Direct. https://www.semanticscholar.org/paper/3917d42970bb4572b152bba81aae0c0a2b3b3341
17. P. Palmer, Nicole A. Teran, N. Wheeler, Jaime M. Yassif (2026). Safety first: input screening for protein design tools. bioRxiv. https://www.semanticscholar.org/paper/edae65675c331d38f41426ea5d392083d0a46152
18. P. Hornbeck, J. Kornhauser, Sasha L. Tkachev, Bin Zhang, E. Skrzypek et al. (2011). PhosphoSitePlus: a comprehensive resource for investigating the structure and function of experimentally determined post-translational modifications in man and mouse. Nucleic Acids Research. https://www.semanticscholar.org/paper/93e4acf4ba3bca1b379ae8292e73dddb344abd90
19. M. Thielert, Enes Ugur, M. Zwiebel, Marc Oeller, C. Diekmann et al. (2026). In the same cell, the proteome defines cellular state and the transcriptome marks transitions. bioRxiv. https://www.semanticscholar.org/paper/10f79a32f16893d7f538117ea24c895bad99321c
20. Ming-Chua Zong, Adarsh Rajesh, Sanju Sinha, P. Adams (2024). PROTGOAT : Improved automated protein function predictions using Protein Language Models. bioRxiv. https://www.semanticscholar.org/paper/e86cd2c5e29214bcf879ebdd0e885bad3270dee0