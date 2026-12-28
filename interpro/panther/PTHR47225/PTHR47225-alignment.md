# EFCAB12 EF-hand comparison

PANTHER 19.0, family PTHR47225, root PTN008715201. All 22 leaves belong to SF1. Run `uv run python interpro/panther/PTHR47225/compare_ef_hand.py` from the repository root. The script checks the first 231 ungapped human alignment residues against the canonical sequence before selecting columns. The residue columns give position 4 followed by the six canonical coordinating positions. ANOCA starts with sixteen gaps and DANRE has a three-residue gap at the beginning of the EF-hand window. Local correspondence is especially uncertain for ANOCA.

The alignment represents all 36 residues of the human EF-hand profile at positions 196–231. Twelve of the 22 SF1 sequences carry glutamate in the column corresponding to human Glu212. The others carry Lys (6), Ala (1), Gly (1), Arg (1) or Gln (1).

The dog sequence DRSESQRISREEF matches PS00018 starting at window position 14. Its 12-residue loop aligns without insertions to human residues 209–220. Human Gly209, Gly211 and Glu220 occupy X, Y and −Z, respectively. Glu212 occupies loop position 4, outside the canonical coordinating positions. The sea urchin DKDKSWAITRDE and Trichoplax DKDKNWQISADE loops independently place an acidic residue before the hydrophobic post-loop residue at the same boundary. Across 22 leaves, the X column has 14 Asp, six Gly, one Glu and one gap. The −Z column has 15 Glu, six Asp and one Pro in the poorly aligned ANOCA sequence. All four sampled primates have X=Gly, as do platypus and chicken. Y varies (dog Ser and zebrafish Asn). The position-4 counts describe the alignment only.

The EFCAB12_C alignment covers 73–94 of 94 represented human positions in all 22 leaves. Exact identities to human range from 9 to 94 with gaps counted in the denominator. The human [PF28620 match](https://www.ebi.ac.uk/interpro/api/entry/pfam/PF28620/protein/uniprot/Q6NXP0/) spans 350–444. The release alignment retains 350–443 and omits 444. The script maps the retained block by matching its sequence and downstream flank. Coverage counts occupied positions, and identity counts exact residue matches. These counts do not constitute profile hits in the other species.

Human Asn213 (Z), the Arg215 backbone carbonyl (−Y), Thr217 (−X, water-mediated) and Glu220 (−Z) occupy canonical ligand positions. At Z, nine leaves carry Asn and two carry Ser. Other residues occur in the remaining 11 leaves. At −X, 19 of 22 leaves carry Ser or Thr. Only CHICK, ANOCA and DANRE carry Lys. Metal occupancy and selectivity require direct measurement.

Species | Accession | Leaf | Human EF-hand profile columns | At E212 (4) | X (G209) | Y (G211) | Z (N213) | −Y (R215) | −X (T217) | −Z (E220) | EFCAB12_C coverage / 94 | Identical / 94
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---: | ---:
HUMAN | Q6NXP0 | PTN002507283 | SRKIKILEIFHKVGQGENQRITREEFIAAVKAVGVP | E | G | G | N | R | T | E | 94 | 94
PANTR | A0A2I3TA51 | PTN001495855 | SRKIKILEIFHKVGQGENQRITREEFIAAVKAVGVP | E | G | G | N | R | T | E | 94 | 92
GORGO | G3RPK2 | PTN002932912 | SRKIKILEIFHKVGQGENQRITREEFIAAIKAVGVP | E | G | G | N | R | T | E | 94 | 92
MACMU | F7EXK6 | PTN001495856 | SRKIKILEIFHKVGQGENQRITREEFITAVKAVGVP | E | G | G | N | R | T | E | 94 | 90
MOUSE | V9GXH0 | PTN001889888 | SRKIKILEIFSKGERGENQRISREEFLMALKAVGVP | E | E | G | N | R | S | E | 94 | 65
RAT | F1M1Q8 | PTN001495857 | SRKIKIQEVFSKADRGENHRISREEFLMAVKAIGVP | E | D | G | N | R | S | E | 94 | 64
BOVIN | E1BCB9 | PTN001495860 | CRKIKILELFHKVDQGKH-QISREEFIVALKAIGVP | K | D | G | H | Q | S | E | 94 | 67
PIG | F1SPK5 | PTN001495861 | SQKIKILEIFNKVDRGENQRISREEFIMALKAVGAP | E | D | G | N | R | S | E | 94 | 75
FELCA | M3VU23 | PTN001889886 | SRKIKILEIFSKVDGGEHQKISREEFIVALKAVGVP | E | D | G | H | K | S | E | 94 | 78
CANLF | A0A8I3PXS3 | PTN001517709 | SRKIKILELFSKGDRSESQRISREEFIVALKAVGVP | E | D | S | S | R | S | E | 94 | 72
MONDO | F7AGC0 | PTN001495863 | KHKVKVFELFAKGDW-EHQKISREEFVDGMKKVNAP | E | D | - | H | K | S | E | 94 | 52
ORNAN | K7EEW7 | PTN002932914 | KHNTTLAEVFTKGG-GARWKISRREFITELKEIHAP | A | G | G | R | K | S | E | 94 | 42
CHICK | A0A8V1ADU3 | PTN008229220 | RRKTTLVNVFKKAGM-EGRNIKKADFIKIIKQTNVP | E | G | - | G | N | K | D | 93 | 44
ANOCA | H9GQ68 | PTN009208461 | ----------------EPKEVKMEPALEAVKSIEVS | E | - | - | P | E | K | P | 94 | 43
XENLA | A0A1L8GPP6 | PTN009208463 | KHHLRLVDLYNQTDKGKMKKISSSDLKAVRKEAAIP | K | D | G | M | K | S | D | 94 | 38
XENTR | A0A6I8T0H5 | PTN008473165 | KHHLRLVDLYNQTDKGKMKKISSNDLKAVRKEAPIP | K | D | G | M | K | S | D | 94 | 41
DANRE | A0A8M3ATK4 | PTN009208465 | ---MREACSFSKLDWNGTGRLKRADLSTLFKKKGFL | G | D | N | T | R | K | D | 83 | 21
LEPOC | W5NAX7 | PTN002932915 | AHRLRLTELFLRLDRRRTGRVSRGDFRTVFEQEGIP | R | D | R | T | R | S | D | 94 | 31
BRAFL | A0A9J7LE46 | PTN009208467 | RNHLRISDVFRRFDKKQNMVITVEEFRTGMKESNII | Q | D | K | N | V | T | E | 81 | 9
BRAFL | A0A9J7L8F2 | PTN009208468 | EHKLRLLDFFMRFDKNKQWLVSREDFKKVIKLTGVP | K | D | N | Q | L | S | D | 92 | 32
STRPU | A0A7M7G489 | PTN001127888 | SKKQRLIDLFSQADKDKSWAITRDEFRKCIKEAKIP | K | D | D | S | A | T | E | 91 | 30
TRIAD | B3RIN1 | PTN001127678 | RTKLRPLELFASVDKDKNWQISADEMRNVVRKYKFP | K | D | D | N | Q | S | E | 73 | 15
