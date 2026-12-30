# bL17 contacts in a PAO1 initiation particle

KT2440 Q88QL0 and PAO1 O52761 share 122 identities across 128 aligned positions (lengths 128 and 129).

In 7UNU the closest modeled heavy atoms of PAO1 bL17 and 16S Ribosomal RNA (chain A) are 31.1 Å apart. Of 0 bL17 positions within 5 Å, 0 are identical in KT2440.

In 7UNU the closest modeled heavy atoms of PAO1 bL17 and 23S Ribosomal RNA (chain Y) are 2.2 Å apart. Of 70 bL17 positions within 5 Å, 67 are identical in KT2440.

In 7UNU the closest modeled heavy atoms of PAO1 bL17 and 50S ribosomal protein L32 (chain AB) are 2.9 Å apart. Of 10 bL17 positions within 5 Å, 10 are identical in KT2440.

The calculation uses bL17 chain MA (UniProt O52761) in [PDB 7UNU](https://www.rcsb.org/structure/7UNU). It aligns the deposited PAO1 sequence with KT2440 Q88QL0 using BLOSUM62. Distances refer to modeled heavy atoms. Interface counts use a 5 Å cutoff. Run `python check_structure.py 7UNU.cif.gz` with Biopython and SciPy.

## PANTHER propagation sources

The PTHR14413 path to the PAO1 bL17 leaf is PTN000373768 → PTN000373840 → PTN009018890 → PTN000373851 → PTN000373854 → PTN002307307. The root PTN000373768 carries the structural-constituent IBD, and PTN000373840 carries the cytosolic large-subunit IBD seeded by E. coli P0AG44. The graft for PTN002307307 lists GO:0022625. [PTHR14413 tree](https://pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR14413) · [PAINT 19.0 IBD records, 2026-08-28](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/IBD.gaf) · [TreeGrafter export from the same release](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz)

```text
PTHR14413:AN380	PTHR14413:SF16  GO:0003735;GO:0006412;GO:0022625;  PC00202;	PTN002307307
PANTHER	PTN000373840	PTN000373840		GO:0022625	GO_REF:0000033	IBD	UniProtKB:P0AG44	C
PANTHER	PTN000373768	PTN000373768		GO:0003735	GO_REF:0000033	IBD	SGD:S000003599|UniProtKB:P0AG44	F
```
