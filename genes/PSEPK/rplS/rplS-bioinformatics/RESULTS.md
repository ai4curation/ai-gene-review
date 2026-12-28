# bL19 at the bacterial subunit interface

KT2440 Q88MV3 and PAO1 Q9HXQ2 share 104 identities across 116 aligned positions (lengths 116 and 116).

In 7UNU the closest modeled heavy atoms of PAO1 bL19 and 23S Ribosomal RNA (chain Y) are 2.5 Å apart. Of 20 bL19 positions within 5 Å, 20 are identical in KT2440.

In 7UNU the closest modeled heavy atoms of PAO1 bL19 and 16S Ribosomal RNA (chain A) are 2.7 Å apart. Of 11 bL19 positions within 5 Å, 11 are identical in KT2440.

Run `python check_structure.py 7UNU.cif.gz` with Biopython and SciPy. The script checks PAO1 bL19 (label chain OA) against Q9HXQ2 and aligns it with KT2440 Q88MV3. It measures the nearest heavy atoms to 23S RNA (Y) and 16S RNA (A) separately. PDB 7UNU is an initiation complex. [Coordinates](https://files.rcsb.org/download/7UNU.cif.gz)

## Protein detection

Sheet1, row 179: RL19_ECOLI | P02420 | 50S ribosomal protein L19

P02420 is a secondary accession of UniProt P0A7K6. Run `uv run cytosol_table.py` to reproduce the E. coli lookup from the original spreadsheet. [Ishihama et al., Table S2](https://pmc-oa-opendata.s3.amazonaws.com/PMC2292177.1/1471-2164-9-102-S2.xls)

Weimer-Table-S1.tsv reproduces the Q88MV3 identifiers and the three KT2440 whole-cell control measurements in row 188 of worksheet Add. File_2_Tab1. [Weimer et al., Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC11389600.1/12934_2024_2509_MOESM3_ESM.xlsx)

## Annotation provenance

The PANTHER release maps the target graft to SF9. The following are the graft line and ancestral gains on its path, selected by the persistent node IDs in column 2 of IBD.gaf and the final column of PAINT_TreeGrafter_Annotations_TOTAL.txt.gz. [PAINT 19.0, 2026-08-28](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/)

```text
PTHR15680:AN363	PTHR15680:SF9  GO:0003735;GO:0022625;  PC00202;	PTN002311630
PANTHER	PTN000402783	PTN000402783		GO:0003735	GO_REF:0000033	IBD	SGD:S000000642|UniProtKB:P0A7K6	F			protein	taxon:	20170228	GO_Central
PANTHER	PTN000402849	PTN000402849		GO:0022625	GO_REF:0000033	IBD	UniProtKB:P0A7K6	C			protein	taxon:2	20170228	GO_Central
```

PTN000402783 → PTN000402849 → PTN000402860 → PTN000402863 → PTN002311630 [PTHR15680 tree](https://pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR15680)

Translation mapping in [UniRule UR000031388](https://rest.uniprot.org/unirule/UR000031388)

```json
{"database":"GO","id":"GO:0006412","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
```

## Experimental comparators

QuickGO searches on 2026-12-27 used the listed accession and exact GO ID. The descendant-inclusive query for GO:1990145 on P0A7K6 also returned zero. [Example query](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=P0A7K6&goId=GO%3A0070180&goUsage=exact)

```text
P0A7K6 GO:0070180: 1 exact annotations. IDA PMID:1702198
P0A7K6 GO:1990145: 0 exact annotations.
P0A7K6 GO:0000027: 1 exact annotations. IDA PMID:3297162
P60422 GO:0070180: 0 exact annotations.
P60422 GO:1990145: 0 exact annotations.
P60422 GO:0000027: 1 exact annotations. IDA PMID:3297162
P0A7K2 GO:0070180: 0 exact annotations.
P0A7K2 GO:1990145: 0 exact annotations.
P0A7K2 GO:0000027: 0 exact annotations.
```

### 16S binding and fidelity comparators, 2026-12-28

The [GO:0070181 definition](https://www.ebi.ac.uk/QuickGO/term/GO:0070181) names small-subunit RNA as the binding partner. It and GO:0070180 are siblings under rRNA binding. The 7UNU rerun reproduced both distance lines above.

Exact [annotation searches](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=P0A7K6&goId=GO%3A0070181&goUsage=exact) used the same parameters as above, substituting each accession and GO ID.

| Accession and bacterial protein | GO:0070181 exact rows | GO:1990145 exact rows |
| --- | ---: | ---: |
| P0A7K6, E. coli bL19 | 0 | 0 |
| Q9HXQ2, PAO1 bL19 | 0 | 0 |
| P0ADY3, E. coli uL14 (also in B8) | 0 | 0 |
| P0A7R9, E. coli uS11 | 2 | 0 |
| P0A7S3, E. coli uS12 | 0 | 1 |

On 2026-12-28 the exact query for E. coli uS11 (P0A7R9) and GO:0070181 returned two annotation records. The final column gives the reference recorded by EcoliWiki for each hit. [QuickGO query for uS11](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=P0A7R9&goId=GO%3A0070181&goUsage=exact)

| QuickGO annotation ID | Qualifier | Evidence | Assigned by | Reference field |
| --- | --- | --- | --- | --- |
| `UniProtKB:P0A7R9!447050899` | enables | IDA | EcoliWiki | PMID:2505863 |
| `UniProtKB:P0A7R9!447050900` | enables | IDA | EcoliWiki | PMID:7585249 |

The [uS12 fidelity annotation](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=P0A7S3&goId=GO%3A1990145&goUsage=exact) is EcoCyc IMP (PMID:17967466). It establishes a positive comparator for fidelity among structural ribosomal proteins. The bL19 decision rests on the distinction between an observed decoding phenotype and the proposed effect on EF-Tu-dependent tRNA selection.
