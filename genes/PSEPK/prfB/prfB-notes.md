# KT2440 prfB (PP_1495)

The KT2440 record carries RF2-specific IPR004374 and HAMAP MF_00094. KT2440 RF2 (A0A140FW22) and E. coli RF2 (P07012) share 258 identical residues across 364 aligned residue pairs. E. coli SPF205–207 and GGQ250–252 align to KT2440 SPF204–206 and GGQ249–251, respectively.

The UAA complex identifies the recognition loop. [PMID:19064930](https://pubmed.ncbi.nlm.nih.gov/19064930/) “We report the crystal structure of a translation termination complex formed by the Thermus thermophilus 70S ribosome bound with release factor RF2, in response to a UAA stop codon, solved at 3 A resolution.” “The backbone of helix alpha5 and the side chain of serine of the conserved SPF motif of RF2 recognize U1 and A2 of the stop codon, respectively.”

The UGA-programmed structure supplies the second stop-codon comparison. [PMID:18988853](https://pubmed.ncbi.nlm.nih.gov/18988853/) “Here we present, at a resolution of 3.5 angstroms, the crystal structure of RF2 in complex with its cognate UGA stop codon in the 70S ribosome.”

The E. coli RF2 substitution affected both codons in vivo. [PMID:17932046](https://pubmed.ncbi.nlm.nih.gov/17932046/) “The viability of Escherichia coli K12 strains depends on the integrity of the release factor methyltransferase PrmC, because K12 strains are partially deficient in RF2 activity due to the presence of a Thr residue at position 246 instead of Ala.” “After correction for the decrease in level of RF2 due to the autocontrol of RF2 synthesis, the mutation Ala-246 --> Thr reduced RF2 termination activity by approximately 10-fold at UGA codons and UAA codons.”

The E. coli fractionation identifies the compartment of the ortholog. [PMID:18304323](https://pubmed.ncbi.nlm.nih.gov/18304323/) “Using a combination of LC-MS/MS approaches with protein and peptide fractionation steps we identified 1103 proteins from the cytosolic fraction of the Escherichia coli strain MC4100.” [Additional file 2, Sheet1](https://pmc-oa-opendata.s3.amazonaws.com/PMC2292177.1/1471-2164-9-102-S2.xls) lists “RF2_ECOLI	P07012	Peptide chain release factor 2 (RF-2)	22”.

Native ribosome footprints document KT2440 prfB expression. [PMID:40413180](https://pubmed.ncbi.nlm.nih.gov/40413180/) “P. putida was grown in glucose-containing M9 minimal medium in three biological replicates, and paired RNA-Seq and Ribo-Seq were performed.” The [count matrix](https://raw.githubusercontent.com/jdtibochab/pputidame/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv) lists “PP_1495,32903,34218,19107,PP_RS07705,prfB,peptide chain release factor 2,CDS,1096”.

Stop-independent rescue requires a separate inference. [PMID:27906161](https://pubmed.ncbi.nlm.nih.gov/27906161/) “Here we present a cryo-electron microscopy reconstruction of the Escherichia coli 70S ribosome stalled on a truncated mRNA in the presence of ArfA and RF2.” This E. coli complex requires a truncated message and a partner. The KT2440 evidence reviewed here establishes neither recruitment by ArfA nor a rescue phenotype.

ENA annotates a +1 shift during synthesis of KT2440 RF2 itself. [AMM02805.1 CDS](https://www.ebi.ac.uk/ena/browser/api/embl/AMM02805.1) contains “/ribosomal_slippage” and skips nucleotide 1700532. A direct estimate of frameshift efficiency in KT2440 was outside the resolution of the deposited gene-level counts.

The Europe PMC search ("Pseudomonas putida" OR KT2440 OR "Pseudomonas alloputida") AND (PP_1495 OR PP_RS07705 OR prfB OR "release factor 2") returned 22 records. No target-specific assay of codon recognition was identified in that search. A manual search for bacterial RF2 structures, genetics and fractionation supplied the comparisons above. Perplexity and the Claude Code fallback were unavailable for provider-generated research.
