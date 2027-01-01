# PTK2 (human, Q05397) review notes

Automated deep research was unavailable for this gene (no deep-research provider
keys in this environment). These notes were compiled manually from the UniProt
record, the cached publications in `publications/` (abstract-only for many; see
`full_text_available:` in each file), the Reactome cache, QuickGO and
`gocams/index.tsv`. No `*-deep-research-*.md` file was created.

## Identity and architecture

- Focal adhesion kinase (FAK1), 1052 aa. FERM - kinase - proline-rich regions - FAT
  (focal adhesion targeting) domain. Isoform 6 (FRNK) is the C-terminal non-catalytic
  fragment that inhibits FAK signalling (UniProt).
- Catalytic activity: EC 2.7.10.2, L-tyrosyl-[protein] + ATP (UniProt; RHEA:10596).

## Core molecular function: tyrosine kinase at integrin adhesions

- Autophosphorylation at Tyr397 is the activating switch and creates the Src docking
  site [source: PMID:12391143 "Autophosphorylation of FAK on Tyr-397 is a critical event, allowing binding of Src family kinases and activation of signal transduction pathways"].
  Note: these experiments used rat FAK isoforms [source: PMID:12391143 "In all experiments, we used rat FAK + ( 2 ) or isoforms FAK +6,7 , FAK +7 , and FAK +6,7,28"].
- Substrates: Cas proteins [source: PMID:9360983 "FAK directly phosphorylates Cas proteins primarily at the YDYVHL sequence that is conserved among all Cas proteins"];
  N-WASP [source: PMID:14676198 "N-WASP is phosphorylated by FAK at a conserved tyrosine residue, Tyr(256)"].
- FAK-Src dual kinase complex [source: PMID:16919435 "Activated FAK-Src functions to promote cell motility, cell cycle progression and cell survival"];
  Src binding is through pTyr397-SH2 [source: PMID:16291744 "Phosphorylation at Tyr-397 activates FAK and creates a binding site for Src family kinases"],
  with an additional proline-rich/SH3 contact [source: PMID:21266176 "The interaction between a peptide encompassing the SH3 and SH2 binding motifs of focal adhesion kinase (FAK) and the Src SH3-SH2 domains has been investigated with NMR spectroscopy and calorimetry"].
- Other pTyr-SH2 partners: GRB2 [source: PMID:7597091 "tyrosine-phosphorylated pp125FAK directly interacts with the SH2 domain of Grb2"];
  p120RasGAP [source: PMID:15077193 "the Y397 residue of FAK plays a role in the formation of this complex and in the activation of Ras"].

## Adhesion targeting

- Paxillin binding targets FAK to FAs [source: PMID:7561682 "These findings strongly suggest that pp125FAK is localized to focal adhesions by the direct association with paxillin"].
- Talin: direct FAT-talin binding; FAK recruits talin to nascent adhesions
  [source: PMID:22270917 "The direct binding site for talin on FAK was identified, and a point mutation in FAK (E1015A) prevented talin association and talin localization to nascent adhesions"];
  [source: PMID:22270917 "FAK promotes talin recruitment to nascent adhesions occurring independently of talin binding to β1 integrins"].
- Integrins: [source: PMID:26763945 "integrin β1 binding to FN is necessary for FAK association with integrin β1 and subsequent FAK activation"];
  [source: PMID:27178753 "Activated β4 integrin interacts with FAK and subsequently induces FAK phosphorylation at Tyr397"].
- Integrin dependence of FAK phosphorylation, even downstream of GPCRs
  [source: PMID:9636140 "tyrosine phosphorylation of paxillin and FAK elicited by stimulation of muscarinic m3 receptors with the acetylcholine analog carbachol is inhibited by soluble peptides containing the arginine-glycine-aspartate motif"].

## Processes

