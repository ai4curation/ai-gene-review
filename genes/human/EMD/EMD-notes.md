# EMD notes

## Primary function

EMD encodes emerin, a LEM-domain tail-anchored protein that resides primarily
at the nuclear inner membrane. The cleanest molecular function annotation is
actin binding: Holaska et al. purified emerin-associated actin from HeLa nuclear
extracts and showed that recombinant emerin caps pointed ends of F-actin
[PMID:15328537, "Emerin binds F-actin with high affinity"].

This actin-binding activity is part of nuclear-envelope organization rather
than a generic cytoskeletal process. The same study concluded that emerin helps
build a cortical actin network at the inner nuclear membrane [PMID:15328537,
"We propose that emerin contributes to the formation of an actin-based cortical
network at the nuclear inner membrane"].

EMD also contributes to nuclear-envelope stiffness in a NEMP1/emerin complex.
Tsatskis et al. showed EMERIN/NEMP1 biochemical association and measured softer
nuclear envelopes after EMERIN knockdown by atomic-force microscopy
[PMID:32923640, "Knockdown of EMERIN softened the NE in both T24 and SHP77
cells"].

## Secondary roles

Emerin has secondary signaling and cytoskeletal links:

- It binds beta-catenin through an APC-like domain and limits beta-catenin
  accumulation in the nucleus, which supports the existing Wnt-pathway rows as
  real but not the central structural function [PMID:16858403, "Emerin
  interacts with beta-catenin through a conserved adenomatous polyposis coli
  (APC)-like domain."].
- A fraction of emerin reaches the outer nuclear membrane and peripheral ER in
  fibroblasts and links the centrosome to the nuclear envelope through tubulin
  [PMID:17785515, "a significant fraction of emerin is located at the outer
  nuclear membrane and peripheral ER"].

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
