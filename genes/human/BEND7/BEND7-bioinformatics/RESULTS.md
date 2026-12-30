# BEND7 BEN domain in the PANTHER 19.0 reference tree

All 21 reference leaves align at 105 or 106 of the 106 human BEN positions, with 92 to 106 identical amino acids. The 21 leaves represent 20 species in SF1, including two Xenopus laevis entries. Alignment coverage tests domain retention. It cannot demonstrate DNA binding or participation in a blood-cell process.

Run `uv run python genes/human/BEND7/BEND7-bioinformatics/ben_domain.py` with the PANTHER 19.0 release database to reproduce the table. The query is residues 287–392 of the canonical human Q8N7W2 sequence. The local alignment uses BLOSUM62, gap-open −11 and gap-extension −1.

```text
PANTHER 19.0 PTHR35068 Euteleostomi
accession	species	subfamily	human BEN residues paired (of 106)	identical pairs
G1K8X0	ANOCA	PTHR35068:SF1	106	103
F1MFZ0	BOVIN	PTHR35068:SF1	106	106
A0A8I3NQQ2	CANLF	PTHR35068:SF1	106	106
E1C1C9	CHICK	PTHR35068:SF1	106	104
A0A8M6Z224	DANRE	PTHR35068:SF1	105	96
M3W266	FELCA	PTHR35068:SF1	106	106
G3R086	GORGO	PTHR35068:SF1	106	105
A0A9L0SLJ3	HORSE	PTHR35068:SF1	106	106
Q8N7W2	HUMAN	PTHR35068:SF1	106	106
W5NJ80	LEPOC	PTHR35068:SF1	105	97
H9H2T1	MACMU	PTHR35068:SF1	106	105
F6Y1G6	MONDO	PTHR35068:SF1	106	106
Q8BSV3	MOUSE	PTHR35068:SF1	106	104
A0A6I8P954	ORNAN	PTHR35068:SF1	106	106
H2M369	ORYLA	PTHR35068:SF1	105	92
H2Q1M7	PANTR	PTHR35068:SF1	106	106
A0A286ZUA0	PIG	PTHR35068:SF1	106	106
F1M8D4	RAT	PTHR35068:SF1	106	105
A0A1L8GTS9	XENLA	PTHR35068:SF1	106	97
A0A8J1MM51	XENLA	PTHR35068:SF1	106	98
A0A8J0QMN2	XENTR	PTHR35068:SF1	106	98
```
