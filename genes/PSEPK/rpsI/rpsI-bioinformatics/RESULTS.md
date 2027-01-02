# uS9 in the PAO1 initiation complex

KT2440 Q88N96 and PAO1 Q9HVY3 share 120 identities across 130 aligned positions (lengths 130 and 130).

KT2440 and PAO1 uS9 end in SKR and SKR, respectively.

In 7UNU the closest modeled heavy atoms of PAO1 uS9 and 16S Ribosomal RNA (chain A) are 2.4 Å apart. Of 56 uS9 positions within 5 Å, 53 are identical in KT2440.

In 7UNU the closest modeled heavy atoms of PAO1 uS9 and P-site initiator tRNA (chain V) are 2.4 Å apart. Of 2 uS9 positions within 5 Å, 2 are identical in KT2440.

PAO1 residues within the terminal tripeptide and within 5 Å of P-site tRNA: [129, 130].

Run `python check_structure.py 7UNU.cif.gz` with Biopython and SciPy. The script aligns the KT2440 sequence to PAO1 chain I and measures modeled heavy-atom distances to 16S rRNA and P-site initiator tRNA. Positions follow the deposited protein sequence. [7UNU coordinates](https://files.rcsb.org/download/7UNU.cif.gz)

## Mapping provenance

In PAINT 19.0, generic RNA binding, the structural activity and small-subunit membership are gained at PTN000490829. The bacterial cytosolic small-subunit gain at PTN000490971 is seeded by E. coli P0A7X3. The PTN002329740 graft carries all four terms. The PANTHER tree identifies this leaf as PA4432 (UniProtKB:Q9HVY3), the PAO1 protein modeled in chain I of 7UNU. [Tree](https://pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR21569) · [PAINT release](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/)

PTN000490829 → PTN000490971 → PTN008577650 → PTN000490984 → PTN002329740

```text
PTHR21569:AN725	PTHR21569:SF1  GO:0003723;GO:0003735;GO:0015935;GO:0022627;  PC00202;	PTN002329740
PANTHER	PTN000490829	PTN000490829		GO:0003723	GO_REF:0000033	IBD	AGI_LocusCode:AT1G74970|AGI_LocusCode:AT5G18380|UniProtKB:P62249|UniProtKB:Q57VV0|AGI_LocusCode:AT2G09990	F			protein	taxon:	20250903	GO_Central
PANTHER	PTN000490829	PTN000490829		GO:0003735	GO_REF:0000033	IBD	FB:FBgn0034743|AGI_LocusCode:AT5G18380|AGI_LocusCode:AT3G04230|UniProtKB:P62249|UniProtKB:P0A7X3|MGI:MGI:98118|AGI_LocusCode:AT2G09990|SGD:S000000350	F			protein	taxon:	20250903	GO_Central
PANTHER	PTN000490829	PTN000490829		GO:0015935	GO_REF:0000033	IBD	MGI:MGI:98118|UniProtKB:P0A7X3|AGI_LocusCode:AT1G74970|UniProtKB:Q58DQ5|UniProtKB:Q29201|UniProtKB:P62249|PomBase:SPBC18H10.14|SGD:S000000350|RGD:621031	C			protein	taxon:	20250412	GO_Central
PANTHER	PTN000490971	PTN000490971		GO:0022627	GO_REF:0000033	IBD	UniProtKB:P0A7X3	C			protein	taxon:2	20170228	GO_Central
```

InterPro2GO signatures from `rules/arba/_interpro2go.txt`

```text
InterPro:IPR000754 Small ribosomal subunit protein uS9 > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR000754 Small ribosomal subunit protein uS9 > GO:translation ; GO:0006412
InterPro:IPR000754 Small ribosomal subunit protein uS9 > GO:ribosome ; GO:0005840
InterPro:IPR020574 Small ribosomal subunit protein uS9, conserved site > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR020574 Small ribosomal subunit protein uS9, conserved site > GO:translation ; GO:0006412
InterPro:IPR020574 Small ribosomal subunit protein uS9, conserved site > GO:ribosome ; GO:0005840
```

[Bacterial ARBA condition](https://rest.uniprot.org/arba/ARBA00026971) and [UniRule translation mapping](https://rest.uniprot.org/unirule/UR000037404)

```jsonl
{"conditions":[{"conditionValues":[{"value":"IPR000754"}],"type":"InterPro id","isNegative":false},{"conditionValues":[{"value":"IPR014721"}],"type":"InterPro id","isNegative":false},{"conditionValues":[{"value":"IPR023035"}],"type":"InterPro id","isNegative":false},{"conditionValues":[{"value":"Bacteria","cvId":"2"}],"type":"taxon","isNegative":false}]}
{"database":"GO","id":"GO:0006412","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
```

## Comparator checks

QuickGO exact annotation counts for E. coli uS9, uS13, uS12 and uS4. Use `annotation/search` with `goUsage=exact`, the listed accession as `geneProductId` and each term as `goId`. The same query on bS20 provides a positive small-subunit rRNA-binding control.

```text
GO:0070181 P0A7X3: 0 exact annotations
GO:0070181 P0A7S9: 0 exact annotations
GO:0070181 P0A7S3: 0 exact annotations
GO:0070181 P0A7V8: 0 exact annotations
GO:0000049 P0A7X3: 0 exact annotations
GO:0000049 P0A7S9: 1 exact annotations
GO:0000049 P0A7S3: 1 exact annotations
GO:0000049 P0A7V8: 0 exact annotations
GO:1990145 P0A7X3: 0 exact annotations
GO:1990145 P0A7S9: 0 exact annotations
GO:1990145 P0A7S3: 1 exact annotations
GO:1990145 P0A7V8: 1 exact annotations
GO:0003735 P0A7X3: 3 exact annotations
GO:0003735 P0A7S9: 2 exact annotations
GO:0003735 P0A7S3: 3 exact annotations
GO:0003735 P0A7V8: 4 exact annotations
GO:0070181 P0A7U7: 2 exact annotations
```

## Donor GO annotations

QuickGO counts checked on 2026-12-27. The publications establish the activities on the orthologs. The counts describe the annotation sets at the time of the query. The ligand assignments for KT2440 rest on the PAO1 structure and E. coli binding experiments.

| Donor | GO term | Query | Exact / descendant-inclusive hits |
| --- | --- | --- | ---: |
| UniProtKB:Q9HVY3 | GO:0070181 | [exact](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=Q9HVY3&goId=GO%3A0070181&goUsage=exact&limit=1) / [descendants](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=Q9HVY3&goId=GO%3A0070181&goUsage=descendants&limit=1) | 0 / 0 |
| UniProtKB:P0A7X3 | GO:0000049 | [exact](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=P0A7X3&goId=GO%3A0000049&goUsage=exact&limit=1) / [descendants](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=P0A7X3&goId=GO%3A0000049&goUsage=descendants&limit=1) | 0 / 0 |
| UniProtKB:P0A7X3 | GO:1990145 | [exact](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=P0A7X3&goId=GO%3A1990145&goUsage=exact&limit=1) / [descendants](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=P0A7X3&goId=GO%3A1990145&goUsage=descendants&limit=1) | 0 / 0 |
