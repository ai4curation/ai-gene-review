# WNT9A review notes

UniProt: O14904 (WNT9A_HUMAN), 365 aa, Flags: Precursor. Synonym WNT14. Signal peptide 1-29,
chain 30-365. O-palmitoleoyl Ser221 (by PORCN); N-glycosylation Asn103; 11 conserved Wnt
disulfides. Secreted, extracellular space / extracellular matrix. PANTHER PTHR12027:SF75 (Wnt-9a),
family PTHR12027 (WNT RELATED). Member of the Wnt family.

## Core biology
WNT9A (originally WNT14) is a secreted, lipid-modified canonical (beta-catenin) Wnt ligand.
UniProt FUNCTION: "Ligand for members of the frizzled family of seven transmembrane receptors.
Functions in the canonical Wnt/beta-catenin signaling pathway. Required for normal timing of IHH
expression during embryonic bone development, normal chondrocyte maturation and for normal bone
mineralization during embryonic bone development. Plays a redundant role in maintaining joint
integrity." (these developmental roles are ECO:0000250 By similarity from chicken O42280 and mouse
Q8R5M2). WNT9A/Wnt14 is the classic synovial-joint-inducing Wnt: it is expressed at the presumptive
joint interzone and represses chondrocyte differentiation to establish joints
[file:genes/human/WNT9A/WNT9A-uniprot.txt CC:FUNCTION].

## Receptor / ligand activity
- Frizzled binding (GO:0005109): family-core Wnt ligand activity. UniProt CC:FUNCTION "Ligand for
  members of the frizzled family of seven transmembrane receptors". PAINT IBD node PTN000246517
  (PTHR12027) places frizzled binding at the Wnt-family root.
- Palmitoleoylation (Ser221) is required for efficient Frizzled binding [UniProt PTM].
- GO:0048018 receptor ligand activity (IDA, PMID:28733458): Voloshanenko et al. mapped functional
  Wnt–FZD interactions by multiplex CRISPR; ACCEPT as the receptor-ligand activity.

## Proliferation
- PMID:17351820 (Xiang et al., IMP, GO:0008285): siRNA knockdown of human WNT9A in MCF-7 breast
  cancer cells increased proliferation, overexpression inhibited it; "the cell proliferation was
  promoted after lowering expression of the human Wnt9a in MCF-7 cells by RNAi, but was inhibited
  after over-expression of human Wnt9a". Supports a negative regulation of proliferation role but
  this is a context-specific signaling output (non-core).

## Eye / skeletal ISS rows (from chicken O42280)
- PMID:16258938 (Fokina & Frolova): expression study; "Wnt9a in the corneal endothelium from the
  onset of its differentiation" and "Wnt2, Wnt2b, and Wnt9a were localized in the rim of the optic
  cup (presumptive iris)". Supports iris morphogenesis (GO:0061072) and cornea development
  (GO:0061303) as expression-based developmental context (non-core).
- Chondrocyte differentiation (GO:0032331), embryonic skeletal joint development (GO:0072498):
  ISS from chicken Wnt9a/Wnt14; genuine signature developmental roles but orthology-transferred
  and downstream of the ligand activity -> non-core.

## Decisions
- GO:0005109 frizzled binding IBA -> ACCEPT (core MF).
- GO:0048018 receptor ligand activity IDA -> ACCEPT.
- GO:0005102 signaling receptor binding IEA -> TOO_GENERAL (broader than frizzled binding).
- GO:0005125 cytokine activity IBA -> MODIFY to GO:0048018 (TERM_SCOPING_PROBLEM at family root).
- GO:0005515 protein binding IPI (ZBTB14, PMID:32296183) -> REMOVE (uninformative generic binding).
- GO:0005576 extracellular region (EXP/IBA/IEA/TAS) -> ACCEPT (secreted ligand).
- GO:0016055 Wnt signaling pathway IEA -> TOO_GENERAL (canonical GO:0060070 asserted).
- GO:0060070 canonical Wnt signaling pathway (IBA/IDA/IEA) -> ACCEPT (core pathway).
- Developmental BP rows (neuron differentiation, cell fate commitment, eye, chondrocyte, joint,
  response to retinoic acid, proliferation) -> KEEP_AS_NON_CORE.
