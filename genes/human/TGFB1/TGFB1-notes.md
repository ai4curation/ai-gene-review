# TGFB1 notes

Deep research providers unavailable (no API keys). Notes from UniProt P01137 and cached literature.

## Identity / localization
- Transforming growth factor beta-1. Synthesized as a proprotein cleaved in the Golgi into the
  Latency-associated peptide (LAP) and the mature TGF-beta-1 cytokine, which remain non-covalently associated
  as the small latent complex, stored in the extracellular matrix and at the cell surface via LTBP1,
  LRRC32/GARP and LRRC33/NRROS.
- [source: file:human/TGFB1/TGFB1-uniprot.txt "SUBCELLULAR LOCATION: [Transforming growth factor beta-1]: Secreted"] (UniProt P01137); LAP is "Secreted, extracellular space, extracellular matrix".
- Activation: integrins (ITGAV:ITGB6/ITGB8) distort LAP and release active TGF-beta-1 [source: file:human/TGFB1/TGFB1-uniprot.txt "results in distortion of the Latency-associated peptide chain and subsequent release of the active TGF-beta-1"] (UniProt).
- Localization conclusion: secreted, extracellular space/matrix and tethered at the cell surface in the latent
  complex; signals by binding cell-surface TGF-beta receptors. It is not an intrinsic membrane or cytosolic
  protein; nuclear/cytoplasmic and neuronal-compartment annotations are minor/indirect pools.

## Function
- [source: file:human/TGFB1/TGFB1-uniprot.txt "Multifunctional protein that regulates the growth and differentiation of various cell types"] (UniProt).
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
complex. The cell-surface GARP paper showed [source: PMID:22278742 "Integrin α(V)β(6) and to a lesser extent α(V)β(8) are able to activate TGFβ from the GARP-proTGFβ1 complex."] (ABSTRACT) UniProt's curated DOMAIN
text summarizes the mechanical requirement for latent-complex opening:
[source: file:human/TGFB1/TGFB1-uniprot.txt "Activation by integrin requires force application by the actin cytoskeleton, which is resisted by the 'milieu molecules' (such as LTBP1, LRRC32/GARP and/or LRRC33/NRROS), resulting in distortion of the prodomain and release of the active TGF-beta-1"] (CC:DOMAIN)

Thus the local chain is matrix or cell-surface force on latent TGFB1 complexes
held by LTBP/GARP/NRROS plus alphaV integrins -> release of active TGF-beta-1 ->
TGF-beta receptor and SMAD signaling -> fibroblast activation, matrix gene
expression, and ECM deposition. The force-transducing receptors and tethers do
the mechanical activation; TGFB1 supplies the latent ligand and active cytokine.
The existing `GO:0071260` cellular response to mechanical stimulus row therefore
stays non-core, and no direct `detection of mechanical stimulus` term is added.


## 2026-12-10 LIGANDS_IN_SIGNALING batch 7

Applied decision 4 of the LIGANDS_IN_SIGNALING project. Ten rows are MODIFYed to GO:0048018 receptor ligand activity, because cytokine activity (GO:0005125) is asserted on its own rows. They are the GO:0005114 type II TGF-beta receptor binding rows, the GO:0005160 TGF-beta receptor binding row, and the GO:0034713/GO:0034714 type I/III receptor binding rows. The two receptor-binding cores are merged into one core on GO:0005125 cytokine activity (a child of GO:0048018). It keeps directly_involved_in GO:0007179 and GO:0060391 and both supporting quotes. The receptor-partner protein-binding rows remain REMOVE under the protein-binding policy.

Review follow-up on the same day. Each of the seven TGFBR1/TGFBR2 MODIFY rows now opens with a sentence specific to its evidence and quotes its own source: the abstract (only abstracts are cached) or the curated UniProt function statement for the ARBA rows. The three GO:0034714 type III receptor (betaglycan) rows are kept as KEEP_AS_NON_CORE rather than modified. Betaglycan lacks a signaling domain and presents ligand to TGFBR2 [source: PMID:10092230 "The type III receptor (TBRIII) lacks a recognizable signaling domain"]. TGF-beta1 binding to it therefore does not change a receptor's activity in the sense of GO:0048018, and the specific binding term is the accurate one.

Second review round: the betaglycan rows now cite the TGFBR3 UniProt record (mature TGFB1 among its ligands) and PMID:23826237 on ligand presentation. The earlier TGFB1 UniProt quote came from the LAP-chain block, so it was replaced. Two quotes about TGF-beta2 were removed from the IDA type II row and the IMP type I row; the type I row now cites PMID:1333888.

