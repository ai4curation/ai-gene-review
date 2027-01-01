# Evidence for KT2440 ribosomal protein bS1

## Sequence comparison

Run `python compare_domains.py P0AG67.txt Q9HZ71.txt` using Biopython and the [E. coli](https://rest.uniprot.org/uniprotkb/P0AG67.txt) and [P. aeruginosa PAO1](https://rest.uniprot.org/uniprotkb/Q9HZ71.txt) UniProt records. Alignments use the KT2440 sequence and its six annotated S1 repeat intervals. Denominators count paired residues within each interval.

Q88M03 versus P0AG67, identities per aligned position in S1 repeats 1–6: 48/67, 61/67, 61/69, 62/71, 56/71, 45/70.

Q88M03 versus Q9HZ71, identities per aligned position in S1 repeats 1–6: 65/67, 66/67, 66/69, 69/71, 68/71, 58/70.

## Proteomic measurements

Sheet1, row 7: RS1_ECOLI | P02349 | 30S ribosomal protein S1

P02349 is a secondary accession of E. coli P0AG67. Run `uv run cytosol_table.py` to reproduce the hit in the MC4100 fraction. [Ishihama et al., Table S2](https://pmc-oa-opendata.s3.amazonaws.com/PMC2292177.1/1471-2164-9-102-S2.xls)

[Weimer-Table-S1.tsv](Weimer-Table-S1.tsv) reproduces the KT2440 bS1 entry and the three control measurements from row 7 of worksheet Add. File_2_Tab1. These are whole-cell abundances. [Weimer et al., Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC11389600.1/12934_2024_2509_MOESM3_ESM.xlsx)

## Annotation sources

The target graft follows this path in the [PTHR10724 tree](https://pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR10724).

PTN000076677 → PTN000076728 → PTN000076734 → PTN000076745 → PTN000076750 → PTN002242725

The [PAINT 19.0 TreeGrafter export](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz) contains the following line.

```text
PTHR10724:AN296	PTHR10724:SF7  GO:0003729;GO:0003735;GO:0006412;GO:0022627;  PC00202;	PTN002242725
```

QuickGO comparator checks on 2026-12-27 used geneProductId, goId and goUsage=exact. The descendant-inclusive initiation query for the E. coli bS1 donor also returned zero hits. [Exact binding query](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=P0AG67&goId=GO%3A0003727&goUsage=exact) · [Initiation and descendants](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=P0AG67&goId=GO%3A0006413&goUsage=descendants)

```text
P0AG67 GO:0003727: 1 exact annotations. IDA PMID:22908248
P0AG67 GO:0006413: 0 exact annotations.
P0A7V0 GO:0003727: 0 exact annotations.
P0A7V0 GO:0006413: 0 exact annotations.
P0A7S9 GO:0003727: 0 exact annotations.
P0A7S9 GO:0006413: 0 exact annotations.
```
