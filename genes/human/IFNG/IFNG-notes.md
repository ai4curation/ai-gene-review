# IFNG review notes

Family-batched review of human IFNG in PANTHER `PTHR11419` on 2026-12-07.
IFNG is the only reviewed human Swiss-Prot member of this family in the cached
PANTHER member inventory, and it sits in the sole `PTHR11419:SF0` subfamily.

Automated OpenAI deep research was attempted but was unavailable in this
checkout (`Provider 'openai' not available. Available: claude_code`). This
review was therefore built from the cached UniProt, GOA, PAINT, Reactome and
primary-publication records.

## Core synthesis

Human IFNG is a secreted type II interferon cytokine. The mature extracellular
homodimer binds IFNGR1 and assembles the IFNGR1/IFNGR2 receptor complex,
triggering JAK1/JAK2 and STAT1 signaling and downstream transcriptional
responses for macrophage activation, antigen presentation, and antiviral,
antimicrobial and antitumor immunity.

The most stable core GO assertions are extracellular region, cytokine activity,
type II interferon receptor binding, type II interferon-mediated signaling
pathway, macrophage activation, adaptive immune response, positive regulation
of STAT tyrosine phosphorylation, positive regulation of MHC class II
biosynthetic process, positive regulation of RNA-polymerase-II transcription,
response to virus and cellular response to virus.

## PAINT review

`PTHR11419` is a coherent IFNG cytokine family with one human reviewed member.
The current PAINT slice has six IBD rows. Five rows are sound for human IFNG:
extracellular region, cytokine activity, adaptive immune response, macrophage
activation and type II interferon-mediated signaling pathway. The first two
process rows include human IFNG itself as a seed or rest on the same
one-to-one-ortholog branch, as captured in `IFNG-phylo.yaml`.

The older `GO:0006959` humoral immune response row at `PTN000152037` is an
Amniota placement seeded from mouse Ifng. The phylogenetic summary places human
IFNG below that speciation node without an intervening duplication, so the row
was kept as a true but non-core inherited immune output.

## Contextual rows

Many experimental GOA rows are real IFNG-dependent cell responses rather than
separate core functions of the ligand. Examples kept as non-core include
context-specific apoptosis in HeLa cells, IFNG-driven autophagy, vascular and
epithelial outputs, exosome-like vesicle release by intestinal epithelial
cells, and cytokine-production readouts. Combination-treatment papers were
treated more cautiously: the CXCL16-shedding paper uses a TNFA/IL1B/IFNG
cytokine mix, and the THP-1 macrophage-polarization rows cite IFNG+LPS as an
M1-polarizing reagent while testing IL-16/miR-145 rather than IFNG itself.

## Osteoclast/RANKL annotation

The PMID:16220542 osteoclastogenesis paper is about IFNG-producing T cells,
not IFNG alone as a positive osteoclast-differentiation factor. Its abstract
reports that IFNG-positive T cells have elevated soluble and membrane RANKL and
that osteoclastogenesis increased when anti-IFNG antibodies were added, so the
existing `GO:0045672` and `GO:2000309` rows were removed.
