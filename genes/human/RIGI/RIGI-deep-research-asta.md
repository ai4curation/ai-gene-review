---
provider: asta
model: Asta Scientific Corpus Retrieval
cached: false
start_time: '2026-11-26T19:04:49.769125'
end_time: '2026-11-26T19:04:54.958599'
duration_seconds: 5.19
template_file: templates/gene_research_go_focused.md
template_variables:
  organism: human
  gene_id: RIGI
  gene_symbol: RIGI
  uniprot_accession: O95786
  protein_description: 'RecName: Full=Antiviral innate immune response receptor RIG-I
    {ECO:0000305}; AltName: Full=ATP-dependent RNA helicase DDX58 {ECO:0000305|PubMed:19211564};
    EC=3.6.4.13 {ECO:0000269|PubMed:19211564}; AltName: Full=DEAD box protein 58;
    AltName: Full=RIG-I-like receptor 1; Short=RLR-1; AltName: Full=RNA sensor RIG-I
    {ECO:0000312|HGNC:HGNC:19102}; AltName: Full=Retinoic acid-inducible gene 1 protein;
    Short=RIG-1; AltName: Full=Retinoic acid-inducible gene I protein; Short=RIG-I;'
  gene_info: Name=RIGI {ECO:0000312|HGNC:HGNC:19102}; Synonyms=DDX58;
  organism_full: Homo sapiens (Human).
  protein_family: Belongs to the helicase family. RLR subfamily.
  protein_domains: CARD_dom. (IPR031964); CARD_RIG-I_r2. (IPR042145); DEAD/DEAH_box_helicase_dom.
    (IPR011545); DEATH-like_dom_sf. (IPR011029); Helicase_ATP-bd. (IPR014001)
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
citation_count: 18
---

## Question

# Gene Research for Functional Annotation

## ⚠️ CRITICAL: Gene/Protein Identification Context

**BEFORE YOU BEGIN RESEARCH:** You MUST verify you are researching the CORRECT gene/protein. Gene symbols can be ambiguous, especially for less well-characterized genes from non-model organisms.

### Target Gene/Protein Identity (from UniProt):
- **UniProt Accession:** O95786
- **Protein Description:** RecName: Full=Antiviral innate immune response receptor RIG-I {ECO:0000305}; AltName: Full=ATP-dependent RNA helicase DDX58 {ECO:0000305|PubMed:19211564}; EC=3.6.4.13 {ECO:0000269|PubMed:19211564}; AltName: Full=DEAD box protein 58; AltName: Full=RIG-I-like receptor 1; Short=RLR-1; AltName: Full=RNA sensor RIG-I {ECO:0000312|HGNC:HGNC:19102}; AltName: Full=Retinoic acid-inducible gene 1 protein; Short=RIG-1; AltName: Full=Retinoic acid-inducible gene I protein; Short=RIG-I;
- **Gene Information:** Name=RIGI {ECO:0000312|HGNC:HGNC:19102}; Synonyms=DDX58;
- **Organism (full):** Homo sapiens (Human).
- **Protein Family:** Belongs to the helicase family. RLR subfamily.
- **Key Domains:** CARD_dom. (IPR031964); CARD_RIG-I_r2. (IPR042145); DEAD/DEAH_box_helicase_dom. (IPR011545); DEATH-like_dom_sf. (IPR011029); Helicase_ATP-bd. (IPR014001)

### MANDATORY VERIFICATION STEPS:

1. **Check if the gene symbol "RIGI" matches the protein description above**
2. **Verify the organism is correct:** Homo sapiens (Human).
3. **Check if protein family/domains align with what you find in literature**
4. **If you find literature for a DIFFERENT gene with the same or similar symbol, STOP**

### If Gene Symbol is Ambiguous or You Cannot Find Relevant Literature:

**DO NOT PROCEED WITH RESEARCH ON A DIFFERENT GENE.** Instead:
- State clearly: "The gene symbol 'RIGI' is ambiguous or literature is limited for this specific protein"
- Explain what you found (e.g., "Found extensive literature on a different gene with the same symbol in a different organism")
- Describe the protein based ONLY on the UniProt information provided above
- Suggest that the protein function can be inferred from domain/family information

### Research Target:

Please provide a comprehensive research report on the gene **RIGI** (gene ID: RIGI, UniProt: O95786) in human.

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

