# GGA appendage-binding motif in PTHR35072

The PANTHER 19.0 alignment window spans the human peptide in PDB 1OM9. A dash is a gap in the match-state alignment. The last column searches the full release sequence.

| Leaf | Protein | Aligned peptide | First FGGF in full sequence (1-based) |
|---|---|---|---:|
| HUMAN | Q7Z6B0 | DDDDFGGFEAAETFD | 6 |
| PANTR | H2R7A5 | DDDDFGGFEAAETFD | 6 |
| GORGO | G3QCW8 | DDDDFGGFEAAETFD | 6 |
| MACMU | F6XRS4 | DDDDFGGFEAAETFD | 6 |
| MOUSE | Q9D8L5 | DDDDFGGFEAAETFD | 6 |
| RAT | Q6AY97 | DDDDFGGFEAAETFD | 6 |
| BOVIN | F1MW55 | DDDDFGGFEAAEIFD | 6 |
| PIG | A0A5G2QGH7 | DDDDFGGFEAAEIFD | 6 |
| HORSE | A0A3Q2H912 | ---SWNSHQAAEIFD | absent |
| FELCA | A0A2I2V1J2 | DDDDFGGFEAAEIFD | 6 |
| CANLF | A0A8I3PQ89 | DDDDFGGFEAAEIFD | 6 |
| MONDO | A0A5F8GJ89 | -----SWEQAAETFD | absent |
| ORNAN | A0A6I8PNM6 | DDDEFGGFEAAETFD | 6 |
| CHICK | A0A8V0ZMP6 | DDDDFGGFEAAESYE | 6 |
| ANOCA | A0A803U0B9 | --------------- | absent |
| LEPOC | W5NIC6 | DDDDFGGFEAAETFE | 6 |
| BRAFL | A0A9J7L1I1 | DWDDFGGFEAAEPIQ | 25 |
| STRPU | A0A7M7G3T6 | DWDDFGGFEGAELSQ | 41 |
| NEMVE | A7S599 | DWADFGGFESA--VP | 28 |

## Protein starts and alternative models

Lengths and N-termini below come from the full PANTHER release proteins. Coordinates are 1-based. The first six occupied residues of each model match a unique contiguous stretch in its full sequence. The alignment omits Met1 even in human and mouse, so it cannot establish whether the initiators are homologous.

| Leaf | Release protein | Length | First 16 residues | First occupied column | Start of aligned six-residue block in protein | Met1 column |
|---|---|---:|---|---:|---:|---|
| HUMAN | Q7Z6B0 | 441 | MDDDDFGGFEAAETFD | 6 | 2 | omitted |
| MOUSE | Q9D8L5 | 442 | MDDDDFGGFEAAETFD | 6 | 2 | omitted |
| HORSE | A0A3Q2H912 | 443 | MPELKSWNSHQAAEIF | 9 | 6 | omitted |
| MONDO | A0A5F8GJ89 | 475 | MRRRGEGTGVSGPGDG | 11 | 24 | omitted |
| ANOCA | A0A803U0B9 | 462 | MAKMHDKWALVIKSVS | 26 | 42 | omitted |

The three release proteins are as long as, or longer than, human and mouse p56. Each begins with an alternative sequence before its first aligned block. Their leading alignment gaps do not establish an N-terminal truncation.

| Species | Alternative RefSeq protein | Length | First 16 residues | First FGGF |
|---|---|---:|---|---:|
| HORSE | XP_005611060.2 | 442 | MDDDDFGGFEAAEIFD | 6 |
| MONDO | XP_007502909.1 | 460 | MDDDDFGGFEAAETFD | 6 |
| ANOCA | XP_003221420.2 | 451 | MDDDDFGGFEAAETFK | 6 |

The aligned FGGF motif occurs in 16 of 19 release leaves, including the sea anemone and both sampled nonvertebrate deuterostomes. Each of the other three species has a predicted CCDC91 RefSeq protein with the FGGF motif at residues 6–9. The release representatives therefore understate species-level conservation. Alternative transcripts and first-exon prediction differences remain possible. Protein expression and binding by the divergent forms have not been established.

Run `python compare_gga_motif.py` with access to the PANTHER 19.0 release and NCBI EFetch, or supply the three versioned protein records with `--refseq-fasta`.

[Horse RefSeq](https://www.ncbi.nlm.nih.gov/protein/XP_005611060.2) · [Opossum RefSeq](https://www.ncbi.nlm.nih.gov/protein/XP_007502909.1) · [Anole RefSeq](https://www.ncbi.nlm.nih.gov/protein/XP_003221420.2)
