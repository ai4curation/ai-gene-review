# MRPS21 evidence notes

Koc et al. assigned bovine 28S peptides to the human EST-derived sequence. Table I pairs P82920 with P82921. [PMID:11279123](https://pubmed.ncbi.nlm.nih.gov/11279123/) “Peptide sequence information was used to search the human EST data bases and complete coding sequences of the proteins were assembled.”

Suzuki et al. identify the S21 family member as spot bMRP-61, human EST AI066648 (Table I). Their spot bMRP-S21 is S2. [PMID:11402041](https://pubmed.ncbi.nlm.nih.gov/11402041/) “RFHR two-dimensional PAGE analysis of total proteins from the bovine 55 S mitoribosome.”

Human 3J9M places bS21m in the small subunit. Chain AQ contacts uS11m, bS18m and 12S rRNA; Lys47 and Arg52 approach rRNA phosphate oxygens. The coordinate and variant checks are in [the structural analysis](MRPS21-bioinformatics/RESULTS.md). [PMID:25838379](https://pubmed.ncbi.nlm.nih.gov/25838379/) “We have determined the structure of the intact mitoribosome to 3.5 angstrom resolution by means of single-particle electron cryogenic microscopy.”

Late incorporation dates the addition of bS21m as a structural constituent. It provides no independent evidence that bS21m assembles other components. [PMID:38992089](https://pubmed.ncbi.nlm.nih.gov/38992089/) “The release of ERAL1 is coupled with the incorporation of the late-binding proteins uS11m and bS21m and the biogenesis factor mtRBFA (ref. 7).”

Baltz et al. identified the MRPS21 protein group in endogenous human HEK293 mRNA capture. The original Table S1 lists NP_061870, P82921 and Q5TB11 in row 490. [PMID:22681889](https://pubmed.ncbi.nlm.nih.gov/22681889/) “HEK293 cells were grown in medium supplemented with 200 μM 4SU 16 hr prior to crosslinking.”

Table S1 identifies the captured protein group. The crosslinked poly(A)-selected pool also contained rRNA, leaving the bS21m ligand in this assay unresolved. Figures 1E and S1E report that “the rRNA content increased to 36%, likely reflecting crosslinking of ribosomes to mRNA transcripts”. The direct human 12S contacts support evaluating bare RNA binding as TOO_GENERAL. [PMID:22681889](https://pubmed.ncbi.nlm.nih.gov/22681889/) “We developed a photoreactive nucleotide-enhanced UV crosslinking and oligo(dT) purification approach to identify the mRNA-bound proteome using quantitative proteomics and to display the protein occupancy on mRNA transcripts by next-generation sequencing.”

MitoCoP assigns P82921 to protein group 5474. The supporting workbook and HPA record, which lists mitochondria as the main location with gene-level Supported reliability, can be regenerated with [records.py](MRPS21-bioinformatics/records.py). [PMID:34800366](https://pubmed.ncbi.nlm.nih.gov/34800366/) “To establish a high-definition map of the human mitochondrial proteome, we combined the complementary strengths of subtractive proteomics of mitochondrial preparations of different purity, subcellular (spatial) protein profiling, and mitochondrial importomics in a multidimensional classification approach (Figure 1A), using subcellular fractions of HEK293T, HeLa, Huh7, and U2OS human cell lines (Figures S1B and S1C).”

The inner-membrane location in the eleven Reactome events belongs to the assembled particle. The structural study assigns its OXA1L tether to large-subunit mL45. [PMID:33602856](https://pubmed.ncbi.nlm.nih.gov/33602856/) “Thus, the interaction between OXA1L and mitoribosomes is mediated by mitoribosome-assembled mL45.”

A later mouse study examined changes in two ribosomal proteins, Mrps15 and Mrps21, in diseased myocardium. [PMID:42162768](https://pubmed.ncbi.nlm.nih.gov/42162768/) “Mrps15/Mrps21 expression was reduced in myocardial tissues of HHD mice induced by a 5-week gavage of L-NAME (70 mg/kg).”

The same study reports impaired mitochondrial translation after Mrps15/Mrps21 knockdown. Its abstract does not separate the two proteins’ contributions in cardiomyocytes. [PMID:42162768](https://pubmed.ncbi.nlm.nih.gov/42162768/) “Knockdown of Mrps15/Mrps21 inhibited mitochondrial translation in cardiomyocytes, which resulted in depolarization of mitochondrial membrane potential, impaired mitochondrial respiration, reduced membrane translocation of nuclear-encoded mitochondrial proteins, and mitochondrial reactive oxygen species production associated with reduced mitochondrial glutaredoxin-2.”

The three InterPro2GO lines, eukaryotic ARBA condition and Swiss-Prot subcellular-location mapping are preserved in [mappings.tsv](MRPS21-bioinformatics/mappings.tsv).
