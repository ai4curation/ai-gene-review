# MAPK3 (ERK1, P27361) curation notes

## Identity and core molecular function

- MAPK3 encodes ERK1/p44-MAPK, a CMGC-family proline-directed Ser/Thr kinase; the
  paralog MAPK1 encodes ERK2/p42. [source: file:human/MAPK3/MAPK3-deep-research-falcon.md "MAPK3 is an ATP-dependent, proline-directed protein serine/threonine kinase."]
- UniProt function: [source: file:human/MAPK3/MAPK3-uniprot.txt "Serine/threonine kinase which acts as an essential component of the MAP kinase signal transduction pathway"]
- Activation by MEK1/2 on the TEY motif: [source: file:human/MAPK3/MAPK3-uniprot.txt "Phosphorylated by MAP2K1/MEK1 and MAP2K2/MEK2 on Thr-202 and Tyr-204 in response to external stimuli like insulin or NGF. Both phosphorylations are required for activity."]
- Direct biochemical evidence with human ERK1: [source: PMID:8388392 "The purified MEK2 protein stimulated threonine and tyrosine phosphorylation on ERK1 and concomitantly activated ERK1 kinase activity more than 100-fold."]; cloned human erk1 has MBP kinase activity
  [source: PMID:7687743 "it exhibited a relatively high level of myelin basic protein phosphotransferase activity"].
- ERK1-specific substrate evidence: DEPTOR S235 [source: PMID:35216969 "An in vitro kinase assay confirmed the ability of recombinant activated ERK1 to directly phosphorylate DEPTOR on S235"]; MED1 [source: PMID:18391015 "phosphorylation of MED1 by mitogen-activated protein kinase-extracellular signal-regulated kinase (MAPK-ERK) promotes its association with Mediator"]; PARP1 [source: PMID:16627622 "restored by incubation with active ERK1 or ERK2"]; PD-1 [source: PMID:37208329 "ERK1 was the most potent kinase to elevate PD-1 protein abundance in cells"].
- Autophosphorylation is minor/in vitro only: [source: PMID:7687743 "It underwent further autophosphorylation in vitro (up to 0.01 mol of P per mol) at the regulatory Tyr-204 site"]; [source: file:human/MAPK3/MAPK3-deep-research-falcon.md "ERKs have negligible basal/autophosphorylation activity under ordinary conditions and normally depend on upstream MAP2Ks."] -> peptidyl-tyrosine autophosphorylation treated as over-annotation.

## Localization

- Dynamic cytoplasm/cytosol <-> nucleus shuttling; resting cells cytoplasmic
  [source: file:human/MAPK3/MAPK3-deep-research-falcon.md "In resting cells, ERK is commonly cytoplasmic because of anchoring by MEK and proteins such as PEA-15."].
- Nuclear accumulation on stimulation [source: file:human/MAPK3/MAPK3-uniprot.txt "Autophosphorylation at Thr-207 promotes nuclear localization"].
- The UniProt location record transfers caveola from rat Erk1 (P21708) and focal
  adhesion from mouse Mapk3 (Q63844). Both locations are non-core.
  Endosome/Golgi/mitochondrion/cytoskeleton rows come from the Yao &
  Seger 2009 review (PMID:19565474) and ARBA rules; these are compartment-restricted pools,
  treated as over-annotations, consistent with MAPK1 review.
- Nuclear envelope IDA (PMID:20455999) is an insulin/caveolin-2-specific event
  [source: PMID:20455999 "insulin-activated extracellular signal-regulated kinase (ERK) is translocated to the nuclear envelope by caveolin-2 (cav-2)"] -> non-core.

## Processes

- Core: ERK1 and ERK2 cascade (GO:0070371) / MAPK cascade, protein phosphorylation,
  intracellular signal transduction.
- Many downstream process rows rely on pan-ERK1/2 inhibitors (PD98059, U0126) or phospho-ERK
  readouts, not ERK1-specific perturbation [source: file:human/MAPK3/MAPK3-deep-research-falcon.md "pan-ERK inhibition or total ERK output should not be reannotated as MAPK3-specific"].
  These are kept as non-core or marked as over-annotated.
- IEA transfers from mouse Erk1 (Q63844 / ENSMUSP00000051619): mouse Erk1-null data
  underlie myelination/Schwann cell, pain, synaptic transmission, cholesterol efflux; kept
  as non-core (consistent with mouse Mapk3 review).
