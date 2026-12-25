# Annotation sources for PP_4789

The released TreeGrafter rows for the ancestral node and the PA3983 leaf are reproduced below. [PANTHER 19.0, 28 August 2026](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz)

```text
PTHR22777:AN121	PTHR22777:SF17  GO:0005886;  	PTN000512581
PTHR22777:AN175	PTHR22777:SF27  GO:0005886;  	PTN002334352
```

The PA3983 IBA record gives the ancestral node and the source accessions. [QuickGO](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=UniProtKB%3AQ9HX36&goId=GO%3A0005886)

```json
{"geneProductId":"UniProtKB:Q9HX36","qualifier":"is_active_in","goId":"GO:0005886","goEvidence":"IBA","reference":"GO_REF:0000033","withFrom":[{"connectedXrefs":[{"db":"PANTHER","id":"PTN000512581"}]},{"connectedXrefs":[{"db":"UniProtKB","id":"P0AE45"}]},{"connectedXrefs":[{"db":"UniProtKB","id":"P37908"}]},{"connectedXrefs":[{"db":"UniProtKB","id":"P76389"}]}],"assignedBy":"GO_Central"}
```

The matching condition set and conclusion are excerpts from the main rule. [UniProt ARBA00028763](https://rest.uniprot.org/arba/ARBA00028763.json)

```json
{"conditions":[{"conditionValues":[{"value":"IPR005170"}],"type":"InterPro id","isNegative":false},{"conditionValues":[{"value":"IPR036318"}],"type":"InterPro id","isNegative":false}]}
{"annotationType":"ANNOTATION","dbReference":{"database":"GO","id":"GO:0016020","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}}
```

## InterPro domain matches in Q88DN5

Accession, entry name and residue interval(s) from the [Q88DN5 match record](https://www.ebi.ac.uk/interpro/api/entry/interpro/protein/uniprot/Q88DN5?page_size=200).

```text
IPR000644	CBS domain	63–127, 131–193
IPR005170	Transporter-associated domain	200–278
IPR016169	FAD-binding, type PCMH, subdomain 2	191–277
IPR036318	FAD-binding, type PCMH-like superfamily	198–277
```

The [IPR036318 entry](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR036318/) describes the pocket in PCMH-type flavoproteins.

```text
The two subdomains accommodate the FAD cofactor between them [[cite:PUB00043766]].
```

## Salmonella corC locus

Selected fields from [Swiss-Prot P0A2L3, entry version 108](https://rest.uniprot.org/unisave/P0A2L3?versions=108&format=txt) identify the LT2 gene and its deposited coding sequence ([GenBank AF085347](https://www.ncbi.nlm.nih.gov/nuccore/AF085347)).

```text
GN   Name=corC {ECO:0000303|PubMed:1779764}; OrderedLocusNames=STM0667;
OS   Salmonella typhimurium (strain LT2 / SGSC1412 / ATCC 700720).
DR   EMBL; AF085347; AAC36474.1; -; Genomic_DNA.
DR   PANTHER; PTHR22777:SF27; MAGNESIUM AND COBALT EFFLUX PROTEIN CORC; 1.
```
