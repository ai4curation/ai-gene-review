# PP_1548 and DjlA in KT2440

Run `python compare_domains.py` with Biopython to compare the committed PP_1548 UniProt record (version 93) with the [archived PP_0407 record, version 112](https://rest.uniprot.org/unisave/Q88QT1?format=txt&versions=112). The table lists every Pfam match in the two records.

```text
Locus	Accession	Length (aa)	Pfam domains
PP_1548	Q88MM3	145	PF05099 (TerB)
PP_0407	Q88QT1	255	PF00226 (DnaJ), PF05099 (TerB), PF27507 (DjlA_TM)
```

Both proteins carry PF05099. Only PP_0407 carries the Pfam DnaJ (J-domain) and DjlA_TM matches. The DjlA N-terminal domain annotation on PP_1548 therefore does not establish the J-domain activity assayed for *E. coli* DjlA. [DjlA study](https://pubmed.ncbi.nlm.nih.gov/11106641/)

## Ribosome profiling

[RS-counts.csv](RS-counts.csv) contains the header and exact PP_1548 record from the [authors’ matrix, revision 8a02709](https://github.com/jdtibochab/pputidame/blob/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv). Three biological replicates yielded 1,885, 1,679 and 755 footprints for PP_RS07985. The description column is an input annotation. The measured quantities are counts. [KT2440 RNA and ribosome profiling](https://pubmed.ncbi.nlm.nih.gov/40413180/)
