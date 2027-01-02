# IDH2 review notes

## 2026-11-29 family review

- Deep research was unavailable in this worktree because the provider list only exposed `claude_code`;
  the review therefore used the cached UniProt and GOA records, the PTHR11822 family review, fetched
  GOA publications, and cached Reactome events.
- IDH2 is the human mitochondrial matrix NADP-dependent isocitrate dehydrogenase. Yu et al. identify
  IDH2 as a mitochondrial matrix NADPH source whose acetylation at Lys-413 reduces activity and whose
  SIRT3-mediated deacetylation restores it [source: PMID:22416140 "The mitochondrial matrix protein isocitrate dehydrogenase 2 (IDH2) is a major source of NADPH"] [source: PMID:22416140 "Deacetylation by SIRT3 fully restored maximum IDH2 activity"].
- Reactome describes the IDH2 homodimer as a mitochondrial NADP-IDH that oxidizes isocitrate to
  alpha-oxoglutarate while reducing NADP+ to NADPH. Reactome also treats IDH2 as a major mitochondrial
  NADPH producer and notes that IDH2 may be accessory to, rather than the canonical mediator of, the
  TCA-cycle isocitrate-to-alpha-ketoglutarate step [source: Reactome:R-HSA-450984 "IDH2 is a major NADPH producer in the mitochondria"] [source: Reactome:R-HSA-450984 "IDH3 mediates the conversion of isocitrate to alpha-ketoglutarate in the TCA cycle"].
- The cytosol and peroxisome rows on IDH2 are compartment transfers from the extramitochondrial
  NADP-IDH branch and are removed. The bacterially seeded PTHR11822 TCA-cycle IBA is marked
  over-annotated because human IDH2 is mitochondrial and biochemically competent, but IDH3 is the
  canonical NAD-dependent human TCA-cycle enzyme.
- QuickGO was checked for mouse Idh2 (UniProtKB:P54071) compartment rows on 2026-11-29. GO:0005777
  peroxisome has an MGI IDA row from PMID:18275837 and a UniProt IEA row from
  GO_REF:0000117/ARBA:ARBA00028589; GO:0005829 cytosol has an MGI IDA row from PMID:18275837. These
  mouse compartment rows should not transfer to human mitochondrial IDH2 rather than being treated
  as a wrong-ortholog problem.
- Wild-type IDH2 R-2-hydroxyglutarate production was adjudicated under the promiscuous-activity
  policy. PMID:28263965 supports low D-2HG production from transfected wild-type IDH2 that rises with
  cell-permeable 2-oxoglutarate, but the output was far below oncogenic IDH1 R132H and the paper did
  not purify IDH2. I therefore treated UniProt P48735's curated second Rhea reaction as
  MARK_AS_OVER_ANNOTATED-tier rather than a physiological secondary activity warranting a new
  `(R)-2-hydroxyglutarate dehydrogenase activity` GO annotation.
