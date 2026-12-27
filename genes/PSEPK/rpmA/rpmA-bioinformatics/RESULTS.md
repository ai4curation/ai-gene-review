# PAO1 bL27 contacts and the KT2440 assignment

KT2440 Q88Q09 and PAO1 Q9HVL7 share 70 identities across 85 aligned positions (lengths 85 and 85).

KT2440 and PAO1 bL27 both begin MAHKKAGGST.

In 7UNU the closest modeled heavy atoms of PAO1 bL27 and 23S Ribosomal RNA (chain Y) are 2.3 Å apart. Of 43 bL27 positions within 5 Å, 38 are identical in KT2440.

In 7UNU the closest modeled heavy atoms of PAO1 bL27 and P-site initiator tRNA (chain V) are 6.5 Å apart. Of 0 bL27 positions within 5 Å, 0 are identical in KT2440.

Run `python check_structure.py 7UNU.cif.gz` with Biopython and SciPy. The script checks the PAO1 protein and RNA chain identities, aligns the deposited protein to Q88Q09 and measures distances between modeled heavy atoms. Chain V is the initiator tRNA in this particle. [PDB 7UNU](https://files.rcsb.org/download/7UNU.cif.gz)

The TreeGrafter release maps the bacterial bL27 graft to PTN002312426. The structural-constituent gain traces to PTN000407638 and the cytosolic large-subunit gain to PTN000407710. The latter bacterial node also carries GO:1902626. [PAINT 19.0 export](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/) · [PTHR15893 tree](https://pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR15893)

PTN000407638 → PTN000407710 → PTN000407721 → PTN000407724 → PTN002312426

```text
PTHR15893:AN369	PTHR15893:SF0  GO:0003735;GO:0006412;GO:0022625;GO:1902626;  PC00202;	PTN002312426
PANTHER	PTN000407710	PTN000407710		GO:0022625	GO_REF:0000033	IBD	UniProtKB:O67650|UniProtKB:P0A7L8	C			protein	taxon:2	20170228	GO_Central
PANTHER	PTN000407638	PTN000407638		GO:0006412	GO_REF:0000033	IBD	UniProtKB:Q9P0M9	P			protein	taxon:	20260612	GO_Central
PANTHER	PTN000407638	PTN000407638		GO:0003735	GO_REF:0000033	IBD	SGD:S000004950|UniProtKB:P0A7L8	F			protein	taxon:	20170228	GO_Central
PANTHER	PTN000407710	PTN000407710		GO:1902626	GO_REF:0000033	IBD	UniProtKB:P0A7L8|UniProtKB:O67650	P			protein	taxon:2	20260612	GO_Central
```

InterPro2GO mappings in `rules/arba/_interpro2go.txt`

```text
InterPro:IPR001684 Large ribosomal subunit protein bL27 > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR001684 Large ribosomal subunit protein bL27 > GO:translation ; GO:0006412
InterPro:IPR001684 Large ribosomal subunit protein bL27 > GO:ribosome ; GO:0005840
InterPro:IPR018261 Large ribosomal subunit protein bL27, conserved site > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR018261 Large ribosomal subunit protein bL27, conserved site > GO:translation ; GO:0006412
InterPro:IPR018261 Large ribosomal subunit protein bL27, conserved site > GO:ribosome ; GO:0005840
```

UniRule UR000030614 maps the bacterial bL27 HAMAP match to translation. The ARBA input branches use the KT2440 FunFam assignment. [UniRule](https://rest.uniprot.org/unirule/UR000030614)

```text
{"database":"GO","id":"GO:0006412","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
ARBA00084665 {"conditions":[{"conditionValues":[{"value":"2.40.50.100:FF:000001"}],"type":"FunFam id","isNegative":false}]}
ARBA00092444 {"conditions":[{"conditionValues":[{"value":"2.40.50.100:FF:000001"}],"type":"FunFam id","isNegative":false},{"conditionValues":[{"value":"Bacteria","cvId":"2"}],"type":"taxon","isNegative":false}]}
ARBA00033539 {"conditions":[{"conditionValues":[{"value":"2.40.50.100:FF:000001"}],"type":"FunFam id","isNegative":false},{"conditionValues":[{"value":"Bacteria","cvId":"2"}],"type":"taxon","isNegative":false}]}
```

GO:1902626 has the following logical restriction. The definition of its assembly product GO:0030687 specifies eukaryotic pre-rRNAs. [GO:1902626](https://www.ebi.ac.uk/QuickGO/term/GO:1902626) · [GO:0030687](https://www.ebi.ac.uk/QuickGO/term/GO:0030687)

```text
intersection_of: results_in_assembly_of GO:0030687 ! preribosome, large subunit precursor
A preribosomal complex consisting of 27SA, 27SB, and/or 7S pre-rRNA, 5S rRNA, ribosomal proteins including late-associating large subunit proteins, and associated proteins; a precursor of the eukaryotic cytoplasmic large ribosomal subunit.
```

E. coli P0A7L8 and KT2440 Q88Q09 have the same first 17 encoded residues: MAHKKAGGSTRNGRDSE. [E. coli reference sequence](https://rest.uniprot.org/uniprotkb/P0A7L8.txt) · [KT2440 reference sequence](https://rest.uniprot.org/uniprotkb/Q88Q09.txt)

## E. coli donor annotation check

QuickGO results for UniProtKB:P0A7L8 on 2026-12-27. The table records annotation provenance. The binding and assembly judgments use the experiments in the cited papers.

| Exact query | Hits | Evidence, reference and assigning group |
| --- | ---: | --- |
| [GO:0000049](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=P0A7L8&goId=GO%3A0000049&goUsage=exact&limit=200) | 0 | None |
| [GO:0043022](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=P0A7L8&goId=GO%3A0043022&goUsage=exact&limit=200) | 2 | IEA GO_REF:0000117 (UniProt), IDA PMID:11673426 (CAFA) |
| [GO:1902626](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=P0A7L8&goId=GO%3A1902626&goUsage=exact&limit=200) | 2 | IEA GO_REF:0000117 (UniProt), IGI PMID:11673426 (CAFA) |

The [descendant-inclusive tRNA-binding query](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=P0A7L8&goId=GO%3A0000049&goUsage=descendants&limit=200) also returned zero hits. The [reviewed E. coli record](https://www.uniprot.org/uniprotkb/P0A7L8/entry) describes tRNA cross-links in its subunit comment.
