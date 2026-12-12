# ZEB1 review notes

## 2026-11-29

- PANTHER `PTHR24391` contains the reviewed human proteins ZEB1/`P37275`,
  ZEB2/`O60315`, and HINFP/`Q9BQA5`. This T-Z review covers only the ZEB
  branch; HINFP is outside this lane. ZEB1 and ZEB2 inherit the PAINT
  `PTN001227065` DNA-binding transcription-factor, RNA-polymerase-II
  transcription-regulation, and nuclear-location assertions, and no PAINT loss
  applies to either human ZEB1 or human ZEB2.
- Falcon and Perplexity deep research were unavailable in this checkout, so the
  review used manual notes from the cached GOA publications, the UniProt
  records, PANTHER PAINT metadata, HPA subcellular calls, and Reactome event
  records.
- ZEB1 is a paired C2H2 zinc-finger E-box-binding transcriptional repressor
  that binds E-box-containing RNA polymerase II promoters and recruits
  chromatin-remodeling or corepressor factors such as SMARCA4/BRG1, CTBP1/2,
  SETD8, MPHOSPH8, and TLE1-HDAC1/2 to repress target genes including CDH1.
- The Human Protein Atlas v26 ZEB1 subcellular page reports `Localized to the
  Nucleoplasm (supported)` as the main location and `In addition localized to
  the Nucleoli (supported)` as an additional location, with overall reliability
  `Supported`.
- A 2026-11-29 spot check of Reactome ContentService `data/query` responses
  verified that R-HSA-6790036, R-HSA-9764741, R-HSA-9764786, R-HSA-9765850,
  R-HSA-9765973, and R-HSA-9930711 each have `compartment.displayName =
  nucleoplasm`, while R-HSA-9765791 and R-HSA-9926528 have both `cytosol` and
  `nucleoplasm` compartments.
- ZEB1's endothelial and neuronal annotations are supported, but they describe
  lineage-specific outcomes of its transcriptional repression rather than a
  separate conserved molecular activity.
