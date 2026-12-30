# ACP receptor sequence comparisons

Q7PXR3 matches the 426-residue AAT36323.1 translation of the variant A clone over its entire length. D5FFV1 and ABX52399.1 also have identical sequences. They share the first 395 residues with variant A.

The 604-residue reference product A0A453YZV1 and Q7PXR3 have identical first 394 residues, including the seven predicted transmembrane helices of Q7PXR3. After that shared sequence the reference product has 210 residues and variant A has 32. The 178-residue length difference is therefore on the C-terminal side. Both records start at the same amino acid in their shared sequence. This comparison alone cannot identify the origin of the different C-terminal sequences.

| Sequence | Length | Identical N-terminal residues with Q7PXR3 | SHA-256 |
| --- | ---: | ---: | --- |
| Q7PXR3 | 426 | 426 | `b9e1bf502c2ccffc57c1a3735f849a4a3f592697b5a56ff9ffe8e0ead6c4cdf2` |
| AAT36323.1 | 426 | 426 | `b9e1bf502c2ccffc57c1a3735f849a4a3f592697b5a56ff9ffe8e0ead6c4cdf2` |
| D5FFV1 | 474 | 395 | `5854c00a3f62be83c2ea67388deacb16e85fd8e5f4205e50146e4b609498aa94` |
| ABX52399.1 | 474 | 395 | `5854c00a3f62be83c2ea67388deacb16e85fd8e5f4205e50146e4b609498aa94` |
| A0A453YZV1 | 604 | 394 | `5f19b81e9a806b0f76123e60dce2d374015c2b9b797a8065106a8a662b1b0631` |

Run `just compare` in this directory with Python 3. The recipe retrieves five FASTA records from UniProt and NCBI. The script removes whitespace, uppercases the sequence, hashes it without a trailing newline, and counts consecutive identical residues from the N-terminus. The table records the results on 2026-12-18. The UniProtKB feature coordinates for Q7PXR3 place the final predicted helix at 347–368. [Q7PXR3 protein record](https://www.uniprot.org/uniprotkb/Q7PXR3/entry) · [A0A453YZV1 reference product](https://www.uniprot.org/uniprotkb/A0A453YZV1/entry)
