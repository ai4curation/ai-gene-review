# PAINT evidence for Nmt1

The table reproduces columns 1–9 of the GO PAINT IBD GAF for PTN000146956. Select records whose second field is that node ID and retain the source identifiers in column 8. The three rows have different donor sets. The molecular-function set contains the Candida Genome Database record for the target itself. The cytosol set includes the budding yeast ortholog. The membrane-localization row cites human NMT1.

Source: [GO PAINT IBD annotations](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/IBD.gaf). The records below came from the locally retained IBD.gaf (PANTHER 19.0, generated 2026-08-28).

```tsv
PANTHER	PTN000146956	PTN000146956		GO:0005829	GO_REF:0000033	IBD	UniProtKB:O60551|UniProtKB:P30419|AGI_LocusCode:AT5G57020|SGD:S000004185	C
PANTHER	PTN000146956	PTN000146956		GO:0072657	GO_REF:0000033	IBD	UniProtKB:P30419	P
PANTHER	PTN000146956	PTN000146956		GO:0004379	GO_REF:0000033	IBD	UniProtKB:Q8ILW6|MGI:MGI:102579|UniProtKB:P30419|CGD:CAL0000201559|SGD:S000004185|UniProtKB:Q8TFN1|FB:FBgn0020392|AGI_LocusCode:AT5G57020|UniProtKB:O60551|UniProtKB:P31717	F
```

Run `python extract_ibd.py /path/to/IBD.gaf` to print the displayed fields. The target lineage and donor comparisons are in `../NMT1-phylo.yaml`.
