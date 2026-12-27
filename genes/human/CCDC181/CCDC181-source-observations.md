# CCDC181 sequence and annotation sources

## Ortholog comparison

PANTHER 19.0 ungapped leaf proteins were globally aligned to mouse Q80ZU5 with BLOSUM62 (gap open −10, extend −0.5). Counts refer to mouse residues 393–448 inclusive, the overlap of the two fragments that co-sedimented with polymerized microtubules. This is a comparison of a region implicated by truncation, not a minimal binding-site assignment.

Within PTN002682605, 21 leaves align across 50–56 of the 56 mouse positions, with 20–56 identities.

| PANTHER leaf | Identical / 56 | Aligned / 56 |
|---|---:|---:|
| HUMAN / HGNC=28051 / UniProtKB=Q5TID7 | 51 | 56 |
| PANTR / Ensembl=ENSPTRG00000001657.5 / UniProtKB=H2Q0K2 | 50 | 55 |
| GORGO / Ensembl=ENSGGOG00000026920.2 / UniProtKB=A0A2I2YQN5 | 49 | 55 |
| MACMU / Ensembl=ENSMMUG00000000065.4 / UniProtKB=A0A5F7ZBE6 | 51 | 55 |
| MOUSE / MGI=MGI=1922145 / UniProtKB=Q80ZU5 | 56 | 56 |
| RAT / RGD=1309708 / UniProtKB=Q6AYN9 | 56 | 56 |
| BOVIN / Ensembl=ENSBTAG00000020264.5 / UniProtKB=F1MKX2 | 50 | 55 |
| PIG / Ensembl=ENSSSCG00000028804.4 / UniProtKB=A0A287AG09 | 49 | 56 |
| HORSE / Ensembl=ENSECAG00000008361.4 / UniProtKB=F6UCK7 | 50 | 55 |
| FELCA / Ensembl=ENSFCAG00000007710.5 / UniProtKB=M3W875 | 51 | 56 |
| CANLF / Ensembl=ENSCAFG00845002455.1 / UniProtKB=A0A8I3MT62 | 52 | 56 |
| MONDO / Ensembl=ENSMODG00000003052.4 / UniProtKB=F6PNZ1 | 47 | 56 |
| ORNAN / Ensembl=ENSOANG00000000862.4 / UniProtKB=A0A6I8N8B9 | 20 | 50 |
| CHICK / Ensembl=ENSGALG00010005279.1 / UniProtKB=A0A8V0XK52 | 30 | 56 |
| ANOCA / Ensembl=ENSACAG00000010560.4 / UniProtKB=G1KK94 | 33 | 56 |
| XENLA / Gene=LOC108709410 / UniProtKB=A0A1L8H6E8 | 29 | 50 |
| XENLA / Gene=ccdc181.L / UniProtKB=A0A1L8HF80 | 26 | 56 |
| XENTR / Xenbase=XB-GENE-972794 / UniProtKB=A0A8J0SYK6 | 23 | 56 |
| ORYLA / Ensembl=ENSORLG00000005615.2 / UniProtKB=H2LLY8 | 20 | 56 |
| DANRE / ZFIN=ZDB-GENE-060503-312 / UniProtKB=Q1LY09 | 20 | 56 |
| LEPOC / Ensembl=ENSLOCG00000010088.1 / UniProtKB=W5MVD0 | 25 | 56 |
| CIOIN / Ensembl=ENSCING00000015965.2 / UniProtKB=F6X3J8 | 15 | 47 |
| BRAFL / Gene=LOC118422600 / UniProtKB=A0A9J7N0W8 | 27 | 56 |
| STRPU / EnsemblGenome=LOC576738 / UniProtKB=A0A7M7PG38 | 12 | 55 |
| DROME / FlyBase=FBgn0035286 / UniProtKB=M9MRP4 | 12 | 29 |
| NEMVE / EnsemblGenome=NEMVEDRAFT_v1g244169 / UniProtKB=A7SBR4 | 15 | 56 |
| TRIAD / EnsemblGenome=TriadG56966 / UniProtKB=B3RX22 | 13 | 49 |

## Source mappings

GO external2go records (interpro2go and uniprotkb_sl2go) for the identifiers in the human annotation file.

```
InterPro:IPR026687 Coiled-coil domain-containing protein 181 > GO:microtubule binding ; GO:0008017
UniProtKB-SubCell:SL-0066 Cilium > GO:cilium ; GO:0005929
UniProtKB-SubCell:SL-0304 Cilium axoneme > GO:axoneme ; GO:0005930
UniProtKB-SubCell:SL-0090 Cytoskeleton > GO:cytoskeleton ; GO:0005856
UniProtKB-SubCell:SL-0117 Flagellum > GO:motile cilium ; GO:0031514
```

QuickGO experimental rows for the mouse donor UniProtKB:Q80ZU5 (annotation/downloadSearch, 2026-12-25). Human ENSMUSP WITH/FROM entries refer to this mouse product, not a second experiment.

```
GENE PRODUCT DB	GENE PRODUCT ID	SYMBOL	QUALIFIER	GO TERM	GO ASPECT	ECO ID	GO EVIDENCE CODE	REFERENCE	WITH/FROM	TAXON ID	ASSIGNED BY	ANNOTATION EXTENSION	DATE
UniProtKB	Q80ZU5	Ccdc181	enables	GO:0008017	F	ECO:0000314	IDA	PMID:28283191		10090	UniProt		20170428
UniProtKB	Q80ZU5	Ccdc181	involved_in	GO:0007286	P	ECO:0000315	IMP	PMID:39019207		10090	UniProt		20250428
UniProtKB	Q80ZU5	Ccdc181	involved_in	GO:0007286	P	ECO:0000315	IMP	PMID:39245650		10090	UniProt		20250428
UniProtKB	Q80ZU5	Ccdc181	involved_in	GO:0120316	P	ECO:0000315	IMP	PMID:39019207		10090	UniProt		20250428
UniProtKB	Q80ZU5	Ccdc181	involved_in	GO:1905198	P	ECO:0000315	IMP	PMID:39019207		10090	UniProt		20250428
UniProtKB	Q80ZU5	Ccdc181	involved_in	GO:1905198	P	ECO:0000315	IMP	PMID:39245650		10090	UniProt		20250428
UniProtKB	Q80ZU5	Ccdc181	located_in	GO:0002177	C	ECO:0000314	IDA	PMID:28283191		10090	UniProt		20170428
UniProtKB	Q80ZU5	Ccdc181	located_in	GO:0002177	C	ECO:0000314	IDA	PMID:39019207		10090	UniProt		20250428
UniProtKB	Q80ZU5	Ccdc181	located_in	GO:0002177	C	ECO:0000314	IDA	PMID:39245650		10090	UniProt		20250428
UniProtKB	Q80ZU5	Ccdc181	located_in	GO:0036126	C	ECO:0000314	IDA	PMID:28283191		10090	UniProt		20170428
UniProtKB	Q80ZU5	Ccdc181	located_in	GO:0036126	C	ECO:0000314	IDA	PMID:39019207		10090	UniProt		20250428
UniProtKB	Q80ZU5	Ccdc181	located_in	GO:0036126	C	ECO:0000314	IDA	PMID:39245650		10090	UniProt		20250428
```
