# MTOR review notes

Falcon deep research was attempted after `just fetch-gene human MTOR`, but the
local deep-research client reported that provider `falcon` was unavailable in
this runtime. This file therefore records the manual evidence synthesis used for
the review.

## Core model

- MTOR is the catalytic kinase subunit shared by mTORC1 and mTORC2. UniProt
  summarizes the two-complex split and records serine, threonine and putative
  tyrosine phosphotransferase reactions, with serine/threonine kinase activity
  as the overwhelming physiological activity.
- mTORC1 contains MTOR, RPTOR and MLST8, is recruited to the lysosomal membrane
  by amino-acid signaling, is activated by RHEB, and phosphorylates regulators
  of translation, autophagy, lysosome biogenesis and anabolic metabolism. The
  existing `mtor_complex_signaling` module and the production mTORC1 GO-CAMs
  model this as MTOR protein serine/threonine kinase activity in TORC1 signaling
  at the lysosomal membrane.
- mTORC2 contains MTOR, RICTOR, MAPKAP1, MLST8 and PRR5-family subunits, and
  phosphorylates AGC-family kinases including AKT, SGK1 and PKC. The existing
  mTORC2 GO-CAM models this as MTOR protein serine/threonine kinase activity in
  TORC2 signaling at the plasma membrane.
- The mTORC1/mTORC2 membership rows are kept, as are the exact TORC1 and TORC2
  process rows. The broad kinase rows are retained only where they name MTOR's
  serine/threonine or secondary tyrosine phosphorylation chemistry; generic
  `kinase activity` and `protein kinase activity` rows are too general beside
  those exact terms.

## Non-core and over-annotated calls

- The three RNA polymerase III promoter sequence-specific DNA-binding rows from
  PMID:20233713 come from mTORC1 occupancy at Pol III templates. PMID:20543138
  explains MTOR's presence at tRNA and 5S rRNA genes by TFIIIC binding DNA and
  by MTOR associating with TFIIIC, so those rows over-interpret chromatin
  occupancy as direct sequence-specific DNA binding by MTOR. The TFIIIC-binding
  row and the positive regulation of Pol III transcription row are retained as
  non-core nuclear outputs.
- Nuclear-envelope MTOR associated with RanBP2, the phagosome pool, the Golgi,
  endoplasmic-reticulum and mitochondrial-outer-membrane pools, and structural
  inositol hexakisphosphate binding are kept as context-specific, non-core
  biology.
- Bare `GO:0005515` protein-binding rows are removed under the local protein
  binding policy. Specific binding terms such as identical protein binding,
  TFIIIC-class transcription factor complex binding and ribosome binding are
  retained when the evidence supports them.
- Cytoplasm is treated under `projects/CYTOPLASM.md`: cytoplasm rows are too
  general once the review asserts lysosomal membrane, endoplasmic reticulum
  membrane, Golgi membrane, mitochondrial outer membrane, plasma membrane and
  nuclear-envelope locations. Generic endomembrane-system and membrane rows are
  also too general.
- Several propagated mouse claims, including PML body, dendrite, pain,
  circadian/locomotor and osteoclast rows, are not rejected on title-level
  evidence; they are left undecided unless this review could see human,
  row-local evidence for the exact assertion.

## Mechanobiology context

MTOR is downstream of mechanical inputs in multiple settings rather than a
primary sensor. The laminar-shear Reactome row places mTORC2 downstream of
PIEZO1/PECAM1-CDH5-KDR/P2RY2 signaling to AKT; that is a supported endothelial
mechanotransduction context, but it remains peripheral to MTOR's core kinase
function. ACTN4, YAP1/WWTR1, Rho/ROCK and the ECM/integrin batches cover the
more direct mechanobiology layers.

## AKT phosphorylation in endothelial cells under laminar flow

Jin et al. exposed primary human umbilical arterial endothelial cells to laminar flow after siRNA treatment. Figure 5C measures the effect of depleting Rictor, a defining subunit of mTORC2. [source: PMID:34499618 "Flow-induced AKT phosphorylation at serine 473 was instead blocked by knockdown of the mTORC2 component Rictor (Figure 5C)."] Sarbassov et al. supplied the complementary biochemical result. [source: PMID:15718470 "The rictor-mTOR complex directly phosphorylated Akt/PKB on Ser473 in vitro and facilitated Thr308 phosphorylation by PDK1."] The flow experiment establishes a requirement for the complex. The kinase assay identifies its direct substrate and phosphosite. Together they support the existing non-core endothelial response annotation (GO:0097700).

On 2026-12-31 the Reactome pathway summary R-HSA-9856530 named AKT1 Ser475 twice, once as S475. Its individual reaction R-HSA-9860800 names Ser473, in agreement with both primary studies. The proposed correction concerns those two mentions in the pathway text. [Reactome pathway](https://reactome.org/content/detail/R-HSA-9856530) · [Reactome reaction](https://reactome.org/content/detail/R-HSA-9860800)

## Distinct records in the frozen GOA export

The snapshot has 422 records. Six groups share a term, qualifier, evidence code, reference and WITH/FROM value. The review retains each source and date. For the repeated kinase records, the QuickGO GPAD download on 2026-12-31 resolved annotation extensions where the source and date had a unique match. Two keys each returned two distinct current extensions for one frozen record (UniProt, 20230612, PMID:29750193 and MGI, 20241001, PMID:15467718). Those two records retain the supported kinase activity at the resolution of the frozen export.

The two DEPTOR interactions refine to PDZ domain binding. [source: PMID:19446321 "Finally, reciprocal experiments showed that the PDZ domain of DEPTOR mediates its interaction with mTOR (Figure 1H, 1I)."] In the two TM4SF5 records, arginine sensing belongs to the partner. [source: PMID:30956113 "TM4SF5 bound active mTOR upon arginine sufficiency and constitutively bound amino acid transporter SLC38A9."]

## Kinase substrates and pathway context

Nguyen et al. measured S6K1 Thr389 phosphorylation after depleting mEAK-7. The cellular phosphosite and H1299 co-immunoprecipitation results leave direct regulation of S6K1 by mTOR unverified in this study. Figure 1J also separates the S6K1 and S6 responses without identifying a kinase that mTOR directly inhibits. [source: PMID:29750193 "mEAK-7 knockdown increased the interaction of exogenous HA-S6K1 with endogenous mTOR (Fig. 4K and fig. S8H)."]

Cho et al. place OTUD5 on both sides of a feedback loop. mTOR phosphorylates OTUD5, and OTUD5 promotes signaling through both mTOR complexes by facilitating DEPTOR degradation. The substrate result does not resolve which complex phosphorylates OTUD5. [source: PMID:33110214 "Here, we identified the deubiquitinating enzyme ovarian tumor domain-containing protein 5 (OTUD5) as a novel positive regulator of the mTOR complex (mTORC) 1 and 2 signaling pathways."]
