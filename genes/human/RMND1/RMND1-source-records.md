# Human RMND1 source records

Records checked on 2026-12-28.

## Mitochondrial localization

Table S1B, row 896 (columns A–D): 10948 | Q9NWS8 | RMND1 | 1 (MitoCoP).

Table S1A, row 1006: Q9NWS8 | RMND1 | Membrane-associated [%] 97.40247 | Carbonate: # valid ratios 2.

Table S1A, row 1006 (Q9NWS8, RMND1): Integral [%] 94.08072 | Carbonate: # valid ratios 2 | Membrane-associated [%] 97.40247 | Sonication: # valid ratios 4.

The values are from Morgenstern et al. (PMID:34800366). Table S1A lists protein groups, and Table S1B lists the high-confidence mitochondrial set. The membrane fraction does not distinguish inner and outer membranes. [Supplementary Table S1](https://ars.els-cdn.com/content/image/1-s2.0-S1550413121005295-mmc2.xlsx)

SHA256 of Table S1: 10690847c50567e11055d474fbe265fe5d699384f38437acd95734f0a87a9183

Human MitoCarta3.0, gene 55005: RMND1 | Q9NWS8 | MitoCarta3.0_SubMitoLocalization MIM.

MIM denotes mitochondrial inner membrane. This inventory integrates prior evidence. [Human MitoCarta3.0 workbook](https://sites.broadinstitute.org/files/mitocarta/files/documents/human.mitocarta3.0.xls)

HPA031397 (Supported): A-431, mitochondria; MCF-7, mitochondria; U2OS, mitochondria.

These are three human cell lines stained with one antibody. [Human Protein Atlas XML](https://www.proteinatlas.org/ENSG00000155906.xml)

## Mapping provenance

UniProtKB-SubCell:SL-0173 Mitochondrion > GO:mitochondrion ; GO:0005739

[UniProt subcellular location mapping](https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go)

ARBA00026962 condition set 32 requires IPR003734, IPR051624 and Eukaryota (2759). Q9NWS8 carries both entries and meets the taxonomic condition. [UniProt rule](https://rest.uniprot.org/arba/ARBA00026962.json)

## Human interaction experiments

[IntAct MITAB records](https://www.ebi.ac.uk/Tools/webservices/psicquic/intact/webservices/current/search/query/id:Q9NWS8?format=tab27)

EBI-10585750 | RMND1 (Q9NWS8) | FAM9B (Q8IZU0) | PMID:25416956 | validated two hybrid

EBI-21746422 | RMND1 (Q9NWS8) | GALNT6 (Q8NCL4) | PMID:28514442 | anti tag coimmunoprecipitation

EBI-21842948 | RMND1 (Q9NWS8) | DNAJC1 (Q96KC8) | PMID:28514442 | anti tag coimmunoprecipitation

EBI-54674435 | RMND1 (Q9NWS8) | GALNT6 (Q8NCL4) | PMID:33961781 | anti tag coimmunoprecipitation

EBI-54801816 | RMND1 (Q9NWS8) | DNAJC1 (Q96KC8) | PMID:33961781 | anti tag coimmunoprecipitation

## Interaction data released by the authors

Rolland et al. (PMID:25416956), HI-II-14 (Table S2G). The Ensembl pair is RMND1 (ENSG00000155906) and FAM9B (ENSG00000177138). [Author dataset](https://interactome-atlas.org/data/HI-II-14.tsv)

```tsv
ENSG00000155906	ENSG00000177138
```

Huttlin et al. (PMID:28514442), BioPlex 2.0. Each row gives the bait and prey accessions, gene symbols and interaction score. [Author dataset](https://bioplex.hms.harvard.edu/data/BioPlex_interactionList_v4a.tsv)

```tsv
GeneA	GeneB	UniprotA	UniprotB	SymbolA	SymbolB	p(Wrong)	p(No Interaction)	p(Interaction)
64215	55005	Q96KC8	Q9NWS8	DNAJC1	RMND1	3.94437120597484e-6	0.0147403089338755	0.985255746694918
11226	55005	Q8NCL4	Q9NWS8	GALNT6	RMND1	0.0000154429923424346	0.0539907395325595	0.945993817475098
```

Huttlin et al. (PMID:33961781), BioPlex 3.0. Each row gives the bait and prey accessions, gene symbols and interaction score. [Author dataset](https://bioplex.hms.harvard.edu/data/BioPlex_293T_Network_10K_Dec_2019.tsv)

```tsv
"GeneA"	"GeneB"	"UniprotA"	"UniprotB"	"SymbolA"	"SymbolB"	"pW"	"pNI"	"pInt"
"64215"	"55005"	"Q96KC8"	"Q9NWS8"	"DNAJC1"	"RMND1"	1.95755460313177e-7	0.0328753243875194	0.96712447985702
"11226"	"55005"	"Q8NCL4"	"Q9NWS8"	"GALNT6"	"RMND1"	1.73809704299705e-7	0.108217006560961	0.891782819629335
```
