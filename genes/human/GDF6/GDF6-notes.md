# GDF6 (Growth/differentiation factor 6; BMP-13; GDF16) — curation notes

UniProt: Q6KF10 (human). 455 aa precursor; signal peptide 1-22, propeptide 23-335,
mature chain 336-455 (PRO_0000042253). Member of the TGF-beta family (PANTHER
PTHR11848, subfamily SF43), a secreted, disulfide-linked homodimeric BMP/GDF ligand.

## Provenance of queries
- PubMed MCP: `GDF6 BMP type I receptor ALK3 ALK6 SMAD` → PMID:21702718 (and the
  well-characterised PMID:16049014, cached).
- PubMed MCP: `Gdf6 knockout mouse joint skeletal development` → 0 hits (over-constrained);
  mouse joint biology taken from the Settle/Storm work reviewed inside PMID:26643732.
- Cached full text / abstracts used: PMID:16049014, PMID:23307924 (abstract-only cache),
  PMID:26643732 (full text), PMID:32737436 (full text).

## Molecular identity and location
- Secreted ligand. UniProt SUBCELLULAR LOCATION: "Secreted {ECO:0000269|PubMed:23307924}".
- Homodimer: UniProt SUBUNIT "Homodimer; disulfide-linked." Interchain disulfide at Cys419.
  This is the basis of the `GO:0042802 identical protein binding` annotation (self-association,
  a structural property, not the core signalling function).
- Core molecular activity = secreted TGF-beta-family **cytokine / receptor ligand** (GO:0005125,
  the family-canonical term used across TGFB1 and the BMP/GDF batch). UniProt also calls it a
  "Growth factor" (FUNCTION + keyword), so GO:0008083 growth factor activity is not biologically
  wrong, but the project represents this family's ligand activity as cytokine activity.

## Receptors and signalling
- GDF6 (=BMP13) signals through BMP **type I** receptors ALK3 (BMPR1A) and ALK6 (BMPR1B) and
  **type II** receptors BMPRII and ActRIIA, activating SMAD1/5/8 (not SMAD2/3)
  [source: PMID:16049014 "overexpression of ALK3 or ALK6 conferred ligand signaling by GDF6, GDF7, and BMP10"] [source: PMID:16049014 "transfection of small hairpin RNA for BMPRII and ActRIIA in MC3T3 cells suppressed the signaling of GDF6, GDF7, and BMP10"] [source: PMID:16049014 "their ability to induce the phosphorylation of Smad1, but not Smad2"]. Because it uses the activin type II receptor ActRIIA, GDF6 carries an
  `activin receptor signaling pathway` (GO:0032924) IDA alongside the canonical `BMP signaling
  pathway` (GO:0030509); the downstream SMAD1/5/8 output is the BMP branch.
- UniProt FUNCTION ties chondrogenic and adipogenic differentiation to the same receptor module:
  "positively regulate differentiation of chondrogenic tissue through the growth factor receptors
  subunits BMPR1A, BMPR1B, BMPR2 and ACVR2A, leading to the activation of SMAD1-SMAD5-SMAD8
  complex ... adipogenesis ... through the growth factor receptors subunits BMPR1A, BMPR2 and
  ACVR2A and the activation of SMAD1-SMAD5-SMAD8 complex and MAPK14/p38".
- Antagonised by NOGGIN (NOG). The SYNS4 variant Y444N sits in the TGF-beta domain NOG/type-I
  interface and is NOG-resistant, giving a gain of BMP signalling
  [source: PMID:26643732 "Y444N GDF6 was able to stimulate activity of a Smad1/5/8 reporter (IDWT4F-luciferase) in C2C12-ALK6 cells more potently compared with WT GDF6"] [source: PMID:26643732 "Y444N GDF6 displayed increased chondrogenic activity compared with WT GDF6 in micromass cultures"] [source: PMID:26643732 "addition of NOG inhibited WT GDF6-induced ALP activity ... whereas it had no such effect on GDF6 Y444N"].
  WT GDF6 itself drives ALP, the SMAD1/5/8 reporter and micromass chondrogenesis — direct evidence
  for the chondrocyte-differentiation and SMAD-regulation annotations.

