# PECR active-site coordinate check

All 33 release-19 descendants of PTN001213257 have a contiguous, unambiguous five-residue segment at the human Tyr179 position. Eleven have Tyr, all within Eutheria. Pig has Cys179. A fixed alignment column describes sequence conservation. It cannot establish whether a substitution abolishes substrate turnover.

The script maps human native positions 179–183 through the release alignment. The zero-based column for Tyr179 is 178. For an independent check, a global pairwise alignment of current UniProt sequences to human Q9BY49 (sequence version 2) gives zebrafish Q567C7 Asp175, medaka A0A3B3HAD6 Asp224 and chicken A0A8V0ZIT7 Asp176. Each native sequence reads DNLTK. Rat Q9WVK3 reads YNLTK at 179 and guinea pig Q9JIF5 at 178. Das and colleagues measured recombinant human and guinea-pig enzymes. The rat sequence corroborates the motif. No verified inactive homolog establishes a negative activity control. [Primary biochemical study](https://pubmed.ncbi.nlm.nih.gov/10811639/)

A separate query of current UniProt records checked the nine noncanonical terminal tripeptides. B8BZU4 (DGG) is marked Fragment. H3G759, A0A5F5Q1Y0, A0A8V0ZIT7, A0A5F7ZBQ2, A0A7M7G9H7, A0A5F8GA62, A0A9J7LWE6 and Q5A1C0 carry no fragment flag. An unflagged predicted sequence still has an uncertain gene model. These records describe termini, independently of the internal Tyr-position analysis.

Run `uv run python genes/human/PECR/PECR-bioinformatics/check_tyr179.py` from a checkout with PANTHER 19.0 installed. Coordinates are one-based native positions in the release proteins.

```tsv
organism	accession	position	native_segment
HUMAN	Q9BY49	179	YNLTK
PANTR	H2R656	198	YNLTK
GORGO	G3RHX0	198	YNLTK
MACMU	A0A5F7ZBQ2	277	YNLTK
MOUSE	Q99MZ7	179	YNLTK
RAT	Q9WVK3	179	YNLTK
BOVIN	G3X6L7	181	YNLTK
PIG	A0A4X1UM42	179	CNLTK
HORSE	A0A5F5Q1Y0	202	YNLTK
FELCA	M3WWC2	179	YNLTK
CANLF	A0A8I3PNQ5	180	YNLTK
CANLF	A0A8I3N0C6	179	YNLTK
MONDO	A0A5F8GA62	175	ENMSK
ORNAN	A0A6I8N9M4	179	ANMTK
CHICK	A0A8V0ZIT7	176	DNLTK
ANOCA	A0A803TBR9	177	DNLTK
XENLA	Q6DDM3	175	DNLTK
ORYLA	A0A3B3HAD6	224	DNLTK
DANRE	Q567C7	175	DNLTK
LEPOC	W5MU56	178	DNLTK
CIOIN	F6WJS0	103	DNLTK
BRAFL	A0A9J7MIY3	181	DNLSK
BRAFL	A0A9J7KH09	180	DNLTK
BRAFL	A0A9J7LWE6	180	DNLTK
STRPU	A0A7M7G9H7	179	LNLTK
STRPU	A0A7M7PY65	179	ENLTK
IXOSC	B7P867	183	ENLTR
IXOSC	B7Q4R7	181	ENLTR
NEMVE	A7S1C8	177	HNLTM
CANAL	Q5A1C0	173	QSLTQ
PHANO	Q0UVU2	176	LGCVR
THAPS	B8BZU4	166	ENMSI
PHYRM	H3G759	162	ENLGK
```
