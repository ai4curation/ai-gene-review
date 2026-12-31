# WNT10B (O00744) curation notes

## Summary
WNT10B is a secreted, lipid-modified Wnt-family ligand (389 aa precursor, signal peptide 1-28,
PORCN O-palmitoleoylation at Ser253, conserved Wnt disulfide framework). It is a canonical
Wnt/beta-catenin ligand that triggers beta-catenin/TCF-LEF transcriptional programs
[file:genes/human/WNT10B/WNT10B-uniprot.txt CC:FUNCTION]. Its best-characterized physiology is
as a suppressor of adipogenesis (keeping preadipocytes undifferentiated and blocking white and
brown fat development), with additional roles in bone mass, hematopoietic progenitor
proliferation, and tooth/limb development. Variants cause split-hand/foot malformation 6 (SHFM6)
and selective tooth agenesis 8 (STHAG8); a C256Y variant that abolishes canonical signaling is
associated with obesity.

## Molecular function
- Canonical Wnt ligand / Frizzled binder.
  [source: file:human/WNT10B/WNT10B-uniprot.txt "Specifically activates canonical Wnt/beta-catenin signaling and thus triggers beta-catenin/LEF/TCF-mediated transcriptional programs"] (CC:FUNCTION).
- Directly activates beta-catenin/TCF reporter activity [source: PMID:17761539 "WNT10B up-regulated beta-catenin/Tcf activity"], grounding the IC GO:0048018 receptor ligand activity and IDA
  GO:0060070 canonical Wnt rows.
- Secreted; forms a soluble 1:1 complex with afamin/AFM [PMID:26902720].

## Core physiological roles
- Negative regulation of fat cell differentiation (the signature WNT10B role): Wnt signaling,
  likely mediated by Wnt-10b, is a molecular switch governing adipogenesis, keeping preadipocytes
  undifferentiated via inhibition of C/EBPalpha and PPARgamma
  [source: PMID:10937998 "Wnt signaling, likely mediated by Wnt-10b, is a molecular switch that governs adipogenesis"]. Transgenic Wnt10b blocks white and brown adipose development in vivo
  [PMID:15190075] (basis of the cold-induced thermogenesis annotation).
- Hematopoietic stem/progenitor proliferation: WNT10B acts as a hematopoietic growth factor on
  CD34+ progenitors in coculture [PMID:9787155].

## Annotation review decisions
- Core MF = GO:0005109 frizzled binding (ACCEPT, IBA); GO:0048018 receptor ligand activity
  (ACCEPT, IC). GO:0005102 signaling receptor binding (IEA, InterPro) TOO_GENERAL vs frizzled
  binding.
- GO:0005125 cytokine activity (IBA) family-root mis-scoping; MODIFY to GO:0048018 receptor
  ligand activity with propagation_review (mirrors merged WNT1).
- GO:0005515 protein binding (IPI, PMID:32814053, APP from a large neurodegeneration interactome
  screen) → REMOVE under the uninformative bare protein-binding policy; no informative MF is
  established by this high-throughput Y2H/IntAct hit.
- GO:0016055 Wnt signaling pathway (IEA) TOO_GENERAL vs asserted descendant GO:0060070 canonical
  Wnt signaling pathway (ACCEPT, IBA+IDA).
- GO:0045599 negative regulation of fat cell differentiation (IDA, PMID:10937998) → ACCEPT: the
  signature WNT10B physiological role.
- GO:0071425 hematopoietic stem cell proliferation (IDA, PMID:9787155) → KEEP_AS_NON_CORE
  (genuine WNT10B output, one of several context-specific roles).
- GO:0120163 negative regulation of cold-induced thermogenesis (IEA from mouse Wnt10b; ISS
  PMID:15190075) → KEEP_AS_NON_CORE: downstream of WNT10B's anti-brown-adipose role.
- GO:0050821 protein stabilization (IDA, PMID:10937998) → KEEP_AS_NON_CORE: reflects downstream
  beta-catenin stabilization that is the hallmark of the canonical pathway WNT10B activates, not a
  direct ligand enzymatic function.
- GO:0043065 positive regulation of apoptotic process (IMP, PMID:17761539) → KEEP_AS_NON_CORE: a
  context-specific, beta-catenin-independent growth-suppressive output described in the WNT10B
  "functional dualism" paper.
- GO:0002062 chondrocyte differentiation (IEP, PMID:15135146) and GO:0071300 cellular response to
  retinoic acid (ISS) → KEEP_AS_NON_CORE: context-specific expression/response associations.
- GO:0048513 animal organ development (IEA/ARBA) → KEEP_AS_NON_CORE: plausible generic
  developmental context; no specific organ-development descendant is asserted for WNT10B.
- Conserved pan-Wnt IBA developmental terms (neuron differentiation, cell fate commitment) →
  KEEP_AS_NON_CORE.
- GO:0005576 extracellular region → ACCEPT (secreted ligand; EXP + IBA + IEA + NAS + Reactome).

## Phylogeny
IBA rows derive from PANTHER family PTHR12027 node PTN000246517 (Wnt-family root). No IBA row is
removed or marked, so PAINT seed lists are cited directly as supporting_text (WNT1 precedent).
