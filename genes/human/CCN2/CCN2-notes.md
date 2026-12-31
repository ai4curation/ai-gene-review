# CCN2 review notes

## Scope

CCN2 is the next Batch E matricellular target after the DCN and TGFB1 reviews.
This review keeps the PR restricted to the new `genes/human/CCN2` files plus its
per-PMID publication caches and history record.

## Evidence decisions

- `GO:0005178` integrin binding is retained for both the PAINT and Ensembl
  Compara rows. The most direct row for the CCN2 ortholog is the Fisp12/mouse
  CTGF platelet alpha(IIb)beta(3) solid-phase assay in PMID:10446209; human CCN2
  binding to fibronectin and alpha5beta1-dependent chondrocyte adhesion in
  PMID:16457822 supports the same extracellular adhesion biology but was not
  over-interpreted as a direct integrin-binding assay.
- The FN1 protein-binding row from PMID:16457822 is modified to `GO:0001968`
  fibronectin binding. The ESR1 and ESR2 rows from PMID:21629692 are modified to
  `GO:0030331` nuclear estrogen receptor binding because the paper reports CCN2
  interaction with the ER DNA-binding domain. The paper also shows that secreted
  CTGF, rather than a nonsecreted signal-peptide mutant, represses ER
  transcriptional activity, so the activity is kept as a secreted
  CCN2-to-estrogen-receptor signaling effect rather than evidence for
  plasma-membrane residence. The TSKU row from PMID:30232710 is removed under
  the generic protein-binding policy because no Tsukushi-specific binding term
  exists.
- The PMID:9927660 fibulin-1C row is suspicious because the paper's title and
  abstract are about NOVH/CCN3 binding fibulin 1C, not CCN2. Under the
  wrong-gene maintainer ruling, that is still only a `PROBABLE` source query
  because the local cache is abstract-only and cannot exclude a full-text CCN2
  comparison panel.
- The low-affinity IGF-binding row is marked over-annotated. PMID:9371786 shows
  recombinant CTGF/CCN2 can bind IGF-I and IGF-II in vitro, but its title and
  abstract place CCN2 among low-affinity IGFBP-related proteins and the review
  found no evidence that an IGF-dependent activity is a physiological CCN2 core
  function.
- The PMID:23825719 `GO:0140149` IDA row cites a CCN1/Cyr61 review. The paper
  contains only CCN2 family background, so the narrow interstitial-matrix
  component row was marked over-annotated and paired with a probable
  wrong-reference source defect.
- PMID:20008146 is abstract-only in the local cache even though the open full
  text is available elsewhere. Full-text reading confirmed that the paper
  assayed CTGF-stimulated ERK1/2 and JNK phosphorylation and JNK/MEK inhibitor
  effects on CTGF-induced alpha2AP expression. The ERK and JNK rows are
  therefore retained as non-core. For GO:0051496, the original Figure 2
  fibroblast assay still needs a cache-checkable record of the CTGF and
  α2-antiplasmin comparisons. An independent experiment in lung epithelial
  cultures establishes a secondary response to extracellular human CTGF.
  Figure 8D compares untreated cultures with cultures given recombinant protein
  and shows incorporation of induced α-smooth muscle actin into actin fibers.
  [source: PMID:23525012 "Furthermore, deconvoluted z-stack images (Fig. 8D,g–i) show that the induced aSMA is incorporated into the actin filament stress fibers."]
- The old PMID:10809757 TAS rows are also abstract-only. The extracellular
  matrix row is correct from other CCN2 evidence, but the plasma membrane,
  epidermis development, and response to wounding rows were not treated as
  verified by that abstract.
- CCN2 fits Batch E as a YAP/TAZ- and TGF-beta-linked transcriptional output and
  matricellular amplifier, not as a primary mechanotransduction sensor. The
  full-text PMID:20008146 fibrosis paper supports a CTGF -> alpha2AP -> ERK/JNK
  dermal-fibrosis axis with alpha2AP feeding back into TGF-beta expression.
  Reactome also places CCN2 as a YAP1/WWTR1 transcriptional target, consistent
  with the mechanobiology project's Hippo/YAP/TAZ output branch. Those axes are
  downstream outputs of mechanosensing rather than evidence for adding
  `detection of mechanical stimulus` to CCN2 itself.

## Cyclic stretch and CCN2 expression

Kanazawa et al. cultured skin-derived fibroblasts in collagen-coated elastic chambers. After 24 hours of cyclic stretch, CCN2 transcript and protein had both fallen [source: PMID:19863391 "Specifically, the CTGF mRNA and protein levels were 50% and 48% of the control levels, respectively."]. Thus, in this assay the mechanical stimulus decreased the amount of the matricellular protein. The readout was CCN2 production. The experiment leaves open whether CCN2 activity contributes to the cellular response and which upstream pathway controls its expression under this loading regimen.
