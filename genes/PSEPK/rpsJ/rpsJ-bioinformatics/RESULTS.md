# KT2440 uS10 and its two protein complexes

The PAO1 structural comparator is chain J (entity 10, Q9HWD4) of PDB 7UNU. “We report cryo-EM structures of the Pseudomonas aeruginosa 70S-IC bound to IF2, mRNA, and initiator fMet-tRNAifMet.” [PMID 35697706](https://pubmed.ncbi.nlm.nih.gov/35697706/) · [7UNU chain J](https://www.rcsb.org/structure/7UNU)

E. coli P0A7R5 and KT2440 uS10 share 92 identities over 103 aligned residue pairs. E. coli P0A7R5 and PAO1 uS10 share 93 identities over 103 aligned residue pairs. The PAO1 structure establishes ribosomal membership. The E. coli experiments identify the surface that binds NusB outside the ribosome. KT2440 retains all nine E. coli NusB-contact residues listed by Luo et al. “S10 residues His15, Arg37, Pro39, Ile40, Pro41, Pro43, Thr44, His70 and Arg72, which directly interact with NusB, also directly contact 16S rRNA in the 30S subunit (within 3.5 Å distance; (Schuwirth et al., 2005)).” [PMID 19111659](https://pubmed.ncbi.nlm.nih.gov/19111659/)

```text
E. coli	KT2440	PAO1
H15	H15	H15
R37	R37	R37
P39	P39	P39
I40	I40	I40
P41	P41	P41
P43	P43	P43
T44	T44	T44
H70	H70	H70
R72	R72	R72
```

## Ribosomal RNA leaders

The GCTCTTTAACAA BoxA motif occurs 161 nt upstream of the annotated 16S rRNA start in all seven KT2440 rrn operons. The scan examines the 250 nt preceding each oriented 16S feature on RefSeq NC_002947.4. The offset is measured from the first base of the motif to the first annotated 16S nucleotide. The motif is the DNA equivalent of the RNA sequence in Arnvig et al. Table 3 for the P. aeruginosa leader. Those authors tested the leader in E. coli. “In this study we tested putative rrn transcription antitermination-inducing sequences from five different bacteria for their abilities to function in E. coli.” [PMID 18757535, Table 3](https://doi.org/10.1128/JB.00760-08) · [Table extract](Arnvig-Table-3.tsv)

```text
16S left	16S right	strand	BoxA left	BoxA right	5' offset from 16S start
171374	172910	+	171213	171224	-161
176804	178340	+	176643	176654	-161
524934	526470	+	524773	524784	-161
697809	699345	+	697648	697659	-161
1325488	1327024	+	1325327	1325338	-161
2548675	2550211	+	2548514	2548525	-161
5311160	5312696	-	5312846	5312857	-161
```

KT2440 also encodes NusB (PP_0518, Q88QH5). The conserved protein interface, partner and RNA motif support transfer of the rrn role. Leader sequence and partner presence do not quantify binding or terminator readthrough in KT2440. [NusB sequence record, version 116](https://rest.uniprot.org/unisave/Q88QH5?format=txt&versions=116)

## Reproduction

Run `python check_evidence.py 7UNU.cif.gz P0A7R5.txt genome.fna.gz features.gff.gz` from this directory. The script aligns both target sequences to E. coli K-12 P0A7R5 using BLOSUM62, gap opening −10 and extension −0.5. The checks use the gene folder’s KT2440 sequence, the deposited PAO1 polymer sequence, and these inputs. [7UNU](https://files.rcsb.org/download/7UNU.cif.gz) · [E. coli uS10 entry version 174](https://rest.uniprot.org/unisave/P0A7R5?format=txt&versions=174) · [KT2440 genome](https://ftp.ncbi.nlm.nih.gov/genomes/all/GCF/000/007/565/GCF_000007565.2_ASM756v2/GCF_000007565.2_ASM756v2_genomic.fna.gz) · [Genome annotation](https://ftp.ncbi.nlm.nih.gov/genomes/all/GCF/000/007/565/GCF_000007565.2_ASM756v2/GCF_000007565.2_ASM756v2_genomic.gff.gz)
