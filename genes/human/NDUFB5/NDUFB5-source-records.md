---
transcribed_MitoCoP_Table_S1B:
  reference: PMID:34800366
  sheet: (B) MitoCoP (1,134 genes)
  row: 724
  protein_group: 1899
  simplified_protein_IDs: O43674
  gene: NDUFB5
transcribed_Stroud_Table_S7:
  reference: PMID:27626371
  worksheet: Table S7
  column: AE
  heading: Median log2 ratio NDUFB5
  KO_relative_to: parental HEK293T
  measurements:
  - cell: AE5
    gene: MT-ND4
    accessions: P03905
    median_log2_ratio: -2.53549
  - cell: AE6
    gene: MT-ND5
    accessions: P03915
    median_log2_ratio: -0.646174
  - cell: AE24
    gene: NDUFB5
    accessions: O43674;O43674-2
    median_log2_ratio: -2.54511
  - cell: AE29
    gene: NDUFB10
    accessions: O96000;O96000-2
    median_log2_ratio: -2.07232
  - cell: AE30
    gene: NDUFB11
    accessions: Q9NX14;Q9NX14-2
    median_log2_ratio: -1.1987
transcribed_chain_assignments:
  5XTD:
  - O43674
  - a
  - Y
  - 52
  - 189
  8B9Z:
  - Q9VTU2
  - h
  - FA
  - 42
  - 186
  5LC5:
  - Q02380
  - h
  - HA
  - 1
  - 91
---

# NDUFB5 source records

## Cryo-EM chain assignments

The chain assignments in the front matter give the accession, author chain, label chain and SIFTS UniProt range in order. [Human 5XTD](https://www.ebi.ac.uk/pdbe/api/mappings/uniprot/5xtd) · [Fly 8B9Z](https://www.ebi.ac.uk/pdbe/api/mappings/uniprot/8b9z) · [Cattle 5LC5](https://www.ebi.ac.uk/pdbe/api/mappings/uniprot/5lc5)

## Human membrane-arm contacts

Minimum distances from the heavy atoms of NDUFB5 (author chain a) to the heavy atoms of each named protein were calculated from the deposited ATOM coordinates, matching author chains to their SIFTS accessions. Distances in the 3.7 Å model describe adjacency. [5XTD coordinates](https://files.rcsb.org/download/5XTD.cif.gz)

| Accession | Protein | Author chain | Minimum distance (Å) |
|---|---|---|---:|
| P03905 | NU4M_HUMAN | r | 2.11 |
| P03915 | NU5M_HUMAN | l | 3.26 |
| O96000 | NDUBA_HUMAN | d | 2.25 |
| Q9NX14 | NDUBB_HUMAN | e | 2.24 |
| O00217 | NDUS8_HUMAN | B | 48.14 |

## Human Protein Atlas

Immunofluorescent staining of human cell line U2OS shows localization to nucleoplasm and mitochondria. [Antibody HPA005640, human ICC/IF](https://www.proteinatlas.org/ENSG00000136521.xml)

## MitoCoP

The table record above was read from the human MitoCoP gene set in Table S1B. [Morgenstern et al., Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx)

## Knockout proteomics

The front matter gives selected median log2 ratios from the NDUFB5 knockout column in Stroud et al. Table S7. The NDUFB5 signal is a protein group shared by two isoforms. [Supplementary workbook](https://static-content.springer.com/esm/art%3A10.1038%2Fnature19754/MediaObjects/41586_2016_BFnature19754_MOESM333_ESM.xlsx)
