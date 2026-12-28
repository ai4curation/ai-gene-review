# WNT9B review notes

UniProt: O14905 (WNT9B_HUMAN), 357 aa, Flags: Precursor. Synonyms WNT14B, WNT15. Signal peptide
1-22, chain 23-357. O-palmitoleoyl Ser216 (by PORCN); N-glycosylation Asn99; conserved Wnt
disulfides. Secreted, extracellular space / extracellular matrix. PANTHER PTHR12027:SF84 (Wnt-9b),
family PTHR12027 (WNT RELATED). Member of the Wnt family.

## Core biology
WNT9B is a secreted, lipid-modified canonical (beta-catenin) Wnt ligand. UniProt FUNCTION: "Ligand
for members of the frizzled family of seven transmembrane receptors (Probable). Functions in the
canonical Wnt/beta-catenin signaling pathway. Required for normal embryonic kidney development, and
for normal development of the urogenital tract, including uterus and part of the oviduct and the
upper vagina in females, and epididymis and vas deferens in males. Activates a signaling cascade in
the metanephric mesenchyme that induces tubulogenesis. Acts upstream of WNT4 in the signaling
pathways that mediate development of kidney tubules and the Muellerian ducts. Plays a role in
craniofacial development and is required for normal fusion of the palate during embryonic
development (By similarity)." [file:genes/human/WNT9B/WNT9B-uniprot.txt CC:FUNCTION]. These roles are
ECO:0000250 By similarity (mouse O35468) plus ECO:0000305 from PMID:20093360. WNT9B drives nephron
induction from the caudal mesonephros and Mullerian-duct / craniofacial (lip/palate) development.

## Receptor / co-receptor binding
- Frizzled binding (GO:0005109, IBA): family-core Wnt ligand activity. UniProt CC:FUNCTION "Ligand
  for members of the frizzled family of seven transmembrane receptors". PAINT IBD PTN000246517.
- Co-receptor (LRP6) binding (GO:0039706): WNT9B binds the LRP5/6 co-receptor directly. PMID:20093360
  (Bourhis et al.) reconstituted the Fz8.Wnt.LRP6 complex: "Wnt9b binds to a different part of the
  LRP6 extracellular domain, E1E2, and we demonstrate that Wnt3a and Wnt9b can bind to LRP6
  simultaneously." UniProt CC:SUBUNIT: "Component of the Wnt-Fzd-LRP5-LRP6 signaling complex...
  Interacts directly in the complex with LRP6 (PubMed:20093360)." This is a specific, experimentally
  grounded co-receptor engagement -> ACCEPT + core function (distinct from generic GO:0005102).
- Also interacts with PKD1 extracellular domain in Wnt/Ca2+ signalling (PMID:27214281).
- GO:0048018 receptor ligand activity (IDA, PMID:28733458) -> ACCEPT.

## Signalling-context BP rows
- PMID:25640183 (Lee et al., hPSC 17q21.31/WNT3-WNT9B amplification): canonical WNT via LRP6 drives
  undifferentiated proliferation; without bFGF "noncanonical WNT signaling becomes dominant due to
  upregulation of SIAH2, enhancing JNK signaling and promoting loss of pluripotency"; with bFGF
  "stabilization of canonical WNT signaling causes upregulation of LMX1A and mDA induction".
  Grounds: GO:0035567 non-canonical Wnt signaling pathway (IDA; context-dependent secondary output,
  non-core); GO:1902455 negative regulation of stem cell population maintenance (IMP, loss of
  pluripotency); GO:1904948 midbrain dopaminergic neuron differentiation (IMP, mDA induction).
- PMID:11604992 (Kirikoshi et al., WNT14B cloning, NAS GO:0032526 response to retinoic acid):
  "WNT14B mRNA was significantly up-regulated by all-trans retinoic acid in NT2 cells" -> non-core.
- PMID:16258938 (eye expression): "Wnt9b in the ocular surface ectoderm, including the corneal
  epithelium" -> cornea development (GO:0061303) ISS, non-core.

## Decisions
- GO:0005109 frizzled binding IBA -> ACCEPT (core MF).
- GO:0039706 co-receptor binding IEA -> ACCEPT (core; LRP6 engagement, PMID:20093360).
- GO:0048018 receptor ligand activity IDA -> ACCEPT.
- GO:0005102 signaling receptor binding IEA -> TOO_GENERAL.
- GO:0005125 cytokine activity IBA -> MODIFY to GO:0048018 (TERM_SCOPING_PROBLEM at family root).
- GO:0005576 extracellular region (EXP/IBA/IEA/TAS) -> ACCEPT.
- GO:0016055 Wnt signaling pathway IEA -> TOO_GENERAL (canonical GO:0060070 asserted).
- GO:0060070 canonical Wnt signaling pathway (IBA/IDA/IEA) -> ACCEPT (core pathway).
- Developmental / signalling-output BP rows -> KEEP_AS_NON_CORE.
