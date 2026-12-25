# MRPS28 evidence journal

## The protein at the human mRNA exit

Figure 6C places bS1m at the exit of the message channel. “mRNA emerges through an exit formed by bS1m, bS21m, and mS37.” [PMID:25838379](https://pubmed.ncbi.nlm.nih.gov/25838379/) Model 1 of 3J9M puts chain AW within 4 Å of seven ribosomal proteins, including uS2m and bS21m. [Calculated contacts](MRPS28-bioinformatics/structure.txt)

The patient fibroblast assay measures small-subunit abundance and mitochondrial translation. “Molecular and biochemical characterization of patient fibroblasts revealed a decrease in the abundance of the bS1m protein, decreased abundance of assembled mtSSU and inhibited mitochondrial translation.” [PMID:30566640](https://pubmed.ncbi.nlm.nih.gov/30566640/) Wild-type complementation establishes that these outcomes depend on MRPS28. “Expression of wild-type MRPS28 restored mitoribosomal assembly, mitochondrial translation and OXPHOS biogenesis, thereby demonstrating the deleterious nature of the identified MRPS28 variants.” [PMID:30566640](https://pubmed.ncbi.nlm.nih.gov/30566640/) The patient also expressed an exon-skipped transcript, so the rescue does not isolate the effect of the Lys119Arg substitution. “Polymerase chain reaction (PCR) amplification and Sanger sequencing of MRPS28 cDNA from patient fibroblasts revealed the presence of a truncated MRPS28 transcript, which lacked exon 2.” [PMID:30566640](https://pubmed.ncbi.nlm.nih.gov/30566640/)

## Two independent RNA-capture experiments

In HeLa cells, Castello Table S1 row 542 identifies endogenous NP_054737 in the crosslinked sample and lists it as undetected in the control. “Employing two complementary protocols for covalent UV crosslinking of RBPs to RNA, we describe a systematic, unbiased, and comprehensive approach, termed "interactome capture," to define the mRNA interactome of proliferating human HeLa cells.” [PMID:22658674](https://pubmed.ncbi.nlm.nih.gov/22658674/) [Workbook row](MRPS28-bioinformatics/tables.tsv)

In HEK293 cells, Baltz Table S1 row 182 attributes the enrichment to a protein group containing Q9Y2Q9. “HEK293 cells were grown in medium supplemented with 200 μM 4SU 16 hr prior to crosslinking.” [PMID:22681889](https://pubmed.ncbi.nlm.nih.gov/22681889/) The group identification does not identify the RNA it crosslinked to. [Workbook row](MRPS28-bioinformatics/tables.tsv)

The nearest bS1m atom to the modeled mRNA in 7QI4 is 26.21 Å away. The model and the capture experiments leave open whether another segment or state places mRNA in direct contact with bS1m. [Calculated distances](MRPS28-bioinformatics/structure.txt) · [Deposited coordinates](https://www.rcsb.org/structure/7QI4)

## Historical names and the TAS citation

The 2000 survey describes six classes of mammalian small-subunit proteins. “Mammalian mitochondrial small subunit ribosomal proteins from six different classes of ribosomal proteins were identified.” [PMID:10938081](https://pubmed.ncbi.nlm.nih.gov/10938081/) The 2001 survey’s Table I pairs bovine P82928 with human Q9Y2Q9 under MRP-S35. Table IV, protein and species accessions — `MRP-S35 Q9Y2Q9 (NP_054737) AAF57671 CAA21611`. [PMID:11279123](https://pubmed.ncbi.nlm.nih.gov/11279123/) These accessions distinguish modern MRPS28 from modern MRPS35. The later study and human cryo-EM support retaining the small-subunit annotation and checking its original reference.

The original survey also reports human cDNA assembly and homologs in both fly and worm. “The peptide sequences obtained were used to screen human expressed sequence tag data bases, and complete consensus cDNAs were assembled.” “Homologs of two human mitochondrial proteins not found in prokaryotes were observed in the genomes of Drosophila melanogaster and Caenorhabditis elegans.” [PMID:10938081](https://pubmed.ncbi.nlm.nih.gov/10938081/) Two proteins fit the reported distribution. The TAS entry is dated 21 August 2001, so either paper could have been available to the curator. [GOA record](MRPS28-goa.tsv)

## Organelle and membrane

MitoCoP group 11775 lists Q9Y2Q9 as its leading protein. “We classified >8,000 proteins in mitochondrial preparations of human cells and defined a mitochondrial high-confidence proteome of >1,100 proteins (MitoCoP).” [PMID:34800366](https://pubmed.ncbi.nlm.nih.gov/34800366/) The Human Protein Atlas assigns mitochondria as the main IF location with gene-level reliability Supported. [Source rows](MRPS28-bioinformatics/tables.tsv) · [Atlas record](https://www.proteinatlas.org/ENSG00000147586-MRPS28/subcellular)

The eleven human Reactome events include MRPS28 through their 28S participant. The inner-membrane assignment describes bS1m in the assembled, matrix-facing particle. The human structure places the membrane interface on the large subunit and leaves the location of free 28S particles open. “Mitochondrial ribosomes (mitoribosomes) are tethered to the mitochondrial inner membrane to facilitate the cotranslational membrane insertion of the synthesized proteins.” “We report cryo-electron microscopy structures of human mitoribosomes with nascent polypeptide, bound to the insertase oxidase assembly 1-like (OXA1L) through three distinct contact sites.” [PMID:33602856](https://pubmed.ncbi.nlm.nih.gov/33602856/) [Participant paths](MRPS28-bioinformatics/participants.tsv)
