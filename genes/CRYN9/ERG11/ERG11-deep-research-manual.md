# Identity and biochemical evidence for H99 Erg11

The H99 reference proteome (UP000010091) maps CNAG_00040 to the 547-residue
protein J9VHT4. A symbol-only search for ERG11 also retrieves Q6U7R0, a
41-residue fragment. The full-length reference-proteome entry is the subject
of this review.

Warrilow et al. identify Q09GQ2 as their C. neoformans var. grubii CYP51
sequence in Materials and Methods. The study measured turnover of three
14-methylated sterols by purified cryptococcal CYP51 enzymes and observed
inhibition of the demethylase reaction by azoles. Its substrate data support
the enzyme class. They do not establish which substrate predominates in H99.
[Warrilow et al., 2016](https://pmc.ncbi.nlm.nih.gov/articles/PMC4958158/)

**Sequence check.** J9VHT4 and Q09GQ2 are identical at 546 of 547 positions
in an end-to-end comparison. Both canonical UniProt sequences had length 547.
The sole difference is at one-based position 99, isoleucine in H99 J9VHT4
and valine in Q09GQ2. This comparison uses the canonical proteins. Warrilow
et al. modified the termini of the recombinant enzyme used in their assay.
[J9VHT4 sequence](https://rest.uniprot.org/uniprotkb/J9VHT4.fasta) · [Q09GQ2 sequence](https://rest.uniprot.org/uniprotkb/Q09GQ2.fasta)

To repeat the check, run
`python3 genes/CRYN9/ERG11/ERG11-bioinformatics/compare_sequences.py` from
the repository root. This reads both canonical UniProt records and reports
the lengths, digests, identity count and each differing position.

The count is the number of equal characters at corresponding positions in
the two unmodified amino-acid strings. SHA-256 of the uppercase sequence
without FASTA header, whitespace or terminal newline:

| Accession | SHA-256 |
| --- | --- |
| J9VHT4 | b6829905283b441dbc7e8b20e1f2365d86933d29e27ca572778575d3ca501f05 |
| Q09GQ2 | 89f5ebd7c032401a242c5d9afda880bbddc96a926596256f4668cdee681f29f6 |

The independent H99 lipid analysis by Singh et al. measured sterols and
places Erg11 in the sterol pathway in Figure 5. That pathway reconstruction
provides organism-specific context for the sequence-based enzyme assignment.
[Singh et al., 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5625125/)
