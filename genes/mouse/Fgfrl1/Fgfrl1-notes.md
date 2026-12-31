# Fgfrl1 (mouse, Q91V87) review notes

## Literature search (2026-12-10)

No provider deep research was available for this gene. Literature work was done
by hand:

- PubMed query `Fgfrl1[tiab] AND (mouse OR mice OR murine)` (47 hits); titles
  screened, abstracts read for the papers cited below.
- Publications cached with `ai-gene-review fetch-pmid` and read (abstract unless
  noted): PMID:11418238, PMID:12813049, PMID:17986259, PMID:19383940 (full
  text), PMID:19715689, PMID:19920134, PMID:21080029, PMID:21616146,
  PMID:24026051 (full text), PMID:25126760 (full text), PMID:25172430.
- The merged human review (genes/human/FGFRL1) was read as precedent: its
  GO:0005007 rows were modified to GO:0017134 fibroblast growth factor binding.

## Key facts with provenance

- Mouse FGFR5/Fgfrl1 was cloned from a lymph node stromal library; it has no
  kinase domain and the Fc-fused ectodomain binds FGF2 but not FGF7 or EGF
  [source: PMID:11418238 "A unique feature of FGFR5 is that it does not contain an intracellular tyrosine kinase domain"] [source: PMID:11418238 "Recombinant FGFR5 beta Fc and R5 gamma Fc demonstrated specific binding to the ligand FGF-2, but not FGF-7 or EGF"].
- FGFRL1 lacks the kinase domain, binds heparin and FGF2, sits at the plasma
  membrane, and was proposed to be a decoy receptor [source: PMID:12813049 "However, it lacked the intracellular protein tyrosine kinase domain required for signal transduction by transphosphorylation"] [source: PMID:12813049 "Taken together our data are consistent with the view that FGFRL1 acts as a decoy receptor for FGF ligands"]. The
  abstract does not say which species' recombinant protein was used (the clones
  came from chicken, homologues were identified in man and mouse); MGI and
  UniProt both attach the paper's binding/localisation results to the mouse
  entry.
- Decoy evidence: ectodomain shedding, high-affinity binding of FGF2/3/4/8/10/22,
  antagonism of FGFR signalling in Xenopus [source: PMID:19920134 "Taken together, our data provide strong evidence that FGFRL1 is indeed a decoy receptor for FGFs"].
- The intracellular domain is dispensable in vivo: mice lacking the conserved
  intracellular motifs are normal, so the vital functions are extracellular
  [source: PMID:25126760 "We conclude that the extracellular domain of the protein must conduct the vital functions of FgfrL1"].
- Knockout phenotypes: perinatal death from a hypoplastic diaphragm
  [PMID:17986259]; metanephric kidney agenesis [source: PMID:19715689 "Here we show that Fgfrl1-/- embryos also fail to develop the metanephric kidney"]; craniofacial,
  axial/appendicular skeletal and heart defects, ventricular septal defects and
  thickened valves [PMID:19383940]; loss of slow muscle fibres [PMID:25172430].
- Indirect signalling via FGFR1 is only a hypothesis from co-expression
  [source: PMID:24026051 "It is therefore conceivable that FgfrL1 signals indirectly via Fgfr1"]. The C-terminal tail binds Spred1 (yeast two-hybrid,
  co-precipitation) [PMID:21616146].

## Curation decisions

- GO:0005007 FGF receptor activity (IBA, IEA, ISO, IDA): GO keeps this term
  under GO:0004714 transmembrane receptor protein tyrosine kinase activity
  (go-ontology 33056 ruling relayed for this batch), so it asserts a kinase that
  Fgfrl1 lacks. All four rows MODIFY to GO:0017134 FGF binding, matching the
  human review. Tree check: the PAINT node PTN000459281 (Deuterostomia) is
  seeded by mouse Fgfrl1 itself and human FGFRL1; Fgfrl1 is inside the seed
  clade, so the node placement is fine, only the term is wrong.
- GO:0001571 non-tyrosine kinase FGF receptor activity (ISA): no transmembrane
  signalling by Fgfrl1 has been shown; marked over-annotated.
- GO:0040037 negative regulation of FGFR signalling (IC): accepted as core
  (decoy).
- Heart valve and ventricular septum morphogenesis (IMP, PMID:19383940): the
  full text supports these, unlike the human ortholog-transfer rows that the
  human review left UNDECIDED.
- NEW: GO:0001656 metanephros development (IMP, PMID:19715689).
