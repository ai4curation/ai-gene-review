# BEND4 BEN segment in the reference tree

The PANTHER 19.0 reference tree contains 21 leaves in SF1 and has an Euteleostomi root. Seventeen sequences align across all 109 positions of the human BEN segment. Four align across only 50 to 73 positions.

Run `uv run python genes/human/BEND4/BEND4-bioinformatics/ben_domain.py` with the retained PANTHER 19.0 release database. The script locally aligns the canonical Swiss-Prot BEN feature (390–498) to each reference-leaf protein with BLOSUM62. Coverage counts paired positions. Partial coverage can reflect isoform choice or an incomplete protein model. It does not establish an evolutionary loss.

Percent identity uses only paired positions. The script checks that the human self-alignment has 109 paired and identical residues.

```text
PANTHER 19.0 PTHR35082 Euteleostomi
accession	species	subfamily	human BEN residues paired (of 109)	identical pairs	identity of paired positions (%)
G1KLW2	ANOCA	PTHR35082:SF1	109	108	99.1
E1BIW2	BOVIN	PTHR35082:SF1	109	109	100.0
A0A8I3NTW8	CANLF	PTHR35082:SF1	109	109	100.0
A0A8V0YYU8	CHICK	PTHR35082:SF1	109	109	100.0
A0A2R8QJE3	DANRE	PTHR35082:SF1	109	101	92.7
A0A5F5XU22	FELCA	PTHR35082:SF1	73	73	100.0
G3QJW9	GORGO	PTHR35082:SF1	109	109	100.0
F6TYX2	HORSE	PTHR35082:SF1	50	50	100.0
Q6ZU67	HUMAN	PTHR35082:SF1	109	109	100.0
W5N3Z6	LEPOC	PTHR35082:SF1	109	105	96.3
F7AHD9	MACMU	PTHR35082:SF1	109	109	100.0
F7A1N7	MONDO	PTHR35082:SF1	109	109	100.0
P86174	MOUSE	PTHR35082:SF1	109	109	100.0
A0A6I8P1B9	ORNAN	PTHR35082:SF1	109	108	99.1
A0A3B3HL54	ORYLA	PTHR35082:SF1	109	98	89.9
H2RD72	PANTR	PTHR35082:SF1	50	50	100.0
F1S3T7	PIG	PTHR35082:SF1	54	50	92.6
A0A0G2K5Z6	RAT	PTHR35082:SF1	109	108	99.1
A0A1L8HL61	XENLA	PTHR35082:SF1	109	108	99.1
A0A1L8HTT8	XENLA	PTHR35082:SF1	109	106	97.2
A0A8J0QIU5	XENTR	PTHR35082:SF1	109	108	99.1
```
