# Testing the IF-2 assignment of PP_4196

All five Pfam models assigned to KT2440 InfB (PP_4712, Q88DV7) matched that protein at their gathering thresholds. None matched PP_4196 (Q88FA2), including the translation-factor GTPase model PF00009 and the IF-2 model PF11987. The reviewed InfB control is 846 residues long. The complete predicted PP_4196 product is 144 residues. The comparison tests both a full-length IF-2 assignment and the possibility that the smaller protein carries one of the control’s annotated domains. [KT2440 InfB](https://rest.uniprot.org/uniprotkb/Q88DV7.txt)

| Pfam model | Profile name | PP_4196 | InfB residues (domain score in bits) |
| --- | --- | --- | --- |
| [PF04760.23](https://www.ebi.ac.uk/interpro/entry/pfam/PF04760/) | IF2_N | no match | 1-51 (31.2), 271-321 (56.6) |
| [PF08364.18](https://www.ebi.ac.uk/interpro/entry/pfam/PF08364/) | IF2_assoc | no match | 61-95 (40.7) |
| [PF00009.34](https://www.ebi.ac.uk/interpro/entry/pfam/PF00009/) | GTP_EFTU | no match | 350-506 (130.9) |
| [PF22042.4](https://www.ebi.ac.uk/interpro/entry/pfam/PF22042/) | EF-G_D2 | no match | 523-601 (108.2) |
| [PF11987.15](https://www.ebi.ac.uk/interpro/entry/pfam/PF11987/) | IF-2 | no match | 644-743 (119.7) |

To reproduce, download the five Pfam HMMs from `https://www.ebi.ac.uk/interpro/api/entry/pfam/<accession>/?annotation=hmm` or the equivalent `/interpro/wwwapi/` endpoint. Decompress each to `<accession>.hmm` and run `python check_if2.py <profile-directory>` with PyHMMER 0.12.1. The script reads both KT2440 sequences from the repository. Coordinates are one-based and inclusive.

The GTPase domain is experimentally characterized in another bacterial IF2. “Here, we present the solution structures of GDP-bound and apo-IF2-G2 of Bacillus stearothermophilus and provide evidence that this isolated domain binds the 50 S ribosomal subunit and hydrolyzes GTP.” [PMID:22308033] This experiment used an isolated Bacillus domain. There is no matching domain in PP_4196 at the tested threshold. A weaker or unrelated interaction with the translation machinery would require separate evidence.

## Product identity and expression

ENA places the CDS on the reverse strand at 4741900–4742334 on AE015451.2 and calls its product a conserved exported protein of unknown function. The ENA translation agrees with all 144 residues of Q88FA2. RefSeq gives the same coordinates on NC_002947.4 and calls WP_010954953.1 a hypothetical protein. SignalP predicts a signal peptide at residues 1–25 of PP_4196. Cleavage and the location of the mature protein have not been verified in KT2440. The export description and the sequence prediction do not establish a specific destination. [ENA AAN69777.1](https://www.ebi.ac.uk/ena/browser/view/AAN69777.1) · [RefSeq assembly annotation](https://ftp.ncbi.nlm.nih.gov/genomes/all/GCF/000/007/565/GCF_000007565.2_ASM756v2/GCF_000007565.2_ASM756v2_genomic.gff.gz) · [UniProt Q88FA2](https://rest.uniprot.org/uniprotkb/Q88FA2.txt)

The UniRef50 cluster representative also has an IF-2 name attributed solely to Google ProtNLM. It supplies no independent functional evidence. [Cluster](https://www.uniprot.org/uniref/UniRef50_A0A380T2A5) · [Representative A0A380T2A5](https://rest.uniprot.org/uniprotkb/A0A380T2A5.txt)

“P. putida was grown in glucose-containing M9 minimal medium in three biological replicates, and paired RNA-Seq and Ribo-Seq were performed.” [PMID:40413180] The published matrix contains separate PP_4196 and infB rows. PP_4196 has 1,856, 2,210 and 1,040 assigned footprints. These measurements support translation of its transcript and leave the activity of the resulting protein open. [Published matrix at the archived revision](https://github.com/jdtibochab/pputidame/blob/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv) · [Two source rows](RS-counts.csv)
