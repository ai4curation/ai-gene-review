# Coverage of the ENOPH1 magnesium-binding sites in the SF2 predictions

Neither SF2 prediction aligns to human Asp16 or Glu18. Human Asp212 aligns to Asp141 in the chimpanzee prediction and Asp118 in the gorilla prediction. Thus both models cover one of the three ligands annotated for the canonical human protein. The missing N-terminal coverage could reflect an incomplete gene model or a genuine truncation. The alignments alone cannot distinguish those explanations or establish catalytic activity in either predicted protein.

| Predicted protein | Length | Human residues aligned to query residues (inclusive) | Human Asp212 maps to |
| --- | ---: | --- | --- |
| Chimpanzee A0A2I3TXI3 | 178 | 80–113, 120–230, 243–261 | Asp141 |
| Gorilla A0A2I2ZMC5 | 160 | 89–113, 120–234, 242–261 | Asp118 |

## Reproduction

The reference is canonical Q9UHY7 in the adjacent UniProt flat file (261 residues, sequence version 1). Its binding features identify residues 16, 18 and 212 as magnesium ligands. The two UniProt FASTA records in `sf2.fasta` are predicted proteins, each at sequence version 1. [Human structure](https://doi.org/10.1016/j.jmb.2005.01.072) · [Chimpanzee sequence](https://rest.uniprot.org/uniprotkb/A0A2I3TXI3.fasta) · [Gorilla sequence](https://rest.uniprot.org/uniprotkb/A0A2I2ZMC5.fasta)

Run `just align` from this directory using the repository's locked environment (Biopython 1.85). The script uses the first optimal local BLOSUM62 alignment with gap-open score −11 and gap-extension score −1. It reports all ungapped reference blocks and the one-based query residue corresponding to each requested reference site.

- [x] The script accepts reference and query files and site positions as arguments and writes a table to standard output.
- [x] A budding-yeast Utr4 self-alignment returned positions Met1 and Leu227 across the full 227-residue reference.
- [x] The two SF2 alignments completed and their output is included in `alignment.tsv`.