- Papers retrieved: 18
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
  - Snippet 1 (score: 0.772)
    > Ever since the advent of commercial next-generation sequencing platforms in the early 2000s with its associated decrease in sequencing costs [1], the number of DNA sequences increased considerably [2]. Generally, these data become publicly accessible in databases provided by projects focussing on different aspects of biological sequence information [3,4]. Ensembl [5] and NCBI [6] for instance, have a strong focus on genome annotation with the help of RNA transcript information while UniProt has a pronounced emphasis on protein-coding genes and biological function of proteins. UniProt's records are either based on manually annotated, non-redundant protein sequences (SwissProt) or on highquality computationally analysed records, which are enriched with automatic annotation (TrEMBL) [7]. Relying on accurate genome annotations and protein descriptions, Gene Ontology (GO) [8,9] categorises gene products and fits them into a computational model of biological systems. Their assignment deploys a controlled vocabulary, so-called GO terms, to link genes and gene products to biological processes, cellular components, or molecular functions.
    > However, genome annotation is not standardised, and each service provider uses their own custom-built annotation pipelines. As a consequence, this often leads to ambiguity in gene names during genome annotation with different gene symbols being given to the same gene or the same gene symbol being given to different, but similar genes. Additionally, since the pre-existing wealth of sequencing information relies on model organisms like human and mouse, there is a strong bias in gene symbols towards those chosen for these species. Particularly for model species, this issue has been partially addressed, for example by the Human Genome Organisation (HUGO) Gene Nomenclature Committee (HGNC) [10], the Vertebrate Gene Nomenclature Committee (VGNC) [11], or the Chicken Gene Nomenclature Consortium [12]. However, this neither guarantees that gene names are harmonised among these consortia, nor does it keep researchers from assigning alternative gene symbols in their annotations, especially when working with non-model species.
  - Snippet 2 (score: 0.652)
    > Genomic and genetic studies often require a target list of genes before conducting any hypothesis testing or experimental verification. With the ever-growing number of sequenced genomes and a variety of different annotation strategies, comes the potential for ambiguous gene symbols, making it cumbersome to capture the “correct” set of genes. In this article, we present and describe the Avian Immunome DB (Avimm) for easy gene property extraction as exemplified by avian immune genes. The avian immune system is characterised by a cascade of complex biological processes underlaid by more than 1000 different genes. It is a vital trait to study particularly in birds considering that they are a significant driver in spreading zoonotic diseases. With the completion of phase II of the B10K (“Bird 10,000 Genomes”) consortium’s whole-genome sequencing effort, we have included 363 annotated bird genomes in addition to other publicly available bird genome data which serve as a valuable foundation for Avimm. A relational database with avian immune gene evidence from Gene Ontology, Ensembl, UniProt and the B10K consortium has been designed and set up. The foundation stone or the “seed” for the initial set of avian immune genes is based on the well-studied model organism chicken (Gallus gallus). Gene annotations, different transcript isoforms, nucleotide sequences and protein information, including amino acid sequences, are included. Ambiguous gene names (symbols) are resolved within the database and linked to their canonical gene symbol. Avimm is supplemented by a command-line interface and a web front-end to query the database. The internal mapping of unique gene symbol identifiers to canonical gene symbols allows for an ambiguous gene property search. The database is organised within core and feature tables, which makes it straightforward to extend for future purposes. The database design is ready to be applied to other taxa or biological processes. Currently, the database contains 1170 distinct avian immune genes with canonical gene symbols and 612 synonyms across 363 bird species. While the command-line interface readily integrates into bioinformatics pipelines, the intuitive web front-end with download functionality offers sophisticated search functionalities and tracks the origin for each record. Avimm is publicly accessible at https://avim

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
  - Snippet 1 (score: 0.724)
    > 3. Fig. S2B -match/mismatch colours mixed up? (I think match should be teal and mismatch -red?) 4. Line 162-163: Rv1430 is in UniProt (EC 3.1.1.-) and has been present in Uniprot since version 45 of the gene record: https://www.uniprot.org/uniprot/L7N697. I presume you had conducted your literature analysis before the UniProt entry was updated to include the EC code, so maybe you can add the dates when the data was retrieved from UniProt and other databases you used in the Materials and Methods section? 5. Supplementary text, p. 9, first paragraph. I believe that an unrelated fragment of text was copy-pasted into the second sentence of the paragraph ("Many mutations that altered bacterial clearance...") 6. Supplementary text, p. 12, final paragraph. It should be Rv1191, not Rv1191c. Could you also add a short explanation why you believe it should be classified as a cathepsin (what protein did you transfer this annotation from)?
    > Reviewer #3 (Comments for the Author):
    > In this manuscript, Modlin et al., attempt to tackle the problem of assigning functions to ~1700 hypothetical and/or underannotated genes in the Mycobacterium tuberculosis H37Rv (Mtb) genome. Rapid and accurate annotation of microbial genomes is indeed a very critical and under appreciated part of microbial ecophysiology. This step is especially crucial for pathogenic organisms such as Mtb where accurate functional annotation of these hypothetical proteins could unravel mechanisms which could act as drug targets. The authors employed a two-pronged strategy to define a set of these unannotated or under-annotated genes and to then provide possible functions for many of these genes. First, they undertook a large-scale manual curation of literature to assign functions (including EC numbers for enzymatic functions) to ~575 genes.
  - Snippet 2 (score: 0.654)
    > (I think match should be teal and mismatch -red?)
    > The legend was previously mismatched with the labels. This has been corrected in the new uploaded figure . 4. Line 162-163: Rv1430 is in UniProt (EC 3.1.1.-) and has been present in Uniprot since version 45 of the gene record: https://www.uniprot.org/uniprot/L7N697. I presume you had conducted your literature analysis before the UniProt entry was updated to include the EC code, so maybe you can add the dates when the data was retrieved from UniProt and other databases you used in the Materials and Methods section?
    > The reviewer's presumption is correct; we had stated the date of data retrieval in the caption of Table 1, but we agree it should instead be stated centrally in the Methods. We have now added it to the Methods section as well, for clarity (Lines 696-700) 5. Supplementary text, p. 9, first paragraph. I believe that an unrelated fragment of text was copypasted into the second sentence of the paragraph ("Many mutations that altered bacterial clearance...")
    > We thank the reviewer for catching this accidental insertion. We have now removed the spurious fragment.
    > 6. Supplementary text, p. 12, final paragraph. It should be Rv1191, not Rv1191c. Could you also add a short explanation why you believe it should be classified as a cathepsin (what protein did you transfer this annotation from)?
    > We have removed this speculation in the revised submission.
    > Reviewer #3 (Comments for the Author):
    > In this manuscript, Modlin et al., attempt to tackle the problem of assigning functions to ~1700 hypothetical and/or under-annotated genes in the Mycobacterium tuberculosis H37Rv (Mtb) genome. Rapid and accurate annotation of microbial genomes is indeed a very critical and under appreciated part of microbial ecophysiology. This step is especially crucial for pathogenic organisms such as Mtb where accurate functional annotation of these hypothetical proteins could unravel mechanisms which could act as drug targets.

