# KT2440 uS7 and the PAO1 small subunit

PDB 7UNU chain G (entity 7) is PAO1 uS7 (Q9HWD1), and chain A is 16S rRNA. “We report cryo-EM structures of the Pseudomonas aeruginosa 70S-IC bound to IF2, mRNA, and initiator fMet-tRNAifMet.” [PMID 35697706](https://pubmed.ncbi.nlm.nih.gov/35697706/) · [Deposited structure](https://www.rcsb.org/structure/7UNU)

KT2440 Q88QN9 and 7UNU chain G match at 147 of 156 positions in an ungapped comparison. The closest modeled heavy atoms are uS7 ARG10 NH1 and 16S rRNA U1370 O4 (2.3 Å). Distances are between atoms in the deposited model.

Download [7UNU.cif.gz](https://files.rcsb.org/download/7UNU.cif.gz) and the [E. coli donor entry version 244](https://rest.uniprot.org/unisave/P02359?format=txt&versions=244) as `P02359.txt`, and run `python check_structure.py 7UNU.cif.gz P02359.txt` from this directory. The script verifies the chain identities, compares the deposited full-length sequence with KT2440 uS7 and searches the modeled heavy atoms for the closest protein–RNA pair.

## Comparison to the assembly-assay ortholog

KT2440 uS7 and E. coli K-12 P02359 share 111 identities in 156 aligned residue pairs. The comparison uses global alignment with BLOSUM62, gap opening −10 and extension −0.5. The longer E. coli carboxy terminus extends beyond the KT2440 sequence.

```text
target            0 MPRRRVAAKREILDDPKYGSQILAKFMNHVMESGKKAVAERIVYGALDTVKARKNSDPLE
                  0 ||||||...|.||.|||.||..||||.|..|..|||..||.|||.||.|...|.....||
query             0 MPRRRVIGQRKILPDPKFGSELLAKFVNILMVDGKKSTAESIVYSALETLAQRSGKSELE

target           60 IFEKALDAIAPLVEVKSRRVGGATYQVPVEVRPSRRNALAMRWLVDYARKRGEKSMALRL
                 60 .||.||....|.||||||||||.||||||||||.|||||||||.|..|||||.|||||||
query            60 AFEVALENVRPTVEVKSRRVGGSTYQVPVEVRPVRRNALAMRWIVEAARKRGDKSMALRL

target          120 AGELLDAAEGKGAAVKKREDVHRMAEANKAFSHYRF-----------------------
                120 |.||.||||.||.||||||||||||||||||.|||.-----------------------
query           120 ANELSDAAENKGTAVKKREDVHRMAEANKAFAHYRWLSLRSFSHQAGASSKQPALGYLN

target          156
                179
query           179
```

## KT2440 rpsL–rpsG interval

RefSeq NC_002947.4 places the two genes on the plus strand, with 106 nucleotides between rpsL and rpsG (546544–546649, one-based inclusive). Genomic spacing identifies an interval to test for feedback regulation.

```text
NC_002947.4	RefSeq	gene	546172	546543	.	+	.	ID=gene-PP_RS02390;Name=rpsL;gbkey=Gene;gene=rpsL;gene_biotype=protein_coding;locus_tag=PP_RS02390;old_locus_tag=PP_0449
NC_002947.4	RefSeq	gene	546650	547120	.	+	.	ID=gene-PP_RS02395;Name=rpsG;gbkey=Gene;gene=rpsG;gene_biotype=protein_coding;locus_tag=PP_RS02395;old_locus_tag=PP_0450
```

[KT2440 RefSeq GFF, GCF_000007565.2](https://ftp.ncbi.nlm.nih.gov/genomes/all/GCF/000/007/565/GCF_000007565.2_ASM756v2/GCF_000007565.2_ASM756v2_genomic.gff.gz)
