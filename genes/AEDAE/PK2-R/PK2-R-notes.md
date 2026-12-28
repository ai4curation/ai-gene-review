# Aedes aegypti PK2-R (PBAN receptor)

UniProt V9P4J1 links VectorBase AAEL019607 to the translation AGT80483.1 of cDNA KC155994. Lajevardi and Paluzzi identify KC155994.1 as PK2-R and EAT35008.1 as the other mosquito pyrokinin receptor, PK1-R. This accession match distinguishes the PBAN receptor assayed here from the diapause hormone receptor. [PMID:32528310, receptor identification](https://doi.org/10.3389/fphys.2020.00490)

UniProt also cautions that missing conserved residues limit PROSITE feature transfer. This concerns assignment of individual sequence features. The functional assay on the cloned receptor directly demonstrates peptide responsiveness. [UniProt V9P4J1](https://www.uniprot.org/uniprotkb/V9P4J1/entry) · [Lajevardi and Paluzzi, Figure 3](https://doi.org/10.3389/fphys.2020.00490)

## Receptor and ligand evidence

Choi et al. functionally expressed the Aedes PBAN and diapause hormone receptors. Their binding assays establish recognition of PBAN by PBAN-R. The accessible 2013 abstract reports both receptors together. The 2020 full text clarifies that the ligands in the 2013 experiments all came from the mosquito hugin precursor (AAEL012060). [PMID:23727337](https://pubmed.ncbi.nlm.nih.gov/23727337/) · [PMID:32528310, introduction](https://doi.org/10.3389/fphys.2020.00490)

In the 2020 study, cells expressing the Aedes PK2-R responded to two naturally occurring *Rhodnius prolixus* PK2 peptides. Their EC50 values were 17.47 nM (RhoprPK2a) and 8.54 nM (RhoprPK2b). The mosquito capa-derived PK1 was less potent (158 nM). These measurements identify the receptor's ligand class. PK2-R RNA was abundant in the adult female ileum and significantly enriched in reproductive organs relative to whole body. PK2b reduced contraction frequency in isolated ileum, but the experiment did not isolate the contribution of this receptor to that response. The staining localized peptide immunoreactivity, and the expression assays measured receptor transcripts. [PMID:32528310, Figures 1, 3 and 6](https://doi.org/10.3389/fphys.2020.00490)

## Automated assignments and candidate PAINT request

The InterPro2GO mapping assigns GO:0001607 to IPR005390. This term requires recognition of neuromedin U. Neither mosquito receptor paper establishes that specificity. GO:0036401 describes the experimentally measured pyrokinin receptor activity. [InterPro2GO snapshot](../../../rules/arba/_interpro2go.txt) · [GO:0001607](https://www.ebi.ac.uk/QuickGO/term/GO:0001607) · [GO:0036401](https://www.ebi.ac.uk/QuickGO/term/GO:0036401)

UniProt assigns PK2-R to PTHR24243:SF232. The PTHR24243 PAINT export records two IBD assertions at PTN002797693, GO:0008188 and GO:0007218, each with Drosophila PK2-R1 (FBgn0038140) among the seeds. The Aedes coverage diagnosis found no PAINT reference leaf, and V9P4J1 has only IEA rows. Ask PAINT to check inheritance of these two terms if AAEL019607 becomes eligible. Its current TreeGrafter evidence uses PTN000663868. The ligand-specific proposal in this review has independent experimental support. [PTHR24243 PAINT export](../../../interpro/panther/PTHR24243/PTHR24243-paint.tsv) · [Aedes coverage diagnosis](../../../projects/EUKARYOTIC_PATHOGENS/iba_zero_diagnosis.md) · [FlyBase PK2-R1](https://flybase.org/reports/FBgn0038140.html)

An experiment on the corn earworm PBAN receptor found a response to vertebrate neuromedin U. The distinction between the vertebrate and insect ligands is biologically relevant, but cross-species pharmacology cannot be excluded from taxonomy alone. There is no corresponding neuromedin U assay on Aedes V9P4J1 in the two Aedes studies. [Choi et al., corn earworm receptor study](https://pmc.ncbi.nlm.nih.gov/articles/PMC187832/)

## Source retrieval

QuickGO's annotation search returned eight rows for V9P4J1. Its optional GO-name lookup failed, so the rows were retrieved with gene names from QuickGO, their GO labels resolved by identifier through OLS, and the repository's TSV exporter and review seeder applied. Both primary publications were already cached. Falcon and Perplexity were unavailable in this environment. The literature assessment above uses the cached 2013 abstract and 2020 full text.
