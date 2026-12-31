# CATSPERQ reference sequence comparison

The human and mouse sequences align across both human transmembrane intervals. Only two of the first 67 human residues pair with the deposited 171-residue mouse sequence. This comparison uses the deposited sequences and does not infer translation start codons. The 18 release 19.0 reference sequences all belong to SF1. The two opossum copies differ in C-terminal coverage, and the Ciona sequence has limited coverage of the second human transmembrane interval.

Run `uv run python genes/human/CATSPERQ/CATSPERQ-bioinformatics/compare_segments.py`. Global alignments use BLOSUM62 with gap-open −11 and extension −1. Columns show paired positions/identical residues for human UniProtKB:Q2WGJ8 topological intervals. These counts do not test membrane insertion or function.

```text
Human–mouse common ancestor: SPECIATION, Euarchontoglires
accession	species	subfamily	length	TOPO_DOM:1-67	TRANSMEM:68-82	TOPO_DOM:83-93	TRANSMEM:94-105	TOPO_DOM:106-235
Q2WGJ8	HUMAN	PTHR35442:SF1	235	67/67	15/15	11/11	12/12	130/130
H2RDQ9	PANTR	PTHR35442:SF1	235	67/65	15/14	11/11	12/12	130/128
G3RJ82	GORGO	PTHR35442:SF1	235	67/65	15/15	11/11	12/12	130/126
F7E5M3	MACMU	PTHR35442:SF1	234	67/60	15/10	11/10	12/12	129/121
A0A2R8VHF7	MOUSE	PTHR35442:SF1	171	2/2	15/8	11/6	12/7	128/97
F1N6X3	BOVIN	PTHR35442:SF1	238	67/53	15/6	11/8	12/11	128/100
F1RSN4	PIG	PTHR35442:SF1	237	67/49	15/4	11/8	12/9	130/99
F6Y5L7	HORSE	PTHR35442:SF1	291	67/51	15/5	11/7	12/11	129/100
A0A337RWC6	FELCA	PTHR35442:SF1	244	67/55	12/5	11/7	12/9	127/99
A0A8I3NG85	CANLF	PTHR35442:SF1	241	67/54	15/5	11/7	12/8	130/101
K7E4S3	MONDO	PTHR35442:SF1	188	67/35	15/4	11/5	12/8	71/39
K7E566	MONDO	PTHR35442:SF1	337	67/40	15/4	11/5	12/8	127/85
A0A6I8N3Y8	ORNAN	PTHR35442:SF1	230	65/36	15/4	9/3	12/8	128/78
W5MPR9	LEPOC	PTHR35442:SF1	219	63/25	15/4	11/3	12/4	117/52
F6TT24	CIOIN	PTHR35442:SF1	184	38/9	11/4	0/0	1/1	126/42
A0A9J7LW73	BRAFL	PTHR35442:SF1	225	55/15	15/3	11/1	12/1	120/41
A0A7M7P5R6	STRPU	PTHR35442:SF1	203	57/17	15/3	11/2	12/0	107/35
A7SRF4	NEMVE	PTHR35442:SF1	192	54/15	15/7	7/2	12/3	100/27
```
