# Canonical histone H4 of T. brucei

Q57Z31 represents ten adjacent H4 loci, Tb927.5.4170 through Tb927.5.4260. The structure paper identifies the H4 reference sequence as “H4: Tb927.5.4170”. [PMID:37427792, Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC10450195/) · [UniProt entry, Gene names](Q57Z31-uniprot.txt)

## Nucleosome structure and DNA contacts

The authors observed DNA wrapped around the histone octamer, “compacting and bending DNA around the core of the histone octamer (Figure 1D).” [PMID:37427792, Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC10450195/)

The deposited alignment assigns both H4 chains to Q57Z31. The following two records are from the `_struct_ref_seq` loop. [PDB 8COM, mmCIF](https://files.rcsb.org/download/8COM.cif.gz)

```text
2  2 8COM B 1 ? 99  ? Q57Z31 2   ? 100 ? 1   99
6  2 8COM F 1 ? 99  ? Q57Z31 2   ? 100 ? 1   99
```

In 8COM, Arg75 (Q57Z31 Arg76) in H4 chain B contacts DNA chain I DG −33 (NH2–OP1, 2.72 Å). Lys77 (Q57Z31 Lys78) in H4 chain F contacts DNA chain I DG 27 (NZ–OP1, 2.38 Å). These are Euclidean distances between modeled atoms in the deposited structure, using author residue numbers. The four `_atom_site` records below give the Cartesian coordinates in ångströms. [PDB 8COM, mmCIF](https://files.rcsb.org/download/8COM.cif.gz)

```text
ATOM 1120  N NH2   . ARG B 2 75  ? 114.552 123.706 153.446 1.00 84.13  ? 75  ARG B NH2   1
ATOM 3867  N NZ    . LYS F 2 77  ? 150.862 105.262 121.892 1.00 76.37  ? 77  LYS F NZ    1
ATOM 6038  O OP1   . DG  I 5 40  ? 115.885 121.333 153.342 1.00 121.38 ? -33 DG  I OP1   1
ATOM 7278  O OP1   . DG  I 5 100 ? 152.152 103.989 120.353 1.00 113.74 ? 27  DG  I OP1   1
```

## Nuclear and extranuclear localization

Antibodies to endogenous H4K4 revealed “a punctate pattern throughout the nucleus, excluding only the nucleolus (Fig. 2).” The staining cannot distinguish free H4 from H4 bound to chromatin. [PMID:18179414, Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC2253726/)

Endogenous H4 fractionation gave a different result from the N-tag imaging. “No unmodified or acetylated H4 could be detected in the cytoplasmic fraction, suggesting that H4 is very rapidly imported into the nucleus (Fig. 5).” The authors checked the separation with enolase and RNA polymerase I. [PMID:18179414, Results and Fig. 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC2253726/)

GeneDB deposited two nucleoplasm rows, on 2016-08-14 and 2017-08-01. Neither row identifies a tagged locus. The GO definition excludes chromosomes from the nucleoplasm. [GO:0005654](https://www.ebi.ac.uk/QuickGO/term/GO:0005654)

TrypTag reports the locus and tagged terminus for each localization array below. Eight of ten H4 records have a call. Tb927.5.4190 and Tb927.5.4210 have none. These arrays identify the recorded constructs, with limited resolution among tandem duplicates. As the authors explain, “Generally, only one N- and one C-terminal tagging attempt was made for a set of genes that could not be uniquely targeted. This mostly affected genes that are found tandemly duplicated or in an array.” [PMID:36804636, Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC9981465/)

A search for Q57Z31 or canonical H4 with “transition zone” or “flagellar cytoplasm” recovered the atlas. I found no independent endogenous H4 localization at either ciliary site. The N and C records for Tb927.5.4200 give different distributions for the same reference locus.

[Tb927.5.4170](https://tryptag.org/database/Tb927.5.4170.json)

```text
Tb927.5.4170 | N | [{"localisation": "nucleoplasm"}]
```

[Tb927.5.4180](https://tryptag.org/database/Tb927.5.4180.json)

```text
Tb927.5.4180 | N | [{"localisation": "nucleoplasm", "modifiers": ["patchy"]}]
```

[Tb927.5.4200](https://tryptag.org/database/Tb927.5.4200.json)

```text
Tb927.5.4200 | N | [{"localisation": "cytoplasm", "modifiers": ["reticulated"]}, {"localisation": "flagellar cytoplasm", "modifiers": ["weak"]}]
Tb927.5.4200 | C | [{"localisation": "nucleoplasm"}]
```

[Tb927.5.4220](https://tryptag.org/database/Tb927.5.4220.json)

```text
Tb927.5.4220 | N | [{"localisation": "nucleoplasm", "modifiers": ["<10%"]}, {"localisation": "transition zone"}]
```

[Tb927.5.4230](https://tryptag.org/database/Tb927.5.4230.json)

```text
Tb927.5.4230 | N | [{"localisation": "nucleoplasm"}]
```

[Tb927.5.4240](https://tryptag.org/database/Tb927.5.4240.json)

```text
Tb927.5.4240 | N | [{"localisation": "nucleoplasm"}]
```

[Tb927.5.4250](https://tryptag.org/database/Tb927.5.4250.json)

```text
Tb927.5.4250 | N | [{"localisation": "cytoplasm"}, {"localisation": "nucleoplasm", "modifiers": ["<10%", "strong"]}, {"localisation": "flagellar cytoplasm"}, {"localisation": "nuclear lumen"}]
```

[Tb927.5.4260](https://tryptag.org/database/Tb927.5.4260.json)

```text
Tb927.5.4260 | N | [{"localisation": "nucleoplasm", "modifiers": ["75%"]}, {"localisation": "cytoplasm", "modifiers": ["25%"]}]
```

## Histone tail

Mandava et al. found that “the histone H4 N-terminus is heavily modified”. [PMID:17714803, abstract](https://pubmed.ncbi.nlm.nih.gov/17714803/)

Siegel et al. “generated highly specific antibodies to acetylated and unmodified H4K4.” They assign the reaction to HAT3. “Western blot analysis of the various cell lines indicated that HAT3 is responsible for H4K4 acetylation in BF and PF (Fig. 4A and Fig. S2).” [PMID:18179414, abstract and Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC2253726/)

UniProt numbers the mature chain from residue 2 (`CHAIN           2..100`). Mature Lys4 is residue 5 of the translated sequence. [UniProt Q57Z31, sequence features](Q57Z31-uniprot.txt)

## Annotation mappings

PANTHER 19.0 places Q57Z31 at PTN002235527 in PTHR10484:SF0. The three IBD assertions below are on the family root, PTN008499984. The release tree records no intervening loss along the path to Q57Z31, and the annotation export contains all three IBAs. The fields following each GO identifier give the reference, evidence code and supporting gene products. [PAINT release, 2026-08-28](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/IBD.gaf) · [H4 tree and donor placements](Q57Z31-phylo.yaml)

```text
PANTHER	PTN008499984	PTN008499984		GO:0005634	GO_REF:0000033	IBD	CGD:CAL0000174606|MGI:MGI:2140113|UniProtKB:Q587H6|FB:FBgn0001200|RGD:620814|SGD:S000000213|UniProtKB:P62805|UniProtKB:Q57Z31	C			protein	taxon:	20260528	GO_Central
PANTHER	PTN008499984	PTN008499984		GO:0006334	GO_REF:0000033	IBD	UniProtKB:P62805|FB:FBgn0001200	P			protein	taxon:	20250325	GO_Central
PANTHER	PTN008499984	PTN008499984		GO:0030527	GO_REF:0000033	IBD	UniProtKB:P62805|dictyBase:DDB_G0276863|UniProtKB:P62799	F			protein	taxon:	20250902	GO_Central
```

The UniProt subcellular-location vocabulary exports these two GO mappings. [UniProt location records, tabular export](https://rest.uniprot.org/locations/stream?query=%28id%3ASL-0191%20OR%20id%3ASL-0468%29&format=tsv&fields=id,name,gene_ontologies)

```text
Subcellular location ID	Name	Gene Ontologies
SL-0191	Nucleus	GO:0005634:nucleus
SL-0468	Chromosome	GO:0005694:chromosome
```

GeneDB cites PF00125 for its 2014 model-based nucleosome assembly row. The current Pfam entry names the family “Core histone H2A/H2B/H3/H4 domain” and has no GO terms assigned directly to the entry. Its integrated entry, IPR007125, maps to DNA binding. These are the relevant database fields and mapping, followed separately in the review by the experimental evidence for assembly. [Pfam PF00125](https://www.ebi.ac.uk/interpro/api/entry/pfam/PF00125/) · [InterPro2GO](../../../rules/arba/_interpro2go.txt)

```text
"go_terms":null,"source_database":"pfam","member_databases":null,"integrated":"IPR007125","hierarchy":null,"name":{"name":"Core histone H2A/H2B/H3/H4 domain","short":"Histone"}
```

The held review used manual literature and structure research when the automated providers were unavailable.
