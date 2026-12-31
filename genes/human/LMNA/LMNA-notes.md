# LMNA notes

## Primary function

LMNA encodes A-type lamins, principally lamin A and lamin C. The strongest GO
claim is structural constituent of nuclear lamina: the products are intermediate
filament proteins that assemble into the nuclear lamina on the nucleoplasmic
side of the inner nuclear membrane. UniProt summarizes this conserved function:
"Lamins are intermediate filament proteins that assemble into a filamentous
meshwork providing a framework for the nuclear envelope, a network that is
required for nuclear integrity, nuclear positioning, shape and mechanics."

The experimental rows fit that structural interpretation. Ward and Kirschner
showed that bacterially expressed human lamin C assembled into filaments in
vitro and that MPF-dependent phosphorylation disassembled those filaments
[source: PMID:2188730 "Bacterially expressed human nuclear lamin C, assembled in vitro into filaments, showed increased phosphorylation on specific sites in the extract in response to MPF. Phosphorylation was accompanied by disassembly of the lamin filaments."]. Heald and McKeon showed that phosphorylation sites in
lamin A control lamina disassembly in mitosis [source: PMID:2344612 "Mutations in Ser-22 and Ser-392 that prevent phosphorylation at these sites block the disassembly of the nuclear lamina during mitosis."]. Kochin et al. likewise
state the structural term directly [source: PMID:24741066 "Nuclear lamins form the major structural elements that comprise the nuclear lamina."].

LMNA is a force-bearing component of the nuclear envelope, but it is not a
primary mechanosensor by the criteria in the mechanosensation guide. Its
mechanobiology contribution is nuclear stiffness, shape, and force buffering.
The LINC complex connects the cytoskeleton to the nuclear lamina through SUN and
KASH proteins; lamins A/C are a structural lamina partner adjacent to that
complex, not the channel or receptor that detects mechanical force.

## Secondary roles

Several annotations capture bona fide secondary lamina roles:

- Lamin A/C forms an interior nucleoskeleton with IFFO1 and restricts movement
  of double-strand DNA breaks [source: PMID:31548606 "IFFO1 interacts with lamin A/C, forming an interior nucleoskeleton."].
- DNA damage can remodel lamin A/C via ATR-dependent phosphorylation and lamina
  reorganization [source: PMID:37832547 "Upon DNA damage, lamin A/C is phosphorylated in an ATR-dependent manner, leading to changes in lamina assembly and, ultimately, NE rupture."].
- Nucleoplasmic lamin A/C pools are reported, but the nuclear lamina remains the
  core active site [source: PMID:23658700 "A-type lamins encoded by LMNA form a structural fibrillar meshwork within the mammalian nucleus."].

I kept these DNA-break and nuclear-interior locations as non-core rather than
making repair or hypoxia/senescence/migration readouts part of the core LMNA
function.

## Lamina reinforcement during repeated loading

