# ZEB2 review notes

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
- ZEB2 is a paired C2H2 zinc-finger transcriptional repressor that binds
  CACCT/E-box promoter elements and represses RNA-polymerase-II genes including
  CDH1 and MEOX2; it also acts in melanocyte and neural-crest developmental
  programs through transcriptional networks centered on MITF and ZEB1.
- The Human Protein Atlas v26 ZEB2 subcellular page reports `Localized to the
  Nucleoplasm (supported), Nucleoli (supported)` as the main location and
  `Plasma membrane (uncertain)` as an additional location, with overall
  reliability `Supported`.
- A 2026-11-29 spot check of Reactome ContentService `data/query` responses
  verified that R-HSA-9761025, R-HSA-9761027, and R-HSA-9765313 each have
  `compartment.displayName = nucleoplasm`.
- ZEB2's GOA rows for positive Wnt and TGF-beta receptor signaling derive from
  liver-cancer miR-498/ZEB2 perturbation readouts of beta-catenin, c-Myc,
  TGF-beta1, and phosphorylated SMAD2/3; they are indirect pathway readouts
  rather than evidence that ZEB2 executes those signaling pathways.
- A full-text PMC spot check of PMID:24769727 found that Zeb2-deficient
  melanocytes had significantly reduced Tyrp1, Tyr, Dct, Pmel, Mc1R, and Mitf
  mRNA, largely lacked tyrosinase activity and melanin in hair-bulb melanocytes,
  and regained pigmentation after transgenic Zeb2 rescue.
- The same full-text check found abnormal spherical melanosomes with irregular
  borders by electron microscopy in the few remaining pigmented ZEB2-deficient
  hair follicles, supporting a non-core melanosome-organization effect.
