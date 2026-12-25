# Leishmania major ribosomal protein eS8

## Two loci encode the same protein

Bard and Janeczko reported the S8 locus in *Leishmania*. Their sequence record X62942.1 identifies the source as `/organism="Leishmania major"` and `/strain="LT252"`. I compared the two CDS translations (CAA44714.1 and CAA44715.1) with P25204. Each matches all 220 residues. The Friedlin reference names are RPS8A (LmjF24.2070) and RPS8B (LmjF24.2080). The protein sequence cannot distinguish the copy of origin. [PMID:1741265, “Sequence and genomic locus of a Leishmania protein homologous to rat ribosomal protein S8.”](https://pubmed.ncbi.nlm.nih.gov/1741265/) · [Deposited sequence X62942.1](https://www.ncbi.nlm.nih.gov/nuccore/X62942.1) · [UniProt P25204](https://www.uniprot.org/uniprotkb/P25204/entry)

## The parental 80S structure

Rajan and colleagues compared parental and snoRNA-mutant ribosomes. “To understand the structural implication of Ψ512 on the ribosome, we studied the 3D structure of L. major ribosomes using cryo-EM. Intact vacant 80S ribosomes were purified from cells expressing Cas9 (PS), and from LM32Cs3H1 sKO cells and subjected to cryo-EM data collection.” The parental structure is 8OVJ. Entity 37 is “40S ribosomal protein S8” from “Leishmania major strain Friedlin”. Its polymer sequence matches P25204 across residues 1–220 (author chain SK, label chain KA). This establishes membership in the mature small subunit for the shared protein. The sequence range is the deposited polymer length. [PMID:38722744, Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC11156624/) · [8OVJ entity 37](https://www.rcsb.org/structure/8OVJ) · [SIFTS chain mapping](https://www.ebi.ac.uk/pdbe/api/mappings/uniprot/8ovj)

## Localization of the two T. brucei donor fusions

Billington and colleagues imaged procyclic *T. brucei* SmOxP9 cells. “Trypanosoma brucei brucei TREU927 was selected for our protein localization database as it is the original genome strain72 with a high-quality reference genome supported by community annotation11,73. We used the SmOxP9 line, which expresses T7 polymerase and Tet repressor74.” “We generated cell lines and microscopy data in the procyclic life cycle stage by endogenous N- or C-terminal tagging, using the workflow outlined in the project announcement12.” The workbook reports the following complete localization calls. [PMID:36804636, Methods and Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC9981465/) · [Supplementary Data 2, TableS3](https://pmc-oa-opendata.s3.amazonaws.com/PMC9981465.1/41564_2022_1295_MOESM2_ESM.xlsx)

| TableS3 gene cell | Locus | Localization cell | Tag | Complete cell value |
|---|---|---|---|---|
| A5856 | Tb927.8.6150 | Y5856 | N-terminal | nucleolus[strong],cytoplasm[patchy] |
| A6191 | Tb927.8.6160 | Y6191 | N-terminal | cytoplasm[points],nucleolus |
| A6191 | Tb927.8.6160 | N6191 | C-terminal | cytoplasm |

Both donor names map to Q57YL6. The nucleolar call supports the transferred localization as peripheral to the mature ribosome. Assembly in the nucleolus is a possible interpretation of the ortholog signal. The atlas did not measure assembly or image the *L. major* protein. [Donor record](https://www.uniprot.org/uniprotkb/Q57YL6/entry) · [PMID:36804636, TableS3 cells above](https://pmc-oa-opendata.s3.amazonaws.com/PMC9981465.1/41564_2022_1295_MOESM2_ESM.xlsx)

## PANTHER mappings and literature search

All three deposited IBA annotations reach P25204. These are the original root gain rows from the PANTHER 19.0 PAINT release dated 2026-08-28. The gene phylogeny file records each seed's relationship to the target. [PAINT IBD.gaf](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/IBD.gaf)

```text
PANTHER	PTN008944674	PTN008944674		GO:0002181	GO_REF:0000033	IBD	PomBase:SPAC521.05	P			protein	taxon:	20251104	GO_Central
PANTHER	PTN008944674	PTN008944674		GO:0022627	GO_REF:0000033	IBD	PomBase:SPAC521.05|RGD:61910|SGD:S000000904|MGI:MGI:98166|SGD:S000000168|UniProtKB:P62241	C			protein	taxon:	20251104	GO_Central
PANTHER	PTN008944674	PTN008944674		GO:0003735	GO_REF:0000033	IBD	AGI_LocusCode:AT5G20290|SGD:S000000168|UniProtKB:P62241|AGI_LocusCode:AT5G59240|FB:FBgn0039713|SGD:S000000904|MGI:MGI:98166	F			protein	taxon:	20251104	GO_Central
```

Manual research covered the cloned S8 locus, the parental 80S structure, the tagged orthologs and the PAINT evidence. The Falcon and Perplexity runs were unavailable during the initial review.
