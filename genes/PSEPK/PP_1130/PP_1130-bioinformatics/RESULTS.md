# PP_1130 product identity and coding boundaries

ENA AAN66755.1 encodes 101 residues at PP_1130. RefSeq PP_RS05880 encodes 77 residues on the same reverse strand and shares the stop codon. The starts differ by 72 bp. WP_014860076.1 (77 aa) matches residues 25–101 of Q88NS4 exactly.

The ENA CDS spans complement(1294139..1294444) in AE015451.2 and describes a “conserved protein of unknown function”. The RefSeq CDS spans complement(1294139..1294372) in NC_002947.4 and describes a hypothetical protein. The boundaries establish a discrepancy between the models. Neither record identifies the native start experimentally. The Phobius feature at Q88NS4 residues 27–46 maps to residues 3–22 of WP_014860076.1. Both translations therefore contain this hydrophobic segment.

[ENA AAN66755.1](https://www.ebi.ac.uk/ena/browser/view/AAN66755.1) · [RefSeq annotation](https://ftp.ncbi.nlm.nih.gov/genomes/all/GCF/000/007/565/GCF_000007565.2_ASM756v2/GCF_000007565.2_ASM756v2_genomic.gff.gz) · [WP_014860076.1](https://www.ncbi.nlm.nih.gov/protein/WP_014860076.1)

At the Pfam gathering thresholds, neither PP_1130 translation matches KH_2 or Ribosomal_S3_C. KT2440 RpsC (PP_0460, Q88QM9, 228 residues) matches both profiles. The absence of either profile alone would be inconclusive for a short sequence. The positive control, the topology prediction and the separate chromosomal loci together weigh against the S3 product name.

```text
PF07650.24  Q88NS4  no domain passes GA
PF07650.24  WP_014860076.1  no domain passes GA
PF07650.24  Q88QM9  39–111 (78.9 bits)
PF00189.27  Q88NS4  no domain passes GA
PF00189.27  WP_014860076.1  no domain passes GA
PF00189.27  Q88QM9  120–202 (139.1 bits)
```

Run `python compare_models.py Q88QM9.txt WP_014860076.1.fasta PF07650.hmm PF00189.hmm` with PyHMMER and Biopython. Supply the [reviewed RpsC flat file](https://rest.uniprot.org/uniprotkb/Q88QM9.txt), the RefSeq protein FASTA above, and the decompressed [KH_2](https://www.ebi.ac.uk/interpro/wwwapi/entry/pfam/PF07650/?annotation=hmm) and [S3 C-terminal](https://www.ebi.ac.uk/interpro/wwwapi/entry/pfam/PF00189/?annotation=hmm) models, versions 24 and 27 respectively. GA denotes the curated profile-specific gathering threshold.

The authors’ [ribosome-footprint counts](https://github.com/jdtibochab/pputidame/blob/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv) identify separate features for PP_1130 and rpsC. The [two published rows](RS-counts.csv) retain the original column names. “P. putida was grown in glucose-containing M9 minimal medium in three biological replicates, and paired RNA-Seq and Ribo-Seq were performed.” [PMID:40413180](https://pubmed.ncbi.nlm.nih.gov/40413180/) Assigned reads support translation of PP_1130. Gene-level counts cannot resolve initiation at the upstream or downstream codon, localization, or molecular activity.
