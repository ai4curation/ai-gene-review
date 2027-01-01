# DKK1 manual notes

Provider deep research could not be generated in this checkout because the local
environment lacks `agentapi`; these notes record the manual literature synthesis
used for the review.

DKK1 is the reference human member of the Dickkopf family. Fedi et al. cloned
the human SK/Dkk-1 homolog and showed that human Sk/Dkk-1 antagonized Wnt-2
upstream of beta-catenin in NIH3T3 cells [source: PMID:10383463 "human Sk/Dkk-1 caused reversion of Wnt-2 induced morphological alterations and inhibited the Wnt-2 induced increase in uncomplexed beta-catenin levels"]. Semenov et al. then
identified DKK1 as a high-affinity LRP6 ligand that blocks Wnt-induced
Frizzled-LRP6 complex formation [source: PMID:11448771 "Dkk-1 is a high-affinity ligand for LRP6 and inhibits Wnt signaling by preventing Fz-LRP6 complex formation induced by Wnt"]. Bafico et al. independently tied human DKK1 inhibition of
canonical Wnt signaling to the LRP6 component of the receptor complex
[source: PMID:11433302 "Dkk-1 specifically inhibits canonical Wnt signalling by binding to the LRP6 component of the receptor complex"].

The core molecular activity is therefore extracellular LRP5/6 co-receptor
binding, with receptor antagonist activity as its mechanistic outcome. Purified
DKK1 binds multiple LRP6 propeller regions and competes with Wnt ligands
[source: PMID:20093360 "Dkk1 binds to both E1E2 and E3E4 fragments and competes with both Wnt3a and Wnt9b for binding to LRP6"]. Structures of human LRP6 with DKK1
mapped the C-terminal DKK1 domain to the LRP6 E3 surface and explained how DKK1
engages LRP5/6 extracellular domains [source: PMID:21984209 "Dickkopf 1 (DKK1) inhibits Wnt signaling by interacting with the extracellular domains of LRP5/6"]. A later
Kremen structure showed a stable KRM1-DKK1-LRP6 ternary complex
[source: PMID:27524201 "Binary and ternary KRM1ECD-DKK1fl and KRM1ECD-DKK1fl-LRP6PE3PE4 complexes were stable in gel-filtration eluting as distinct monodisperse peaks"].

KREMEN is a co-receptor branch of DKK1 action rather than the sole mechanism.
Binnerts et al. showed that RSPO1 relieves inhibition by interfering with
DKK1/Kremen-mediated LRP6 internalization, increasing LRP6 at the cell surface
[source: PMID:17804805 "RSpo1 activity critically depends on the presence of canonical Wnt ligands and LRP6"]. Reactome models both direct DKK-LRP5/6 receptor
competition and DKK:LRP:KRM trafficking to early endosomes; the endosome is a
post-binding trafficking event, not the native residence of secreted DKK1
[source: Reactome:R-HSA-3769401 "DKK1, 2 and 4 are secreted antagonists of WNT signaling that act by binding to LRP5/6 and preventing the formation of an LRP:FZD receptor complex"] [source: Reactome:R-HSA-5368586 "Binding of DKK1 to LRP6 induces the clathrin-mediated endocytosis of LRP6"].

The annotations that name embryonic patterning, cardiac differentiation,
synapse loss, dopaminergic differentiation, apoptosis or gene expression should
be kept out of the core. They are real contexts or experimental outputs of DKK1
blocking Wnt signaling in particular cells rather than separate direct functions
of the DKK1 gene product. For example, DKK1 is used as a soluble reagent to
stage human embryonic stem-cell differentiation [source: PMID:20559569 "early inhibition of endogenous Wnt/beta-catenin signaling with Dkk1 inhibited cardiac differentiation"], and Alzheimer's disease models use DKK1 induction to connect
amyloid toxicity to Wnt-PCP-JNK and synapse disassembly [source: PMID:23164821 "Clusterin regulates beta-amyloid toxicity via Dickkopf-1-driven induction of the wnt-PCP-JNK pathway"].
