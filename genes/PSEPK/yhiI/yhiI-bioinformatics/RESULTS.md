# YhiI in KT2440 and E. coli

KT2440 YhiI (Q88CH5, 319 residues) shares 153 identical residues across 316 aligned residue pairs with E. coli K-12 YhiI (P37626, 355 residues). Both proteins belong to PTHR30438:SF2. The strongest 19-residue hydrophobic window spans residues 8–26 in Q88CH5 and 9–27 in P37626. The mean Kyte–Doolittle scores for those windows are 1.77 and 2.18 respectively. The corresponding maxima for windows starting after residue 30 are 1.42 and 1.21. The hydrophobic N terminus is compatible with membrane targeting. The comparison does not distinguish a retained anchor from a cleaved signal sequence. P37626 has a predicted signal peptide at residues 1–19 (ECO:0000255). Q88CH5 has a predicted MdtA-like barrel-sandwich hybrid domain at residues 48–209.

Use the accompanying Q88CH5 flat file (entry version 109) and the archived E. coli entry. Biopython 1.85 supplies the first optimal global BLOSUM62 alignment with gap opening −10 and extension −0.5. Paired positions exclude gaps.

```sh
curl -fsSL 'https://rest.uniprot.org/unisave/P37626?versions=152&format=txt' -o P37626.txt
python compare_yhii.py P37626.txt
```

## Localization experiment

“The wild-type strain used in this study is Escherichia coli K-12 MG1655 Δ(argF-lac)U169 rprA::lacZ (53).” [PMID:32127419](https://pubmed.ncbi.nlm.nih.gov/32127419/) “Proteins in cluster 1 were strongly enriched for OM proteins, cluster 2 with IM proteins, and cluster 3 and 4 with soluble proteins (Fig. 3C).” [PMID:32127419](https://pubmed.ncbi.nlm.nih.gov/32127419/) The YHII / P37626 entry in Table S3, row 1504 of “Average ratio and clustering,” has replicate assignments 2 and 2 and the experimental location IM. The six extracted fields retain the experimental assignments separately from prior annotations in the spreadsheet. [Table S3](https://pmc-oa-opendata.s3.amazonaws.com/PMC7055658.1/mSystems.00808-19-st003.xlsx) · [Extracted fields](Sueki-Table-S3.tsv)

Reproduce the six Table S3 fields from the published workbook with openpyxl.

```sh
curl -fsSL 'https://pmc-oa-opendata.s3.amazonaws.com/PMC7055658.1/mSystems.00808-19-st003.xlsx' -o Table-S3.xlsx
python extract_sueki.py Table-S3.xlsx | diff - Sueki-Table-S3.tsv
```

## Chromosomal neighbors

The following coding sequences are on the plus strand of KT2440 chromosome NC_002947.4. Positions are one-based and inclusive. [RefSeq feature table for the region](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=NC_002947.4&rettype=ft&retmode=text&seq_start=5927000&seq_stop=5947000)

| Locus | Chromosome interval | RefSeq product | Protein accession |
| --- | --- | --- | --- |
| PP_5205 | 5935939–5936388 | EVE domain-containing protein | WP_010955729.1 |
| PP_5206 | 5936484–5937443 | HlyD family secretion protein | WP_010955730.1 |
| PP_5207 | 5937440–5940160 | ribosome-associated ATPase/putative transporter RbbA | WP_010955731.1 |
| PP_5208 | 5940162–5941274 | ABC transporter permease | WP_010955732.1 |

The upstream EVE-domain gene ends 95 bases before PP_5206. PP_5206 overlaps the downstream rbbA (PP_5207) by four bases. One base separates rbbA from PP_5208, which encodes an annotated ABC transporter permease. The spacing is consistent with cotranscription of the three downstream genes. It leaves their physical association and the identity of an outer-membrane partner unresolved.

## Electronic source

The graft lies at the internal Proteobacteria node PTN000764877. Its path from the PANTHER 19 root is PTN002411688 → PTN001252467 → PTN000764877. The E. coli YhiI leaf PTN000764882 is a descendant of that node. The following lines give the graft and its ancestral IBD source. [Family tree](https://archive.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR30438) · [PAINT snapshot](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/)

```text
PTHR30438:AN13	PTHR30438:SF2  GO:0005886;  	PTN000764877
PANTHER	PTN001252467	PTN001252467		GO:0005886	GO_REF:0000033	IBD	UniProtKB:P37626	C			protein	taxon:2	20170908	GO_Central
```

## Native expression

“P. putida was grown in glucose-containing M9 minimal medium in three biological replicates, and paired RNA-Seq and Ribo-Seq were performed.” [PMID:40413180](https://pubmed.ncbi.nlm.nih.gov/40413180/) The deposited ribosome-profiling matrix reports 14,735, 16,231 and 6,823 counts for PP_5206 (PP_RS27125). The measurements establish expression under the sampled condition. The product label in the matrix comes from genome annotation. [Published matrix](https://github.com/jdtibochab/pputidame/blob/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv) · [Extracted row](RS-counts.csv)
