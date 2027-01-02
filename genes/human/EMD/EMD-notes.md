# EMD notes

## Primary function

EMD encodes emerin, a LEM-domain tail-anchored protein that resides primarily
at the nuclear inner membrane. The cleanest molecular function annotation is
actin binding: Holaska et al. purified emerin-associated actin from HeLa nuclear
extracts and showed that recombinant emerin caps pointed ends of F-actin
[source: PMID:15328537 "Emerin binds F-actin with high affinity"].

Holaska et al. proposed that capping helps stabilize a cortical actin network at the
inner nuclear membrane. Figure 4 depicts this model. Figure 3 measures capping in vitro.
[source: PMID:15328537 "We propose that emerin contributes to the formation of an actin-based cortical network at the nuclear inner membrane, conceptually analogous to the actin cortical network at the plasma membrane."] [Holaska et al., Figures 3–4](https://pubmed.ncbi.nlm.nih.gov/15328537/)

EMD also contributes to nuclear-envelope stiffness in a NEMP1/emerin complex.
Tsatskis et al. showed EMERIN/NEMP1 biochemical association and measured softer
nuclear envelopes after EMERIN knockdown by atomic-force microscopy
[source: PMID:32923640 "Knockdown of EMERIN softened the NE in both T24 and SHP77 cells"].

## Secondary roles

Emerin has secondary signaling and cytoskeletal links:

- It binds beta-catenin through an APC-like domain and limits beta-catenin
  accumulation in the nucleus, which supports the existing Wnt-pathway rows as
  real but not the central structural function [source: PMID:16858403 "Emerin interacts with beta-catenin through a conserved adenomatous polyposis coli (APC)-like domain."].
- A fraction of emerin reaches the outer nuclear membrane and peripheral ER in
  fibroblasts and links the centrosome to the nuclear envelope through tubulin
  [source: PMID:17785515 "a significant fraction of emerin is located at the outer nuclear membrane and peripheral ER"].

## Spindle-associated membrane caveat

PMID:19494128 is about Samp1/TMEM201, not EMD. The abstract makes the contrast
explicit: "another integral inner nuclear membrane protein, emerin, was absent
from the spindle-associated membranes." The emerin spindle pole and cortical ER
rows that cite this paper are therefore unsupported.

## Emerin phosphorylation during nuclear loading

Guilluy et al. measured how isolated nuclei responded to repeated pulls on
nesprin-1. Re-expressing wild-type emerin restored adaptive stiffening in
emerin-depleted nuclei. The Y74F/Y95F mutant failed to restore stiffening or
load-dependent recruitment of lamin A/C. Disrupting nuclear actin filaments
did not abolish this response. The phosphorylation experiment thus supports a
distinct role alongside emerin’s pointed-end actin capping. The biochemical
step connecting phospho-emerin to lamin recruitment remains open. [Guilluy et al., Figures 2–3](https://pubmed.ncbi.nlm.nih.gov/24609268/) · [Nuclear stiffening module](../../../modules/emerin_lamin_nuclear_stiffening.yaml)

Stiffness depends on the readout. Emerin depletion increased initial rigidity
in the nesprin-pulling experiment but prevented further reinforcement. The
atomic-force microscopy measurements of T24 and SHP77 cells in the NEMP study found a softer nuclear
envelope after emerin knockdown. These experiments probe different loading
geometries and cell types. [Guilluy et al., Figure 2c](https://pubmed.ncbi.nlm.nih.gov/24609268/) · [NEMP study, Figure 5](https://pubmed.ncbi.nlm.nih.gov/32923640/)

Guilluy et al. also loaded integrins on intact cells with fibronectin-coated
beads and measured increased emerin phosphorylation. This direct readout
supports GO:0071260 (cellular response to mechanical stimulus, IDA). The
Y74F/Y95F rescue experiment separately tested why the modification matters
for nuclear stiffening. [Guilluy et al., Figure 3 and Supplementary Figure 5b](https://pubmed.ncbi.nlm.nih.gov/24609268/)

Rat Rac1 provides a comparator for the IDA annotation. Stretch changed Rac
activity, and a constitutively active mutant altered the response. Human
PTPN11 illustrates a different experimental inference. SHP2 depletion
diminished flow-induced Gab1 phosphorylation, supporting an upstream IMP
annotation to the same process. The emerin IDA rests on the measurement of
emerin phosphorylation itself. [Katsumi et al.](https://pubmed.ncbi.nlm.nih.gov/12105187/) · [Xu et al.](https://pubmed.ncbi.nlm.nih.gov/26706435/)

## Nuclear shape and emerin distribution under sustained strain

Bautista et al. measured nuclear shape in human skin fibroblasts (PMID:31771260, Results §3.3, Fig. 4). “We thus studied the influence of increasing mechanical strains on the nuclear shape of wild type (Emd+/y) and emerin null (Emd−/y) human skin fibroblasts by patterning them on increasingly narrow rectangular fibronectin islands inked on HMDS-coated coverslips (Figure 4A,B).” “Indeed, rescuing emerin expression in Emd−/y cells by lentiviral transduction of a SNAP-tag N-terminal fusion to wild type emerin (SNAP-emerin) results in a full recovery of normal nuclear responses to forces, with no significant difference in NSI compared to wild type Emd+/y fibroblasts (ns, Figure 4C).” This rescue restores nuclear shape on the patterns. It does not measure the rigidity of isolated nuclei.

The redistribution experiment used endogenous emerin in wild-type cells (PMID:31771260, Figs. 5–6). “The distribution of emerin was studied in wild type Emd+/y skin fibroblasts micropatterned on increasingly narrow rectangular fibronectin islands using cell permeabilization with Triton-X100 to image the entire cellular pool of ER, ONE, and INE emerin or with saponin to image only the ER and ONE pools (Figure 5).” “A quantitative analysis of cells treated with Triton X-100, reveals that the ratio of ER to total nuclear envelope emerin increases by about 25% as the nucleus adapts to strains (p < 0.01, Figure 6A).” “A similar analysis of cells permeabilized with saponin confirms that the amount of endogenous ER and ONE emerin increases significantly when the nucleus is subjected to mechanical strains in micropatterns (Figure 6B).” The ER-to-envelope ratio resolves a peripheral ER pool. Saponin alone leaves ER and outer nuclear membrane pooled. A predicted C-terminal membrane helix in UniProt P50402 (FT TRANSMEM 223..243) places the peripheral ER protein in the membrane.

Fernandez et al. report the separate self-assembly measurement in PMID:35178558 (abstract). “We show that emerin monomers form localized oligomeric nanoclusters stabilized by both lamin A/C and the SUN1-containing linker of nucleoskeleton and cytoskeleton (LINC) complex.” “In nuclei subjected to mechanical challenges, the mechanotransduction functions of emerin are coupled to changes in its oligomeric state, and the incremental self-assembly of emerin determines nuclear shape adaptation against mechanical forces.” These observations leave the relationship between oligomerization and the phosphosite-dependent stiffening measured in PMID:24609268 open.

QuickGO exact-term checks on 2026-12-30 returned GO:0005789 for human LBR (IDA and IEA), with no exact hit for human TMPO or EMD. No retained EMD term entails the ER membrane through is_a or part_of. The emerin–lamin stiffening module models the isolated-nucleus assay. The GO-CAM index lists no activity for human P50402.


## Pointed-end capping by the nucleoplasmic domain

Holaska et al. used HeLa nuclear lysates to detect the association with actin. [source: PMID:15328537 "Consistent with previous reports (Fairley et al. 1999; Lattanzi et al. 2003), antibodies specific for emerin coprecipitated actin from HeLa cell nuclear lysates, as shown by Western blotting with immune serum (Figure 1B, Im)."] The capping assay used a separate, purified preparation. [source: PMID:15328537 "The full nucleoplasmic domain of wild-type emerin (residues 1–222) and corresponding mutants (detailed in Holaska et al. 2003) were expressed in bacteria and purified as described (Lee et al. 2001; Holaska et al. 2003)."] [source: PMID:15328537 "Purified rabbit actin was purchased from Cytoskeleton."] Holaska et al. cite Lee et al. for the construct. Segura-Totten et al. used the Lee et al. construct in a separate BAF assay and identify the species in the Figure 2 legend. [source: PMID:12163470 "Blots bearing human emerin protein (residues 1–222) were cut into strips."] The capping evidence comes from Holaska et al. [Holaska et al., Figures 1 and 3](https://pubmed.ncbi.nlm.nih.gov/15328537/) · [Segura-Totten et al.](https://pubmed.ncbi.nlm.nih.gov/12163470/)

With barbed ends blocked by gelsolin, the second color marked growth at the pointed end. [source: PMID:15328537 "In the absence of emerin, single filaments contained both short red (gelsolin–actin seeds) and longer green (pointed-end growth) segments (Figure 3D)."] [source: PMID:15328537 "However, when emerin was present, the preformed filaments remained predominantly short and red, demonstrating that emerin blocks pointed-end growth (Figure 3D)."] Dilution of preformed filaments tested subunit loss. [source: PMID:15328537 "Supporting our model, depolymerization was slowed up to 8-fold by emerin (Figure 3B)."] The filament-binding activity (GO:0051015) describes physical association. The direction of growth and the dilution experiment identify pointed-end capping (GO:0051694). Faster bulk polymerization in Figure 2A is consistent with stabilization of existing filaments. That measurement does not establish a second mechanism such as nucleation or branching. [Holaska et al., Figure 3](https://pubmed.ncbi.nlm.nih.gov/15328537/)

The cellular model and the stiffening experiment answer different questions. Holaska et al. presented a cortical-network model. [source: PMID:15328537 "We propose that emerin stabilizes and promotes the formation of a nuclear actin cortical network, analogous to the actin cortical network at the plasma membrane (Figure 4)."] Guilluy et al. tested repeated loading through nesprin-1. [source: PMID:24609268 "Consistent with this, we found that treatment of nuclei with agents that disrupt actin filaments (latrunculin A or cytochalasin D) did not affect stiffening of isolated nuclei in response to force (Figure 2b)."] Whether pointed-end capping bears load in intact nuclei remains open. The emerin–lamin stiffening module describes that load response. The GO-CAM index lists no activity for P50402. [Holaska et al., Figure 4](https://pubmed.ncbi.nlm.nih.gov/15328537/) · [Guilluy et al., Figure 2](https://pubmed.ncbi.nlm.nih.gov/24609268/) · [Emerin–lamin stiffening module](../../../modules/emerin_lamin_nuclear_stiffening.yaml)

QuickGO exact-term searches on 2026-12-31 returned no GO:0051694 row for human EMD. Human tropomodulins carry electronic mappings. Chicken skeletal tropomodulin and C. elegans UNC-94 carry IDA annotations for this process. They provide comparisons for term usage. The proposed human emerin annotation rests on the direct filament assays. GO:0051694 has no is_a or part_of descendants, and the existing nuclear membrane organization and actin filament binding terms do not entail it. [Pointed-end actin filament capping](https://www.ebi.ac.uk/QuickGO/term/GO:0051694)
