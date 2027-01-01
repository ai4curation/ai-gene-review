# TRPV4 human review notes

## Session 1

- `just fetch-gene human TRPV4` resolved UniProt Q9HBA0 and seeded 142 GOA rows.
- `just paint-losses human TRPV4` reported no IRD or IKR loss on the TRPV4 lineage.
- `just deep-research-falcon human TRPV4 --fallback perplexity-lite` failed because
  the Falcon and Perplexity providers were not available in this environment. Manual
  synthesis is in `TRPV4-deep-research-manual.md`.
- Rat Trpv4 already had a merged review, so the human row decisions were aligned to
  the established rat calls where the same term and evidence source applied:
  calcium-channel and osmosensory terms are core; inherited actin/microtubule
  rows are real but peripheral; mouse adipocyte chemokine/ERK/JNK outputs are
  non-core; organismal diet/glucose/energy phenotypes are downstream
  over-annotations.

### Main decisions

- Core functions: `GO:0005262` calcium channel activity, directly involved in
  `GO:0098703` calcium ion import across plasma membrane; and `GO:0005034`
  osmosensor activity, directly involved in osmosensory signaling and cellular
  hypotonic response.
- `GO:0015275` stretch-activated, monoatomic cation-selective, calcium channel
  activity was accepted for the TRPV4 mechano-osmotic gating mode. Per the
  mechanosensation evidence guide and issue #7187, this asserts that TRPV4 is a
  stretch-activated cation channel that conducts Ca2+, not that it is selective
  for Ca2+.
- `GO:0009612` response to mechanical stimulus was kept as non-core from
  PMID:15753126. Human TRPV4 is sufficient for high-viscosity-evoked cation
  currents in HeLa cells, but the paper does not by itself establish a stronger
  mechanical-detection BP or purified force-from-lipids channel gating.
- The generic transport/process parents (`GO:0006811`, `GO:0006816`,
  `GO:0070509`, `GO:0070588`, `GO:0055085`, `GO:1902656`) were modified to
  `GO:0098703`.
- `GO:0006971` hypotonic response was modified to `GO:0071476` cellular
  hypotonic response, and `GO:0071477` cellular hypotonic salinity response was
  generalized to `GO:0071476`.
- `GO:0009986` cell surface and `GO:0016020` membrane were modified to
  `GO:0005886` plasma membrane.
- The inherited focal adhesion rows were marked over-annotated: the rat
  cytoskeleton paper describes actin-rich structures that resemble focal
  adhesions, not a focal-adhesion marker.
- The three bare `GO:0005515` protein binding rows, for AQP4 and DDX3X, were
  removed per the protein-binding policy. Both interactions are real regulatory
  contexts but do not define a more specific TRPV4 molecular function.
- `GO:0045989` positive regulation of striated muscle contraction and
  `GO:0097497` blood vessel endothelial cell delamination were left
  `UNDECIDED`: the accessible evidence does not substantiate those exact
  process terms.

## Articular chondrocytes and dynamic loading

