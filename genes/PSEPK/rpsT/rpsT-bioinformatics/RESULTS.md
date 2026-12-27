# KT2440 bS20 and the 16S rRNA interface

KT2440 Q88Q95 and PAO1 Q9HVM1 share 83 identities across 91 aligned positions (lengths 92 and 91).

In 7UNU the closest modeled heavy atoms of PAO1 bS20 and 16S Ribosomal RNA (chain A) are 2.3 Å apart. Of 48 bS20 positions within 5 Å, 46 are identical in KT2440.

In 7UNU the closest modeled heavy atoms of PAO1 bS20 and 23S Ribosomal RNA (chain Y) are 11.6 Å apart. Of 0 bS20 positions within 5 Å, 0 are identical in KT2440.

Run `python check_structure.py 7UNU.cif.gz` with Biopython and SciPy. The script aligns the native KT2440 sequence to the PAO1 protein in chain T and measures minimum heavy-atom distances to both ribosomal RNAs. [PDB 7UNU coordinates](https://files.rcsb.org/download/7UNU.cif.gz)

The 2026-08-28 PAINT 19.0 export traces the three imported TreeGrafter terms to E. coli bS20 (P0A7U7). The path is PTN002122407 → PTN002122411 → PTN002122464 → PTN002122467 → PTN002433615. The tree service identifies the terminal node as PA4563 (Q9HVM1). Its current subfamily display is SF7, whereas the dated export below lists SF1. The persistent node and the three GO IDs agree. [PAINT release](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/) · [Family tree](https://pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR33398)

```text
PTHR33398:AN146	PTHR33398:SF1  GO:0005829;GO:0015935;GO:0070181;  PC00202;	PTN002433615
PANTHER	PTN002122407	PTN002122407		GO:0015935	GO_REF:0000033	IBD	UniProtKB:P0A7U7	C
PANTHER	PTN002122407	PTN002122407		GO:0070181	GO_REF:0000033	IBD	UniProtKB:P0A7U7	F
PANTHER	PTN002122411	PTN002122411		GO:0005829	GO_REF:0000033	IBD	UniProtKB:P0A7U7	C
```

Both InterPro signatures describe bS20. Their GO outputs are transcribed from `rules/arba/_interpro2go.txt`.

```text
InterPro:IPR002583 Small ribosomal subunit protein bS20 > GO:RNA binding ; GO:0003723
InterPro:IPR002583 Small ribosomal subunit protein bS20 > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR002583 Small ribosomal subunit protein bS20 > GO:translation ; GO:0006412
InterPro:IPR002583 Small ribosomal subunit protein bS20 > GO:ribosome ; GO:0005840
InterPro:IPR036510 Small ribosomal subunit protein bS20 superfamily > GO:RNA binding ; GO:0003723
InterPro:IPR036510 Small ribosomal subunit protein bS20 superfamily > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR036510 Small ribosomal subunit protein bS20 superfamily > GO:translation ; GO:0006412
InterPro:IPR036510 Small ribosomal subunit protein bS20 superfamily > GO:ribosome ; GO:0005840
```

UR000030811 applies the bacterial bS20 HAMAP signature MF_00500. The following entries give its function and GO outputs. [UniRule record](https://rest.uniprot.org/unirule/UR000030811)

```jsonl
{"annotationType": "ANNOTATION", "comment": {"commentType": "FUNCTION", "texts": [{"value": "Binds directly to 16S ribosomal RNA"}]}}
{"annotationType": "ANNOTATION", "dbReference": {"database": "GO", "id": "GO:0006412", "properties": [{"key": "GoTerm", "value": "-"}, {"key": "GoEvidenceType", "value": ":-"}]}}
{"annotationType": "ANNOTATION", "dbReference": {"database": "GO", "id": "GO:0019843", "properties": [{"key": "GoTerm", "value": "-"}, {"key": "GoEvidenceType", "value": ":-"}]}}
```

Run `python extract_tables.py Ishihama-S2.xls Weimer-S1.xlsx` with xlrd and openpyxl to regenerate the two TSV extracts. The script selects bS20 by accession from [Ishihama et al., Table S2](https://pmc-oa-opendata.s3.amazonaws.com/PMC2292177.1/1471-2164-9-102-S2.xls) and [Weimer et al., Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC11389600.1/12934_2024_2509_MOESM3_ESM.xlsx).
