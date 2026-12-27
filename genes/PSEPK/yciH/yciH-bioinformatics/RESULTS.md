# YciH domain and annotation sources

Within Q88QC8 residues 52–115, P08245 aligns at 64 of 64 positions with 34 identities.

Within Q88QC8 residues 52–115, Q9HUX0 aligns at 64 of 64 positions with 48 identities.

Global protein alignments used BLOSUM62 with gap-open −10 and extension −0.5. Counts use paired residues inside the KT2440 PROSITE SUI1 interval. The inputs are UniProt Q88QC8, E. coli K-12 P08245 and PAO1 Q9HUX0.

The PANTHER tree places the July GOA graft at the PAO1 PA4840 leaf. The path from the family root is PTN000300443 → PTN001400373 → PTN001765308 → PTN001765310 → PTN002291944. The August 2026 export differs from the July GOA snapshot.

```text
PTHR12789:AN280	PTHR12789:SF0  GO:0002188;GO:0005737;GO:0043024;  PC00224;	PTN002291944
PANTHER	PTN000300443	PTN000300443		GO:0043024	GO_REF:0000033	IBD	UniProtKB:P08245	F
PANTHER	PTN000300443	PTN000300443		GO:0005737	GO_REF:0000033	IBD	UniProtKB:O43583	C
PANTHER	PTN000300443	PTN000300443		GO:0002188	GO_REF:0000033	IBD	FB:FBgn0030802|UniProtKB:O43583	P
```

[PANTHER tree](https://pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR12789) · [PAINT 19.0 export](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/)

The InterPro2GO mappings behind the other two rows are recorded in the repository mapping file.

```text
InterPro:IPR001950 SUI1 domain > GO:translation initiation factor activity ; GO:0003743
InterPro:IPR001950 SUI1 domain > GO:translational initiation ; GO:0006413
InterPro:IPR005872 Archaeal/bacterial translation initiation factor SUI1 > GO:translation initiation factor activity ; GO:0003743
InterPro:IPR036877 SUI1 domain superfamily > GO:translation initiation factor activity ; GO:0003743
InterPro:IPR036877 SUI1 domain superfamily > GO:translational initiation ; GO:0006413
```

To reproduce the alignment counts, download the [P08245](https://rest.uniprot.org/uniprotkb/P08245.txt) and [Q9HUX0](https://rest.uniprot.org/uniprotkb/Q9HUX0.txt) UniProt text records and run `python check_domains.py P08245.txt Q9HUX0.txt` from this directory with Biopython.

The IPR005872 entry describes the scope as archaeal and bacterial. Its description states “The function of non-eukaryotic family members is unclear.” and its GO cross-reference lists GO:0003743. [InterPro IPR005872](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR005872/)

QuickGO defines GO:0001731 as joining the small ribosomal subunit, ternary complex and mRNA. Its taxon constraint is only_in_taxon cellular organisms (NCBITaxon:131567). [QuickGO taxon constraints](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0001731/constraints)