In primary human chondrocytes from healthy and osteoarthritic cartilage,
Steinecker-Frohnwieser et al. measured a calcium rise after the TRPV4 agonist
GSK1016790A (Fig. 2). Their separate cyclic-stretch experiment measured
transcript abundance. The calcium traces therefore establish agonist sensitivity
in human cells and leave the initiating stimulus during joint loading open.
[Human chondrocytes, PMID:37175575](https://pubmed.ncbi.nlm.nih.gov/37175575/)

The [cartilage loading module](../../../modules/trpv4_cartilage_loading.yaml)
uses the porcine experiments. Phan et al. found that TRPV4 inhibition reduced
the calcium response and regulatory volume decrease after hypotonic swelling.
O’Conor et al. measured calcium responses to relative hypo-osmotic shifts
and, in a separate experiment, repeatedly compressed precultured constructs.
Loaded constructs accumulated more sulfated glycosaminoglycan and collagen
than free-swelling controls. TRPV4 inhibition during loading prevented both
gains. Phan et al. proposed that fluid displacement and reabsorption during
loading change the osmotic environment of chondrocytes. Whether this opens the
channel during a particular loading cycle remains unresolved. [Osmotic challenge, PMID:19790068](https://pubmed.ncbi.nlm.nih.gov/19790068/) · [Compression, PMID:24474754](https://pubmed.ncbi.nlm.nih.gov/24474754/)

O’Conor et al., Results for Figure 3C–D, describe the increase in loaded disks
and the effect of adding GSK205 during loading. [Figure 3 and Results, PMID:24474754](https://pmc.ncbi.nlm.nih.gov/articles/PMC3910592/#F3)

> total sulfated glycosaminoglycan (s-GAG) content (P = 0.01) and total collagen content (P < 0.01), whereas the presence of GSK205 prevented these increases

Phan et al. deposited the porcine chondrocyte TRPV4 cDNA as GenBank EU784669.
UniProtKB:B3VP30 lists this mRNA and its translation ACF05802.1 for *Sus scrofa*.
[Phan et al., PMID:19790068](https://pubmed.ncbi.nlm.nih.gov/19790068/) · [UniProtKB:B3VP30](https://rest.uniprot.org/uniprotkb/B3VP30.txt)

Servin-Vences et al. identify hypo-osmotic challenge as the stimulus in
O’Conor et al.’s calcium-imaging experiment. They tested force directly in primary mouse chondrocytes.
Both TRPV4 and PIEZO1 contributed to currents evoked by deflecting the substrate
at cell contacts. Pressure-clamp stretch currents persisted in Trpv4-null
patches and were attenuated by Piezo1 knockdown. These assays distinguish
cell–matrix force transmission from stretch applied to an excised patch.
[Contact deflection and patch stretch, PMID:28135189](https://pubmed.ncbi.nlm.nih.gov/28135189/)

## TRPV4 in the endothelial response to laminar flow

Hong et al. exposed human aortic endothelial monolayers to unidirectional laminar flow. GCaMP imaging revealed focal calcium signals at the downstream end of aligned cells. Adding GSK205 during imaging suppressed calcium activity. In a separate experiment, TRPV4 siRNA reduced eNOS levels and increased nuclear NF-κB p65 in cells exposed to laminar flow. The genetic perturbation supports IMP for GO:0097700. The study establishes a channel-dependent signaling response and leaves the mechanism of initial channel activation open. [Hong et al., Figures 2 and 5 and Supplemental Figure 8](https://pmc.ncbi.nlm.nih.gov/articles/PMC11213468/)

Mendoza et al. also found that TRPV4-specific siRNA reduced endothelial calcium influx evoked by shear. Their cached abstract identifies mouse mesenteric arteries in the vasodilation experiment and TRPV4-transfected HEK-293 cells in the reconstitution experiment. It leaves the species of the siRNA-treated endothelial cells unspecified. The human assignment comes from Hong et al. [Mendoza et al.](https://pubmed.ncbi.nlm.nih.gov/19966050/)

The existing GO:0009612 annotation concerns a viscosity challenge. GO:0097700 specifies laminar fluid shear and vascular endothelial cells. QuickGO places it under GO:0097699 and GO:0071498 and returns no more specific is_a or part_of descendants. The GO-CAM index contains no human TRPV4 activity. Reactome explicitly includes the TRPV4 calcium transport reaction R-HSA-9858800 in the human laminar-flow pathway. [QuickGO term](https://www.ebi.ac.uk/QuickGO/term/GO:0097700) · [Reactome pathway](https://reactome.org/content/detail/R-HSA-9856530)

QuickGO exact-term queries on 2026-12-31 found no human GO:0097700 annotation for TRPV4 or the comparator channels PIEZO1, PKD2 and TRPC1. AKT1 and PDPK1 both carry it by TAS from the same Reactome pathway. The proposed TRPV4 annotation rests on the human endothelial experiment.
