# KT2440 uS2 at the rRNA and bS1 interfaces

KT2440 Q88MI0 and PAO1 O82850 share 212 identities across 245 aligned positions (lengths 245 and 246).

In 7UNU the closest modeled heavy atoms of PAO1 uS2 and 16S Ribosomal RNA (chain A) are 2.3 Å apart. Of 26 uS2 positions within 5 Å, 26 are identical in KT2440.

Run `python check_structure.py 7UNU.cif.gz` with Biopython and SciPy. The script checks label chain B against PAO1 O82850, aligns it to KT2440 Q88MI0, and measures its heavy-atom distances to 16S RNA (chain A). [7UNU coordinates](https://files.rcsb.org/download/7UNU.cif.gz)

## Comparison with the E. coli assembly donor

The same script aligns the reviewed KT2440 uS2 sequence to the deposited [E. coli K-12 P0A7V0 sequence](P0A7V0.fasta) (UniProt sequence version 2). The alignment is global, with BLOSUM62, gap-open −10 and gap-extension −0.5. Identity counts use residue pairs aligned without a gap. Hairpin coverage is relative to the 41 donor residues defined in Figure 6 of the E. coli study. [source: PMID:22412910 "As shown in Figure 6, the protein consists of a large globular domain (indicated in green) and a protruding coiled-coil domain spanning amino acids 110–150 (S2α2; indicated in red), which are connected by an unstructured neck region (Figure 6A and B)."]

KT2440 Q88MI0 and E. coli P0A7V0 share 165 identities across 241 aligned residue pairs (lengths 245 and 241).

Of 41 E. coli S2α2 residues (P0A7V0 110–150), 41 align to Q88MI0 residues 110–150 and 33 are identical.

E. coli uS2 globular-domain contacts map to KT2440 as follows: F32 to F32, D188 to D188, D205 to D205, R208 to R208.

The fragment experiment recovered full-length bS1 with S2α2. [source: PMID:22412910 "Western blot analysis of the elution fractions revealed that only full length protein S1 co-purifies with protein S2α2 (Figure 6C, panel a, lane 2)."] In the later crystal structure of the bS1 N terminus with uS2, the principal aromatic contact is on the globular domain. [source: PMID:25510494 "The aromatic rings of two phenylalanine residues, Phe5 and Phe9 located in the S1NTH, form a stabilizing π-stacking interaction (50) with the aromatic ring of Phe32 located on β-strand 2 of the globular domain of S2 (Figure 2B)."] [source: PMID:25510494 "In addition, the core domain S1D1 interacts with S2 via two salt bridges: the side chain of Asp39 of S1D1 interacts with Arg208 of S2 (Figure 2C), whereas the side chain of Lys43 of S1D1 protrudes towards the Zn2+ binding pocket in protein S2 and interacts via polar bonds with the side chains of Asp188 and Asp205 thereby stabilizing their Zn2+ coordinating position (Figure 2C)."] Both the hairpin alignment and the globular contact residues support transfer of bS1 recruitment to KT2440. The alignment measures sequence conservation. Binding was assayed in E. coli.

## Fraction and whole-cell measurements

Sheet1, row 44: RS2_ECOLI | P02351 | 30S ribosomal protein S2

P02351 is a secondary accession of E. coli K-12 uS2 (P0A7V0). Run `uv run cytosol_table.py` to verify the MC4100 fraction entry. [Ishihama et al., Table S2](https://pmc-oa-opendata.s3.amazonaws.com/PMC2292177.1/1471-2164-9-102-S2.xls)

Weimer-Table-S1.tsv contains the identifiers and three whole-cell control measurements for Q88MI0 from row 114 of worksheet Add. File_2_Tab1. [Weimer et al., Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC11389600.1/12934_2024_2509_MOESM3_ESM.xlsx)

## Mapping provenance

PTN000283441 → PTN000283499 → PTN000283510 → PTN000283513 → PTN002288521 [PTHR12534 tree](https://pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR12534)

The August release contains the following graft. The July GOA snapshot also attributes translation to this node. The August graft lists only structural constituent and cytosolic small subunit. [PAINT export](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz)

```text
PTHR12534:AN289	PTHR12534:SF0  GO:0003735;GO:0022627;  PC00202;	PTN002288521
```

Translation output of [UR000035388](https://rest.uniprot.org/unirule/UR000035388)

```json
{"database":"GO","id":"GO:0006412","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
```

QuickGO exact-term queries on 2026-12-27 used the indicated accessions and GO IDs. [Example query](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=P0A7V0&goId=GO%3A0000028&goUsage=exact)

```text
P0A7V0 GO:0000028: 1 exact annotations. IDA PMID:3297162
P0A7T3 GO:0000028: 1 exact annotations. IDA PMID:19343072
P0A7S9 GO:0000028: 0 exact annotations.
```
