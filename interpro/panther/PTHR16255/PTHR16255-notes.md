# Scope of the RMD1/Sad1-interacting family

InterPro counts 10,289 matching proteins in 4,074 proteomes. The curated entries table contains ten reviewed proteins. The v20 PANTHER tree samples 166 leaves in 83 species and nine subfamilies. These three counts describe different populations.

PANTHER v20: PTN000417420 contains 44 SF1 leaves in 44 species (31 bilaterians, one choanoflagellate and 12 fungi).

The human gene extract uses PANTHER 19 and counts 43 species at this same node. Human Q9NWS8 is the sole PAINT seed in both releases. The fungal ortholog in SF1 is Mrx10 (Q05648). Rmd1 (Q03441, SF15) and Rmd8 (P43620, SF4) are separate budding-yeast paralogs. Arabidopsis RRG and RRL belong to SF16 and SF6. [PANTHER v20 tree](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR16255)

## Experimental evidence

Human fibroblast rescue supports mitochondrial translation. [PMID:25604853](https://pubmed.ncbi.nlm.nih.gov/25604853/) “The levels of mitochondrial ribosome proteins were reduced in patient fibroblasts, causing a translation defect, which was rescued by expression of the wild-type cDNA.”

The mouse heart phenotype concerns the abundance of mitoribosome proteins. [PMID:42875586](https://pubmed.ncbi.nlm.nih.gov/42875586/) “Quantitative proteomic analysis of Rmnd1N238S heart revealed extensive metabolic remodeling, with significant alterations in the abundance of mitoribosomal proteins and factors associated with mitoribosome maturation.”

The authors distinguish this measurement from a translation-rate assay. [PMID:42875586](https://pubmed.ncbi.nlm.nih.gov/42875586/) “Direct measurements of mitochondrial translation in mutant tissues will therefore be required to define the relative contribution of impaired protein synthesis to the in vivo phenotype.”

The cross-species localization result includes yeast. [PMID:23022099](https://pubmed.ncbi.nlm.nih.gov/23022099/) “We documented that the protein localizes to mitochondria in mammalian and yeast cells.”

MIOREX purification identifies ribosome associations. The reviewed Mrx10 record below identifies the family member. [PMID:25683707](https://pubmed.ncbi.nlm.nih.gov/25683707/) “Quantitative mass spectrometry revealed extensive interactions of ribosomes with factors involved in all the steps of posttranscriptional gene expression.”

The sporulation screen pertains to a different budding-yeast paralog. [PMID:12586695](https://pubmed.ncbi.nlm.nih.gov/12586695/) “We have used a single-gene deletion mutant bank to identify the genes required for meiosis and sporulation among 4323 nonessential Saccharomyces cerevisiae annotated open reading frames (ORFs).”

Arabidopsis RRG affects mitochondrial morphology and root development. [PMID:21984726](https://pubmed.ncbi.nlm.nih.gov/21984726/) “RRG is a mitochondria-localized protein conserved in plants and shares a DUF155 domain with proteins related to cell division in yeast, and rrg mutants displayed extensive vacuolization in mitochondria.”

Arabidopsis RRL has a distinct ABA-response phenotype. [PMID:26163700](https://pubmed.ncbi.nlm.nih.gov/26163700/) “In this study, disruption of RRL decreased ABA sensitivity whereas overexpression of RRL increased ABA sensitivity during seed germination and seedling growth.”

## Budding-yeast source records

[UniProt Mrx10, Q05648](https://www.uniprot.org/uniprotkb/Q05648/entry)

```
CC   -!- SUBUNIT: Associates with the mitochondrial ribosome.
CC       {ECO:0000269|PubMed:25683707}.
CC   -!- SUBCELLULAR LOCATION: Mitochondrion inner membrane
CC       {ECO:0000269|PubMed:23022099}; Single-pass membrane protein
CC       {ECO:0000255}.
```

[UniProt Rmd1, Q03441](https://www.uniprot.org/uniprotkb/Q03441/entry)

```
CC   -!- FUNCTION: Required for sporulation where it is believed to have a role
CC       in meiotic nuclear division. {ECO:0000269|PubMed:12586695}.
CC   -!- SUBCELLULAR LOCATION: Cytoplasm {ECO:0000269|PubMed:14562095}.
```

SGD phenotype 7754758: MRX10 / YDR282C | null | W303 | viable | PMID:23022099.

[SGD phenotype records](https://www.yeastgenome.org/backend/locus/YDR282C/phenotype_details)

The W303 null is viable. Viability and ribosome association alone cannot settle the direction of translational regulation. Figure S5 of PMID:23022099 is the relevant translation assay. A citable full-text or signed excerpt is still needed before treating that experiment as grounds to change PAINT.
