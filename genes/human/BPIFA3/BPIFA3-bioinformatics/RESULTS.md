# Mature BPIFA3 across PTHR47736

Mouse Bpifa3 shares 137 identities across 206 paired positions of the 233-residue mature human chain. The PANTHER 19.0 reference tree contains 12 proteins from 11 placental mammal species, all in SF1. Eleven sequences pair at least 206 positions. The shorter horse entry covers 105, which could reflect an incomplete protein model. Coverage cannot identify a bound lipid or the tissue that secretes the protein.

Run `uv run python genes/human/BPIFA3/BPIFA3-bioinformatics/compare_chain.py` with the PANTHER 19.0 release. The query is the mature CHAIN feature (22–254) in the canonical human record. Local alignments use BLOSUM62, gap open −11 and extension −1. The paired-position count excludes all gaps.

```text
PANTHER 19.0 PTHR47736 Eutheria
accession	species	subfamily	human mature-chain positions paired (of 233)	identical pairs
Q32KP5	BOVIN	PTHR47736:SF1	214	144
A0A8I3PSX2	CANLF	PTHR47736:SF1	214	145
M3XDZ6	FELCA	PTHR47736:SF1	211	147
G3S2A3	GORGO	PTHR47736:SF1	233	224
A0A3Q2HZ59	HORSE	PTHR47736:SF1	105	68
A0A3Q2HWX3	HORSE	PTHR47736:SF1	219	144
Q9BQP9	HUMAN	PTHR47736:SF1	233	233
F7EW58	MACMU	PTHR47736:SF1	232	213
Q9D9J8	MOUSE	PTHR47736:SF1	206	137
H2QK66	PANTR	PTHR47736:SF1	229	222
I3LVM4	PIG	PTHR47736:SF1	217	141
D3ZJA2	RAT	PTHR47736:SF1	212	144
```
