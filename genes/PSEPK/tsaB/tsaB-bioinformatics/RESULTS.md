# Identifying the experimentally characterized counterpart of PP_1507

KT2440 TsaB shares 112 identical residues at 219 paired positions with E. coli TsaB (P76256) and 162 at 224 paired positions with PAO1 TsaB (Q9HXV5). The same-strain TsaD paralog, PP_0390 (Q88QU6), shares 68 identical residues at 220 paired positions. PP_1507 and the two TsaB orthologs carry InterPro IPR022496 and PANTHER subfamily PTHR11735:SF11. PP_0390 is in SF6. The subfamily distinction matters for transferring the activity of the heterodimer to its individual subunits.

| UniProt accession | Protein | Length | Paired residues | Identical residues |
| --- | --- | ---: | ---: | ---: |
| P76256 | E. coli K-12 TsaB | 231 | 219 | 112 |
| Q9HXV5 | P. aeruginosa PAO1 TsaB | 226 | 224 | 162 |
| Q88QU6 | P. putida KT2440 TsaD | 341 | 220 | 68 |

The query is the 224-residue Q88MR3 in the accompanying UniProt flat file (entry version 125). Download the three UniSave flat files as P76256.txt, Q9HXV5.txt and Q88QU6.txt and run `python compare_tsab.py <record-directory>` using Biopython 1.85. The script uses the first optimal global BLOSUM62 alignment with gap opening −10 and extension −0.5. The paired count excludes gap columns. [P76256 v177](https://rest.uniprot.org/unisave/P76256?versions=177&format=txt) · [Q9HXV5 v137](https://rest.uniprot.org/unisave/Q9HXV5?versions=137&format=txt) · [Q88QU6 v113](https://rest.uniprot.org/unisave/Q88QU6?versions=113&format=txt)

## Origin of the three GO mappings

The TsaB-specific InterPro2GO entry maps to the process.

    InterPro:IPR022496 tRNA threonylcarbamoyl adenosine modification protein TsaB > GO:tRNA threonylcarbamoyladenosine modification ; GO:0002949

The UniProt subcellular-location vocabulary maps SL-0086 to the bacterial cytoplasm term. The Q88MR3 location line is automated.

    UniProtKB-SubCell:SL-0086 Cytoplasm > GO:cytoplasm ; GO:0005737

The PAINT TreeGrafter export places the graft in SF11. The PANTHER 20 family tree gives the path PTN000200094 → PTN000200223 → PTN000200224 → PTN000200233 → PTN000200236 → PTN002271698, ending at the PAO1 TsaB leaf. The IBD export at PTN000200224 points to E. coli P76256. The relevant TreeGrafter and IBD records follow in that order. [PAINT annotation exports](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/) · [PANTHER family tree](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR11735)

    PTHR11735:AN484	PTHR11735:SF11  GO:0005829;  PC00147;	PTN002271698
    PANTHER	PTN000200224	PTN000200224		GO:0005829	GO_REF:0000033	IBD	UniProtKB:P76256	C			protein	taxon:2	20210217	GO_Central

## Experimental records

“Using a combination of LC-MS/MS approaches with protein and peptide fractionation steps we identified 1103 proteins from the cytosolic fraction of the Escherichia coli strain MC4100.” [PMID:18304323](https://pubmed.ncbi.nlm.nih.gov/18304323/) The first four fields of Additional file 2, Sheet1, row 1095 identify P76256 with two parent ions. The protein name in that table is historical. Detection identifies the protein in the sampled E. coli fraction. The corresponding compartment in KT2440 is inferred. [Original spreadsheet](https://pmc-oa-opendata.s3.amazonaws.com/PMC2292177.1/1471-2164-9-102-S2.xls) · [Extracted row](Ishihama-Table-S2.tsv)

“P. putida was grown in glucose-containing M9 minimal medium in three biological replicates, and paired RNA-Seq and Ribo-Seq were performed.” [PMID:40413180](https://pubmed.ncbi.nlm.nih.gov/40413180/) The deposited ribosome-footprint counts for PP_1507 are 4,856, 5,460 and 1,990. These measure expression of the native locus. [Source matrix](https://github.com/jdtibochab/pputidame/blob/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv) · [Extracted row](RS-counts.csv)
