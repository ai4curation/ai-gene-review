# DORIP1 annotations across PANTHER releases

The PAN-GO functionome GAF and its IBD file were generated on 13 October 2025 with PANTHER 19.0 and GO dated 5 October 2025. The two human records reproduce the count on the Q4W4Y0 Swiss-Prot cross-reference. To reproduce the selection, filter GAF column 2 by exact accession Q4W4Y0 in the human export and by PTN002859977 in the ancestral export. [Human GAF](https://data.pantherdb.org/ftp/downloads/pango/functionome_release.gaf.gz) · [Ancestral GAF](https://data.pantherdb.org/ftp/downloads/pango/IBD.gaf)

Human IBA records

```text
UniProtKB	Q4W4Y0	DORIP1	involved_in	GO:0007212	GO_REF:0000033	IBA	PANTHER:PTN002859977|MGI:MGI:2685373	P	Dopamine receptor-interacting protein 1	DORIP1|C14orf28|DRIP1	protein	taxon:9606	20241126	GO_Central		UniProtKB:Q4W4Y0
UniProtKB	Q4W4Y0	DORIP1	involved_in	GO:0098989	GO_REF:0000033	IBA	PANTHER:PTN002859977|MGI:MGI:2685373	P	Dopamine receptor-interacting protein 1	DORIP1|C14orf28|DRIP1	protein	taxon:9606	20241126	GO_Central		UniProtKB:Q4W4Y0
```

IBD records on the Euteleostomi node (taxon 117571)

```text
PANTHER	PTN002859977	PTN002859977		GO:0019933	GO_REF:0000033	IBD	MGI:MGI:2685373	P			protein	taxon:117571	20241126	GO_Central
PANTHER	PTN002859977	PTN002859977		GO:0007212	GO_REF:0000033	IBD	MGI:MGI:2685373	P			protein	taxon:117571	20241126	GO_Central
PANTHER	PTN002859977	PTN002859977		GO:0098989	GO_REF:0000033	IBD	MGI:MGI:2685373	P			protein	taxon:117571	20241126	GO_Central
```

The project's later PAINT snapshot (paint-19.0-2026-08-28) yielded zero node-level assertions across the 35 nodes of PTHR35350. On 28 December 2026 the QuickGO annotation search for UniProtKB:Q4W4Y0 returned numberOfHits = 0, consistent with the header-only DORIP1-goa.tsv. These observations establish the release difference. The records give no reason for the change. [QuickGO accession query](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=UniProtKB%3AQ4W4Y0&limit=100)
