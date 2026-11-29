# TGFB1 notes

Deep research providers unavailable (no API keys). Notes from UniProt P01137 and cached literature.

## Identity / localization
- Transforming growth factor beta-1. Synthesized as a proprotein cleaved in the Golgi into the
  Latency-associated peptide (LAP) and the mature TGF-beta-1 cytokine, which remain non-covalently associated
  as the small latent complex, stored in the extracellular matrix and at the cell surface via LTBP1,
  LRRC32/GARP and LRRC33/NRROS.
- [UniProt P01137 "SUBCELLULAR LOCATION: [Transforming growth factor beta-1]: Secreted"]; LAP is "Secreted, extracellular space, extracellular matrix".
- Activation: integrins (ITGAV:ITGB6/ITGB8) distort LAP and release active TGF-beta-1 [UniProt "results in distortion of the Latency-associated peptide chain and subsequent release of the active TGF-beta-1"].
- Localization conclusion: secreted, extracellular space/matrix and tethered at the cell surface in the latent
  complex; signals by binding cell-surface TGF-beta receptors. It is not an intrinsic membrane or cytosolic
  protein; nuclear/cytoplasmic and neuronal-compartment annotations are minor/indirect pools.

## Function
- [UniProt "Multifunctional protein that regulates the growth and differentiation of various cell types"].
- Secreted cytokine/growth factor; binds TGF-beta receptors (type I/II/III), activating SMAD signaling. Highly
  pleiotropic: fibrosis/ECM, immune regulation (Treg, IgA switching), EMT, proliferation control, development,
  wound healing. Most process annotations are legitimate downstream roles of this one signaling ligand and are
  marked non-core.

## Mechanobiology Batch E pass - 2026-11-29

TGFB1 fits Batch E as a fibrosis-linked output and matrix-stored cytokine, not as
a primary detector of stretch, shear, membrane tension, or substrate stiffness.
Its direct core activity is receptor binding by the active TGF-beta-1 dimer,
which initiates TGFBR1/TGFBR2 kinase and SMAD signaling; collagen biosynthesis,
myofibroblast differentiation, extracellular-matrix assembly, EMT, miRNA
transcription, and related fibrosis rows are downstream target-cell outputs and
remain non-core in this review.

The mechanobiology-specific step is force-dependent activation of the latent
complex. The cell-surface GARP paper showed [PMID:22278742, ABSTRACT,
"Integrin alpha(V)beta(6) and to a lesser extent alpha(V)beta(8) are able to
activate TGFbeta from the GARP-proTGFbeta1 complex."] UniProt's curated DOMAIN
text summarizes the mechanical requirement for latent-complex opening:
[file:human/TGFB1/TGFB1-uniprot.txt, CC:DOMAIN, "Activation by integrin requires
force application by the actin cytoskeleton, which is resisted by the 'milieu
molecules' (such as LTBP1, LRRC32/GARP and/or LRRC33/NRROS), resulting in
distortion of the prodomain and release of the active TGF-beta-1"]

Thus the local chain is matrix or cell-surface force on latent TGFB1 complexes
held by LTBP/GARP/NRROS plus alphaV integrins -> release of active TGF-beta-1 ->
TGF-beta receptor and SMAD signaling -> fibroblast activation, matrix gene
expression, and ECM deposition. The force-transducing receptors and tethers do
the mechanical activation; TGFB1 supplies the latent ligand and active cytokine.
The existing `GO:0050896` cellular response to mechanical stimulus row therefore
stays non-core, and no direct `detection of mechanical stimulus` term is added.