### [3] The USDA-ARS Ag100Pest Initiative: High-Quality Genome Assemblies for Agricultural Pest Arthropod Research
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
  - Snippet 1 (score: 0.675)
    > Structural annotation refers to the prediction of gene structures on a genome assembly, including the positions of transcripts, exons, introns, coding sequences, and other features [49]. Functional annotation provides information about the gene's biological role(s), for example, gene ontologies [50], pathways, functional domains, and names. Model organism databases can manually assign biological function to genes by accumulating evidence from the scientific literature and structuring it in human and machine-readable formats. In contrast, for non-model organisms such as those in the Ag100Pest Initiative, most, if not all, functional annotation is performed computationally, as (1) gene function in very few genes have been established experimentally for these non-model species, and (2) the capacity for literature-based curation of gene function does not yet exist for these species.
    > Most of the genome assemblies generated by the Ag100Pest project are being annotated using the NCBI eukaryotic annotation pipeline [51]. This pipeline relies on Gnomon [52] for gene prediction and uses genome assembly, RNA sequencing (RNA-Seq) alignments, transcripts, and protein alignments as inputs. The resulting gene predictions are given an accession number and made publicly available. Gene names are assigned based on homology to proteins in SwissProt [53,54]. The NCBI eukaryotic annotation pipeline requires both the genome assembly and associated RNA-Seq evidence to be publicly available in the NCBI's GenBank and Sequence Read Archive, respectively (SRA; see [55]). In the event that an Ag100Pest species lacks sufficient RNA-Seq evidence in SRA, additional data will be generated, as appropriate, and submitted to aid with NCBI gene structure prediction and annotation.
    > NCBI does not currently generate additional functional annotations. Proteins deposited in GenBank or generated by RefSeq should eventually be functionally annotated by UniProt [53].

### [4] UVB-induced genotoxic stress activates the DNA damage response and innate immune pathways in sea urchin coelomocytes
- Authors: Riss M. Kell, M. Weber, Rosa Y. Escalante, Jeffrey C. Silva, A. Bodnar
- Year: 2026
- Venue: Frontiers in Immunology
- URL: https://www.semanticscholar.org/paper/60abe08b5f0d5bb0a71ceade694b3ef757eb56c1
- DOI: 10.3389/fimmu.2026.1787989
- PMID: 41939874
- PMCID: 13043383
- Citations: 2
- Summary: The concurrent induction of DDR and innate immune pathways in an invertebrate deuterostome is demonstrated and a molecular framework for understanding how echinoderms respond to damaged self in the absence of vertebrate-specific DNA sensors is established.
- Evidence snippets:
  - Snippet 1 (score: 0.672)
    > Overall, the upregulation of NLR genes in response to DNA damage indicates a role for NLRs in the DNA damage response in sea urchins. Enhanced expression of three RIG-I genes (also known as DExD-box helicase DDX58 genes) was also observed in response to UVB. These genes are members of the RIG-I-like receptor (RLR) family. This family of RNA helicases is involved in the antiviral response, acting as viral nucleic acid sensors and regulating signal transduction downstream of various PRRs (127). RIG-I detects viral RNA in the cytoplasm and triggers type I interferon responses through the mitochondrial antiviral signaling protein MAVS (128,129). In addition to its well-characterized function as a sensor of viral infection, RIG-I also detects cytoplasmic mitochondrial RNA and triggers an immunological response (130), linking innate immune signaling to RNA sensing pathways. Sensors of mtRNA and cytosolic RNA are therefore crucial mediators between the immune system and DNA damage (13).
    > Future work to characterize the proteins encoded by the RIG-I genes in sea urchins is expected to reveal their role in the DDR.

### [5] RM2Target v2.0: an updated database for the target genes of writers, erasers, and readers of RNA modifications
- Authors: Xiaoqiong Bao, Qi Jiang, Wei-Xuan Chen, Hui-Qin Li, Xuan Li et al.
- Year: 2025
- Venue: Nucleic Acids Research
- URL: https://www.semanticscholar.org/paper/15dbf5509222f17a624912633aa05cc9183fcc70
- DOI: 10.1093/nar/gkaf1206
- PMID: 41206768
- PMCID: 12807602
- Citations: 7
- Influential citations: 1
- Summary: The new RM2Target v2.0 will serve as a foundational resource for exploring RNA epitranscriptomic regulation, enabling investigations into cross-talk among modifications, underlying molecular mechanisms, and disease connections, thereby facilitating both basic research and translational applications in RNA epigenetics.
- Evidence snippets:
  - Snippet 1 (score: 0.671)
    > To obtain basic information on WERs and their target genes, such as official gene symbols, gene IDs, gene types, and genomic locations, gene annotations were downloaded from the GENCODE project [ 44 ] for human and mouse, and from NCBI [ 45 ] and Ensembl [ 46 ] for the other species. Genomic locations were extracted from the corresponding GTF annotation files. Gene symbols were primarily standardized based on the NCBI Gene database [ 45 ] for mRNAs and lncRNAs, GtR-NAdb [ 47 ] for tRNAs, miRbase [ 48 ] for microRNAs, and cir-cBase [ 49 ] for circRNAs. Deprecated or substituted versions of genes were filtered out. The LiftOver [ 50 ] program was employed to convert and unify genomic coordinates across different genome assembly versions.
    > The functional descriptions of WERs were compiled based on the UniProt database [ 51 ] and further supplemented with evidence from relevant publications, with particular emphasis on their functions as RNA modification regulatory proteins.