- PMID:11096076 (QRS-ASK1, glutamine deprivation) abstract does not mention ERK; IDA rows
  for amino acid starvation set UNDECIDED; stress-activated MAPK cascade is a JNK/p38 term
  and marked over-annotated.
- PMID:24854121 is a BBB permeability paper; it supports EGFR-ERK1/2 signaling but the
  abstract does not discuss neuroinflammation -> positive regulation of neuroinflammatory
  response IDA set UNDECIDED.
- PMID:21531765 RNAi telomerase screen highlights ERK8 (MAPK15) in abstract; MAPK3 row kept
  as over-annotation (full text not available).
- PMID:19593445 (BAD / prostate cancer): documented batch miscitation for GO:0071260
  (see projects/MISCITATIONS.md) -> UNDECIDED; reference relevance NONE, MISCITED.

## 2026-12-13 MECHANOBIOLOGY pass

Both GO:0005925 focal-adhesion rows are KEEP_AS_NON_CORE, as for MAPK1.
The UniProt focal-adhesion location names mouse Mapk3 (Q63844) as its donor.
The separate GIT1 interaction is annotated by similarity in a SUBUNIT block
that cites both rat P21708 and mouse Q63844.
Yin et al. detected both activated ERKs together at focal adhesions after EGF
stimulation [source: PMID:15923189 "Immunofluorescence showed that GIT1 co-localized with phospho-ERK1/2 in focal adhesions after epidermal growth factor stimulation."].
GIT1 knockdown reduced that local pool [source: PMID:15923189 "GIT1 small interfering RNA significantly inhibited ERK1/2 recruitment to and activation in focal adhesions."].
This supports stimulus-dependent recruitment. The imaging does not resolve the two kinases.

Hu et al. measured ERK1/2 phosphorylation downstream of MEK in stretched human
umbilical vein endothelial cells (Fig. 3C) [source: PMID:23977025 "PD98059, a selective inhibitor of MEK1/2, inhibited stretch-induced phosphorylation of Erk1/2 in a dose-dependent manner"].
This experiment does not establish a force-detection role for ERK1.

The GO:0071260 IEP row remains UNDECIDED. Its cited study measured BAD
expression and prostate cancer growth. Figure 1E identifies the purpose of
the ERK blot [source: PMID:19593445 "Expression of total ERK was used as loading control."]. The citation error is confirmed; the intended reference for this
2011 UniProt batch remains unknown.

## Protein binding (GO:0005515) policy

Replacement MF terms follow the MAPK1 review choices:
- phosphatases (DUSP1, DUSP6, PTPRR, PTPRB, PTPRJ) -> GO:0019903 protein phosphatase binding
  [source: file:human/MAPK3/MAPK3-uniprot.txt "Dephosphorylated by PTPRJ at Tyr-204."]
- kinases (MAPK14, DAPK1) -> GO:0019901 protein kinase binding
- MAP2K1 -> GO:0031434 mitogen-activated protein kinase kinase binding
- transcription factors (ELK1, HSF1, KLF4, ZNF263) -> GO:0140297
- scaffolds (PEA15, SCRIB) -> GO:0097110 scaffold protein binding
- substrates/high-throughput partners without an informative MF (DHPS, TPR, RPS3, Eps8,
  Nsmf/Jacob, PKM, CDKN2AIP, PNKD, UNG, FAM135B, OTUD7B, MRFAP1L1, KLHL32, CD248, PADI3)
  -> REMOVE (removal does not mean the interaction is false).

## 2026-11-03 ORGANELLES batch 4 (mitochondrion rows)

Rows: GO:0005739 IEA (GO_REF:0000117, ARBA:ARBA00026962) and TAS (PMID:19565474), both located_in, both
MARK_AS_OVER_ANNOTATED before. No sub-compartment rows.

Checks:
- ARBA00026962 is a multi-family association rule without its own evidence; not used as support.
- TAS review PMID:19565474 is abstract-only and does not mention mitochondria.
- Direct human ERK1 evidence, PMID:19847302 (Galli 2009, HeLa, full text): [source: PMID:19847302 "we demonstrated the presence of endogenous and recombinant hERK1 in purified non-contaminated mitochondria of HeLa cells"];
  [source: PMID:19847302 "Approximately 15% of the hERK1-GFP molecules localized in mitochondria"]; ER contamination
  checked [source: PMID:19847302 "5′ nucleotidase and glucose-6-phosphatase were determined in mitochondria from HeLa cells"]. Serum stimulation moves ERK1 out towards the nucleus. Histone partners placed at the OMM by
  proteinase K; the discussion speculates about matrix/TFAM.
