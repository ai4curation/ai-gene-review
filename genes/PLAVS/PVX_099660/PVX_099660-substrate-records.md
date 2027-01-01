# Sal-1 alpha-tubulin records

The two UniProtKB records below identify the Sal-1 loci and their deposited protein translations. The UniProt and GenPept windows span residues 1–60 in each deposited translation. All positions use one-based protein numbering. Records retrieved on 2026-12-31.

## A5K6A8

```text
AC   A5K6A8;
DT   10-JUL-2007, sequence version 1.
DE   RecName: Full=Tubulin alpha chain {ECO:0000256|ARBA:ARBA00071544, ECO:0000256|RuleBase:RU000352};
GN   ORFNames=PVX_098630 {ECO:0000313|EMBL:EDL44849.1};
OS   Plasmodium vivax (strain Salvador I).
DR   EMBL; AAKM01000007; EDL44849.1; -; Genomic_DNA.
```

```text
SQ   SEQUENCE   453 AA;  50225 MW;  2AF3ED66343F1BA9 CRC64;
     MREVISIHVG QAGIQVGNAC WELFCLEHGI QPDGQMPSDK AARANDDAFN TFFSETGAGK
```

[UniProtKB A5K6A8](https://www.uniprot.org/uniprotkb/A5K6A8/entry)

```text
>EDL44849.1:40-40 tubulin alpha chain, putative [Plasmodium vivax]
K
```

[GenPept EDL44849.1, residue 40](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=protein&id=EDL44849.1&rettype=fasta&retmode=text&seq_start=40&seq_stop=40)

```text
>EDL44849.1:1-60 tubulin alpha chain, putative [Plasmodium vivax]
MREVISIHVGQAGIQVGNACWELFCLEHGIQPDGQMPSDKAARANDDAFNTFFSETGAGK
```

[GenPept EDL44849.1, residues 1–60](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=protein&id=EDL44849.1&rettype=fasta&retmode=text&seq_start=1&seq_stop=60)

## A5K661

```text
AC   A5K661;
DT   10-JUL-2007, sequence version 1.
DE   RecName: Full=Tubulin alpha chain {ECO:0000256|ARBA:ARBA00071544, ECO:0000256|RuleBase:RU000352};
GN   ORFNames=PVX_090155 {ECO:0000313|EMBL:EDL45396.1};
OS   Plasmodium vivax (strain Salvador I).
DR   EMBL; AAKM01000006; EDL45396.1; -; Genomic_DNA.
```

```text
SQ   SEQUENCE   450 AA;  49719 MW;  EFBD5B4AEEF7DDBF CRC64;
     MREVISIHVG QAGIQIGNAC WELFCLEHGI QPDGQMPSDQ VVAGGDDAFN TFFSETGAGK
```

[UniProtKB A5K661](https://www.uniprot.org/uniprotkb/A5K661/entry)

```text
>EDL45396.1:40-40 tubulin alpha chain, putative [Plasmodium vivax]
Q
```

[GenPept EDL45396.1, residue 40](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=protein&id=EDL45396.1&rettype=fasta&retmode=text&seq_start=40&seq_stop=40)

```text
>EDL45396.1:1-60 tubulin alpha chain, putative [Plasmodium vivax]
MREVISIHVGQAGIQIGNACWELFCLEHGIQPDGQMPSDQVVAGGDDAFNTFFSETGAGK
```

[GenPept EDL45396.1, residues 1–60](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=protein&id=EDL45396.1&rettype=fasta&retmode=text&seq_start=1&seq_stop=60)

## Reference acetylation site

Human TUBA1B (UniProtKB P68363, sequence version 1) anchors the comparison to the experimentally annotated acetylation site.

```text
FT   MOD_RES         40
FT                   /note="N6-acetyllysine; alternate"
FT                   /evidence="ECO:0000269|PubMed:24906155"
SQ   SEQUENCE   451 AA;  50152 MW;  94355B4EC2086429 CRC64;
     MRECISIHVG QAGVQIGNAC WELYCLEHGI QPDGQMPSDK TIGGGDDSFN TFFSETGAGK
```

[UniProtKB P68363](https://www.uniprot.org/uniprotkb/P68363/entry) · [Szyk et al.](https://pubmed.ncbi.nlm.nih.gov/24906155/)

## P01 paralogue names

Table 1 of Kumar et al. uses P01 locus tags. The complete deposited protein sequences connect those tags to Sal-1 independently of the residue at position 40.

```text
DEFINITION  alpha tubulin 1, putative [Plasmodium vivax].
VERSION     VUZ94648.1
                     /locus_tag="PVP01_0702100"
```

A5K6A8 and VUZ94648.1 encode identical 453-residue proteins. SHA-256 of either uppercase amino-acid string: `7e179929cb4108d0efac603022328205b10378cc1a491eaf33628535a04fd528`.

[GenPept VUZ94648.1](https://www.ncbi.nlm.nih.gov/protein/VUZ94648.1)

```text
DEFINITION  alpha tubulin 2, putative [Plasmodium vivax].
VERSION     VUZ94200.1
                     /locus_tag="PVP01_0530800"
```

A5K661 and VUZ94200.1 encode identical 450-residue proteins. SHA-256 of either uppercase amino-acid string: `d9dd9539054d136e684b11387f870d2dbd0f98bc372ea9cc4c2b43c6ec131357`.

[GenPept VUZ94200.1](https://www.ncbi.nlm.nih.gov/protein/VUZ94200.1)

[Kumar et al., Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC12795560/#tbl001ed) · [Reference alignment](PVX_099660-bioinformatics/RESULTS.md)