- Migration via GEF/GAP control of Rho GTPases [source: PMID:19525103 "FAK is in a unique signaling position to modulate RhoGTPase activity in space and time, thereby affecting various steps (integrin activation, leading edge formation, FA turnover, and trailing edge retraction) needed for efficient directional cell migration"].
- Survival: PI3K/Akt [source: PMID:15166238 "Blocking FAK by pharmacologic inhibition or by dominant negative FAK attenuated phosphorylation of p85 subunit of PI3K and Akt"]; anoikis suppression [PMID:22402981].
- Nuclear scaffold for p53 degradation [source: PMID:18206965 "These studies define a scaffolding role for nuclear FAK in facilitating cell survival through enhanced p53 degradation under conditions of cellular stress"];
  direct p53 binding [source: PMID:15855171 "the N-terminal fragment of FAK directly interacts with the N-terminal transactivation domain of p53"].
- Development (review): [source: PMID:20552554 "Various published data supported the role of the molecule in the development of the placenta, as well as of several organ systems, like the musculoskeletal, nervous, cardiovascular, genitourinary and respiratory organ systems"].

## Premetazoan evidence (ancestral vs animal-specific)

- Canonical FAK is holozoan, not animal-specific: [source: PMID:20479219 "bona fide FAK are only present in Metazoa and C. owczarzaki"];
  [source: PMID:20479219 "C. owczarzaki FAK have all of the functional domains involved in its protein–protein interactions"].
- Choanoflagellates lost it (with integrins and the IPP complex), retaining only a FAK-related kinase domain:
  [source: PMID:20479219 "lack both integrin β and α, the full IPP complex, and one of the signaling molecules involved in the integrin adhesome, FAK"];
  [source: PMID:20479219 "M. brevicollis has a gene encoding a tyrosine kinase domain that, by phylogenetic analysis, seems to be related to FAK"].
- Apusozoan Amastigomonas has most of the adhesome but not FAK or c-Src
  [source: PMID:20479219 "including all of the components of the canonical metazoan complex, except for the signaling molecules FAK and c-Src"].
  The authors' preferred scenario is a holozoan origin of the canonical machinery, with the
  alternative that FAK and c-Src were lost in apusozoans.
- Capsaspora integrin adhesion is functional, but FAK was not examined (abstract only):
  [source: PMID:32857975 "during the adherent life stage, C. owczarzaki adheres to surfaces using actin-dependent filopodia"];
  [source: PMID:32857975 "We show that integrin β2 and its associated protein vinculin localize as distinct patches in the filopodia"].
- Interpretation:
  - Ancestral, inferred from domain conservation only: the FAK domain set (FERM, kinase, FAT) and so,
    plausibly, kinase signalling at integrin adhesions. There is no functional FAK data from any
    non-animal.
  - Animal-specific on current evidence: all developmental roles (placenta, heart, vasculature,
    neurons), growth-factor/GPCR/netrin/Eph receptor crosstalk, immune contexts, nuclear p53 regulation,
    and specialised locations such as ciliary basal bodies.
  - This matches the TLN1/VCL reviews, where the integrin-talin-vinculin linkage is treated as ancestral
    (sponge biochemistry; Capsaspora filopodia), and the CSK review on Src-family regulation.

## GO-CAM

`gocams/index.tsv` has PTK2 in two models, both with GO:0004715 non-membrane spanning protein
tyrosine kinase activity:
- 682fbcd000002551 (FAISL): part of GO:0051894 positive regulation of focal adhesion assembly.
- In model 689e7a5d00003515, FAK kinase activity at a focal adhesion is part of GO:0022409, positive regulation of cell-cell adhesion. The model records the automated replacement of GO:0033634 by GO:0022409. Both terms specify adhesion between cells. The model represents the pathway interpretation for both IDAs.

