# CNTFR (human, UniProt P26992) — review notes

Reviewed 2026-12-23. Status DRAFT. All 69 GOA rows reviewed; rows sharing a term share a verdict
(the bare protein-binding rows split by partner, as the policy allows).

## What the gene is

The GPI-anchored, non-signalling ligand-binding alpha chain of the CNTF receptor
[source: PMID:1648265 "In contrast to all known receptors, the CNTF receptor is anchored to cell membranes by a glycosyl-phosphatidylinositol linkage."].
CNTF binds it first and the pair recruits gp130 and LIFR
[source: PMID:36930708 "CNTF binds to CNTF receptor subunit alpha (CNTFRα) first and then assembles into a 1:1:1:1 quaternary signaling complex with gp130 and LIFR"].
It is also the receptor for CLCF1 / CLCF1-CRLF1
[source: PMID:11294841 "an absolute requirement of the membrane form of CNTFR was required to generate a functional response to the composite cytokine"],
and works in soluble form as part of a heterodimeric ligand (PMID:7681218, PMID:31932351).

## Sources and limits

- `CNTFR-uniprot.txt`; all 17 GOA PMIDs cached (full text for PMID:18775332, 19386761, 21912637,
  26858303, 36930708; the rest abstract-only).
- Reactome R-HSA-6783530 and R-HSA-6783556 read with `git show` (outside the sparse checkout; not
  quoted, titles filled). R-HSA-5696490 and R-HSA-5696491 are not cached; titles left as
  placeholders.
- QuickGO definitions checked for GO:0140597, GO:7770013, GO:0019898, GO:0097059, GO:0070110,
  GO:0004897; term search for CNTF terms (GO:0070119 ciliary neurotrophic factor binding exists).
- No PANTHER tree (PANTHER data unreachable); no provider deep research; no extra PubMed searches.

## Decisions

- Core: CNTF receptor activity (in the CNTF receptor complex, external side of plasma membrane, CNTF
  signalling) and cytokine binding of CLCF1 (CNTFR-CLCF1 complex).
- IBA IL-11 receptor activity and IL-11 binding (node PTN002745550, seeded by IL11RA and mouse
  Il11ra1) UNDECIDED: CNTFR's ligands are CNTF, CLCF1 and humanin, and no study reports IL-11
  binding, but the PANTHER tree could not be read, so where the node sits relative to the IL11RA
  and CNTFR lineages is unknown and an IBA is not overruled without it. Needs a `just phylo` run.
  The GO_REF:0000108 IL-11 signalling row derived from them stays MARK_AS_OVER_ANNOTATED on its own
  evidence (nothing places CNTFR in IL-11 signalling).
- IBA positive regulation of cell population proliferation MARK_AS_OVER_ANNOTATED: the only CNTFR
  proliferation study shows inhibition of OPC proliferation.
- Bare protein binding: rows with CNTF partners MODIFY to GO:0070119, CLCF1 partners to
  GO:0019955 cytokine binding, gp130/LIFR partners to GO:0005102; CRLF1-only, SORL1 and humanin
  rows REMOVE.
- GO:0019898 extrinsic component of membrane MODIFY to GO:0009897 (GPI anchor is covalent).
- Signal transduction, membrane, protein-containing complex and signaling receptor activity
  TOO_GENERAL.
- Soluble-form functions (extracellular region, cytokine activity, protein carrier activity),
  apical membrane (RPE), nervous system development, neuron survival, OPC proliferation, humanin
  receptor complex and gp130/LIFR binding KEEP_AS_NON_CORE.

## Source defects

- PAINT node PTN002745550 propagates IL-11 receptor activity and IL-11 binding to CNTFR; the node
  may span both the IL11RA and CNTFR lineages. Worth a PAINT check once the tree can be read
  (candidate IRD on the CNTFR branch if so). Not confirmed against the tree.
- GO:0019898 (TAS, PMID:1648265) should be the external side of the plasma membrane for a
  GPI-anchored protein.