## Biological roles (all downstream of the BMP/SMAD ligand activity)
- **Skeleton / joints.** GDF6 patterns boundaries between skeletal elements and is required for
  normal joint formation; human mutations cause Klippel-Feil syndrome (KFS1, vertebral fusion),
  multiple synostoses syndrome 4 (SYNS4, progressive joint fusions), and the gain-of-function
  Y444N drives chondrogenesis/joint fusion [PMID:26643732]. Chondrocyte differentiation
  (GO:0032332) is experimentally supported (IMP) but is a tissue-level consequence of the ligand's
  BMP signalling.
- **Eye / retina.** Specifies the dorso-ventral retinal axis and supports photoreceptor survival;
  loss causes retinal apoptosis and underlies Leber congenital amaurosis 17 (LCA17) and isolated
  microphthalmia 4 (MCOP4) [source: PMID:23307924 "deficiency of gdf6 results in photoreceptor degeneration"] [source: PMID:23307924 "we observe retinal apoptosis"]. Note GDF6 **suppresses** retinal apoptosis
  (survival factor); its loss causes apoptosis. The GO:0006915 "apoptotic process" and GO:1990009
  "retinal cell apoptotic process" involved_in annotations (ISS only) misframe this regulatory,
  anti-apoptotic role as participation in apoptosis — marked over-annotated.
- **Kidney.** gdf6 expressed in Xenopus pronephric tubule and murine ureteric tree; knockdown
  impairs pronephros development; rare heterozygous human variants associate with renal
  hypodysplasia/fusion [source: PMID:32737436 "Knockdown of gdf6 in Xenopus laevis resulted in impaired pronephros development"] [source: PMID:32737436 "Gdf6 expression was observed in the ureteric tree of the murine kidney"].
  Annotated as `metanephros development` with `acts_upstream_of_or_within` — an upstream
  developmental influence, non-core.
- **Adipogenesis.** Induces adipogenesis from mesenchymal stem cells via BMPR1A/BMPR2/ACVR2A →
  SMAD1/5/8 + p38 (UniProt FUNCTION, By similarity to mouse P43028). Basis of the fat-cell
  differentiation (GO:0045444) and positive regulation of p38MAPK cascade (GO:1900745) rows.
- **Ear.** Long-range enhancers of GDF6 are required for ear development; homozygous enhancer
  deletions cause DFNB118 deafness with cochlear aplasia (PMID:32369452, not yet cached;
  regulatory, not a GDF6 protein-function annotation).

## Review framework (per LIGANDS_IN_SIGNALING decision 4; mirror TGFB1)
- GDF6 has **no** receptor-specific binding MF rows and **no** bare GO:0005515 rows in GOA, so
  the decision-4 MODIFY rule and the protein-binding REMOVE rule do not touch any row here.
- Core MF = GO:0005125 cytokine activity (ACCEPT the IBA). The IEA growth-factor-activity row is
  modified to cytokine activity (family-canonical ligand term; lateral correction).
- Core location = GO:0005576 extracellular region (secreted; direct EXP evidence).
- Core proximal signalling = GO:0030509 BMP signaling pathway + GO:0060391 positive regulation of
  SMAD protein signal transduction.
- Downstream/tissue processes (metanephros, chondrocyte, fat-cell, p38, transcription,
  activin-receptor framing) = KEEP_AS_NON_CORE; the generic positive regulation of cell
  differentiation = TOO_GENERAL (entailed by the specific chondrocyte/fat-cell rows); the two
  apoptosis rows (ISS) = MARK_AS_OVER_ANNOTATED (GDF6 regulates/suppresses apoptosis).
</content>
