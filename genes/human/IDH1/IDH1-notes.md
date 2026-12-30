# IDH1 review notes

## 2026-11-29 family review

- Deep research was unavailable in this worktree because the provider list only exposed `claude_code`;
  the review therefore used the cached UniProt and GOA records, the PTHR11822 family review, fetched
  GOA publications, and cached Reactome events.
- IDH1 is the human cytosolic/peroxisomal NADP-dependent isocitrate dehydrogenase. Geisbrecht and
  Gould identified human PICD/IDH1 from the yeast peroxisomal IDP3 homolog, showed bacterially
  expressed protein catalyzed NADP-dependent oxidation of isocitrate to 2-oxoglutarate, and found the
  protein in human and rat liver cytoplasm and peroxisomes
  [source: PMID:10521434 "Kinetic studies on bacterially expressed PICD demonstrated that this enzyme catalyzed the oxidative decarboxylation of isocitrate to 2-oxoglutarate"] [source: PMID:10521434 "we found PICD in both peroxisomes and cytoplasm of human and rat liver cells"].
- Reactome curates separate cytosolic and peroxisomal IDH1 reactions that both use isocitrate and NADP+
  to form 2-oxoglutarate, CO2 and NADPH [source: Reactome:R-HSA-389540 "Cytosolic IDH1 (isocitrate dehydrogenase 1) homodimer catalyzes the reaction"] [source: Reactome:R-HSA-389550 "Peroxisomal IDH1 (isocitrate dehydrogenase 1) homodimer catalyzes the reaction"].
- The PTHR11822 family review is correct that PTN008982454 over-propagates the bacterial TCA-cycle
  role of NADP-ICD. Reactome explicitly notes that cytosolic IDH1 does not seem to be part of a
  cytosolic TCA cycle, so the human IDH1 `GO:0006099` IBA is removed while `GO:0004450`,
  `GO:0006102`, and `GO:0006739` are kept [source: Reactome:R-HSA-389540 "IDH1 doesn't seem to be part of a hypothetical cytosolic TCA cycle"].
- QuickGO was checked for mouse Idh1 (UniProtKB:O88844) compartment rows on 2026-11-29. GO:0005739
  mitochondrion has an MGI IDA row from PMID:18275837 and an MGI HDA row from PMID:18614015;
  GO:0005782 peroxisomal matrix has an MGI IDA row from PMID:18275837; GO:0005829 cytosol has MGI
  IDA rows from PMID:14327193, PMID:18275837, and PMID:12031902. PMID:18275837 is an abstract-only
  mouse IDP2/Idh1 compartment paper, `Dual compartmental localization and function of mammalian
  NADP+-specific isocitrate dehydrogenase in yeast`; it reports that mouse IDP2/Idh1 partitions
  between cytosolic and peroxisomal compartments when expressed in yeast and can compensate for yeast
  Idp2 and Idp3 loss. This mixed source is not a wrong ortholog, but its compartment rows should not
  overrule the reviewed human IDH1 cytosolic/peroxisomal record.
- Wild-type IDH1 R-2-hydroxyglutarate production was adjudicated under the promiscuous-activity
  policy. PMID:28263965 supports low D-2HG production by transfected wild-type IDH1 and by recombinant
  human IDH1 in phosphate buffer, but the output is about 50-100 fold lower than oncogenic IDH1 R132H;
  PMID:19935646 instead explicitly found no 2-oxoglutarate reduction by purified wild-type IDH1 under
  its assay conditions. I therefore treated the curated second Rhea reaction on UniProt O75874 as real
  but MARK_AS_OVER_ANNOTATED-tier, not a physiological secondary activity warranting a new
  `(R)-2-hydroxyglutarate dehydrogenase activity` GO annotation, and recorded a source defect against
  UniProt's PMID:19935646 evidence on that reaction.
