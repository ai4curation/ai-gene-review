# IL11 (human, UniProt P20809) — review notes

Reviewed 2026-12-23. Status DRAFT. All 44 GOA rows reviewed; rows sharing a term share a verdict.

## What the gene is

Interleukin-11, a secreted IL-6-family four-helix cytokine (signal peptide 1-21). It binds IL11RA
(site I) and then two gp130 chains (sites II and III), forming a 2:2:2 hexamer
[source: PMID:37985757 "All structures show a hexamer consisting of two copies each of IL-11, IL-11Rα and gp130"],
which activates JAK/STAT and ERK/MAPK signalling
[source: PMID:37985757 "Following the formation of the receptor complex, the Janus kinase (JAK)/signal transducer and activator of stat (STAT) and extracellular signal regulated kinase (ERK)/mitogen-activated protein kinase (MAPK) pathways are primarily activated"].
Classical haematopoietic activities [source: PMID:2145578 "IL-11 stimulates the T-cell-dependent development of immunoglobulin-producing B cells and synergizes with IL-3 in supporting murine megakaryocyte colony formation"];
cloned independently as adipogenesis inhibitory factor (PMID:1828438); autocrine hepatocyte
signalling in NASH [source: PMID:33397952 "Autocrine IL11 activity causes hepatocyte death through NOX4-derived ROS, activation of ERK, JNK and caspase-3"].

## Sources and limits

- `IL11-uniprot.txt`; all 15 GOA PMIDs are cached (full text for PMID:25416956, 32296183,
  33262481, 33397952, 37985757; the rest abstract-only).
- Reactome: R-HSA-449976 read with `git show` (outside the sparse checkout, so not quoted; title
  filled from its display name). R-HSA-449829 is not in the cached set; its title is left as the
  stub placeholder.
- PubMed search "interleukin-11 endothelial cells immune-mediated injury Pober" found
  PMID:10725745 (Mahboubi et al. 2000, J Immunol): low-dose IL-11 activates STAT3/MAPK in HUVEC and
  partially protects against antibody-plus-complement and CTL lysis. Abstract read; not cached, so
  only mentioned in `reason` text for the two NOT rows, not quoted.
- QuickGO: checked GO:0045599, GO:0045654, GO:0005142, GO:0038154, GO:0043235 and searched for an
  IL-11 receptor complex term (none exists).
- No PANTHER tree (PANTHER data unreachable); no provider deep research.

## Decisions

- Core: interleukin-11 receptor binding and cytokine activity, in the IL-11-mediated signalling
  pathway, extracellular.
- GO:0001960 and GO:0060302 (NAS, PMID:37985757) REMOVE: they describe the engineered IL-11
  Mutein antagonist, not the native cytokine.
- Five bare protein-binding rows REMOVE (MAGEA11 x3, S100P, UBQLN2).
- Cytoplasm IBA (node PTN002704120) UNDECIDED: secreted cytokine with a signal peptide, but the
  PANTHER tree could not be read and an IBA is not overruled without it; needs a `just phylo` run.
- Cytoplasm IEA (GO_REF:0000107, from mouse) MARK_AS_OVER_ANNOTATED: secreted cytokine.
- GO:0045444 fat cell differentiation MODIFY to GO:0045599 negative regulation (AGIF inhibits
  adipogenesis).
- Two NOT rows from porcine endothelial cells (PMID:16034134) MARK_AS_OVER_ANNOTATED: true for the
  xenogeneic system, contradicted for human endothelium by PMID:10725745.
- Downstream effects (proliferation, MAPK, phosphorylation, transcription, hormone secretion,
  B cell and megakaryocyte differentiation, growth factor activity) KEEP_AS_NON_CORE.

## Source defects

- None formally recorded. The negative-regulation NAS rows from PMID:37985757 attribute the
  Mutein's antagonism to the gene; worth reporting to the annotating group.
