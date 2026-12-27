# PTHR35349 sequence comparison

The last 38 residues contain 19–30 serines or threonines in SF7, 11–16 in SF5, 1–7 in SF4 and 3–4 in SF8. The SF4 bovine CUPIN1 A0A3Q1LZI5 and SF8 frog A0A1L8I2R1 each carry two Pfam Cupin_1 matches in addition to CLLAC. Spotted gar W5M6T7 carries two Cupin_1 matches. Mouse SF5 Q9D7M5 carries CLLAC and a predicted transmembrane segment at 57–78.

The human reference for the alignment is the 210-residue release sequence. The current 184-residue Q8N1N2 retains its entire C terminus. Use PANTHER release 19.0, family PTHR35349. The duplication PTN002176059 has three descendant branches: eight SF7 leaves under PTN005075680, six SF5 leaves under PTN002176073, and two SF4 leaves. For each tree leaf retrieve its subfamily and full sequence by accession. Count S and T in the last 38 residues, the region tested in the human construct (PMID:35022995). In the family alignment, count columns containing letters in both this leaf and human Q8N1N2, then count equal pairs among them. A tail composition is a comparison, not a localization measurement.

```text
Subfamily | Species | Accession | Length | Identical | Paired | S+T in last 38
SF7 | HUMAN | Q8N1N2 | 210 | 148 | 148 | 20
SF7 | PANTR | A0A2I3TL62 | 210 | 143 | 148 | 19
SF7 | GORGO | G3R5H4 | 210 | 145 | 148 | 20
SF7 | MACMU | A0A5F8AD86 | 363 | 68 | 145 | 26
SF7 | MACMU | G7NKR2 | 210 | 138 | 148 | 21
SF7 | RAT | A0A8I6AJT4 | 303 | 69 | 126 | 30
SF7 | PIG | A0A8W4FMD6 | 189 | 79 | 139 | 24
SF7 | HORSE | A0A3Q2HLU9 | 277 | 82 | 124 | 25
SF5 | MOUSE | Q9D7M5 | 161 | 40 | 131 | 14
SF5 | RAT | D3ZFD3 | 157 | 39 | 118 | 16
SF5 | BOVIN | E1BB83 | 161 | 32 | 121 | 13
SF5 | HORSE | A0A3Q2I2H0 | 160 | 33 | 121 | 11
SF5 | FELCA | A0A5F5Y6R7 | 151 | 33 | 128 | 16
SF5 | CANLF | A0A8I3MNI2 | 158 | 33 | 120 | 13
SF4 | BOVIN | A0A3Q1LZI5 | 440 | 23 | 88 | 2
SF4 | PIG | A0A287AFS7 | 472 | 25 | 106 | 2
SF4 | MONDO | A0A5F8GLZ8 | 417 | 24 | 110 | 7
SF4 | ORNAN | A0A6I8NJP6 | 473 | 24 | 99 | 1
SF4 | CHICK | A0A8V0Y803 | 462 | 19 | 103 | 3
SF4 | CHICK | A0A8V0YLV2 | 499 | 19 | 104 | 4
SF4 | ANOCA | A0A803TL29 | 476 | 22 | 106 | 1
SF8 | XENLA | A0A1L8I2R1 | 471 | 28 | 101 | 4
SF8 | XENTR | A0A6I8Q1F8 | 471 | 28 | 114 | 3
SF4 | XENLA | A0A8J1LE66 | 484 | 24 | 91 | 3
SF4 | XENLA | A0A8J0QHD8 | 475 | 28 | 107 | 3
SF4 | XENTR | A0A6I8Q6G2 | 473 | 26 | 119 | 3
SF4 | LEPOC | W5M6T7 | 430 | 14 | 79 | 3
```

UniProtKB feature and domain records used to interpret the alignment:

[A0A3Q1LZI5](https://rest.uniprot.org/uniprotkb/A0A3Q1LZI5.txt)

```text
DR   Pfam; PF15675; CLLAC; 1.
DR   Pfam; PF00190; Cupin_1; 2.
FT   TRANSMEM        35..61
FT   DOMAIN          132..275
FT   DOMAIN          317..452
```

[A0A1L8I2R1](https://rest.uniprot.org/uniprotkb/A0A1L8I2R1.txt)

```text
DR   Pfam; PF15675; CLLAC; 1.
DR   Pfam; PF00190; Cupin_1; 2.
FT   DOMAIN          95..261
FT   DOMAIN          325..457
```

[W5M6T7](https://rest.uniprot.org/uniprotkb/W5M6T7.txt)

```text
DR   Pfam; PF00190; Cupin_1; 2.
FT   DOMAIN          86..240
FT   DOMAIN          285..416
```

[Q9D7M5](https://rest.uniprot.org/uniprotkb/Q9D7M5.txt)

```text
DR   Pfam; PF15675; CLLAC; 1.
FT   TRANSMEM        57..78
FT   DOMAIN          51..78
```
