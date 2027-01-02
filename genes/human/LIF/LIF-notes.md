# LIF (human, UniProt P15018) — review notes

Reviewed 2026-12-23. Status DRAFT. All 66 GOA rows reviewed; rows sharing a term share a verdict.

## What the gene is

Leukaemia inhibitory factor, a secreted gp130-family cytokine identical to HILDA, which assembles a
heterotrimer with LIFR and gp130
[source: file:human/LIF/LIF-uniprot.txt "Initiation of assembly proceeds with LIF binding through its site 3 interface to the Ig domain of LIFR"]
[source: PMID:14527405 "We have determined the crystal structure of human leukemia inhibitory factor (LIF) bound to the cytokine binding region (CHR) of gp130 at 2.5 A resolution."].
Its effects are target-cell-dependent
[source: PMID:3143918 "The demonstration that the differentiation factor LIF will also serve as a growth factor for at least one myeloid leukaemic cell line provides further evidence that the distinction between growth-promoting and differentiation-inducing activities are largely determined by the target cell type."].

## Sources and limits

- `LIF-uniprot.txt`: FUNCTION, INTERACTION, SUBCELLULAR LOCATION, ALTERNATIVE PRODUCTS, the DOMAIN block
  describing sites 1 to 3 and the order of receptor assembly, PHARMACEUTICAL and SIMILARITY.
- Cached publications for all 14 GOA PMIDs. Full text is cached for PMID:20624457, PMID:32296183 and
  PMID:36930708; the rest are abstract-only, which each `reference_review` states.
- Four Reactome events (R-HSA-6783524, R-HSA-6783681, R-HSA-6784160, R-HSA-6789615) read with
  `git show` (reactome/ is outside the sparse checkout), so not quoted; titles from the cached display
  names.
- QuickGO: term records for GO:0033630, GO:0033628 and GO:0045785 (the first two are obsolete with no
  replacement), and ancestor queries for GO:0048861, GO:0045651, GO:0072108, GO:0072307 and GO:1904894.
  These fixed the TOO_GENERAL set: GO:0045595, GO:2000026 and GO:0051240 are ancestors of the accepted
  macrophage-differentiation term, and GO:0010646/GO:0023051 are ancestors of the kept STAT-regulation
  term, while GO:0048861 is **not** under GO:0097696, so that row is kept instead.
- No PANTHER/phylo extract (PANTHER data unreachable); no IBA row is overruled, and the node
  (PTN008502444) is seeded by human LIF itself.
- No provider deep research.

## Decisions

- Core: cytokine activity and leukaemia inhibitory factor receptor binding, in the LIF signalling
  pathway and positive regulation of macrophage differentiation, in the extracellular region.
- The eight bare `GO:0005515` rows REMOVE under the protein-binding policy; partners named (gp130, and
  gp130 with LIFR in one row; HPGDS, KRTAP12-3, NCALD and KRT31 from HuRI).
- `GO:0030225` macrophage differentiation MODIFY to `GO:0045651` positive regulation of macrophage
  differentiation: LIF is the signal, the responding cell does the differentiating. The replacement is
  ACCEPTed on its own row from the same paper.
- `GO:0033630` (obsolete positive regulation of cell adhesion mediated by integrin) MODIFY to
  `GO:0045785` positive regulation of cell adhesion. The integrin finding is sound, but GO obsoleted
  both that class and its parent GO:0033628 without replacements, so the row is generalised to the live
  term; a suggested question asks GO what the intended route is.
- `GO:0005829` cytosol (HPA immunofluorescence) MARK_AS_OVER_ANNOTATED: LIF is a signal-peptide-bearing
  secreted cytokine with no recorded cytosolic function.
- TOO_GENERAL: `GO:0005102` signaling receptor binding, `GO:0045595`, `GO:2000026`, `GO:0051240`,
  `GO:0010646`, `GO:0023051`, each against a specific term asserted here.
- Everything downstream of receptor activation (MAPK, peptidyl-serine/tyrosine phosphorylation, Pol II
  transcription, STAT-pathway regulation), the cell-type-specific outcomes (proliferation, stem cell
  division, the two metanephros rows, hormone secretion) and the family-level `GO:0006955` and
  `GO:0030154` rows are KEEP_AS_NON_CORE.
- Five rows cite papers whose cached abstracts are about other cytokines or receptors (CLCF1/CNTF in
  PMID:11294841 and PMID:12643274, the IL-11 receptor in PMID:7957045, Sin3a in PMID:22783022). LIF is
  the standard comparator stimulus in that work and the curators read the full texts, so the rows are
  deferred to; the limitation is recorded in each `reference_review` and in a suggested question, and no
  wrong-gene or wrong-reference defect is asserted.
- No source defects recorded.