Miao et al. activated EphA2 with ephrin-A1–Fc in PC-3 prostate cells. Figure 2 measured attachment to extracellular matrix. Figure 3 used immobilized ligand to simulate cell contact. The FAK-specific assay in Figure 4 measured the kinase activity of immunoprecipitated FAK. [source: PMID:10655584 "Indeed, EphA2-kinase activation inhibited cell adhesion to fibronectin (Fig. 2a) and laminin (Fig. 2b)."] (Results, Figure 2a,b and Figure 4b legend) [source: PMID:10655584 "FAK from ephrin-A1-stimulated cells exhibited reduced autophosphorylation activity."] ([link](https://www.nature.com/articles/ncb0200_62))

In Figure 5 the phosphatase inhibitor preserved FAK and paxillin phosphorylation and cell spreading. This supports a contribution of FAK inactivation to the inhibitory response and leaves the individual contribution of active FAK unresolved. The GO:0033629 IDA assigns the inhibitory direction to FAK, while the GO:0033634 IDA specifies an intercellular adhesion assay. Both are marked over-annotated on those distinct grounds. QuickGO, checked 2026-12-30, maps obsolete GO:0033630 to GO:0045785, positive regulation of cell adhesion. Its scope includes matrix adhesion, but the phosphatase intervention cannot isolate FAK well enough to propose that replacement as an IDA. [PMID:10655584, Figures 2–5](https://www.nature.com/articles/ncb0200_62)

## 2026-11-29 mechanobiology alignment

- The experiments below place PTK2/FAK downstream of force transmission at focal adhesions. The core
  GO process remains `GO:0007229` integrin-mediated signaling pathway plus `GO:0051893`
  regulation of focal adhesion assembly: substrate force and integrin clustering change FAK
  activation, and FAK then phosphorylates adhesion substrates and helps tune assembly and turnover.
- The BHF-UCL `GO:0035995` detection of muscle stretch row from PMID:30568254 was downgraded to
  over-annotation. That paper examines PI3K/gelsolin-dependent cytoskeletal remodeling during
  cardiomyocyte stretch and cites integrin-mediated FAK autophosphorylation as one cardiac
  mechanotransduction branch; it does not show that PTK2 itself receives or encodes the stretch
  stimulus. The row is useful context for PTK2 downstream of muscle load but should not be treated
  like a direct sensor-layer detection annotation.
- The Reactome `GO:0097706` vascular endothelial cell response to oscillatory fluid shear stress row
  is kept as non-core. In that model PIEZO1 and integrins are upstream shear-responsive elements, and
  PTK2 phosphorylates CHUK downstream in the inflammatory NF-kappaB arm.
- Cytoplasm rows were changed to `TOO_GENERAL` under `projects/CYTOPLASM.md`: the review already
  keeps cytosol for the diffuse pool and focal adhesion for the core membrane-proximal signaling
  site.

## Annotation decisions (summary)

- 75 generic protein-binding rows: 66 removed under the repository policy. 9 modified where the
  binding mode is defined: SH2 domain binding (SRC pY397, GRB2 pY925, Src SH3-SH2 peptide), SH3
  domain binding (Src SH3 NMR), p53 binding (x2), integrin binding (ITGB4), PH domain binding
  (Etk/BMX), talin binding.
- Protein tyrosine phosphatase activity (IMP, PMID:9360983) was modified to tyrosine kinase activity.
  The paper shows FAK phosphorylating Cas, and FAK has no phosphatase domain.
- UNDECIDED: actin binding (PMID:16803572, abstract silent on FAK); two IL-34/macrophage IGI rows (PMID:26754294,
  abstract silent on FAK); molecular function activator activity (PMID:12467573, structure paper).
- NEW: peptidyl-tyrosine autophosphorylation (GO:0038083). FAK itself catalyses the Tyr397 step
  (Reactome R-HSA-354073).

## How FAK contributes to migration up a stiffness gradient

Al-Hilal et al. tested the FAK–paxillin contact in a binding assay and in cells.
A time-resolved fluorescence assay showed that FAK L994E abolished binding
between the FAK FAT domain and the paxillin LD2 motif. Human lung fibroblasts
expressing L994E were impaired in migration toward stiffer matrix (Figure 4d,e).
The biochemical assay assigns the interface. The cell assay establishes what
happens to directional migration when that interface is disrupted. [Al-Hilal et al., Figures 3–4](https://pubmed.ncbi.nlm.nih.gov/40925952/)

Plotnikov et al. measured traction at individual mature adhesions in mouse
embryonic fibroblasts on fibronectin-coated gels. Inhibiting FAK or altering
paxillin Tyr31/Tyr118 reduced force transmission on 8.6 kPa gels. The adhesions
could still exert fluctuating traction on 4.1 kPa gels. These stiffness values
describe that experiment. The established FAK kinase and paxillin adaptor steps
in the integrin module supply the signaling context for this rigidity-dependent
output. [Plotnikov et al., Figures 4 and 6](https://pubmed.ncbi.nlm.nih.gov/23260139/) · [Integrin–FAK–SRC module](../../../modules/integrin_fak_src_signaling.yaml)

## Talin binding and force at individual adhesions

The original interaction study recovered FAK with the chicken talin head in a hamster-cell extract. [source: PMID:9786953 "The GST-chicken talin 1-435 fusion (GST-CT) was made by ligating a BamHI/EcoRI fragment from chicken talin clone A14 into BamHI/EcoRI-digested pGEX-2T (Pharmacia Biotech Inc.)."] (Methods and Figure 4) [source: PMID:9786953 "To confirm and characterize further the interaction between talin and layilin, we tested the ability of GST fusion proteins containing either talin or layilin sequences to bind layilin or talin, respectively, in detergent extracts from CHO cells."] [source: PMID:9786953 "We examined the material bound to the talin and control fibronectin GST-fusions for the presence of other focal contact proteins, and found that FAK bound to talin's NH2-terminal domain (Fig. 4 b, top)."] Lawson et al. then tested the interface directly with translated FAK and a talin fragment. [source: PMID:22270917 "In a direct binding assay, in vitro translated full-length WT but not FAK E1015A formed a complex with the GST-talin F2-F3 FERM domain (Fig. 3 E)."] (Figure 3E)

Zhou et al. measured local traction and FAK staining on fibronectin microposts. In mouse fibroblasts the two FAK signals scaled with traction on stiff posts. Human mesenchymal stem cells also showed this correlation. [source: PMID:33883558 "Mouse embryonic fibroblasts (MEFs) were cultured overnight on fibronectin-coated mPADs of either soft (5 kPa) or stiff (14 kPa) elastic modulus."] (Figure 1 and Supplementary Figure 4) [source: PMID:33883558 "Strikingly, tFAK and pY397-FAK levels both increase linearly with traction force at FAs for cells on stiff substrates (linear regression force-tFAK P < 0.0001; force-pY397-FAK P < 0.0001, Fig. 1r, s), but there is no relationship between force and tFAK (P = 0.1230) or force and pY397-FAK (P = 0.1072) on soft substrates (Fig. 1p, q)."] [source: PMID:33883558 "The linear relationships for force-tFAK and force-pY397-FAK were observed across multiple cells (Supplementary Fig. 3), as well as in human mesenchymal stem cells (Supplementary Fig. 4)."]

The mutant comparison was performed in FAK-null fibroblasts. Wild-type FAK showed local force-dependent recruitment and Tyr397 phosphorylation. E1015A disrupted both relationships despite comparable averages. [source: PMID:33883558 "We next evaluated the role of FAK functional sites on force-FAK signaling coupling using FAK-null fibroblasts expressing eGFP-FAK wild-type (WT) and mutant constructs (Fig. 2j) on stiff (14 kPa) mPADs."] (Figure 2J–N) [source: PMID:33883558 "Consistent with results for wild-type MEFs (Fig. 1r, s), WT FAK-expressing FAK-null cells exhibit force-tFAK and force-pY397-FAK linear relationships (Fig. 2k, l, linear regression force-tFAK P < 0.0001; force-pY397-FAK P < 0.0001)."] [source: PMID:33883558 "In contrast, FAK-null cells expressing the talin-binding mutant FAK E1015A do not show linear coupling between force and tFAK (Fig. 2m, P = 0.0607) and force and pY397-FAK (Fig. 2n, P = 0.0619) at individual FAs, even though the average levels of total traction force (P = 0.0721), tFAK localization (P > 0.9999), and pY397-FAK (P = 0.2785) are not different between WT and E1015A FAK-expressing cells (Supplementary Fig. 8, 9)."]

Pulling on fibronectin-coated beads provided an independent test of the phosphorylation response. The phosphorylated fraction of bead-associated FAK increased with applied force for the wild-type rescue. The E1015A rescue still responded to bead adhesion, with no significant linear dependence on the applied force. [source: PMID:33883558 "After incubating adherent cells with fibronectin-coated magnetic beads for 40 min, a permanent magnet was placed at a defined height over the cells for 10 min to apply external tensile forces to FAs associated with the magnetic beads."] (Figure 4B–D) [source: PMID:33883558 "For cells expressing WT FAK, incubation of beads with no applied magnetic force results in a significant increase in pY397-FAK/tFAK levels compared to suspension cells (Fig. 4b, P = 0.0013). Importantly, the levels of pY397-FAK/tFAK increase linearly with applied magnetic force (Fig. 4b, linear regression P = 0.0489)."] [source: PMID:33883558 "For FAK-null cells expressing the E1015A talin-binding FAK mutant, incubation of beads with no applied magnetic force results in a significant increase in pY397-FAK/tFAK levels compared to suspension cells (Fig. 4d, P = 0.0158). However, there is no relationship between applied magnetic force and pY397-FAK/tFAK levels (Fig. 4d, P = 0.0578)."] The load was applied to an adhesion complex. These experiments establish a talin-dependent step in integrin signaling and leave the identity of the first molecular force sensor open. They do not test muscle stretch. The human stem-cell observation alone does not establish the mutant mechanism in human cells.

For these experiments, the signaling step belongs under the existing integrin-mediated signaling annotation (GO:0007229). Substrate traction correlates with FAK in human cells, and the talin-interface test establishes dependence in mouse fibroblasts. The phenotype of a mutant expressed in those fibroblasts does not establish direct detection by human FAK. An exact-term QuickGO comparison on 2026-12-30 found no GO:0071260 (cellular response to mechanical stimulus) annotation on human PTK2B (Q14289), SRC (P12931) or paxillin (P49023). The separate human L994E durotaxis experiment tests the paxillin interface. [source: PMID:40925952 "Introducing this L994E FAK mutation into human lung fibroblasts significantly impaired durotaxis in vitro (Fig. 4e), confirming its role in mechanosensing."] (Figure 4E) A general response row would add little to the existing kinase and adhesion mechanisms in this review.

Falcon and its Perplexity fallback were unavailable for this session. The evidence assessment above uses the cached primary papers.

## Growth hormone signaling in human neutrophils

Ryu et al. identify the FAK-associated kinase in Figure 5. “Jak2 associates with p125FAK via STAT3 in vivo in human neutrophils.” The reciprocal immunoprecipitations support membership in a complex and leave direct contact unresolved. The BHF-UCL IDA uses GO:0008432, which specifies binding to JUN kinase. This paper assayed Janus kinase 2. [Ryu et al., Figure 5](https://pubmed.ncbi.nlm.nih.gov/10925297/)

The growth hormone receptor signaling row from the same paper has independent experimental support. FAK recovered from hormone-treated neutrophils had increased autophosphorylation activity. This places FAK downstream of the stimulus in these cells and supports retaining GO:0060396 as non-core. [Ryu et al.](https://pubmed.ncbi.nlm.nih.gov/10925297/)