### [6] Genomic insights of the most prevalent sequence type of Xanthomonas citri pv. punicae strain 118, causative agent of bacterial blight on pomegranate
- Authors: N. Manjunatha, S. Pokhare, J. Sharma, P. Patil, Vimal S. Prajapati et al.
- Year: 2026
- Venue: Scientific Reports
- URL: https://www.semanticscholar.org/paper/eee51c867499a707ade475f5ba1fd5be619b54a4
- DOI: 10.1038/s41598-026-52082-w
- Summary: The complete genome sequence of Xcp-118 can be exploited to unveil novel insights into the organization of genes involved in pathogenesis of Xcp on pomegranate and may assist in developing suitable blight management practices.
- Evidence snippets:
  - Snippet 1 (score: 0.666)
    > The final assembled draft genome was used for identification of protein-coding and RNA-coding genes and FASTA sequences were retrieved for the same. The process of gene prediction was performed by Prokka (version 1.12) 12 . The sequences of predicted genes were searched against NCBI non redundant (nr) protein database using Basic Local Alignment Search Tool (BlastX) (E-value: 1e-05) through Diamond tool.
    > Gene ontology (GO) annotations, used to classify the functions of the predicted genes, were determined by the Blast2GO platform 13 . GO mapping was used to retrieve GO terms for all the BLAST functionally annotated genes based on the following criteria (i) gene names or symbols were retrieved based on BLAST result accession IDs which were then searched in the species specific entries of the gene product tables in GO database, (ii) UniProt IDs were retrieved based on BLAST result accession IDs with the help of various databases such as GenPept, PDB, PSD, RefSeq, SwissProt, TrEMBL, UniProt present in PIR, (iii) Accession IDs were directly searched in the dbxref table of GO database. Based on GO mapping, gene product properties were grouped into three main domains: Molecular function (MF), Biological process (BP) and Cellular component (CC) which was obtained through Blast2GO and WEGO portal (http://wego.genomics.org.cn/cgi-bin/wego/index.pl).

### [7] IDTrack: Time- and Namespace-Aware Identifier Harmonization for Reproducible Workflows
- Authors: Kemal Inecik, Erkmen Erken, F. Theis
- Year: 2026
- Venue: bioRxiv
- URL: https://www.semanticscholar.org/paper/6feca36007b678d04651d25ad092f39af6c05dd6
- DOI: 10.64898/2026.02.05.703984
- Summary: IDTrack reconceptualizes identifier harmonization as a time-indexed coordinate transformation by materializing annotation release history into a snapshot-bounded identifier graph and solving conversions through a time-traveling, contract-constrained pathfinder that pins release boundaries, assembly contexts, and ambiguity policies as explicit parameters rather than implicit endpoint state.
- Evidence snippets:
  - Snippet 1 (score: 0.666)
    > UniProt is the central protein knowledge infrastructure, maintaining curated protein records, accession and isoform semantics, rich functional annotation, and extensive crossreferences, and its identifier mapping services provide practical conversion between UniProt accessions and many external identifier systems via web and API interfaces (16). This proteincentric posture is scientifically appropriate when the objective is to interpret proteins, isoforms, and functional annotations rather than to define a gene-level feature space, and UniProt's curation and cross-reference breadth make it a common pivot point in proteomics and proteogenomics workflows. UniProt mapping is also operationally robust: batch jobs can map large identifier lists and return structured results, which supports reproducible reporting when the UniProt release version and input accession versions are recorded. However, UniProt's time semantics are organized around UniProt releases and protein record histories rather than around Ensembl release history, and cross-references to Ensembl, RefSeq, and gene symbols update asynchronously, so UniProt mapping does not provide a native time axis that can project arbitrary historical Ensembl identifiers into a declared Ensembl snapshot. Furthermore, protein-to-gene relationships are intrinsically many-to-many across isoforms, splice variants, and gene families, so conversions that pass through protein identifiers can introduce implicit aggregation and evidence mixing that is correct in protein biology but can be an unintended confound when the goal is a stable gene-level vocabulary for cross-study expression integration. IDTrack does not replace UniProt; it treats UniProt-derived namespaces as optional externals within a snapshot-bounded Ensembl history graph, so UniProt participation is controlled by an explicit inclusion policy and interpreted under the same release and assembly boundary that defines the target feature space. Practically, UniProt mapping can be seen as authoritative protein annotation infrastructure, while IDTrack provides the release-and assembly-explicit contract needed when heterogeneous transcriptomic datasets must first be reconciled into a single Ensembl coordinate system before protein-centric interpretation is applied.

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
  - Snippet 1 (score: 0.665)
    > In order to detect gene and protein names which are assigned to products of different genes and thus result in erroneous cross-references, dedicated lists are created for each organism separately. Organism-specific lists are necessary, since terms that are ambiguous in one organism might be explicit in another. For example, ADORA2 is an ambiguous gene name in Homo sapiens but not in mouse, and GALT in mouse but not in H.sapiens.
    > In a first step, ambiguous names within the databases were extracted. If a name occurs in at least two entries describing different genes or proteins (splice variants count as one gene/protein), this particular name is marked as ambiguous and is excluded from the mapping process. In a second step, corresponding gene names occurring in the manually annotated sections of RefSeq as well as in UniProt were analyzed. Entries containing the same gene product name and having a one-to-many or many-to-many relation (e.g. one Swiss-Prot entry maps to many RefSeq entries) were scrutinized for misleading annotation. This process is done manually by inspecting additional information like sequence similarity or functional information about the involved entries. In most of the cases, the exclusion of the ambiguous gene names resulted in correct one-to-one relations.
    > As statistical analysis revealed (Supplementary Material S2) that gene names with less than four letters are exceptionally error-prone, only gene names with at least four letters are kept for mapping purposes. However, gene names with less than four letters can be queried, e.g. a search for the tumor suppressor 'p53' reveals the respective entries with the official gene name 'TP53'. Organism-specific lists of ambiguous gene and protein names are available for download on the CRONOS home page.

### [9] Discovering and Summarizing Relationships Between Chemicals, Genes, Proteins, and Diseases in PubChem
- Authors: L. Zaslavsky, Tiejun Cheng, A. Gindulyte, Si-Qian He, Sunghwan Kim et al.
- Year: 2021
- Venue: Frontiers in Research Metrics and Analytics
- URL: https://www.semanticscholar.org/paper/57b86aef9aae576c2ae4199c0b74971f4c195211
- DOI: 10.3389/frma.2021.689059
- PMID: 34322655
- PMCID: 8311438
- Citations: 25
- Summary: The literature knowledge panels developed and implemented in PubChem help to uncover and summarize important relationships between chemicals, genes, proteins, and diseases by analyzing co-occurrences of terms in biomedical literature abstracts.
- Evidence snippets:
  - Snippet 1 (score: 0.661)
    > We decided to prioritize human genes and proteins. The following strategy has been implemented to resolve gene and protein text entities to the most reasonable gene, protein, or enzyme symbol (corresponding to human, when possible):
    > -Try to find a match among Human Genome Organization (HUGO) Gene Nomenclature Committee (HGNC) names (Braschi et al., 2019;HUGO, 2021);
    > -Try to find a match among names in The IUPHAR/BPS Guide to Pharmacology (Armstrong et al., 2020; IUPHAR/BPS, 2021); -Try to find matches among names in UniProt (Bateman et al., 2017); -Otherwise, try to match to an enzyme name and resolve to an EC number (Bairoch, 2000;Expassy, 2021).
    > In general, it is very difficult and often impossible to distinguish the name of a gene from the name of the protein encoded by that gene. Therefore, gene and protein names are not strictly distinguished from each other but considered as one category. Therefore, the annotations considered in this study can be grouped into three categories: chemicals, genes/proteins, and diseases.

### [10] Undergraduate Bioinformatics Conceptualizing Form and Function on a Molecular Scale
- Authors: P. Kramer, J. Treml
- Year: 2022
- Venue: Midwestern Journal of Undergraduate Sciences
- URL: https://www.semanticscholar.org/paper/58a6af68fc2fd768735d429724ffdd52e16dfb27
- DOI: 10.17161/mjusc.v1i1.18565
- Summary: The following is a walkthrough of a project designed to overcome the lack of sense for proteins as real objects.
- Evidence snippets:
  - Snippet 1 (score: 0.656)
    > i. Click "See more" to view a bar chart containing data on where in the body's tissues the gene is expressed (as determined by RNA sequencing). Save and include this bar chart as the deliverable for this step.
    > II. Universal Protein Research Knowledgebase (UniProtKB) 8 6. UniProt Entry Number
    > i. Follow the UniProt link in the Resources then search for the protein using the NCBI Gene ID ii. Carefully select the result that best matches the gene and organism of interest by clicking on the blue entry number. iii. This page will be used later to gather further details about the protein.
    > III. RCSB Protein Data Bank (PDB) 9 7. RCSB PDB Solved Structure Identifi er i. Follow the RCSB PDB link in the Resources and search for the protein by either the common name or the NCBI Gene ID, making sure to select the organism of interest on the left. ii. You must ensure that your chosen protein has an existing solved structure in this data bank in order to do a mutational analysis in later parts of this exercise.
    > IV. NCBI GenBank 10 8. AA Protein Sequence i. From the NCBI Gene page, go to the "Genomic regions, transcripts, and products" section and then click "GenBank" on the right. Scroll down to the fi rst Coding Sequence "CDS" section and look directly after "/translation=" for the full protein sequence. ii. Sequence needs to be in FASTA Format consisting of '>' followed by a simple name, a return, and then the sequence in one continuous line of text. See "FASTA Formatting" link in Resources.

### [11] ViralMultiNet: A structure-aware multimodal framework for viral protein function prediction in wastewater surveillance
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
  - Snippet 1 (score: 0.649)
    > To reduce redundancy while preserving sequence diversity, the 235,441 validated ORFs were subjected to two-stage clustering using VSEARCH v2.21.1: first at 90% sequence identity, then refined at 95% identity. Cluster representatives were aligned against UniProt/Swiss-Prot (release 2024_01) using DIAMOND v2.0.15 in sensitive mode (--sensitive). The initial alignment yielded 62,689 ORFs with putative UniProt matches. For each match, protein names, functional descriptions, and Gene Ontology (GO) terms were extracted for downstream label assignment.
    > 2.1.4. Functional labeling. Functional labels (Enzymatic, Structural, Transport, Other) were assigned to the 62,689 UniProt-mapped ORFs using hierarchical keyword matching against a curated dictionary of 847 functional terms derived from UniProt protein descriptions and Gene Ontology annotations. The classification hierarchy prioritized primary molecular functions:
    > • Enzymatic: Proteins with catalytic activity (GO:0003824), including polymerases, proteases, methyltransferases, and helicases
    > • Structural: Proteins involved in virion assembly and structural maintenance (GO:0019012), including spike, envelope, membrane, and nucleocapsid proteins
    > • Transport: Proteins mediating membrane transport and ion channels (GO:0006810, GO:0015267)
    > • Other: All remaining ORFs, including regulatory proteins, accessory factors, and hypothetical proteins ORFs with ambiguous or conflicting annotations (e.g., proteins with both enzymatic and structural roles) were manually reviewed by two independent annotators, achieving 94.2% inter-annotator agreement (Cohen's κ = 0.92). After removing ambiguous cases, this resulted in 53,575 unique labeled ORF sequences with unambiguous functional assignments.The 'Other' category encompasses a functionally heterogeneous set of accessory proteins with distinct biological roles, as summarized in Table 1 Variants were filtered to retain only those with ≥2% sequence divergence from their corresponding base ORF to ensure meaningful diversity while maintaining functional annotation consistency.

### [12] In search of the Aplysia immunome: an in silico study
- Authors: N. Kron
- Year: 2022
- Venue: BMC Genomics
- URL: https://www.semanticscholar.org/paper/60dbd3bb5604aa9b6430752c6db3b7d57dc22f09
- DOI: 10.1186/s12864-022-08780-6
- Summary: The Aplysia reference genome was mined using InterProScan and OrthoFinder for putative immune genes and the resulting immune gene set provides a basis for interpretation of future immune studies in this important model organism.
- Evidence snippets:
  - Snippet 1 (score: 0.648)
    > To detect infection by pathogens, animals employ a diverse array of nucleotide sensing PRRs to alert intracellular immune cascades to the presence of pathogenic DNA or RNA in the cytosol. The quintessential cytosolic Table 1 Putative glycan receptor genes identified in the Aplysia. Conserved protein domains identified by InterProScan used to identify each immune gene set are listed under "Required Domains. " The Strict column contains diagnostic domains know from vertebrate orthologs of target genes. The relaxed column represents more relaxed criteria, using family level annotation for domains that are more divergent in invertebrate lineages. The count column contains the number of genes identified for each group based on mining IPS results for requisite domains and then vetting with OrthoFinder predicted orthologs. Genes with fewer than 5 representatives per group have their gene identifiers listed, otherwise readers are encouraged to access Supplemental File SFile3 for full gene and protein identifier lists  PRR sensor is RIG-I, which detects viral RNAs [29]. Three proteins with RIG-I-like c-terminal domains (CTD) involved in viral RNA recognition were identified. Two of these, LOC101847784 and LOC101853474, contain DExD/H-box helicase domains in addition to RIG-I-like CTDs, whereas LOC101853805 lacked any identifiable domain other than the RIG-I-like CTD. As in Biomphalaria, all three proteins lacked CARD domains typical of vertebrate and bivalve RLRs (Fig. 2). Two additional genes were identified as RLRs by OrthoFinder homology search (LOC101858480 and LOC101846979). These genes contain RIG-I/MAVS-type CARD (IPR031964) domains but In addition to RLRs, several other DExD/H-box helicases have been implicated in immune sensing [30]. Fifty-nine other DExD/H-box helicase genes were identified in Aplysia.

### [13] Multiple model species selection for transcriptomics analysis of non-model organisms
- Authors: Tun-Wen Pai, Kuan Li, Cing-Han Yang, Chin-Hwa Hu, Han-Jia Lin et al.
- Year: 2018
- Venue: BMC Bioinformatics
- URL: https://www.semanticscholar.org/paper/110be4fb3dd4a35e32df8f6ec7f467b8860f84c5
- DOI: 10.1186/s12859-018-2278-z
- PMID: 30367568
- PMCID: 6101069
- Citations: 13
- Summary: This work proposed a novel approach for finding the most effective reference model species through taxonomic associations and ultra-conserved orthologous (UCO) gene comparisons among species and showed that the proposed system indeed provides superior performance by selecting appropriate multiple species for transcriptomic analysis compared to traditional approaches.
- Evidence snippets:
  - Snippet 1 (score: 0.648)
    > For effective and efficient gene functional analysis in this study, a total of 291 eukaryotic reference model species were verified and selected from the Kyoto Encyclopedia of Genes and Genomes (KEGG) [14], Universal Protein Resource (UniProt) [15], and NCBI RefSeq [16] databases simultaneously. These 291 selected species possess comprehensive gene annotations for functional enrichment analysis. The NCBI RefSeq database contains non-redundant, well-annotated, and curated information for genomic DNA, RNA, and protein sequences, and genomes in RefSeq are copies of selected assembled genomes available in GenBank. This annotated information from RefSeq can be accessed through the BLAST, Entrez, and NCBI FTP sites. In order to utilize functional information from the biological pathway and GO annotations, initial integration with both the KEGG and UniProt databases was performed in advance. We collected all annotated genes and corresponding pathway information for differential expression analysis, in particular for the 291 selected model species. In other words, we collected corresponding GO annotations from UniProt and functional molecular interaction relationships from KEGG. The UniProt database is a freely accessible website that provides comprehensive protein sequences and corresponding high-quality, curated functional annotations. Therefore, we retrieved gene information including the protein ID, gene ID, and corresponding GO annotations for the 291 selected model species from UniProt in advance. The downloaded information from these two databases was integrated by mapping the information to protein IDs and gene IDs indexed by the RefSeq database. We also downloaded the NCBI Taxonomy database, which contains almost all species appearing in the NCBI database and the detailed corresponding positions of these species within the phylogenetic tree. Lineage information for all organisms in this database allows users to select appropriate reference species from among the 291 reference model species. The NCBI Taxonomy database is the standard nomenclature and classification repository for the INSDC, comprising the GenBank, ENA (EMBL), and DDBJ databases [17]. It includes the names and taxonomic lineages of species based on either nucleotide or protein sequences collected in the INSDC databases.

### [14] KlinkPPI: Single Point of Access to Protein-Protein Interactions Across Databases
- Authors: Ahmad Lutfi, Sukrit Dang, Robert Warneke, Lutz Fischer, J. Rappsilber
- Year: 2026
- Venue: bioRxiv
- URL: https://www.semanticscholar.org/paper/eca10a7c69be47729504f5df3ccd660dd62a4381
- DOI: 10.64898/2026.08.02.742057
- Summary: KlinkPPI is a web server that retrieves, compares and exports PPI evidence from STRING, BioGRID, IntAct, CORUM, HuRI and Predictomes from a single query, and deliberately does not merge heterogeneous confidence scores, nor collapse functional associations, complex co-membership, binary interactions and structural predictions into a single consensus network.
- Evidence snippets:
  - Snippet 1 (score: 0.648)
    > KlinkPPI accepts UniProtKB accessions, NCBI Gene identifiers, Ensembl identifiers and gene names. Non-UniProt identifiers are mapped to UniProtKB through the UniProt identifier-mapping API, with the supplied taxonomy identifier used to restrict the mapping where available. When the user does not specify an organism, the taxonomy identifier is obtained from the resolved UniProtKB entry. UniProtKB was selected as the principal query identifier because it provides extensive cross-references between protein, gene and organism-specific identifier systems.
    > Gene-name searches were performed against the UniProtKB search service using both the submitted gene name and the selected taxonomy identifier. Candidate entries were ranked by exact agreement with the reported gene symbols, followed by UniProt review status and accession. The user can therefore distinguish between multiple proteins associated with the same or similar gene names before performing the PPI search.
    > For HuRI queries, UniProtKB accessions were additionally mapped to Ensembl gene identifiers using the Ensembl cross-references provided in the corresponding UniProtKB entry. When no UniProtKB mapping was available for a HuRI interactor, the original Ensembl identifier was retained. This avoids discarding interactions merely because a cross-reference is unavailable. Ensembl provides complementary gene-centred annotation and identifier mapping across supported genomes. Species names were normalized independently of protein identifiers. User-provided names were converted to a case-insensitive normalized representation and compared with scientific names, common names and database-specific aliases. Ambiguous species names produced candidate suggestions rather than being assigned automatically. The resolved NCBI taxonomy identifier was subsequently used to determine which PPI resources support the selected organism.

### [15] In search of the Aplysia immunome: an in silico study
- Authors: N. Kron
- Year: 2022
- Venue: BMC Genomics
- URL: https://www.semanticscholar.org/paper/8fcaf4c65b7567bd7d37795f59627929e2c2694c
- DOI: 10.1186/s12864-022-08780-6
- PMID: 35906538
- PMCID: 9334734
- Citations: 12
- Summary: The Aplysia reference genome was mined using InterProScan and OrthoFinder for putative immune genes and the resulting immune gene set provides a basis for interpretation of future immune studies in this important model organism.
- Evidence snippets:
  - Snippet 1 (score: 0.648)
    > To detect infection by pathogens, animals employ a diverse array of nucleotide sensing PRRs to alert intracellular immune cascades to the presence of pathogenic DNA or RNA in the cytosol. The quintessential cytosolic Table 1 Putative glycan receptor genes identified in the Aplysia. Conserved protein domains identified by InterProScan used to identify each immune gene set are listed under "Required Domains. " The Strict column contains diagnostic domains know from vertebrate orthologs of target genes. The relaxed column represents more relaxed criteria, using family level annotation for domains that are more divergent in invertebrate lineages. The count column contains the number of genes identified for each group based on mining IPS results for requisite domains and then vetting with OrthoFinder predicted orthologs. Genes with fewer than 5 representatives per group have their gene identifiers listed, otherwise readers are encouraged to access Supplemental File SFile3 for full gene and protein identifier lists  PRR sensor is RIG-I, which detects viral RNAs [29]. Three proteins with RIG-I-like c-terminal domains (CTD) involved in viral RNA recognition were identified. Two of these, LOC101847784 and LOC101853474, contain DExD/H-box helicase domains in addition to RIG-I-like CTDs, whereas LOC101853805 lacked any identifiable domain other than the RIG-I-like CTD. As in Biomphalaria, all three proteins lacked CARD domains typical of vertebrate and bivalve RLRs (Fig. 2). Two additional genes were identified as RLRs by OrthoFinder homology search (LOC101858480 and LOC101846979). These genes contain RIG-I/MAVS-type CARD (IPR031964) domains but In addition to RLRs, several other DExD/H-box helicases have been implicated in immune sensing [30]. Fifty-nine other DExD/H-box helicase genes were identified in Aplysia.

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
  - Snippet 1 (score: 0.647)
    > Get more information about your gene. After searching for your gene, you will be taken to the gene's page, which provides some external information. You can also find this by clicking on the Information tab. The information for our example gene, which corresponds to the human protein S100 calcium binding protein P, is shown in Figure 5. The information page includes the OMA ID, description, organism, locus, other IDs and cross-reference, domain architectures, and Gene Ontology annotations.

### [17] Protocol for analysis of plasma proteomes from patients with hepatocellular carcinoma receiving combination therapy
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
  - Snippet 1 (score: 0.646)
    > The above commands list the methods to retrieve gene symbols (like UniProt: MASP2), UniProt entry names (like UniProt: MASP2_HUMAN), and protein UniProt accession number (like UniProt: O00187). We use gene symbols for enrichment analysis.
    > 25. Enrichment analysis using R package UniprotR. Note: The functional enrichment analysis of the differential proteins is performed using R package UniprotR. 16 In our paper, we utilized the online functional enrichment analysis tool Metascape. 25 However, there is no R version of Metascape. Another R package, clusterProfiler, is commonly used in enrichment analysis. 10 Since clusterProfiler only supports ENTREZ ID, protein accession numbers or protein names must be converted into ENTREZ ID using ID transformation R packages, such as org.Hs.eg.db (https://bioconductor.org/packages/ release/data/annotation/html/org.Hs.eg.db.html), biomaRt, 26 or gconvert function in g:pro-filer2. 27 It is important to note, however, that not all protein accessions or protein names can be successfully connected to ENTREZ IDs using these tools. Interestingly, UniprotR is ideally suited for proteomics results due to its ability to use all accession numbers or protein names for enrichment analysis.
    > Note: The figures will write into a single PDF file in current directory.
    > Note: In some instances, functional enrichment analysis may not yield significant results. See problem 4.

### [18] Metadata standard and data exchange specifications to describe, model and integrate complex and diverse high-throughput screening data from the Library of Integrated Network-based Cellular Signatures (LINCS)
- Authors: U. Vempati, Caty Chung, C. Mader, Amar Koleti, Nakul Datar et al.
- Year: 2014
- Venue: Journal of biomolecular screening
- URL: https://www.semanticscholar.org/paper/91af493a67a83d599ad00f4da275e8eadd165b5e
- DOI: 10.1177/1087057114522514
- PMID: 24518066
- PMCID: 7723305
- Citations: 86
- Influential citations: 3
- Summary: The National Institutes of Health Library of Integrated Network-based Cellular Signatures (LINCS) program is generating extensive multidimensional data sets, including biochemical, genome-wide transcriptional, and phenotypic cellular response signatures to a variety of small-molecule and genetic perturbations with the goal of creating a sustainable, widely applicable, and readily accessible systems biology knowledge resource. Integration and analysis of diverse LINCS data sets depend on the a...
- Evidence snippets:
  - Snippet 1 (score: 0.640)
    > Although this is a fairly obvious requirement, it is not trivial to implement because a protein reagent expressed recombinantly is typically not the exact same entity or in the same state as its corresponding assay participant in a living cell (e.g., kinase domain binding assay vs. corresponding kinase occurring in a specific cell line used for a growth inhibition assay). In this first version of metadata standards, we take a rudimentary approach. We use the UniProt accession and approved Gene symbol (NCBI Gene) and accession number to identify and reference proteins and their coding genes, respectively. Although we recognize limitations, for the purpose of our current simple use cases, this is sufficient. Linking protein and gene identifiers in addition is relevant to integrate RNAi reagent gene targets (see below). The recommended explicit fields for proteins include a standardized name, both for the protein and the gene that encodes it; source of protein (e.g., chemically synthesized, purified from natural source, recombinantly expressed); protein modifications (e.g., mutations, posttranslational modification); protein purity; subunit information for components of a protein complex; and isoform information (derived from either alternative promoter usage, alternative splicing, alternative translation initiation, or frame shifting). We are currently working on a formal description of proteins that will allow ambiguity (more-or less-specific definition of proteins), because in some cases, the exact entity and state of a protein reagent or model system participant is not definitively known (full length, functional domain, exact sequence, mutation, phosphorylation state, etc.).
    > Inhibitory RNAs (siRNA, shRNA). RNA interference is a standard methodology to transiently knock down gene expression in living cells. This can be achieved using different types of small RNA molecules, including siRNA, shRNA, and miRNA. Information that is relevant to identify and describe these perturbations include probe ID, name, source/provider, target gene symbol and accession number, sequence of the probe, and modifications to the probe (e.g., chemical modification) if any are specified.
    > Antibody Reagents.

## Notes

- This provider combines `search_papers_by_relevance` with `snippet_search`.
- No synthesis or second-stage model call is performed.

## Citations

1. Ralf C. Mueller, Nicolai Mallig, J. Smith, Lél Eöery, R. Kuo et al. (2020). Avian Immunome DB: an example of a user-friendly interface for extracting genetic information. BMC Bioinformatics. https://www.semanticscholar.org/paper/b894d9ca8ea2d653bf1711a0c67dab71d054487c
2. Samuel J. Modlin, A. Elghraoui, Deepika Gunasekaran, A. Zlotnicki, Nicholas A. Dillon et al. (2021). Structure-Aware Mycobacterium tuberculosis Functional Annotation Uncloaks Resistance, Metabolic, and Virulence Genes. mSystems. https://www.semanticscholar.org/paper/76ff9a62b36b32cc10e46e71ffd4dd90344e4706
3. Anna K. Childers, S. Geib, S. Sim, M. Poelchau, B. Coates et al. (2021). The USDA-ARS Ag100Pest Initiative: High-Quality Genome Assemblies for Agricultural Pest Arthropod Research. Insects. https://www.semanticscholar.org/paper/a33d31da6f5aee18501cfc2332ff50d5b7f23508
4. Riss M. Kell, M. Weber, Rosa Y. Escalante, Jeffrey C. Silva, A. Bodnar (2026). UVB-induced genotoxic stress activates the DNA damage response and innate immune pathways in sea urchin coelomocytes. Frontiers in Immunology. https://www.semanticscholar.org/paper/60abe08b5f0d5bb0a71ceade694b3ef757eb56c1
5. Xiaoqiong Bao, Qi Jiang, Wei-Xuan Chen, Hui-Qin Li, Xuan Li et al. (2025). RM2Target v2.0: an updated database for the target genes of writers, erasers, and readers of RNA modifications. Nucleic Acids Research. https://www.semanticscholar.org/paper/15dbf5509222f17a624912633aa05cc9183fcc70
6. N. Manjunatha, S. Pokhare, J. Sharma, P. Patil, Vimal S. Prajapati et al. (2026). Genomic insights of the most prevalent sequence type of Xanthomonas citri pv. punicae strain 118, causative agent of bacterial blight on pomegranate. Scientific Reports. https://www.semanticscholar.org/paper/eee51c867499a707ade475f5ba1fd5be619b54a4
7. Kemal Inecik, Erkmen Erken, F. Theis (2026). IDTrack: Time- and Namespace-Aware Identifier Harmonization for Reproducible Workflows. bioRxiv. https://www.semanticscholar.org/paper/6feca36007b678d04651d25ad092f39af6c05dd6
8. B. Waegele, I. Dunger-Kaltenbach, G. Fobo, Corinna Montrone, H. Mewes et al. (2008). CRONOS: the cross-reference navigation server. Bioinformatics. https://www.semanticscholar.org/paper/8c05b3aa0ba01c41ee97c2dc98ea7b5b14ce0e9c
9. L. Zaslavsky, Tiejun Cheng, A. Gindulyte, Si-Qian He, Sunghwan Kim et al. (2021). Discovering and Summarizing Relationships Between Chemicals, Genes, Proteins, and Diseases in PubChem. Frontiers in Research Metrics and Analytics. https://www.semanticscholar.org/paper/57b86aef9aae576c2ae4199c0b74971f4c195211
10. P. Kramer, J. Treml (2022). Undergraduate Bioinformatics Conceptualizing Form and Function on a Molecular Scale. Midwestern Journal of Undergraduate Sciences. https://www.semanticscholar.org/paper/58a6af68fc2fd768735d429724ffdd52e16dfb27
11. FuGuo Liu, T. Y. Emmy Lai, Wen-Xia Xu, Guo-Dong Li (2026). ViralMultiNet: A structure-aware multimodal framework for viral protein function prediction in wastewater surveillance. PLOS One. https://www.semanticscholar.org/paper/7d7965ec223f5715675839cb57efdc776d25e216
12. N. Kron (2022). In search of the Aplysia immunome: an in silico study. BMC Genomics. https://www.semanticscholar.org/paper/60dbd3bb5604aa9b6430752c6db3b7d57dc22f09
13. Tun-Wen Pai, Kuan Li, Cing-Han Yang, Chin-Hwa Hu, Han-Jia Lin et al. (2018). Multiple model species selection for transcriptomics analysis of non-model organisms. BMC Bioinformatics. https://www.semanticscholar.org/paper/110be4fb3dd4a35e32df8f6ec7f467b8860f84c5
14. Ahmad Lutfi, Sukrit Dang, Robert Warneke, Lutz Fischer, J. Rappsilber (2026). KlinkPPI: Single Point of Access to Protein-Protein Interactions Across Databases. bioRxiv. https://www.semanticscholar.org/paper/eca10a7c69be47729504f5df3ccd660dd62a4381
15. N. Kron (2022). In search of the Aplysia immunome: an in silico study. BMC Genomics. https://www.semanticscholar.org/paper/8fcaf4c65b7567bd7d37795f59627929e2c2694c
16. Monique Zahn-Zabal, C. Dessimoz, N. Glover (2020). Identifying orthologs with OMA: A primer. F1000Research. https://www.semanticscholar.org/paper/3b77eadcdd6979352c81d0876b0ed3a3ef4215d6
17. Z. Pan, Ling Du, Feng Liu (2024). Protocol for analysis of plasma proteomes from patients with hepatocellular carcinoma receiving combination therapy. STAR Protocols. https://www.semanticscholar.org/paper/1632ed4453801a085e45bc15fbeccd9d47313c04
18. U. Vempati, Caty Chung, C. Mader, Amar Koleti, Nakul Datar et al. (2014). Metadata standard and data exchange specifications to describe, model and integrate complex and diverse high-throughput screening data from the Library of Integrated Network-based Cellular Signatures (LINCS). Journal of biomolecular screening. https://www.semanticscholar.org/paper/91af493a67a83d599ad00f4da275e8eadd165b5e