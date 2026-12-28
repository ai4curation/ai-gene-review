# COMTD1 source records

## Location and domain mappings

UniProtKB subcellular location to GO and InterPro2GO, exact source records.

UniProtKB-SubCell:SL-0162 Membrane > GO:membrane ; GO:0016020

InterPro:IPR002935 Class I-like SAM-dependent O-methyltransferase > GO:O-methyltransferase activity ; GO:0008171

## Native mitochondrial proteomics

PMID:34800366, Supplementary Table S1 (mmc2.xlsx, MD5 def6b0581826b02d2736ec4bf1475837, verified against the publisher deposit). The workbook lists the following source cells.

Table S1A, row 224: E224 Q86VU5; M224 COMTD1; Q224 1 (MitoCoP); BX224 Integral.

In sheet (B) MitoCoP (1,134 genes), A199:D199 read: 7721, Q86VU5, COMTD1, 1 (protein group, simplified protein ID, gene name and membership flag). The signed excerpt “7721 Q86VU5 COMTD1 Integral” reads A224, E224, M224 and BX224 of sheet A, in that order. The separate signed MitoCoP membership excerpt reads A199:D199 of sheet B. Spaces join the selected COMTD1 cells in the verified excerpts. For comparison across table extracts, their column order is protein group | accession | gene | integration call (sheet A) or membership flag (sheet B).

## Ligand structure

RCSB PDB entry, polymer entity 1 and nonpolymer entity 2 (2AVD). Fields below are entry, organism, mapped protein accession and ligand identifier/name.

2AVD | Homo sapiens | Q86VU5 | SAM | S-ADENOSYLMETHIONINE

The deposited mmCIF lists ASP A 185 (author numbering) under site AC1. AC1 is the software-defined binding site for SAM A 501. The ligand in this site is SAM. [2AVD mmCIF](https://files.rcsb.org/download/2AVD.cif)

```text
AC1 Software A SAM 501 ? 24 'BINDING SITE FOR RESIDUE SAM A 501'
12 AC1 24 ASP A 152 ? ASP A 185 . ? 1_555 ?
```

## Interaction provenance

IntAct MITAB, PMID:25416956. Fields are the two participants, detection method, publication and interaction accessions.

uniprotkb:Q9UMX0-2 | uniprotkb:Q86VU5 | psi-mi:"MI:1356"(validated two hybrid) | imex:IM-23318|pubmed:25416956 | intact:EBI-10629564|imex:IM-23318-43050

## Q7F8T6 rice representative

UniProtKB/Swiss-Prot [record](https://www.uniprot.org/uniprotkb/Q7F8T6/entry), 04-NOV-2026, entry version 120.

```text
AC   Q7F8T6; A0A0P0XH89; Q7F8T5;
DE   RecName: Full=Tricin synthase 2;
GN   Name=ROMT-17; OrderedLocusNames=Os08g0498400, LOC_Os08g38910;
GN   ORFNames=OsJ_27815, P0026F07.26-1, P0026F07.26-2;
```

The three predicted divalent-cation contacts and the corresponding activity measurements have different evidence codes in this record.

```text
FT   BINDING         208
FT                   /ligand="a divalent metal cation"
FT                   /ligand_id="ChEBI:CHEBI:60240"
FT                   /evidence="ECO:0000255|PROSITE-ProRule:PRU01019"
FT   BINDING         234
FT                   /ligand="a divalent metal cation"
FT                   /ligand_id="ChEBI:CHEBI:60240"
FT                   /evidence="ECO:0000255|PROSITE-ProRule:PRU01019"
FT   BINDING         235
FT                   /ligand="a divalent metal cation"
FT                   /ligand_id="ChEBI:CHEBI:60240"
FT                   /evidence="ECO:0000255|PROSITE-ProRule:PRU01019"
FT   MUTAGEN         208
FT                   /note="D->L: Total loss of activity."
FT                   /evidence="ECO:0000269|PubMed:17943312"
FT   MUTAGEN         234
FT                   /note="D->L: Total loss of activity."
FT                   /evidence="ECO:0000269|PubMed:17943312"
FT   MUTAGEN         235
FT                   /note="N->L: Total loss of activity."
FT                   /evidence="ECO:0000269|PubMed:17943312"
```

## Q9XGP7 rice representative

UniProtKB/Swiss-Prot [record](https://www.uniprot.org/uniprotkb/Q9XGP7/entry), 04-NOV-2026, entry version 138.

```text
AC   Q9XGP7; A0A0P0XHD0; A3BUH5; Q7XXS6;
DE   RecName: Full=Tricin synthase 1;
GN   Name=ROMT-15; Synonyms=COA20;
GN   OrderedLocusNames=Os08g0498100, LOC_Os08g38900;
```

The three predicted divalent-cation contacts and the corresponding activity measurements have different evidence codes in this record.

```text
FT   BINDING         168
FT                   /ligand="a divalent metal cation"
FT                   /ligand_id="ChEBI:CHEBI:60240"
FT                   /evidence="ECO:0000255|PROSITE-ProRule:PRU01019"
FT   BINDING         194
FT                   /ligand="a divalent metal cation"
FT                   /ligand_id="ChEBI:CHEBI:60240"
FT                   /evidence="ECO:0000255|PROSITE-ProRule:PRU01019"
FT   BINDING         195
FT                   /ligand="a divalent metal cation"
FT                   /ligand_id="ChEBI:CHEBI:60240"
FT                   /evidence="ECO:0000255|PROSITE-ProRule:PRU01019"
FT   MUTAGEN         168
FT                   /note="D->L: Total loss of activity."
FT                   /evidence="ECO:0000269|PubMed:17943312"
FT   MUTAGEN         194
FT                   /note="D->L: Total loss of activity."
FT                   /evidence="ECO:0000269|PubMed:17943312"
FT   MUTAGEN         195
FT                   /note="N->L: Total loss of activity."
FT                   /evidence="ECO:0000269|PubMed:17943312"
```

## Arabidopsis clone in the Ibdah et al. assay

UniProtKB Q9C5D7, gene and EMBL fields (https://rest.uniprot.org/uniprotkb/Q9C5D7.txt). The protein accession AAM64800.1 identifies the At4g26220 construct in PMID:12941960.

    GN   OrderedLocusNames=At4g26220; ORFNames=T25K17.30;
    DR   EMBL; AY087244; AAM64800.1; -; mRNA.
