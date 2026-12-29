# PP_5726 product identity

ENA records a 231-residue product at 5972993–5973688 on AE015451.2. RefSeq places PP_RS27300 at 5972712–5973688 on NC_002947.4 and flags the CDS as frameshifted and the locus as a pseudogene. Both records use locus tag PP_5726 (old_locus_tag in RefSeq) and the plus strand. The ENA description is “conserved protein of unknown function”. RefSeq gives a hypothetical product and supplies no translated protein accession for this CDS. The disagreement concerns the existence and boundaries of a stable product. [ENA AMM03064.1](https://www.ebi.ac.uk/ena/browser/view/AMM03064.1) · [RefSeq GFF for assembly GCF_000007565.2](https://ftp.ncbi.nlm.nih.gov/genomes/all/GCF/000/007/565/GCF_000007565.2_ASM756v2/GCF_000007565.2_ASM756v2_genomic.gff.gz)

The PF00318.27 ribosomal S2 profile detects residues 9–224 of KT2440 RpsB (Q88MI0, 320.3 bits) at the Pfam gathering threshold. The same search detects no domain in PP_5726 (A0A140FWT1). The positive control is the reviewed 245-residue product of the separate rpsB locus (PP_1591). This result weighs against the automated S2 family name. It does not identify an alternative biochemical activity.

To reproduce the comparison, run `python check_s2.py PF00318.hmm rpsB-uniprot.txt` with the decompressed [Pfam profile](https://www.ebi.ac.uk/interpro/wwwapi/entry/pfam/PF00318/?annotation=hmm), the [reviewed KT2440 RpsB record](https://rest.uniprot.org/uniprotkb/Q88MI0.txt) and PyHMMER 0.12.1.

## Ribosome profiling

“P. putida was grown in glucose-containing M9 minimal medium in three biological replicates, and paired RNA-Seq and Ribo-Seq were performed.” [PMID:40413180] The [published replicate counts](https://github.com/jdtibochab/pputidame/blob/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv) assign reads to the 977-base PP_RS27300 feature. [The two original rows](RS-counts.csv) distinguish it from rpsB. Gene-level counts do not resolve the reading frame or the ends of a protein.
