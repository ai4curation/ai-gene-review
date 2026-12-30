# Protein records for the two repair steps

Retrieved on 2026-12-26. Each link specifies the entry version used.

## P12887

[UniSave entry version 191](https://rest.uniprot.org/unisave/P12887?format=txt&versions=191)

```text
ID   UNG_YEAST               Reviewed;         359 AA.
DT   04-NOV-2026, entry version 191.
DE   RecName: Full=Uracil-DNA glycosylase {ECO:0000255|HAMAP-Rule:MF_03166};
DE   Flags: Precursor;
GN   Name=UNG1 {ECO:0000255|HAMAP-Rule:MF_03166}; OrderedLocusNames=YML021C;
OS   Saccharomyces cerevisiae (strain ATCC 204508 / S288c) (Baker's yeast).
DR   GeneID; 854987; -.
CC       Reaction=Hydrolyzes single-stranded DNA or mismatched double-stranded
CC         DNA and polynucleotides, releasing free uracil.; EC=3.2.2.27;
CC         Evidence={ECO:0000255|HAMAP-Rule:MF_03166,
CC         ECO:0000269|PubMed:7031606};
```

## A3FPN2

[UniSave entry version 62](https://rest.uniprot.org/unisave/A3FPN2?format=txt&versions=62)

```text
ID   A3FPN2_CRYPI            Unreviewed;       211 AA.
DT   04-NOV-2026, entry version 62.
DE   SubName: Full=Uracil-DNA glycosylase, putative {ECO:0000313|EMBL:EAZ51571.1};
GN   ORFNames=cgd7_1590 {ECO:0000313|EMBL:EAZ51571.1};
OS   Cryptosporidium parvum (strain Iowa II).
OX   NCBI_TaxID=353152 {ECO:0000313|EMBL:EAZ51571.1, ECO:0000313|Proteomes:UP000006726};
DR   GeneID; 3371784; -.
DR   InterPro; IPR002043; UDG_fam1.
```

## Q5CT26

[UniSave entry version 89](https://rest.uniprot.org/unisave/Q5CT26?format=txt&versions=89)

```text
ID   Q5CT26_CRYPI            Unreviewed;       364 AA.
DT   04-NOV-2026, entry version 89.
DE   SubName: Full=AP endonuclease of the TIM barrel fold, possible bacterial horizontal transfer {ECO:0000313|EMBL:EAK88592.1};
DE   Flags: Fragment;
GN   ORFNames=cgd1_310 {ECO:0000313|EMBL:EAK88592.1};
OS   Cryptosporidium parvum (strain Iowa II).
OX   NCBI_TaxID=353152 {ECO:0000313|EMBL:EAK88592.1, ECO:0000313|Proteomes:UP000006726};
DR   GeneID; 3371380; -.
DR   InterPro; IPR001719; AP_endonuc_2.
DR   InterPro; IPR018246; AP_endonuc_F2_Zn_BS.
FT   NON_TER         1
```

## Comparison of deposited translations

All three translations contain motif A (GQDPY, residues 129–133) with Asp131. WRK33327.1 and QOY40473.1 also contain motif B (HPSPLS, residues 249–254) with His249. EAZ51571.1 diverges after residue 198 and ends at residue 211, before the motif B loop.

The two 283-residue translations are identical. The comparison uses the CDS translation qualifier of each versioned ENA record and an exact search for each motif. Counts and positions below use the translated amino acid sequence and one-based coordinates.

| Protein record | Strain or isolate in record | CDS locus tag | Length | Motif A (GQDPY) | Motif B (HPSPLS) |
|---|---|---|---:|---|---|
| [EAZ51571.1](https://www.ebi.ac.uk/ena/browser/api/embl/EAZ51571.1) | Iowa type II | cgd7_1590 | 211 | 129–133 | absent |
| [WRK33327.1](https://www.ebi.ac.uk/ena/browser/api/embl/WRK33327.1) | IOWA | cpbgf_7001590 | 283 | 129–133 | 249–254 |
| [QOY40473.1](https://www.ebi.ac.uk/ena/browser/api/embl/QOY40473.1) | IOWA-ATCC | CPATCC_0007340 | 283 | 129–133 | 249–254 |