- Rodent ERK1/2 antibody data: PMID:18545666 (OMM and IMS subfractions), PMID:15030409 (OMM/IMS fraction).

Outcome: both rows MARK_AS_OVER_ANNOTATED -> KEEP_AS_NON_CORE. Stays at root (transient trafficking,
disagreeing sub-mitochondrial lines). References added: PMID:18545666, PMID:15030409, PMID:19847302.

## 2026-11-18 ORGANELLES Golgi batch 3 (Golgi apparatus rows)

- Two GO:0005794 rows: IEA GO_REF:0000117 (ARBA00028708) and TAS PMID:19565474 (UniProt), both
  `located_in`. Changed MARK_AS_OVER_ANNOTATED -> KEEP_AS_NON_CORE on both.
- Check: PMID:16533948 (full text cached) - endogenous ERK1c, an alternatively spliced ERK1 cloned
  from human cells, co-stains with GM130 and p58 in synchronized mitotic HeLa cells (isoform-specific
  antibody; signal reduced by ERK1c siRNA), earlier also seen in the Golgi of confluent cells, and
  drives mitotic Golgi fragmentation. Canonical ERK1 was not detected in the Golgi at any stage [source: PMID:16533948 "the Golgi localization was specific to ERK1c, as the more abundant ERK1 isoform was not detected in the Golgi during prophase"]. So the MAPK3 gene product has a real, recruited, functional Golgi pool, but
  only in the ERK1c form; non-core for the gene.
- Source defect (UniProt, CHECK, SUSPECTED) on the TAS row: the rows name no isoform. Candidate
  isoform P27361-3 (named ERK1b in UniProt; 357 aa, C-terminal 40 residues replaced by 18) matches the
  described structure of human ERK1c, but the mapping was inferred, not checked against the ERK1c
  cloning paper (Aebersold et al. 2004, not cached). If ERK1c is not among the entry's isoforms the
  case is MISSING_ISOFORM.
- PMID:37208329 (Golgi-enrichment-kit fraction in MOLT-4 with a pan-ERK antibody) adds little.
- MARK_AS_OVER_ANNOTATED was the close alternative (canonical ERK1 is shown absent).
- No sub-compartment row (p58 and GM130 are one cis line; p58 does not separate ERGIC from cis-Golgi).

## Human ERK1 responds to a laminar flow impulse

Bao et al. compared three laminar flow profiles in human endothelial cells. ERK1 phosphorylation rose 8.5-fold at ten minutes after a three-second flow impulse. ERK2 rose 7.5-fold. The direction depended on how the flow was applied. [source: PMID:10775139 "Relative to static controls, impulse flow stimulated the phosphorylation of ERK1/ERK2 8.5- to 7.5-fold, respectively at 10 min, as well as the mRNA expression of c-fos 51-fold at 30 min, and Cx43 8-fold at 90 min."] [source: PMID:10775139 "In contrast, ramp flow was unable to significantly induce gene expression and even inhibited the activation of ERK1/ERK2."] This is the direct ERK1 readout behind the proposed GO:0097700 IDA annotation. MEK inhibition cannot assign the downstream expression changes to ERK1 individually.

Takahashi and Berk observed an additional increase in ERK1/2 activation when human umbilical vein endothelial cells experienced shear during adhesion. [source: PMID:8958227 "Fluid shear stress (12 dyn/cm2) enhanced ERK1/2 activation stimulated by adhesion, suggesting the presence of a separate pathway."] That pathway measurement complements the separate ERK1 and ERK2 values reported by Bao et al.

QuickGO exact-term queries on 2026-12-31 found GO:0097700 on human AKT1 (P31749) and PDPK1 (O15530), both TAS from Reactome R-HSA-9856530. These provide a single curation precedent for downstream kinases. ERK1 (P27361), ERK2 (P28482) and p38α (Q16539) had no exact hit. The GO is_a/part_of ancestors of GO:0097700 include GO:0034405 and GO:0071498. They do not include GO:0071260. The old IEP row still has a source defect: Figure 1E of PMID:19593445 used total ERK as a loading control. The flow paper measures phosphorylation and does not identify the intended expression experiment.
