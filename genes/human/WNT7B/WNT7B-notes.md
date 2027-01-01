# WNT7B review notes

UniProt: P56706 (WNT7B_HUMAN), 349 aa. HGNC:12787. Secreted, lipid-modified (palmitoleoyl,
by PORCN) Wnt-family ligand. Paralog of WNT7A; same PANTHER family PTHR12027, node
PTN000246517; P56706 is inside the clade and among the GO:0005576/GO:0060070 IBD seeds
[file:interpro/panther/PTHR12027/PTHR12027-paint.tsv].

## Core identity
- Secreted Frizzled ligand acting in the canonical Wnt/beta-catenin pathway.
  UniProt CC:FUNCTION: "Ligand for members of the frizzled family of seven transmembrane
  receptors that functions in the canonical Wnt/beta-catenin signaling pathway" (PubMed:30026314)
  [file:genes/human/WNT7B/WNT7B-uniprot.txt].
- Receptor interactions: "Interacts with FZD1 and FZD10. Interacts with FZD4 (in vitro)";
  with glypican GPC3; and via its intrinsically disordered linker with RECK for Wnt7-selective
  CNS vascular signaling [file UniProt SUBUNIT; PMID:16227623 GPC3/AFM; PMID:30026314 RECK].
- Maintained soluble/active by afamin (AFM) 1:1 complex [PMID:26902720, PMID:16227623].

## Pathway assignment
- Primarily CANONICAL (GO:0060070): Wnt-Frizzled interaction mapping and beta-catenin reporter
  activity [PMID:28733458]; activates canonical signaling in hippocampal neurons increasing
  presynaptic inputs [source: PMID:18986540 "Wnt7a and Wnt7b activate canonical signaling"]; cortical
  progenitor maturation with Wnt7a [PMID:12843296]. UniProt/ISS canonical + CNS angiogenesis/BBB
  via RECK [PMID:30026314].
- PCP (GO:0060071) and JNK cascade are carried as ISS/IBA; real but non-core for this
  primarily-canonical ligand. Treated as non-core.

## Developmental / context roles (downstream of ligand activity -> non-core)
- Placenta: "Required for normal fusion of the chorion and the allantois during placenta
  development" [file UniProt CC:FUNCTION]; embryonic placenta morphogenesis, chorio-allantoic fusion.
- Lung: branching/epithelium/bronchus/tracheal-cartilage morphogenesis (mouse Wnt7b, ISS).
- Kidney: metanephros / collecting-duct / medulla / loop-of-Henle development (mouse Wnt7b, ISS).
- Bone: positive regulation of osteoblast differentiation (ISS).
- CNS: forebrain regionalization from distinctive human WNT2b/WNT7b expression boundaries
  [PMID:15164427, IEP]; neuron differentiation / response to retinoic acid in NT2 cells
  [PMID:12429992, PMID:12239632, IEP, review/expression].
- Lung fibroblast proliferation / stem-cell proliferation from MSC-conditioned-media Wnt
  isoforms [PMID:19734317, IEP].
- Mammary gland epithelium: WNT7B expression in breast cell lines/tissue and tumours
  [PMID:8168088, IEP].

## Annotation handling
- GO:0005109 frizzled binding (IBA) and GO:0060070 canonical Wnt signaling (IBA, IDA 28733458,
  ISS): ACCEPT, core.
- GO:0048018 receptor ligand activity (IDA PMID:28733458): ACCEPT, secreted-ligand MF.
- GO:0005125 cytokine activity (IBA root): MODIFY -> GO:0048018 receptor ligand activity
  (Wnt-family root IBD mis-scoping; merged WNT convention).
- GO:0005102 signaling receptor binding (IEA): TOO_GENERAL (parent of accepted frizzled binding).
- GO:0005515 protein binding (IPI RECK, PMID:30026314): REMOVE under generic-binding policy.
- GO:0005576 extracellular region (EXP, IBA, IEA, TAS): ACCEPT. GO:0005886 plasma membrane,
  GO:0070062 exosome (Reactome TAS): KEEP_AS_NON_CORE. GO:0005788 ER lumen, GO:0005796 Golgi
  lumen, GO:0030666 endocytic vesicle membrane (Reactome TAS): MARK_AS_OVER_ANNOTATED.
- GO:0016055 Wnt signaling pathway (IEA, ISS): TOO_GENERAL (canonical child asserted as core).
- All developmental, lung/kidney/placenta/bone/CNS, neuronal and context BP rows:
  KEEP_AS_NON_CORE. GO:0032364 intracellular oxygen homeostasis and GO:0042592 homeostatic
  process (ISS from mouse) are weakly-specific/indirect; KEEP_AS_NON_CORE.
