# EFCAB12 EF-hand comparison

PANTHER 19.0, family PTHR47225, root PTN008715201. All 22 leaves belong to SF1. Run `uv run python interpro/panther/PTHR47225/compare_ef_hand.py` from the repository root. The script checks the first 231 ungapped human alignment residues against the canonical sequence before selecting columns. The residue column is aligned to human Glu212. ANOCA starts with sixteen gaps and DANRE has a three-residue gap at the beginning of the EF-hand window. Local correspondence is especially uncertain for ANOCA.

The alignment represents all 36 residues of the human EF-hand profile at positions 196–231. Twelve of the 22 SF1 sequences carry glutamate in the column corresponding to human Glu212. The others carry Lys (6), Ala (1), Gly (1), Arg (1) or Gln (1).

The EFCAB12_C alignment covers 73–94 of 94 represented human positions in all 22 leaves. Exact identities to human range from 9 to 94 with gaps counted in the denominator. The human [PF28620 match](https://www.ebi.ac.uk/interpro/api/entry/pfam/PF28620/protein/uniprot/Q6NXP0/) spans 350–444. The release alignment retains 350–443 and omits 444. The script maps the retained block by matching its sequence and downstream flank. Coverage counts occupied positions, and identity counts exact residue matches. These counts do not constitute profile hits in the other species.

Species | Accession | Leaf | Human EF-hand profile columns | Residue at human E212 | EFCAB12_C coverage / 94 | Identical / 94
--- | --- | --- | --- | --- | ---: | ---:
HUMAN | Q6NXP0 | PTN002507283 | SRKIKILEIFHKVGQGENQRITREEFIAAVKAVGVP | E | 94 | 94
PANTR | A0A2I3TA51 | PTN001495855 | SRKIKILEIFHKVGQGENQRITREEFIAAVKAVGVP | E | 94 | 92
GORGO | G3RPK2 | PTN002932912 | SRKIKILEIFHKVGQGENQRITREEFIAAIKAVGVP | E | 94 | 92
MACMU | F7EXK6 | PTN001495856 | SRKIKILEIFHKVGQGENQRITREEFITAVKAVGVP | E | 94 | 90
MOUSE | V9GXH0 | PTN001889888 | SRKIKILEIFSKGERGENQRISREEFLMALKAVGVP | E | 94 | 65
RAT | F1M1Q8 | PTN001495857 | SRKIKIQEVFSKADRGENHRISREEFLMAVKAIGVP | E | 94 | 64
BOVIN | E1BCB9 | PTN001495860 | CRKIKILELFHKVDQGKH-QISREEFIVALKAIGVP | K | 94 | 67
PIG | F1SPK5 | PTN001495861 | SQKIKILEIFNKVDRGENQRISREEFIMALKAVGAP | E | 94 | 75
FELCA | M3VU23 | PTN001889886 | SRKIKILEIFSKVDGGEHQKISREEFIVALKAVGVP | E | 94 | 78
CANLF | A0A8I3PXS3 | PTN001517709 | SRKIKILELFSKGDRSESQRISREEFIVALKAVGVP | E | 94 | 72
MONDO | F7AGC0 | PTN001495863 | KHKVKVFELFAKGDW-EHQKISREEFVDGMKKVNAP | E | 94 | 52
ORNAN | K7EEW7 | PTN002932914 | KHNTTLAEVFTKGG-GARWKISRREFITELKEIHAP | A | 94 | 42
CHICK | A0A8V1ADU3 | PTN008229220 | RRKTTLVNVFKKAGM-EGRNIKKADFIKIIKQTNVP | E | 93 | 44
ANOCA | H9GQ68 | PTN009208461 | ----------------EPKEVKMEPALEAVKSIEVS | E | 94 | 43
XENLA | A0A1L8GPP6 | PTN009208463 | KHHLRLVDLYNQTDKGKMKKISSSDLKAVRKEAAIP | K | 94 | 38
XENTR | A0A6I8T0H5 | PTN008473165 | KHHLRLVDLYNQTDKGKMKKISSNDLKAVRKEAPIP | K | 94 | 41
DANRE | A0A8M3ATK4 | PTN009208465 | ---MREACSFSKLDWNGTGRLKRADLSTLFKKKGFL | G | 83 | 21
LEPOC | W5NAX7 | PTN002932915 | AHRLRLTELFLRLDRRRTGRVSRGDFRTVFEQEGIP | R | 94 | 31
BRAFL | A0A9J7LE46 | PTN009208467 | RNHLRISDVFRRFDKKQNMVITVEEFRTGMKESNII | Q | 81 | 9
BRAFL | A0A9J7L8F2 | PTN009208468 | EHKLRLLDFFMRFDKNKQWLVSREDFKKVIKLTGVP | K | 92 | 32
STRPU | A0A7M7G489 | PTN001127888 | SKKQRLIDLFSQADKDKSWAITRDEFRKCIKEAKIP | K | 91 | 30
TRIAD | B3RIN1 | PTN001127678 | RTKLRPLELFASVDKDKNWQISADEMRNVVRKYKFP | K | 73 | 15
