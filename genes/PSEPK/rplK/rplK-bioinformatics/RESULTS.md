# Sequence and structural evidence for KT2440 uL11

KT2440 uL11 (Q88QP5) and P. aeruginosa PAO1 uL11 (Q9HWC5, PDB 7UNR entity 34) match at 135 of 143 positions in a full-length ungapped comparison.

In P. aeruginosa PAO1 structure 7UNR, uL11 chain HA (author J) is modeled from residue 9 to 142. 20 uL11 residues have a heavy atom within 4 Å of 23S rRNA chain Y (author A).

KT2440 uL11 and the E. coli K-12 reference (P0A7J7) share 100 identities across 142 aligned residue pairs (143 and 142 residues in total).

Run `python check_ul11.py 7UNR.cif.gz` with the archived structure, Biopython, SciPy and NumPy. The script checks atom-to-atom distances in the deposited model and counts distinct protein residues. The sequence comparison uses the complete polymer sequence, including residues outside the modeled interval. The K-12 comparison uses entry version 180 and a global BLOSUM62 alignment. [7UNR coordinates](https://files.rcsb.org/download/7UNR.cif.gz) · [PAO1 protein entity](https://data.rcsb.org/rest/v1/core/polymer_entity/7unr/34)

In 1MMS, entity 1 is an in vitro transcript of *Thermotoga maritima* 23S rRNA (58 nucleotides, residues 1051–1108 with U1108C). Entity 2 is *Thermotoga maritima* uL11 expressed in *Escherichia coli* BL21(DE3). The deposited mmCIF identifies the RNA source explicitly as “IN VITRO TRANSCRIBED RRNA FROM THERMOTOGA MARITIMA”. [PMID:10338213](https://pubmed.ncbi.nlm.nih.gov/10338213/) · [Deposited mmCIF](https://files.rcsb.org/download/1MMS.cif) · [1MMS molecule records](https://www.ebi.ac.uk/pdbe/api/pdb/entry/molecules/1mms)

Weimer et al.'s Additional file 3, Table S1, identifies PP_0443/Q88QP5 in the native KT2440 proteome. The TSV preserves the identifiers and three control log2 LFQ measurements from columns A–D and G–I of rows 3 and 97 of worksheet `Add. File_2_Tab1`. Those measurements establish native expression. [PMID:39261865](https://pubmed.ncbi.nlm.nih.gov/39261865/) · [Original workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC11389600.1/12934_2024_2509_MOESM3_ESM.xlsx) · [Extract](PMID_39261865-Table-S1.tsv)
