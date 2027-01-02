# IspD in Plasmodium vivax Sal-1

## Enzyme and compartment

PVX_081425 encodes the Sal-1 IspD (UniProtKB A5K9U5). IspD transfers CMP from CTP to methylerythritol phosphate (MEP), yielding CDP-ME and diphosphate. This is reaction 3 in the MEP route to isoprenoid precursors. Saggu et al. measured enzyme activity in vitro and reported apicoplast staining of endogenous IspD in asexual blood-stage parasites from Indian clinical isolates. The imaging supports the compartment at species level. The isolate distinction matters when assigning evidence to the Sal-1 accession. [Primary study, PMID:29958953](https://doi.org/10.1016/j.gene.2018.06.084) · [MEP module, IspD reaction](../../../modules/mep_isoprenoid_precursor_biosynthesis.yaml)

The paper identifies KX176847 as the sequence used for its comparison with Sal-1. GenBank identifies it as isolate F4 and lists AQM52344.1 as the translated protein. On 2026-12-19 I compared the complete AQM52344.1 and A5K9U5 protein records by counting identical amino acids at corresponding positions. Their equal lengths allow this direct comparison. The published clinical series supports transfer to the Sal-1 homolog. The F4 sequence provides a representative comparison and does not identify the individual parasites imaged. [GenBank KX176847.1](https://www.ncbi.nlm.nih.gov/nuccore/KX176847.1) · [F4 protein](https://www.ncbi.nlm.nih.gov/protein/AQM52344.1) · [Sal-1 protein](https://www.uniprot.org/uniprotkb/A5K9U5/entry)

| Sal-1 protein | F4 protein | Sal-1 length | F4 length | Identical positions |
| --- | --- | ---: | ---: | ---: |
| A5K9U5 | AQM52344.1 | 618 | 618 | 615 |

## InterPro and PANTHER evidence

IPR018294 is the IspD conserved site. InterPro describes the reaction as “the formation of 4-diphosphocytidyl-2C-methyl-D-erythritol from CTP and 2C-methyl-D-erythritol 4-phosphate” and specifies “the third step of the deoxyxylulose-5-phosphate pathway (DXP) of isoprenoid biosynthesis”. This assignment resolves both the catalytic and pathway rows. IPR034683 covers IspD and TarI and supports their common cytidylyltransferase activity. [IspD conserved site](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR018294/) · [IspD/TarI domain](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR034683/)

The QuickGO export for A5K9U5 contains four IEA rows. The substrate-specific activity comes from TreeGrafter. The PANTHER 19.0 release-index query below returned the 3D7 IspD reference leaf. UniProt independently assigns Sal-1 IspD to the same subfamily. [PANTHER 19.0 release](https://data.pantherdb.org/ftp/downloads/TreeGrafter/PANTHER19.0_data.tar.gz) · [3D7 accession](https://www.uniprot.org/uniprotkb/Q8I273/entry)

```sql
SELECT l.accession, n.ptn, n.subfamily
FROM leaf AS l JOIN node AS n USING (family, an)
WHERE n.family = 'PTHR32125'
  AND (n.ptn = 'PTN001594058' OR l.accession IN ('Q8I273', 'A5K9U5'));
```

| Accession | Leaf | Subfamily |
| --- | --- | --- |
| Q8I273 | PTN001594058 | PTHR32125:SF4 |

PAINT already asserts GO:0050518 at root PTN000781812. The family review supports that activity in SF4 and recommends pruning its propagation to the distinct SF8 TarI enzymes. For Sal-1, a useful PAINT request is reference-taxon inclusion and verification of the terminal SF4 assignment. A new ancestral activity assertion would duplicate the existing one. [Family review](../../../interpro/panther/PTHR32125/PTHR32125-review.yaml) · [Sal-1 taxon audit](../../../projects/EUKARYOTIC_PATHOGENS/iba_zero_diagnosis.md)
