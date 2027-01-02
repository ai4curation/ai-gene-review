# PTHR21680 ribosomal contact alignment

From the repository root run `python genes/human/CCDC124/CCDC124-bioinformatics/alignment.py`. PANTHER release 19.0. The human EDAYWK anchor was verified against residues 35–40 of the canonical sequence. The output counts the aligned tryptophan in each subfamily. A gap means that the release alignment does not cover that position in the member.

```text
PTHR21680:SF0 111 {'-': 4, 'W': 107}
HUMAN|HGNC=25171|UniProtKB=Q96CT7 EDAYWKDD PTN002502694
SCHPO|PomBase=SPBC29A10.12|UniProtKB=O94389 EDEKWSK- PTN000495250
ARATH|TAIR=locus=2032845|UniProtKB=Q8VYC9 EEQYWREA PTN000495260
PTHR21680:SF2 2 {'W': 2}
SETIT|EnsemblGenome=SETIT_039942mg|UniProtKB=K4AM07 EEAYWQAA PTN008371403
ORYSJ|EnsemblGenome=Os03g0131800|UniProtKB=Q10S74 EEAYWQAA PTN002502696
Gap: NEMVE|EnsemblGenome=NEMVEDRAFT_v1g201358|UniProtKB=A7RS85
Gap: NEUCR|EnsemblGenome=NCU07666|UniProtKB=V5INC8
Gap: SETIT|EnsemblGenome=SETIT_012714mg|UniProtKB=K3YEP8
Gap: BRANA|Gene_ORFName=DARMORV10_C06P36040.1|UniProtKB=A0A078GDQ3
PTHR21680:SF0 MRCA PTN000495204: 111 members, 113 descendant leaves.
PTHR21680:SF2 MRCA PTN004554291: 2 members, 2 descendant leaves.
```
