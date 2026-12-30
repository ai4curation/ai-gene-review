# Does PP_3810 belong to the ribosomal S3Ae family?

The Q88GB4 product name comes from Google ProtNLM. The representative of its UniRef50 cluster (A0A239GXE6) has the same name from the same predictor. The repeated name therefore supplies a single source of evidence. [KT2440 entry](https://rest.uniprot.org/uniprotkb/Q88GB4.txt) · [Cluster representative](https://rest.uniprot.org/uniprotkb/A0A239GXE6.txt) · [UniRef50 cluster](https://www.uniprot.org/uniref/UniRef50_A0A239GXE6)

At the Pfam gathering threshold, PF01015.25 matched residues 6–193 of Saccharolobus solfataricus eS1 (Q9UXD4) at 243.4 bits. PP_3810 (Q88GB4) had no passing domain. The positive control is the reviewed 208-residue small-subunit protein eS1, also named S3Ae, with a PF01015 assignment and a structural record (PDB 9FHL, chain A). A distant homolog can escape a profile search. The result gives no sequence support for assigning this family to PP_3810. [Control record](https://rest.uniprot.org/uniprotkb/Q9UXD4.txt)

Run `python check_s3ae.py PF01015.hmm Q9UXD4.txt` with PyHMMER 0.12.1, the reviewed control record and the decompressed [Pfam model](https://www.ebi.ac.uk/interpro/wwwapi/entry/pfam/PF01015/?annotation=hmm). The model used here has sequence and domain thresholds of 29.3 bits and SHA-256 `9521523d52135c89f67781676c91f53bab82500ba0d7f4d374732ee3cde43ac8`.

## KT2440 locus and expression

ENA and RefSeq place the 402-base CDS on the reverse strand at 4335902–4336303. ENA describes AAN69404.1 as a conserved protein of unknown function, and RefSeq describes WP_010954639.1 as a hypothetical protein. The ENA translation matches all 133 residues of Q88GB4. The RefSeq gene carries PP_RS19825 and the old locus tag PP_3810. [ENA CDS on AE015451.2](https://www.ebi.ac.uk/ena/browser/view/AAN69404.1) · [RefSeq GFF for NC_002947.4](https://ftp.ncbi.nlm.nih.gov/genomes/all/GCF/000/007/565/GCF_000007565.2_ASM756v2/GCF_000007565.2_ASM756v2_genomic.gff.gz)

“P. putida was grown in glucose-containing M9 minimal medium in three biological replicates, and paired RNA-Seq and Ribo-Seq were performed.” [PMID:40413180] The published counts are 387, 375 and 200 for PP_3810. These measurements establish ribosome occupancy on the transcript. They do not assay the activity or complex membership of the encoded protein. [Original data at the archived revision](https://github.com/jdtibochab/pputidame/blob/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv) · [Extract with original header](RS-counts.csv)
