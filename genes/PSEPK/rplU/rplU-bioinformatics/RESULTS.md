# PAO1 bL21 contacts and their conservation in KT2440

KT2440 Q88Q10 and PAO1 Q9HVL6 share 89 identities across 103 aligned positions (lengths 104 and 103).

In 7UNU the closest modeled heavy atoms of PAO1 bL21 and 23S Ribosomal RNA (chain Y) are 2.5 Å apart. Of 30 bL21 positions within 5 Å, 29 are identical in KT2440.

In 7UNU the closest modeled heavy atoms of PAO1 bL21 and 5S Ribosomal RNA (chain Z) are 25.8 Å apart. Of 0 bL21 positions within 5 Å, 0 are identical in KT2440.

In 7UNU the closest modeled heavy atoms of PAO1 bL21 and 50S ribosomal protein L20 (chain PA) are 3.0 Å apart. Of 20 bL21 positions within 5 Å, 19 are identical in KT2440.

Run `python check_structure.py 7UNU.cif.gz` with Biopython and SciPy. The script checks chain identities, aligns the reviewed KT2440 sequence to PAO1 chain QA, and measures the minimum modeled heavy-atom distances. [Deposited coordinates](https://files.rcsb.org/download/7UNU.cif.gz)

The PAINT 19.0 export lists structural constituent of ribosome and cytosolic large ribosomal subunit at the PAO1 graft. The root structural-constituent gain is seeded by yeast. The bacterial branch has a cytosolic large-subunit gain seeded by E. coli P0AG48 and a loss of mitochondrial translation. The identification as bacterial bL21 rests on the sequence and the PAO1 particle, independently of the subfamily display name. [PAINT export](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/) · [PTHR21349 tree](https://pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR21349)

Tree path: PTN000482431 → PTN000482487 → PTN000482498 → PTN000482501 → PTN002328047

```text
PTHR21349:AN355	PTHR21349:SF0  GO:0003735;GO:0022625;  PC00202;	PTN002328047
PANTHER	PTN000482487	PTN000482487	NOT	GO:0032543	GO_REF:0000033	IRD	PANTHER:PTN000482431	P			protein	taxon:2	20260612	GO_Central
PANTHER	PTN000482487	PTN000482487		GO:0022625	GO_REF:0000033	IBD	UniProtKB:P0AG48	C			protein	taxon:2	20260225	GO_Central
PANTHER	PTN000482431	PTN000482431		GO:0003735	GO_REF:0000033	IBD	SGD:S000003632	F			protein	taxon:	20170228	GO_Central
PANTHER	PTN000482431	PTN000482431		GO:0032543	GO_REF:0000033	IBD	SGD:S000003632	P			protein	taxon:	20260612	GO_Central
PANTHER	PTN000482487	PTN000482487		GO:0006412	GO_REF:0000033	IBA	PANTHER:PTN000482431	P			protein	taxon:2	20260612	GO_Central
```

InterPro2GO lines in `rules/arba/_interpro2go.txt`

```text
InterPro:IPR001787 Large ribosomal subunit protein bL21 > GO:RNA binding ; GO:0003723
InterPro:IPR001787 Large ribosomal subunit protein bL21 > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR001787 Large ribosomal subunit protein bL21 > GO:translation ; GO:0006412
InterPro:IPR001787 Large ribosomal subunit protein bL21 > GO:ribosome ; GO:0005840
InterPro:IPR018258 Large ribosomal subunit protein bL21, conserved site > GO:RNA binding ; GO:0003723
InterPro:IPR018258 Large ribosomal subunit protein bL21, conserved site > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR018258 Large ribosomal subunit protein bL21, conserved site > GO:translation ; GO:0006412
InterPro:IPR018258 Large ribosomal subunit protein bL21, conserved site > GO:ribosome ; GO:0005840
InterPro:IPR028909 Large ribosomal subunit protein bL21-like > GO:ribosome ; GO:0005840
```

The bacterial branch of UR000101954 specifies 23S rRNA in the presence of L20. Its two GO outputs and the bacterial ARBA input conditions are recorded below. [UniRule](https://rest.uniprot.org/unirule/UR000101954) · [ARBA](https://rest.uniprot.org/arba/ARBA00026971)

```jsonl
{"database":"GO","id":"GO:0006412","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
{"database":"GO","id":"GO:0019843","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
{"conditions":[{"conditionValues":[{"value":"IPR028909"}],"type":"InterPro id","isNegative":false},{"conditionValues":[{"value":"IPR036164"}],"type":"InterPro id","isNegative":false},{"conditionValues":[{"value":"Bacteria","cvId":"2"}],"type":"taxon","isNegative":false}]}
```
