# WNT2B (Q93097) curation notes

## Identity
- Human WNT2B / WNT13 (HGNC:12781), UniProt Q93097, 391 aa precursor, chromosome 1p13.
- Secreted, lipid-modified (O-palmitoleoyl-Ser243 by PORCN) and N-glycosylated Wnt-family
  ligand. PANTHER family PTHR12027 (WNT RELATED), subfamily PTHR12027:SF93 (Protein Wnt-2b);
  PAINT node PTN000246517.
- Two splice isoforms differing in the N-terminal region (WNT2B1/isoform 2 displayed,
  WNT2B2/isoform 1 = VSP_006794). WNT2B2 is the signaling-active transcript in the axis
  assay below.

## Core molecular function
- Frizzled-family ligand driving canonical (beta-catenin/TCF) Wnt signaling.
  [source: file:human/WNT2B/WNT2B-uniprot.txt "Ligand for members of the frizzled family of seven transmembrane receptors. Functions in the canonical Wnt/beta-catenin signaling pathway. Plays a redundant role in embryonic lung development."] (CC:FUNCTION)
- Direct canonical readout: ventral injection of synthetic WNT2B2 mRNA induced Xenopus axis
  duplication in 90% of embryos, acting through the beta-catenin-TCF pathway
  [source: PMID:11741304 "ventral injection of synthetic WNT2B2 mRNA induced axis duplication in 90% of embryos"] [source: PMID:11741304 "activation of the beta-catenin-TCF signaling pathway"]. This grounds the
  GO:0060070 IDA row.
- Interacts with FZD4 and FZD5 (by similarity to mouse O70283/chick Q98SN7); forms a soluble
  1:1 complex with afamin/AFM that keeps the lipidated ligand water-soluble and active
  [PMID:26902720]. Palmitoleoylation is required for Frizzled binding (UniProt PTM).

## Localization
- Secreted, extracellular space / extracellular matrix [source: file:human/WNT2B/WNT2B-uniprot.txt "Secreted, extracellular space, extracellular matrix"] (UniProt CC:SUBCELLULAR LOCATION) (EXP secretion PMID:26902720).
- HDA proteomic detection in colon-cancer extracellular matrix [PMID:25037231] is consistent
  with the ECM keyword; a specific sub-compartment beyond extracellular region is not the core
  signaling site.

## Physiological roles (context, non-core)
- Embryonic lung development: Wnt2/Wnt2b + beta-catenin are necessary and sufficient for lung
  endoderm specification in mouse (Goss et al. 2009, PMID:19853565, PMC2763331, not cached). UniProt gives this role by similarity to mouse
  [source: file:human/WNT2B/WNT2B-uniprot.txt "redundant role in embryonic lung development"].
- Intestinal stem-cell/epithelial maintenance: homozygous loss-of-function WNT2B causes
  autosomal-recessive neonatal chronic diarrhea (DIAR9, MIM:618168) with abnormal crypt/villus
  architecture and reduced OLFM4+ intestinal stem cells; patient enteroids cannot be expanded
  [UniProt DISEASE + VARIANT notes, from PMID:29909964].
- Eye/retina development (lens, cornea, iris) — ISS transfers from chick WNT2B (Q98SN7)
  [PMID:16258938]; forebrain regionalization and boundary patterning in human brain
  [PMID:15164427]; chondrocyte differentiation during chondroinduction [PMID:15135146];
  fetal testis expression [PMID:17848411]; hematopoietic progenitor support in stromal
  coculture [PMID:9787155]. These are tissue/developmental contexts downstream of the
  secreted-ligand activity, kept as non-core.

## Annotation decisions (summary)
- Core MF = GO:0005109 frizzled binding (ACCEPT, IBA). GO:0005102 signaling receptor binding
  (IEA/InterPro) is true but broader -> TOO_GENERAL (GO:0005109 is the specific term).
- GO:0005125 cytokine activity (IBA) MODIFY -> GO:0048018 receptor ligand activity: the
  PTHR12027 root IBD mis-scopes secreted Wnt ligands as cytokines (TERM_SCOPING_PROBLEM),
  mirroring the merged WNT1/WNT3/WNT5A reviews.
- GO:0016055 Wnt signaling pathway (IEA) TOO_GENERAL: the accepted descendant GO:0060070
  canonical Wnt signaling pathway is asserted.
- GO:0005515 protein binding (IPI, IKBIP/Q70UQ0, PMID:38489235) REMOVE under the project
  generic protein-binding policy; it names no specific receptor-ligand activity.
- GO:0060070 canonical Wnt signaling pathway ACCEPT (IBA + IDA PMID:11741304 + IMP
  PMID:15135146). Extracellular region rows ACCEPT (secreted ligand).
- Developmental/eye/gonad/HSC/forebrain process rows KEEP_AS_NON_CORE (context outputs).

## IBA phylogeny
- No IBA row was removed or marked down, so no adverse tree argument is needed. Frizzled
  binding, extracellular region, neuron differentiation, cell fate commitment and canonical
  Wnt signaling IBAs are the PTHR12027 PTN000246517 root IBDs; WNT2B (Q93097) is itself among
  the seeds for the extracellular-region and canonical-Wnt nodes
  [file:interpro/panther/PTHR12027/PTHR12027-paint.tsv].
