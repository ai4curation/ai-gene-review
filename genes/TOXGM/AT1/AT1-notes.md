# AT1 evidence notes

AT1 is the ME49 locus TGME49_215940 (UniProt A0A125YUW9). The original QuickGO export contains four electronic annotations. The UniSave entry version 33 matched the flat file returned by the gene fetcher byte for byte. The accompanying evidence snapshot identifies its source by URL and SHA-256 and retains the complete subcellular location, similarity and SF9 statements with their source line numbers. [UniSave version 33](https://rest.uniprot.org/unisave/A0A125YUW9?format=txt&versions=33) · [Record evidence](AT1-record-evidence.yaml)

## Localization and metabolism

Qin et al. observed colocalization with SERCA in tachyzoites (Figure 1e) and predicted nine membrane spans (Figure 1a). UniProt assigns ER membrane residence by curator inference. Its experimental location note allows two interpretations for the puncta observed by microscopy. They could lie within the ER or in unidentified structures very close to it. The identity of individual puncta remains open. [Qin et al., Results 2.1](https://pmc.ncbi.nlm.nih.gov/articles/PMC11557232/#s2-1) · [UniProt location evidence](AT1-record-evidence.yaml)

Loss of TgAT1 reduced fatty acid synthesis. This metabolic phenotype is consistent with a role in supplying acetyl-CoA to the ER. The study did not directly measure acetyl-CoA transport by TgAT1 or its direction. Both the microscopy and fatty acid excerpts in the review were checked against the machine-fetched full text. [Qin et al., Results 2.4](https://pmc.ncbi.nlm.nih.gov/articles/PMC11557232/#s2-4)

## Evidence for the transported substrate

TgAT1 and human SLC33A1 (O00400) both belong to PTHR12778:SF9. Jonas et al. measured acetyl-CoA transport by the mammalian protein. Bacterial AmpG belongs to SF10 in the same PANTHER family. The subfamily distinction matters because IPR024371 also maps the acetyl-CoA activity to AmpG, where the curated substrate is anhydromuropeptide. [TgAT1 subfamily](AT1-record-evidence.yaml) · [PANTHER members](../../../interpro/panther/PTHR12778/PTHR12778-entries.csv) · [Jonas et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC2939804/) · [AmpG annotation review](../../PSEAE/ampG/ampG-ai-review.yaml)

## PAINT coverage

The PTHR12778 PAINT snapshot assigns ER membrane, acetyl-CoA transporter activity and acetyl-CoA transmembrane transport to eukaryotic node PTN000299691, each seeded by human O00400. The ME49 export has no IBA row. Check whether a future ME49 reference-proteome leaf descends from this node before transferring those terms. [Family assertions](../../../interpro/panther/PTHR12778/PTHR12778-paint.tsv) · [ME49 taxon diagnostic](../../../projects/EUKARYOTIC_PATHOGENS/iba_zero_diagnosis.md)
