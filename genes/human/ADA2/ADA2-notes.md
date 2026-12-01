# ADA2 notes

## 2026-12-01

ADA2 is the secreted ADGF/ADA2-family adenosine deaminase in human. The cached
abstract for PMID:15926889 says ADA2 is a heparin-binding enzyme and "may be
active in sites of inflammation during hypoxia", while UniProt records the
secreted location and canonical adenosine + water to inosine reaction from
PMID:15926889, PMID:20147294 and PMID:20453107.

PMID:20147294 supports the ADA2-specific architecture: the ADA2 structures
contained a catalytic domain plus ADGF/ADA2-specific domains that mediate
dimerization and cell-surface-receptor binding, and the abstract states that
ADA2 is "specifically designed to act in the extracellular environment". This
supports accepting the extracellular and homodimer/proteoglycan/receptor rows
where they are directly asserted; the receptor and growth-factor rows are
real, but they are treated as non-core relative to the enzymatic adenosine
deamination.

PMID:20453107 provides the human monocyte/macrophage context: "ADA2 is secreted
by monocytes undergoing differentiation into macrophages or DCs" and binds the
cell surface through proteoglycans and adenosine receptors. It also supports
catalysis-independent proliferation of monocyte-activated CD4+ T cells.

Reactome:R-HSA-5693346 explicitly names the extracellular ADA2 reaction and
supports accepting the extracellular adenosine-degradation event. The
neutrophil-degranulation parent Reactome row for the azurophil granule lumen is
left UNDECIDED because the local R-HSA-6798751 summary only says azurophil
granules exocytose and does not itself expose ADA2 participant evidence.

At the family level, human ADA2 belongs in PTHR11409:SF39 and is a valid
recipient for the PTHR11409 root adenosine deaminase, adenosine catabolic
process and inosine biosynthetic process assertions. It should not inherit the
root cytosol/hypoxanthine-loss verdict that is being moved onto the ADA2
secreted branch in the existing PTHR11409 family review.
