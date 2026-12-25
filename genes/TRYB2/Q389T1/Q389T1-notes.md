# Canonical histone H2B in T. brucei TREU927

## Identity and structure

The Q389T1 entry groups canonical H2B products from the chromosome 10 array under the symbol Tb10.406.0330. The structure paper identifies the H2B sequence as “H2B: Tb927.10.10480”. [UniProtKB Q389T1](Q389T1-uniprot.txt) · [PMID:37427792, Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC10450195/)

In the reconstituted nucleosome, the authors localized a DNA contact to the H2A–H2B dimers: “A striking compensation mechanism occurs via H2A–H2B dimers at SHL3.5, whereby DNA binding is increased by a concentrated cluster of basic residues (Figure 5).” [PMID:37427792, Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC10450195/)

Both H2B chains map to reference residues 2–112. The following lines are the chain alignments and the four atom records used for the contact measurements. [PDB 8COM, deposited mmCIF](https://files.rcsb.org/download/8COM.cif.gz)

```text
4  4 8COM D 1 ? 111 ? Q389T1 2   ? 112 ? 1   111
8  4 8COM H 1 ? 111 ? Q389T1 2   ? 112 ? 1   111
```

In 8COM, H2B Arg34 (Q389T1 Arg35) in chain D contacts DNA chain I DC −52 (NH2–OP1, 2.81 Å). H2B Arg31 (Q389T1 Arg32) in chain H contacts DNA chain I DG 48 (NH2–OP2, 2.61 Å). These are distances between modeled atoms, using PDB author chain and residue identifiers.

```text
ATOM 2187  N NH2   . ARG D 4 34  ? 109.542 101.115 119.331 1.00 92.39  ? 34  ARG D NH2   1
ATOM 4890  N NH2   . ARG H 4 31  ? 151.014 133.415 157.789 1.00 71.17  ? 31  ARG H NH2   1
ATOM 5642  O OP1   . DC  I 5 21  ? 108.230 98.784  118.462 1.00 171.86 ? -52 DC  I OP1   1
ATOM 7710  O OP2   . DG  I 5 121 ? 150.010 132.021 159.753 1.00 109.63 ? 48  DG  I OP2   1
```

## Nuclear localization

Fourteen TrypTag locus records with accession Q389T1 report nucleoplasmic labeling. Tb927.10.10520 also has a nucleolar call. The neighboring Tb927.10.10515 record has neither an accession nor a localization call. None of the three dated GeneDB observations specifies the tagged locus. The atlas describes the constraint on these assignments: “Generally, only one N- and one C-terminal tagging attempt was made for a set of genes that could not be uniquely targeted. This mostly affected genes that are found tandemly duplicated or in an array.” [PMID:36804636, Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC9981465/)

[Tb927.10.10460](https://tryptag.org/database/Tb927.10.10460.json)

```text
Tb927.10.10460 | N | [{"localisation": "nucleoplasm"}]
```

[Tb927.10.10470](https://tryptag.org/database/Tb927.10.10470.json)

```text
Tb927.10.10470 | N | [{"localisation": "nucleoplasm"}]
```

[Tb927.10.10480](https://tryptag.org/database/Tb927.10.10480.json)

```text
Tb927.10.10480 | N | [{"localisation": "nucleoplasm"}]
```

[Tb927.10.10490](https://tryptag.org/database/Tb927.10.10490.json)

```text
Tb927.10.10490 | N | [{"localisation": "nucleoplasm"}]
```

[Tb927.10.10500](https://tryptag.org/database/Tb927.10.10500.json)

```text
Tb927.10.10500 | N | [{"localisation": "nucleoplasm", "modifiers": ["75%"]}]
```

[Tb927.10.10510](https://tryptag.org/database/Tb927.10.10510.json)

```text
Tb927.10.10510 | N | [{"localisation": "nucleoplasm"}]
```

[Tb927.10.10515](https://tryptag.org/database/Tb927.10.10515.json)

```text
Tb927.10.10515 | no terminal localization call
```

[Tb927.10.10520](https://tryptag.org/database/Tb927.10.10520.json)

```text
Tb927.10.10520 | N | [{"localisation": "nucleoplasm", "modifiers": ["75%"]}, {"localisation": "nucleolus", "modifiers": ["25%"]}]
```

[Tb927.10.10530](https://tryptag.org/database/Tb927.10.10530.json)

```text
Tb927.10.10530 | N | [{"localisation": "nucleoplasm"}]
```

[Tb927.10.10540](https://tryptag.org/database/Tb927.10.10540.json)

```text
Tb927.10.10540 | N | [{"localisation": "nucleoplasm"}]
```

[Tb927.10.10550](https://tryptag.org/database/Tb927.10.10550.json)

```text
Tb927.10.10550 | N | [{"localisation": "nucleoplasm"}]
```

[Tb927.10.10560](https://tryptag.org/database/Tb927.10.10560.json)

```text
Tb927.10.10560 | N | [{"localisation": "nucleoplasm"}]
```

[Tb927.10.10570](https://tryptag.org/database/Tb927.10.10570.json)

```text
Tb927.10.10570 | C | [{"localisation": "nucleoplasm"}]
```

[Tb927.10.10580](https://tryptag.org/database/Tb927.10.10580.json)

```text
Tb927.10.10580 | N | [{"localisation": "nucleoplasm", "modifiers": ["50%"]}]
```

[Tb927.10.10590](https://tryptag.org/database/Tb927.10.10590.json)

```text
Tb927.10.10590 | N | [{"localisation": "nucleoplasm"}]
```

## Ligand identity

Negreiros et al. recovered H2B from lysate using polymeric phosphate. They report “using polyP as bait we identified > 25 putative protein targets in cell lysates of both Trypanosoma cruzi and Trypanosoma brucei.” The assay leaves direct binding by isolated H2B unresolved. [PMID:30230089, abstract and Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC6281790/)

Table 1 identifies “histone H2B, putative” as “Tb427.10.10460” in the Lister 427 database. Below are the caption, column labels and H2B row as published. The letter suffixes on the headers refer to the table footnotes for scores, gene identifier, amino-acid length and isoelectric point. [PMID:30230089, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC6281790/#T1)

```text
Polyphosphate-binding proteins identified in Trypanosoma brucei.
Mascotscorea	Protein name	Gene IDb	aac	IPd
187/80	histone H2B, putative	Tb427.10.10460	112	12.29
```

## Histone phosphorylation

Jetton et al. tested recombinant H2B as a kinase substrate. “Both the recombinant TbH3 and TbH2B were phosphorylated by TbAUK1, but not by cell homogenates that lacked AU1-tagged TbAUK1 (AnTat).” This assay assigns the catalytic activity to TbAUK1. [PMID:19320832, Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC2697958/)

## Annotation mappings

Four PAINT gains at the root of PTHR23428 reach Q389T1 (leaf PTN002361849) through PTN000603808. The separate nucleosome gain is on its sister branch, PTN008599314. This placement accounts for the absence of a nucleosome IBA on Q389T1. [PANTHER 19.0, IBD.gaf, 2026-08-28](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/IBD.gaf) · [H2B phylogeny](Q389T1-phylo.yaml)

```text
PANTHER	PTN008599313	PTN008599313		GO:0003677	GO_REF:0000033	IBD	CGD:CAL0000199081|SGD:S000002632|RGD:3855	F			protein	taxon:	20250603	GO_Central
PANTHER	PTN008599314	PTN008599314		GO:0000786	GO_REF:0000033	IBD	UniProtKB:P06899|UniProtKB:Q96A08|UniProtKB:Q7Z2G1|MGI:MGI:2448375|UniProtKB:O60814|UniProtKB:P02281	C			protein	taxon:2759	20251220	GO_Central
PANTHER	PTN008599313	PTN008599313		GO:0030527	GO_REF:0000033	IBD	UniProtKB:P02281|UniProtKB:Q7Z2G1|UniProtKB:P06899	F			protein	taxon:	20250903	GO_Central
PANTHER	PTN008599313	PTN008599313		GO:0006325	GO_REF:0000033	IBD	UniProtKB:Q96A08|MGI:MGI:2448375|SGD:S000002632	P			protein	taxon:	20250603	GO_Central
PANTHER	PTN008599313	PTN008599313		GO:0005634	GO_REF:0000033	IBD	MGI:MGI:1925553|MGI:MGI:2448375|UniProtKB:Q389T1|dictyBase:DDB_G0286509|UniProtKB:Q93079|UniProtKB:Q99877|UniProtKB:P23754|MGI:MGI:1916632|UniProtKB:Q16778|UniProtKB:P06899|UniProtKB:P57053|UniProtKB:Q384T0|UniProtKB:P58876|UniProtKB:Q99879|UniProtKB:P33778|AGI_LocusCode:AT5G22880|UniProtKB:P23527|UniProtKB:O60814|UniProtKB:Q389S0|UniProtKB:Q7Z2G1|UniProtKB:Q8N257|UniProtKB:Q389S5|UniProtKB:Q99880	C			protein	taxon:	20260529	GO_Central
```

For the combined electronic nucleus row, Q389T1 matches the rule’s eukaryotic histone FunFam condition. The matched condition and GO output are excerpted from the rule record. [UniProt ARBA00026330, 2026-07-18](https://rest.uniprot.org/arba/ARBA00026330.json)

```text
{"conditions":[{"conditionValues":[{"value":"1.10.20.10:FF:000043"}],"type":"FunFam id","isNegative":false},{"conditionValues":[{"value":"Eukaryota","cvId":"2759"}],"type":"taxon","isNegative":false}]}
{"annotationType":"ANNOTATION","dbReference":{"database":"GO","id":"GO:0005634","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}}
```

The UniProt location vocabulary provides the second nucleus mapping and the chromosome mapping. [UniProt location export](https://rest.uniprot.org/locations/stream?query=%28id%3ASL-0191%20OR%20id%3ASL-0468%29&format=tsv&fields=id,name,gene_ontologies)

```text
Subcellular location ID	Name	Gene Ontologies
SL-0191	Nucleus	GO:0005634:nucleus
SL-0468	Chromosome	GO:0005694:chromosome
```

The automated providers returned no research report. The primary articles, structure, localization records and family phylogeny were reviewed manually.
