# Leishmania major eL18

## Two Friedlin loci encode the same polypeptide

Ivens and colleagues sequenced the Friedlin reference genome. “We have sequenced the 36 chromosomes of the 32.8-megabase haploid genome of Leishmania major (Friedlin strain) and predict 911 RNA genes, 39 pseudogenes, and 8272 protein-coding genes, of which 36% can be ascribed a putative function.” The linked translations identify LMJF_13_0560 (CAJ02600.1) and LMJF_36_4510 (CAJ09418.1). Each is described as “putative 60S ribosomal protein L18” in its sequence record. I compared both products with Q4QG98 and found 198 identical residues out of 198 in each. A protein sequence or structural chain shared by both loci cannot identify the copy of origin. [PMID:16020728, abstract](https://pubmed.ncbi.nlm.nih.gov/16020728/) · [CAJ02600.1](https://www.ncbi.nlm.nih.gov/protein/CAJ02600.1) · [CAJ09418.1](https://www.ncbi.nlm.nih.gov/protein/CAJ09418.1)

## Structural assignment

Rajan et al. compared parental and snoRNA-mutant *L. major* ribosomes. “To understand the structural implication of Ψ512 on the ribosome, we studied the 3D structure of L. major ribosomes using cryo-EM. Intact vacant 80S ribosomes were purified from cells expressing Cas9 (PS), and from LM32Cs3H1 sKO cells and subjected to cryo-EM data collection.” The parental structure 8OVJ assigns entity 23 to 60S ribosomal protein L18. Its sequence matches the 198 residues of Q4QG98. The mmCIF records below give the structure title, entity and chain alignment. P is the author chain and W is the label chain. The sequence range describes the deposited polymer, including any residues without resolved density. [PMID:38722744, Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC11156624/) · [8OVJ mmCIF](https://files.rcsb.org/download/8OVJ.cif) · [Entity 23](https://data.rcsb.org/rest/v1/core/polymer_entity/8OVJ/23)

```text
_struct.title                        'CRYO-EM STRUCTURE OF LEISHMANIA MAJOR 80S RIBOSOME : PARENTAL STRAIN'
23 polymer     nat '60S ribosomal protein L18'                                    22071.080  1   ? ? ? ?
23 23 8OVJ P  1 ? 198  ? Q4QG98     1       ? 198     ? 1 198
```

A second deposition, 8A3W, assigns Q4QG98 residues 1–198 to entity 51 (author P, label YA) with SIFTS identity 1.0. [8A3W wild-type 80S structure](https://www.rcsb.org/structure/8A3W) · [8A3W SIFTS mapping](https://www.ebi.ac.uk/pdbe/api/mappings/uniprot/8a3w)

## What the ortholog images show

Billington et al. describe their microscopy strain and tag orientations. “Trypanosoma brucei brucei TREU927 was selected for our protein localization database as it is the original genome strain72 with a high-quality reference genome supported by community annotation11,73. We used the SmOxP9 line, which expresses T7 polymerase and Tet repressor74.” “We generated cell lines and microscopy data in the procyclic life cycle stage by endogenous N- or C-terminal tagging, using the workflow outlined in the project announcement12.” TableS3 A5266 names Tb927.10.9880. Y5266, headed “N localisation”, reads “cytoplasm[patchy],nucleolus”. F5266, headed “C status”, reads “not attempted”. These cells support the transferred location from the procyclic *T. brucei* N-terminal fusion. They give no measurement of nucleolar assembly kinetics in *L. major*. [PMID:36804636, Methods and Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC9981465/) · [Supplementary Data 2, TableS3](https://pmc-oa-opendata.s3.amazonaws.com/PMC9981465.1/41564_2022_1295_MOESM2_ESM.xlsx)

## Electronic annotation sources

PANTHER 19.0 records three IBD gains at the same root in the 2026-08-28 release. Each reaches Q4QG98. The target lies outside the seed clades for cytoplasmic translation and cytosolic large subunit membership. The plant and animal structural-function seeds span the eukaryotic clade that includes the target. The species-specific chain independently supports all three assignments. [PAINT IBD.gaf](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/IBD.gaf) · [Q4QG98 tree placement](RPL18-A-phylo.yaml) · [Parental structure](https://www.rcsb.org/structure/8OVJ)

```text
PANTHER	PTN000859219	PTN000859219		GO:0022625	GO_REF:0000033	IBD	SGD:S000005480|SGD:S000005245|PomBase:SPAPB17E12.13|MGI:MGI:98003|RGD:621182|UniProtKB:Q07020	C			protein	taxon:	20250902	GO_Central
PANTHER	PTN000859219	PTN000859219		GO:0003735	GO_REF:0000033	IBD	AGI_LocusCode:AT3G05590|FB:FBgn0035753|AGI_LocusCode:AT5G27850|MGI:MGI:98003|UniProtKB:Q07020	F			protein	taxon:	20250902	GO_Central
PANTHER	PTN000859219	PTN000859219		GO:0002181	GO_REF:0000033	IBD	UniProtKB:Q07020|MGI:MGI:98003	P			protein	taxon:	20251218	GO_Central
```

ARBA00026971 matches Q4QG98 on two InterPro signatures, PTHR10934:SF2 and Eukaryota. Its output is the broad cytoplasm term. The matching condition set and output object appear below, followed by the UniProt location mapping. [ARBA source JSON](https://rest.uniprot.org/arba/ARBA00026971.json) · [UniProt location mapping](https://rest.uniprot.org/locations/stream?query=id%3ASL-0086&format=tsv&fields=id,name,gene_ontologies)

```text
{"conditions":[{"conditionValues":[{"value":"IPR000039"}],"type":"InterPro id","isNegative":false},{"conditionValues":[{"value":"IPR021131"}],"type":"InterPro id","isNegative":false},{"conditionValues":[{"value":"PTHR10934:SF2"}],"type":"PANTHER id","isNegative":false},{"conditionValues":[{"value":"Eukaryota","cvId":"2759"}],"type":"taxon","isNegative":false}]}
{"annotationType":"ANNOTATION","dbReference":{"database":"GO","id":"GO:0005737","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}}
SL-0086	Cytoplasm	GO:0005737:cytoplasm
```

Manual research covered Q4QG98, both locus identifiers, eL18 and 60S ribosomal protein L18. I checked the genomic translations, ribosome depositions, donor microscopy, InterPro2GO and PAINT. Falcon and the Perplexity fallback were unavailable during the initial review.
