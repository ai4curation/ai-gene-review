# AT1 evidence notes

TgAT1 is the ME49 protein A0A125YUW9 (TGME49_215940). Its four QuickGO rows are electronic. The UniProt feature export records 605 amino acids, nine predicted transmembrane helices and the InterPro matches. The versioned UniSave extract contains the family and SF9 statements. [UniProt features](AT1-source-evidence/A0A125YUW9-features.tsv) · [UniSave evidence](AT1-record-evidence.yaml)

## Location and transport

The UniProt topology prediction supports a membrane location for TgAT1. Jonas et al. established ER membrane transport for mammalian AT-1, and Nyonda et al. identified the parasite homolog. The cached passages support the family relationship but do not resolve the parasite membrane compartment. The ER membrane IEA therefore remains undecided. [UniProt features](AT1-source-evidence/A0A125YUW9-features.tsv) · [Jonas et al.](https://pubmed.ncbi.nlm.nih.gov/20826464/) · [Nyonda et al.](https://pubmed.ncbi.nlm.nih.gov/35621049/)

TgAT1 and human SLC33A1 (O00400) both belong to PTHR12778:SF9. Jonas et al. measured acetyl-CoA transport by the mammalian homolog. The broader IPR024371 signature also occurs in bacterial AmpG permeases, which fall in SF10. The evidence for a particular substrate therefore comes from SF9 and the mammalian assay. The direction of transport in the parasite remains open. [PANTHER members](../../../interpro/panther/PTHR12778/PTHR12778-entries.csv) · [Jonas et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC2939804/)

Nyonda et al. identified an AT1 homolog in T. gondii and found that global lysine and N-terminal acetylation persisted in its absence. Their acetylation measurements address the consequences of AT1 loss. They do not measure acetyl-CoA flux by the parasite protein. [Nyonda et al.](https://pubmed.ncbi.nlm.nih.gov/35621049/)

## PAINT coverage

The PTHR12778 snapshot assigns ER membrane, acetyl-CoA transporter activity and acetyl-CoA transmembrane transport to eukaryotic node PTN000299691, each seeded by human O00400. The ME49 export has no IBA row. Check whether a future ME49 reference-proteome leaf descends from this node before transferring those terms. [PAINT assertions](../../../interpro/panther/PTHR12778/PTHR12778-paint.tsv) · [ME49 taxon diagnostic](../../../projects/EUKARYOTIC_PATHOGENS/iba_zero_diagnosis.md)