Guilluy et al. pulled on nesprin-1 with antibody-coated magnetic beads attached
to isolated nuclei. Bead displacement decreased over successive equal force
pulses. Nuclei depleted of lamin A/C deformed more on the first pull and failed
to stiffen over subsequent pulls. Loading also increased recovery of lamin A/C
with the LINC complex. The nonphosphorylatable emerin Y74F/Y95F mutant
prevented that recruitment. Baseline rigidity and adaptation can therefore be
read out separately in this assay. [Guilluy et al., Figures 1–3](https://pubmed.ncbi.nlm.nih.gov/24609268/) · [Nuclear stiffening module](../../../modules/emerin_lamin_nuclear_stiffening.yaml)

Among the human GOA records for SYNE1, SYNE2, SUN1, SUN2, LMNB1, LMNB2 and
LBR, none carries GO:0071260 (cellular response to mechanical stimulus).
SUN1 has the broader GO:0009612 by electronic transfer from rat. Guilluy et
al. measured lamin recruitment and stiffening in isolated nuclei. The intact-cell
experiments measured phosphorylation of emerin after loading integrins, supporting
GO:0071260 for EMD. For LMNA, the experiments establish recruitment to the
loaded LINC complex and the requirement for nuclear stiffening. We record
that structural role in the module and retain the existing LMNA process annotations. [Guilluy et al., Figures 2–3 and Supplementary Figure 5](https://pubmed.ncbi.nlm.nih.gov/24609268/)

## Matrix stiffness in intact mesenchymal stem cells

Swift et al. varied gel stiffness and LMNA abundance in human marrow cells. [source: PMID:23990565 "The MSCs studied herein were also human bone marrow–derived, and their potential to contribute to both rigid bone and softer marrow fat is relevant to marrow microenvironments and to a distinct influence of osteoblasts and adipocytes on HSCPs (75)."] [source: PMID:23990565 "Because lipodystrophy is one of the many diseases involving LMNA and because adipocytes are common in human marrow, the softness of fat was mimicked with a soft gel (E = 0.3 kPa), and precalcified bone or ... osteoid ... was mimicked with a stiff gel (E = 40 kPa)."] In Figure 4A, partial knockdown changed the adipogenic response specifically on soft matrix. [source: PMID:23990565 "Soft matrix increased adipogenesis to 8%, but this increased to nearly 20% with partial knockdown of LMNA."] [source: PMID:23990565 "Knockdown did not affect adipogenesis of cells on stiff matrix, which invariably showed about 20-fold fewer adipogenic cells than knockdown cells on soft matrix."]

Buxboim et al. tested the lamina itself in MSCs. [source: PMID:25127216 "To assess the functional importance and properties of lamin-A,C phosphorylation, MSCs were transfected with GFP-fusions of lamin-A having either a phospho-mimetic S22D or a non-phosphorylatable S22A and compared to cells transfected with WT GFP-lamin-A."] [source: PMID:25127216 "Live cell imaging showed that both S22D and S22A completely suppressed differences in nuclear area between cells on soft and stiff matrices: while the WT expressing cells had twice the nuclear area on stiff vs. soft matrix, S22D suppressed nuclear spreading on stiff matrix and S22A suppressed nuclear rounding on soft matrix (Fig. 2D)."] Figure 2D measures nuclear area. The experiment identifies what the lamin A constructs did under load and leaves the corresponding role of lamin C unresolved.

The UniProt CC:FUNCTION and CC:PTM statements both describe regulation of matrix stiffness. That reverses the experimental input and output. The investigators varied the substrate and then measured lamin phosphorylation. [source: PMID:25127216 "MSCs were seeded from suspension onto soft (0.3kPa) or stiff (40kPa) matrices, and then fixed and imaged at various time points."] [source: PMID:25127216 "The fraction of lamin-A,C phosphorylated at Ser22 (pSer22/LMNA) decreased concomitantly with greater nuclear spreading and total lamin-A,C, which were both promoted by stiff matrix (Fig. 1C)."] Figure 3 also limits the kinase attribution. [source: PMID:25127216 "MSCs were treated with an inhibitor, RO3306, shown to act against several CDKs at μM concentration [22]; treatments of ≤ 6 hrs tend to minimize extraneous changes in protein levels."]

GO:0071260 is supported by the human whole-cell knockdown in PMID:23990565. The prior isolated-nucleus result in PMID:24609268 supports structural reinforcement during loading. [source: PMID:24609268 "Significantly, we found that nuclei isolated from lamin A/C knockdown cells not only displayed large bead displacements but also failed to stiffen after multiple pulses of force (Figure 2c)."] The combined evidence places the lamina downstream of matrix elasticity.

QuickGO, 2026-12-30. Exact GO:0071260 was absent on human LMNA (P02545) and the B-type lamins LMNB1 (P20700) and LMNB2 (Q03252). PECAM1 (P16284) returned two IMP annotations with the same query. No retained process or proposed replacement entails GO:0071260 through is_a or part_of. The four human LMNA entries in the GO-CAM index cover nuclear-envelope organization, lamin maturation or DNA-break anchoring. The emerin-dependent nuclear stiffening module covers repeated loading of isolated nuclei.
