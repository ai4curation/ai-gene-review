# CMC4 source records

Checked 27 December 2026.

## Human Protein Atlas

[Human CMC4 subcellular record](https://www.proteinatlas.org/ENSG00000182712-CMC4/subcellular) and [v26 XML](https://www.proteinatlas.org/ENSG00000182712.xml). The human-cell assay and overall subcellular entry both have Supported validation.

HPA045866. Immunofluorescent staining of human cell line U2OS shows localization to mitochondria.

## UniProt localization mapping

UniProtKB-SubCell:SL-0173 Mitochondrion > GO:mitochondrion ; GO:0005739

[UniProtKB subcellular location to GO](https://ftp.ebi.ac.uk/pub/databases/GO/goa/external2go/uniprotkb_sl2go).

## Yeast PAINT seed

[Reviewed Saccharomyces cerevisiae Cmc4, Q3E7A9](https://www.uniprot.org/uniprotkb/Q3E7A9/entry).

GN   Name=CMC4; OrderedLocusNames=YMR194C-B;
OS   Saccharomyces cerevisiae (strain ATCC 204508 / S288c) (Baker's yeast).
CC   -!- SUBCELLULAR LOCATION: Mitochondrion intermembrane space
CC       {ECO:0000269|PubMed:19703468, ECO:0000269|PubMed:22984289}.
CC       Note=Imported into the mitochondria via the mitochondrial MIA40-ERV1
CC       machinery.
DR   SGD; S000028514; CMC4.

## Green branch

[Arabidopsis At1g09794](https://www.uniprot.org/uniprotkb/F4I2K8/entry) and [Chlamydomonas A8HS19](https://www.uniprot.org/uniprotkb/A8HS19/entry) were checked by exact accession in QuickGO. The Arabidopsis chloroplast row is an ISM. Neither accession had an experimental compartment row. The four human motif cysteine columns contain cysteine at all 55 reference tips. See the [alignment results](CMC4-bioinformatics/PTHR15590-cysteines.tsv) and [reproduction script](CMC4-bioinformatics/check_cysteines.py).

The Arabidopsis accession records its ordered locus name as follows.

GN   OrderedLocusNames=At1g09794 {ECO:0000313|EMBL:AEE28493.1};
