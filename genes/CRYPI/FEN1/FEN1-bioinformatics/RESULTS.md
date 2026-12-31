# FEN1 ligand-contact site comparison

All seven magnesium-coordinating positions annotated on human FEN1 have identical acidic residues in the aligned C. parvum sequence. Human D34, D86 and D181 align to parasite D34, D88 and D183. Human DNA-contact residues R47 and R70 align to parasite R47 and R72. All five human DNA-contact positions in the flat file retain their amino acid in the parasite sequence. These observations support transfer of substrate-binding and nuclease chemistry. The alignment provides no evidence of subcellular location.

## Method and checks

The two inputs are the repository UniProt flat files for P39748 and A3FPN7. Biopython 1.85 aligned their displayed sequences globally using BLOSUM62, a gap-opening score of −10 and a gap-extension score of −0.5. The script maps each single-position BINDING feature from the human sequence through the first optimal alignment. The output lists both accessions and one-based positions. Duplicated positions correspond to distinct ligand labels in the reference. The inference about magnesium depends on the human ligand annotations and sequence conservation. Metal occupancy in the parasite protein has not been measured.

- The script takes both input records as arguments and writes tab-separated results to standard output.
- A human-to-human control returned every reference position unchanged.
- The comparison completed for all 12 human ligand annotations. The generated output is in [sites.tsv](sites.tsv).
- Run `just map` in this directory to reproduce the table from the repository records. The recipe uses the repository environment, which declares Biopython ≥1.85. [Human FEN1](../../../human/FEN1/FEN1-uniprot.txt) · [C. parvum FEN1](../FEN1-uniprot.txt) · [Human catalytic-site study](https://pubmed.ncbi.nlm.nih.gov/8621570/) · [Human DNA-contact study](https://pubmed.ncbi.nlm.nih.gov/11986308/)
