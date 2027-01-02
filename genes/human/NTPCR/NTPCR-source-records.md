# NTPCR source records

## Human RNA interactome

Selected columns of the deposited Table S1, worksheet “identified proteins”, row 306. [Baltz et al., PMID:22681889, Table S1](https://ars.els-cdn.com/content/image/1-s2.0-S1097276512004376-mmc1.xls)

IPI | RefSeq | gene symbol | UniProt group | classification

IPI00514501 | NP_115700 | NTPCR | Q5TDF0;Q9BSD7;Q5TDE9 | candidate mRNA binder

## Human mitochondrial proteome

Selected columns of Table S1, worksheet “(B) MitoCoP (1,134 genes)”, row 771. [Morgenstern et al., PMID:34800366, Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx)

Protein Group IDs | Simplified protein IDs | Gene name | MitoCoP | MitoCoP identified/ validated | MitoCoP identified

9773 | Q9BSD7 | NTPCR | 1 | 1 | 1

## Nucleotide turnover

Turnover number (s⁻¹), maximum if reported, substrate, assay conditions, organism. BRENDA transcribes the human wild-type assays from Placzek et al. [BRENDA reference 688347, PMID:17291528](https://brenda.dsmz.de/literature.php?e=3.6.1.15&r=688347)

0.0073 | - | CTP | pH 7.0, 22°C, recombinant wild-type enzyme | Homo sapiens

0.0076 | - | GTP | pH 7.0, 22°C, recombinant wild-type enzyme | Homo sapiens

0.0086 | - | ATP | pH 7.0, 22°C, recombinant wild-type enzyme | Homo sapiens

## Vocabulary mappings

[InterPro2GO](https://current.geneontology.org/ontology/external2go/interpro2go) and [EC2GO](https://current.geneontology.org/ontology/external2go/ec2go)

InterPro:IPR004948 Nucleoside-triphosphatase, THEP1 type > GO:ribonucleoside triphosphate phosphatase activity ; GO:0017111

EC:3.6.1.15 > GO:ribonucleoside triphosphate phosphatase activity ; GO:0017111

[Rhea2GO](https://current.geneontology.org/ontology/external2go/rhea2go)

RHEA:13065 > GO:ATP hydrolysis activity ; GO:0016887

RHEA:19669 > GO:GTPase activity ; GO:0003924

RHEA:23680 > GO:ribonucleoside triphosphate phosphatase activity ; GO:0017111

RHEA:29387 > GO:CTPase activity ; GO:0043273

RHEA:65580 > GO:ribonucleoside triphosphate phosphatase activity ; GO:0017111

## Original annotation extension

The GO:0017111 experimental record has four alternative input/output pairs. [QuickGO annotations for Q9BSD7](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=Q9BSD7)

has_input(CHEBI:63527) AND has_output(CHEBI:61417) OR has_input(CHEBI:37563) AND has_output(CHEBI:58069) OR has_input(CHEBI:37565) AND has_output(CHEBI:58189) OR has_input(CHEBI:30616) AND has_output(CHEBI:456216)

## PANTHER 19.0 SF2 leaves

Leaf-to-subfamily assignments in the PANTHER 19.0 release were joined by accession to the UniProt records. [UniProtKB](https://www.uniprot.org/uniprotkb?query=A0A2K1JVB8%20OR%20A0A2K1KAT1%20OR%20A0A2R6XCL2%20OR%20A0A1Y1HRE5)

```tsv
Entry	Organism	Gene Names	Protein names
A0A2K1KAT1	Physcomitrium patens (Spreading-leaved earth moss) (Physcomitrella patens)	LOC112285047	AAA+ ATPase domain-containing protein
A0A2R6XCL2	Marchantia polymorpha (Common liverwort) (Marchantia aquatica)	MARPO_0023s0154	AAA+ ATPase domain-containing protein
A0A1Y1HRE5	Klebsormidium nitens (Green alga) (Ulothrix nitens)	KFL_000370030	Nucleoside-triphosphatase THEP1
A0A2K1JVB8	Physcomitrium patens (Spreading-leaved earth moss) (Physcomitrella patens)		AAA+ ATPase domain-containing protein
```