## Matrix prestrain and latent TGF-β1 availability

Klingberg et al. stretched decellularized, fibroblast-derived matrix before human dermal myofibroblasts contracted on it. Prior matrix strain increased release of active TGF-β1 during the subsequent contraction (Figure 7) [source: PMID:25332161 "prestraining ECM alone is sufficient to increase the release of active TGF-β1 by subsequent hDMf contraction"]. In a separate cell-free assay, sufficiently large imposed strain released active ligand from the matrix [source: PMID:25332161 "high strain is able to mechanically open the latent complex for active TGF-β1 release even in the absence of cells"]. The measured output was availability of the stored cytokine; the experiment did not measure a change in TGFB1 transcription.

## Stretch-responsive ligand production and activation, 2026-12-30

QuickGO returned two RGD expression-pattern (IEP) records for rat Tgfb1 (P17246) on GO:0071260. Neonatal rat ventricular myocytes increased TGF-β transcript under mechanical loading. In a separate study of neonatal rat cardiomyocytes, cyclic stretch increased secreted TGF-β1. Recombinant TGF-β1 increased miR-208a, and a TGF-β1 antibody attenuated the response to stretch. The latter experiment identifies a signaling contribution beyond a correlation with expression. [PMID:19012730](https://pubmed.ncbi.nlm.nih.gov/19012730/) and [PMID:24120154](https://pubmed.ncbi.nlm.nih.gov/24120154/)

The human dermal myofibroblast experiment addressed a different step. Prestraining the extracellular matrix increased the active ligand released by subsequent contraction. This provides a route to local TGF-β1 activity without requiring new transcription. The human cellular-response transfer remains non-core. TGF-β1 supplies the cytokine signal downstream of loading. [PMID:25332161](https://pubmed.ncbi.nlm.nih.gov/25332161/)

The GOA snapshot contains 441 records. Six had been collapsed among the GARP interaction, cytokine activity, receptor signaling and positive regulation of gene expression rows. Separate reasons now identify the assigning resource and date for each. The two stellate-cell annotations request target-specific excerpts from the TGF-β1 treatment figures. [PMID:19651619](https://pubmed.ncbi.nlm.nih.gov/19651619/), [PMID:32644293](https://pubmed.ncbi.nlm.nih.gov/32644293/), [PMID:19913496](https://pubmed.ncbi.nlm.nih.gov/19913496/) and [PMID:26634652](https://pubmed.ncbi.nlm.nih.gov/26634652/)

The current BHF-UCL annotations for both increased and decreased expression from Ogawa et al. also use `occurs_in(CL:0000122)`. That class is a stellate neuron. The paper identifies human hepatic stellate cells, which are CL:0000632. Both source defects request the cell-type correction. [PMID:19913496](https://pubmed.ncbi.nlm.nih.gov/19913496/)

## Cytokine activity of mature TGF-β1, 2026-12-30

The seven type I, type II and general receptor-binding records describe ligand contacts. QuickGO lists receptor ligand activity (GO:0048018) as an is_a ancestor of cytokine activity (GO:0005125). The latter term captures the measured effect of the mature ligand. Active TGF-β1 drove primary human dermal fibroblasts toward a myofibroblast phenotype, increasing the fraction with α-SMA-positive stress fibers from 7 ± 5% to 40 ± 15%. [PMID:25332161](https://pubmed.ncbi.nlm.nih.gov/25332161/)

Wrana et al. showed that growth inhibition and early gene responses require type II receptor kinase activity and association with the type I receptor. Lai et al. identified the ligand as TGF-β1 in their chicken receptor experiments. Both cloned type I receptors bound it with the type II receptor present, and only ALK5 stimulated the PAI-1 reporter. The Barnett abstract focuses on chicken type II and III receptors and TGF-β2. The Rötzer abstract likewise assigns its splice-form result to TGF-β2. The isoform-specific functional evidence on those records comes from the independent TGF-β1 assays. [PMID:1333888](https://pubmed.ncbi.nlm.nih.gov/1333888/), [PMID:10885742](https://pubmed.ncbi.nlm.nih.gov/10885742/), [PMID:8167376](https://pubmed.ncbi.nlm.nih.gov/8167376/) and [PMID:11157754](https://pubmed.ncbi.nlm.nih.gov/11157754/)
