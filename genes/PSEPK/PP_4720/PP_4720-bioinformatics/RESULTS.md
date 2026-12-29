# KT2440 PP_4720 and E. coli YhbY

KT2440 Q88DU9 and E. coli P0AGK4 share 43 identities across 97 aligned residue pairs. Both have a CRM domain annotated at residues 1–97 and belong to PANTHER subfamily PTHR40065:SF3. A global BLASTP-scored alignment covers all 97 residues of the E. coli chain. Q88DU9 has 102 residues. These features support transfer of the particle interaction. They do not identify a particular RNA nucleotide or distinguish an RNA contact from a protein-mediated interaction.

Reproduce the alignment with Biopython 1.85. Read the [target record](../PP_4720-uniprot.txt) and [E. coli entry version 144](https://rest.uniprot.org/unisave/P0AGK4?format=txt&versions=144) with `SeqIO.read(path, "swiss")`. Apply `Align.PairwiseAligner(scoring="blastp").align(target.seq, donor.seq)[0]` and inspect `.counts()`.

## Mapping provenance

[UniRule UR000413743](https://rest.uniprot.org/unirule/UR000413743) uses the PS51295 CRM domain signature in bacteria, archaea and eukaryotes. Its GO output is `{"database":"GO","id":"GO:0003723","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}`. The InterPro mappings for IPR001890 and IPR017924 also end at RNA binding.

## Native expression

“P. putida was grown in glucose-containing M9 minimal medium in three biological replicates, and paired RNA-Seq and Ribo-Seq were performed.” [PMID:40413180] The authors' [count table](https://github.com/jdtibochab/pputidame/blob/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv) identifies PP_4720 as PP_RS24620 (yhbY). The [original row](RS-counts.csv) records 12270, 11816 and 6337 footprints. These counts establish translation of the locus under the sampled condition.
