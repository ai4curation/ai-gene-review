# Mouse gamma-loop alignment and pore contacts

Run `uv run python genes/human/CATSPERG/CATSPERG-bioinformatics/check_gamma_interface.py 7EEB.cif.gz` using PANTHER 19.0 and the [deposited coordinates](https://files.rcsb.org/download/7EEB.cif.gz) (compressed SHA-256 `0d47e0859974879cf3eb7f2d4e228638378f3d0ad481b5025d382a4a7b60811d`). The four columns correspond to gamma2 residues 280–283 in the reference alignment. The distances are between modeled non-hydrogen polymer atoms in the published mouse monomer. The count is the number of gamma atoms within 4.5 Å of each pore chain. Neither count nor minimum distance estimates binding energy. Chain A is tagged CATSPER1. Chain C is CATSPER3.

```text
accession	species	length	mouse_280_to_283
Q6ZRH7	HUMAN	1159	D279,S280,C281,W282
H2QG81	PANTR	1159	D279,S280,C281,W282
G3RJU1	GORGO	1159	D279,S280,C281,W282
F7BYE6	MACMU	1159	D279,S280,C281,W282
C6KI89	MOUSE	1145	D280,S281,C282,W283
E9Q355	MOUSE	1151	D280,S281,C282,W283
A0A0G2K5S0	RAT	1197	D328,S329,C330,W331
F1RKJ0	PIG	1122	D279,S280,C281,W282
A0A3Q2H2M3	HORSE	1270	D394,S395,C396,W397
A0A8I3MWS1	CANLF	1152	D271,S272,C273,W274
F7AZF8	MONDO	1132	D260,S261,C262,W263
A0A5F8G5J3	MONDO	1135	D258,S259,C260,W261
F7FS67	ORNAN	1132	D279,S280,C281,W282
H9G633	ANOCA	959	D258,S259,C260,R261
R4GCL8	ANOCA	834	D168,S169,C170,W171
W5NAF3	LEPOC	996	E197,S198,C199,W200
A0A9J7L1Z6	BRAFL	1190	P278,S279,R280,Q281
A0A7M7PQ37	STRPU	903	G262,D263,gap,gap
A7RWV6	NEMVE	739	Q272,G273,F274,L275
gamma_chain	pore_chain	pore_entity	closest_A	gamma_atoms_within_4.5A
F	A	Enhanced green fluorescent protein,Cation channel sperm-associated protein 1	2.13	87
F	B	Cation channel sperm-associated protein 2	20.27	0
F	C	Cation channel sperm-associated protein 3	14.93	0
F	D	Cation channel sperm-associated protein 4	3.73	4
```
