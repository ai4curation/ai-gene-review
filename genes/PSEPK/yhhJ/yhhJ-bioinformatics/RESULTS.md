# YhhJ orthology, localization and gene context

KT2440 YhhJ (Q88CH3) and E. coli K-12 YhhJ (P0AGH1) share 183 identical residues across 370 aligned pairs and belong to PTHR30294:SF47. The KT2440 sequence has 370 amino acids and the E. coli sequence has 374. The comparison uses the first optimal global BLOSUM62 alignment with gap opening −10 and extension −0.5.

“The wild-type strain used in this study is Escherichia coli K-12 MG1655 Δ(argF-lac)U169 rprA::lacZ (53).” [PMID:32127419](https://pubmed.ncbi.nlm.nih.gov/32127419/) “Proteins in cluster 1 were strongly enriched for OM proteins, cluster 2 with IM proteins, and cluster 3 and 4 with soluble proteins (Fig. 3C).” [PMID:32127419](https://pubmed.ncbi.nlm.nih.gov/32127419/) The YHHJ/P0AGH1 row is in cluster 2 in both replicates. The experimental IM call comes from the sucrose-gradient column in Table S3, separate from its pre-existing localization field. [Published workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC7055658.1/mSystems.00808-19-st003.xlsx) · [Extracted row](Sueki-Table-S3.tsv)

Run from this directory with Biopython 1.85 and openpyxl. The script reports the alignment to standard error and writes the six experimental identification and assignment fields to standard output.

```sh
curl -fsSL 'https://rest.uniprot.org/unisave/P0AGH1?versions=122&format=txt' -o P0AGH1.txt
curl -fsSL 'https://pmc-oa-opendata.s3.amazonaws.com/PMC7055658.1/mSystems.00808-19-st003.xlsx' -o Table-S3.xlsx
python check_yhhj.py P0AGH1.txt Table-S3.xlsx | diff - Sueki-Table-S3.tsv
```

## Gene order in KT2440 and E. coli

The rbbA coding sequence ends at 5940160 on the plus strand. PP_5208 begins at 5940162 on the same strand. In RefSeq NC_002947.4, the PP_5208 product is WP_010955732.1, annotated as an ABC transporter permease. The one-base gap makes RbbA a candidate partner. Gene spacing does not establish physical association or ATP coupling. [RefSeq feature table](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=NC_002947.4&rettype=ft&retmode=text&seq_start=5927000&seq_stop=5947000)

In E. coli K-12 MG1655, rbbA (b3486) and yhhJ (b3485) overlap by one base on the minus strand, preserving the KT2440 gene order in the direction of transcription. On NC_000913.3, the rbbA CDS spans complement(3626803..3629538) and the yhhJ CDS spans complement(3625679..3626803). TCDB 3.A.1.105.16 groups YhhJ with RbbA and YhiI in a putative ABC export system of unknown substrate. Conserved gene order and this database proposal support RbbA as a candidate coupling partner. Neither establishes ATP-dependent transport by the native KT2440 pair. [MG1655 RefSeq feature table](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=NC_000913.3&rettype=ft&retmode=text&seq_start=3625001&seq_stop=3630000) · [TCDB system description](https://www.tcdb.org/search/result.php?acc=P0AGH1&tc=3.A.1.105.16)

“P. putida was grown in glucose-containing M9 minimal medium in three biological replicates, and paired RNA-Seq and Ribo-Seq were performed.” [PMID:40413180](https://pubmed.ncbi.nlm.nih.gov/40413180/) The deposited matrix records PP_5208 footprints in all three KT2440 cultures. This is evidence for expression. [Source matrix](https://raw.githubusercontent.com/jdtibochab/pputidame/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv) · [Extracted row](RS-counts.csv)

## Annotation provenance

The target graft lies below PTN000767896 via PTN008624551. The E. coli leaf PTN000767910 is below the target graft. The ancestral IBD and graft are from the August 2026 PANTHER 19 release. [Tree](https://archive.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR30294) · [PAINT files](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/)

```text
PTHR30294:AN20	PTHR30294:SF47  GO:0005886;  PC00003;	PTN000767905
PANTHER	PTN000767896	PTN000767896		GO:0005886	GO_REF:0000033	IBD	UniProtKB:P0AGH1	C			protein	taxon:	20200414	GO_Central
```

The second plasma membrane source is the UniProt subcellular location map. [UniProtKB-SL2GO](https://www.geneontology.org/external2go/uniprotkb_sl2go)

```text
UniProtKB-SubCell:SL-0039 Cell membrane > GO:plasma membrane ; GO:0005886
```

UniRule UR000415729 uses PS51012 in Bacteria or Archaea in its first condition set. Its two relevant GO cross-references follow in compact JSON. [UniRule](https://rest.uniprot.org/unirule/UR000415729.json)

```text
{"database":"GO","id":"GO:0016020","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
{"database":"GO","id":"GO:0043190","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
```

The GO_REF:0000108 process inference follows the ontology path below. [QuickGO path](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0140359/paths/GO%3A0055085)

```text
GO:0140359 is_a GO:0042626
GO:0042626 is_a GO:0015399
GO:0015399 is_a GO:0022804
GO:0022804 is_a GO:0022857
GO:0022857 part_of GO:0055085
```
