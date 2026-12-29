# AT1 evidence notes

TgAT1 is the ME49 protein A0A125YUW9 (TGME49_215940). Its four QuickGO rows are electronic. The UniProt feature export records 605 amino acids, nine predicted transmembrane helices and the InterPro matches. The versioned UniSave extract preserves the subcellular location and its evidence codes alongside the family and SF9 statements. [UniProt features](AT1-source-evidence/A0A125YUW9-features.tsv) · [UniSave evidence](AT1-record-evidence.yaml)

## Location and transport

Nyonda et al. identify TgAT1 in their Results section on AT1 conservation. Figure 3B attributes the ER assignment to the published organelle atlas. The text also cites earlier tagging work. Figure 3C shows predicted topology. These panels do not independently resolve which membrane contains TgAT1. The localization evidence needed for GO:0005789 is a primary observation that distinguishes the ER membrane from adjacent structures. [Nyonda et al., Results and Figure 3](https://archive-ouverte.unige.ch/unige:161148)

The UniSave entry distinguishes the inferred ER membrane assignment (ECO:0000305), predicted multipass topology (ECO:0000255) and experimental observation of puncta (ECO:0000269). Its note allows for puncta in the ER or in structures close to it. This is the source of the electronic mapping under review. Together with the predicted helices, the evidence supports the general membrane term. [UniSave evidence](AT1-record-evidence.yaml) · [UniProt features](AT1-source-evidence/A0A125YUW9-features.tsv)

Jonas et al. measured acetyl-CoA transport by human SLC33A1. Its subfamily, PTHR12778:SF9, also contains TgAT1 according to the parasite's versioned UniSave record. The six SF9 members in the reference-proteome snapshot are three mammalian SLC33A1 orthologs and three yeast proteins listed as uncharacterized. The broader InterPro signature also covers bacterial AmpG permeases in SF10. SF9 membership therefore supports acetyl-CoA as a candidate substrate. The parasite protein's transport direction and destination remain open. [Jonas et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC2939804/) · [PANTHER members](../../../interpro/panther/PTHR12778/PTHR12778-entries.csv) · [UniSave evidence](AT1-record-evidence.yaml)

Nyonda et al. found reduced fitness after loss of AT1 in both parasites. In T. gondii, global lysine and N-terminal acetylation persisted. These observations leave open how TgAT1 transport contributes to fitness. Neither endpoint measures substrate flux or localizes the transporter. [Nyonda et al.](https://doi.org/10.1242/jcs.259811)

## PAINT coverage

The PTHR12778 snapshot assigns ER membrane, acetyl-CoA transporter activity and acetyl-CoA transmembrane transport to eukaryotic node PTN000299691, each seeded by human O00400. The ME49 export has no IBA row. Check whether a future ME49 reference-proteome leaf descends from this node before transferring those terms. [PAINT assertions](../../../interpro/panther/PTHR12778/PTHR12778-paint.tsv) · [ME49 taxon diagnostic](../../../projects/EUKARYOTIC_PATHOGENS/iba_zero_diagnosis.md)
