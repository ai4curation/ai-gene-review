# ILK mechanobiology notes

ILK is the central pseudokinase scaffold of the focal-adhesion IPP complex. It binds
PINCH proteins through its N-terminal ankyrin-repeat domain and parvins through its
C-terminal pseudokinase domain, and structural work established that it lacks
intrinsic protein kinase activity even though it retains a folded nucleotide-binding
pseudokinase domain [PMID:20005845; PMID:21524996].

For mechanobiology, ILK sits downstream of integrins in the integrin-actin linkage
rather than at the direct sensor layer. In the main human primary evidence used
here, alpha-parvin-bound ILK engages beta-integrin cytoplasmic tails and targets ILK
to focal adhesions [PMID:20005845], ILK-kindlin-2 binding is needed for focal
adhesion localization and cell spreading [PMID:30254023], and the assembled IPP
complex bundles F-actin through PINCH and parvin WH2 motifs [PMID:30367047]. Those
experiments support focal-adhesion scaffold and adhesion/spreading annotations, but
not a NEW `GO:0050982` detection of mechanical stimulus row: ILK is not shown to be
sufficient for stimulus detection, and the perturbation phenotypes are downstream
adhesion and cytoskeletal readouts.

The many IntAct `GO:0005515` rows are kept distinct in the review because each
WITH/FROM partner is a separate source row. The crystallographic study of the ILK–PINCH1 interface resolves the bound domain, so both the IntAct and UniProt records from this paper support LIM domain binding.

## Nucleotide binding and force transmission

Human ILK forms a nucleotide-bound complex with α-parvin. [source: PMID:20005845 "Based on the previous reports that α-parvin CH2 (therein CH2) binds to ILK KD (Tu et al., 2001) and activates it (Attwell et al., 2003), we constructed a bicistronic coexpression system (Tan, 2001) to co-express CH2 with a human ILK fragment (183-452) containing the putative PH domain and KD (Hannigan et al., 1996)."] [source: PMID:20005845 "We also co-crystallized the complex in the presence of ATP and Mg and solved the structure at 2.0 Å resolution (Table 1)."] The L207W substitution disrupts occupancy of the pocket and impairs actin bundling by IPP. [source: PMID:30367047 "The ATP-binding deficient mutant (L207W) of human ILK KLD was bacterially coexpressed with human α-Parvin CH2 and purified according to the previously described protocol for the ILK KLD wild type13."] [source: PMID:30367047 "The mutation clearly abolished the ATP binding as well as Mg2+ binding to ILK (Supplementary Figure 7D)."] [source: PMID:30367047 "By contrast, IPP L207W has dramatically reduced ability to bundle F-actin as compared with WT IPP (Fig. 6b–d)."]

Martin et al. compared the wild-type and mutant proteins in mouse fibroblasts. [source: PMID:35259013 "To analyze the role of ATP binding on the ILK:α-parvin interaction, we reconstituted ILK-deficient murine fibroblasts (32) with either ILK(WT)–GFP or ILK(L207W)–GFP and performed coimmunoprecipitation assays."] They measured adhesion turnover at two substrate stiffnesses. [source: PMID:35259013 "To understand the effect of this mutation on adhesion stability in conditions of low and high traction forces, we performed time-lapse imaging of FA dynamics in ILK(WT)–GFP and ILK(L207W)–GFP cells plated on polyacrylamide (PAA) gels with either low (8 kPa) or high (40 kPa) stiffness."] [source: PMID:35259013 "However, the L207W mutant showed faster disassembly rates as well as decreased adhesion lifetimes on both soft and stiff substrates."] The separate traction-force assay measured reduced stress against the matrix. [source: PMID:35259013 "Interestingly, both L207W and R255A/R349A showed lower mean traction stresses compared to WT cells (Fig. 6 A–D)."] These experiments locate ATP binding in the force-transmission mechanism. They do not establish kinase activity or direct stimulus detection.

The 117 local GOA records include distinct IntAct and UniProt entries for the same ILK–PINCH1 structure. [source: PMID:19074270 "We report a 1.6-A crystal structure of the ILK ankyrin repeat domain bound to the PINCH1 LIM1 domain, revealing the molecular basis of ILK-PINCH interactions and providing a structural description of this region of ILK."] QuickGO on 2026-12-29 returned the IntAct record Q13418!118538279 with occurs_in(GO:0005925), and the UniProt record Q13418!118538278 without an extension. Both record P48059 as the interaction partner.

## Cardiac outflow tract morphogenesis

Dai et al. tested mouse embryos with a conditional deletion of Ilk in the neural crest. [source: PMID:24131868 "Wnt1-Cre;ILKf/+ mice were backcrossed with ILKf/f mice to generate NCC-specific ILK mutant mice (NKO)."] [source: PMID:24131868 "At E13, control littermates exhibited well-defined aorta and pulmonary arteries, but NKO mutant OFT embryos displayed an enlarged common trunk that was stiff and difficult to separate from surrounding tissues (Figure 1E,F, common arterial trunk (CAT))."]

Arnold et al. independently observed failed septation in mutant mice. [source: PMID:23744273 "Using the Cre-lox system, we deleted Ilk from NCCs of mice to investigate its role in NCC morphogenesis."] [source: PMID:23744273 "The resulting mutant mice showed abnormal blood accumulation in the branchial arch region, and arterial abnormalities including a common arterial trunk (failure of the aorta and pulmonary artery to divide) and a highly aneurysmal common aortic sac."] Their migration and smooth muscle differentiation results distinguish the anatomical phenotype from a general failure of neural crest cells to reach the outflow tract. [source: PMID:23744273 "Ilk mutants showed normal cardiac NCC migration but reduced differentiation into smooth muscle within the aortic arch arteries and the outflow tract."]

QuickGO on 2027-01-01 returned one exact mouse O55222 record for GO:0003151, the CACAO IMP citing Dai et al. The human Q13418 record is an Ensembl IEA. This supports a non-core developmental role by orthology. The outflow tract term includes GO:0009653 among its is_a/part_of ancestors, so the broad anatomical morphogenesis row adds no separate claim. The PTHR44329 family review identifies the ILK/SF57 lineage as adhesion scaffolds. The developmental transfer is specific to the mammalian ILK comparison.
