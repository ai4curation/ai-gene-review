---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATG9A
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q7Z3C6
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 53
citation_count: 53
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATG9A (human)

## Current model (mechanistic narrative)

ATG9A is the sole multispanning transmembrane core autophagy protein, functioning as a lipid scramblase whose homotrimeric, domain-swapped architecture creates a solvated central pore connected to branched lateral cavities that flip phospholipids between membrane leaflets; pore mutations cripple scrambling and yield markedly smaller autophagosomes, establishing that scramblase activity drives phagophore membrane expansion [PMID:33106659, PMID:32610138]. ATG9A directly couples to the rod-shaped lipid transfer protein ATG2A in a 3:1 (ATG9A trimer: ATG2A) assembly, aligning the ATG9A lateral pore with the ATG2A lipid-transfer cavity so that lipids extracted from donor membranes are received and redistributed across the growing bilayer [PMID:36347259, PMID:39174844]. ATG9A integrates into autophagy initiation through a C-terminal HORMA dimer-interacting region that engages the ATG13-ATG101 dimer by β-sheet complementation, a contact required for PINK1/Parkin-NDP52 mitophagy [PMID:36791199], and ATG9A vesicles serve as mobile delivery platforms that bring PI4KIIIβ and PI4P production to nascent autophagosomes [PMID:30917996]. The protein operates within an elaborate trafficking itinerary: it is exported from the TGN as a specific AP-4 cargo and propelled to the cell periphery via RUSC2-kinesin-1 [PMID:29180427, PMID:30262884, PMID:34432492], cycles through recycling endosomes via AP-2 sorting motifs, SNX4-BAR complexes, and retromer [PMID:27587839, PMID:32513819, PMID:33468622], and its trafficking is further tuned by palmitoylation, ubiquitination, and partner GTPases [PMID:40394978, PMID:35196483]. Beyond autophagosome biogenesis, ATG9A acts as a hub for membrane repair and homeostasis, organizing IQGAP1-ESCRT-III (CHMP2A) complexes to protect the plasma membrane and to close autophagosomes [PMID:34257406, PMID:39745851], repairing damaged lysosomes by delivering PI4K2A [PMID:40460835], negatively regulating STING-TBK1 innate immune assembly [PMID:19926846], targeting the TNFR1 cytotoxic complex IIa for lysosomal degradation as a cell-death checkpoint [PMID:36520901], and mobilizing lipids from lipid droplets to mitochondria [PMID:34799570]. ATG9A additionally has autophagy-independent roles in directed cell migration through β1-integrin delivery [PMID:35180289], Golgi integrity via MARCH9-mediated K63-ubiquitination and GRASP55 [PMID:35977480], and unconventional secretion of galectins [PMID:40335523]. Disruption of AP-4-dependent ATG9A trafficking underlies neuronal pathology, including impaired axonal autophagosome generation and accumulation of mutant huntingtin aggregates [PMID:29698489, PMID:31142229].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140096 catalytic activity, acting on a protein, GO:0008289 lipid binding, GO:0005215 transporter activity, GO:0060090 molecular adaptor activity
- **localization:** GO:0005794 Golgi apparatus, GO:0031410 cytoplasmic vesicle, GO:0005768 endosome, GO:0005783 endoplasmic reticulum, GO:0005886 plasma membrane, GO:0005764 lysosome
- **pathway (Reactome):** R-HSA-9612973 Autophagy, R-HSA-5653656 Vesicle-mediated transport, R-HSA-168256 Immune System, R-HSA-1430728 Metabolism, R-HSA-5357801 Programmed Cell Death
- **partners:** ATG2A, ATG13, ATG101, IQGAP1, CHMP2A, PI4KB, OPTN, TRAF6
- **complexes:** ATG9A-ATG2A-WIPI4 lipid transfer complex, ATG9A-IQGAP1-CHMP2A (ESCRT-III) closure complex, ATG9A-ATG13-ATG101 (ULK1 complex via HDIR)

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2020 | High | ATG9A is a lipid scramblase that equilibrates phospholipids across membrane bilayers in vitro. Cryo-EM structures reveal a homotrimeric architecture with a solvated central pore connected laterally to the cytosol through cavities within each protomer. Molecular dynamics simulations suggest the central pore opens laterally to accommodate lipid headgroups, enabling lipid flipping. Mutations in the pore reduce scrambling activity and yield markedly smaller autophagosomes, establishing that lipid scrambling by ATG9A is essential for autophagosome membrane expansion. | PMID:33106659 | Nature structural & molecular biology |
| 2020 | High | Cryo-EM structure of human ATG9A at 2.9-Å resolution reveals a homotrimeric domain-swapped architecture, multiple membrane spans, and a network of branched cavities consistent with a membrane transporter function. Mutational analyses support a role for the cavities in ATG9A function. Structure-guided molecular simulations predict ATG9A causes membrane bending, explaining its localization to small vesicles and highly curved autophagosome edges. | PMID:32610138 | Cell reports |
| 2022 | High | ATG9A and ATG2A form a heteromeric complex essential for autophagosome formation. Using peptide arrays, crosslinking, hydrogen-deuterium exchange mass spectrometry, and cryo-EM, several interfaces mediating ATG9A–ATG2A interaction were identified. The model proposes direct lipid transfer from ATG2A into the lipid-binding perpendicular branch of ATG9A. Mutational analyses of these interfaces combined with functional autophagy assays confirmed their importance. | PMID:36347259 | Molecular cell |
| 2024 | High | Cryo-EM structures of human ATG2A–WIPI4 (3.2 Å) and ATG2A–WIPI4–ATG9A (7 Å) complexes reveal a 3:1 stoichiometry of ATG9A trimer to ATG2A, with the ATG9A lateral pore directly aligned with the ATG2A lipid transfer cavity. The ATG9A trimer contacts both the N-terminal and C-terminal tip of rod-shaped ATG2A. Cryo-electron tomography showed ATG2A tethers lipid vesicles at different orientations, and MD simulations propose a mechanism for lipid extraction from donor membranes. | PMID:39174844 | Nature structural & molecular biology |
| 2023 | High | X-ray crystallographic structure (2.4 Å) of the ATG9A C-terminal tail bound to the ATG13–ATG101 HORMA dimer reveals a 'HORMA dimer-interacting region' (HDIR) in the extreme C-terminus of ATG9A. The HDIR binds the HORMA domain of ATG101 by β-sheet complementation, occupying a deep cleft at the ATG13–ATG101 interface. Disruption of this complex in cells impairs PINK1/Parkin-dependent mitophagy mediated by cargo receptor NDP52. | PMID:36791199 | Science advances |
| 2009 | High | ATG9A co-localizes with STING and LC3 after dsDNA stimulation. Loss of Atg9a (but not Atg7) greatly enhances STING–TBK1 assembly induced by dsDNA, leading to aberrant innate immune activation. Thus ATG9A negatively regulates STING–TBK1 complex formation and innate immune signaling downstream of dsDNA sensing. | PMID:19926846 | Proceedings of the National Academy of Sciences of the United States of America |
| 2017 | High | AP-4 promotes signal-mediated export of ATG9A from the trans-Golgi network (TGN) to the peripheral cytoplasm. AP-4 deficiency causes retention of ATG9A at the TGN, impairs LC3B lipidation, and blocks maturation of preautophagosomal structures. ATG9A is identified as a specific AP-4 cargo. | PMID:29180427 | Proceedings of the National Academy of Sciences of the United States of America |
| 2018 | High | AP-4 deficiency causes missorting of ATG9A in multiple cell types including patient-derived cells. RUSC2 facilitates transport of AP-4-derived ATG9A-positive vesicles from the TGN to the cell periphery. These vesicles cluster near autophagosomes, suggesting they constitute the 'ATG9A reservoir' required for autophagosome biogenesis. Dysregulation of autophagy accompanies ATG9A missorting. | PMID:30262884 | Nature communications |
| 2019 | High | ATG9A vesicles are enriched in BAR-domain proteins (Arfaptins) and phosphoinositide-metabolizing enzymes. Arfaptin2 regulates starvation-dependent distribution of ATG9A vesicles. ATG9A vesicles deliver PI4-kinase PI4KIIIβ to the autophagosome initiation site. PI4KIIIβ interacts with both ATG9A and ATG13 to control PI4P production at the initiation membrane and the autophagic response. | PMID:30917996 | The Journal of cell biology |
| 2020 | High | The autophagy adaptor OPTN forms a complex with ATG9A vesicles. Disruption of OPTN–ATG9A interactions prevents mitophagy. OPTN–ATG9A interaction is required for de novo synthesis of autophagosomal membranes near ubiquitinated mitochondria, defining an OPTN–ATG9A axis for mitophagy initiation. | PMID:32556086 | The Journal of cell biology |
| 2021 | High | ATG9A depletion increases lipid droplet size and/or number and blocks fatty acid transfer from lipid droplets to mitochondria, impairing mitochondrial respiration. ATG9A localizes to vesicular-tubular clusters (VTCs) tightly associated with an ER subdomain enriched in TMEM41B and in proximity to phagophores, lipid droplets, and mitochondria, establishing a non-autophagic role for ATG9A in lipid mobilization. | PMID:34799570 | Nature communications |
| 2021 | High | ATG9A organizes, together with IQGAP1, components of the ESCRT system at the plasma membrane (PM). ATG9A and ESCRTs cooperate to protect the PM from damage by a broad spectrum of agents including gasdermin, MLKL, and coronavirus ORF3a. ATG9A KO sensitizes the PM to permeabilization. | PMID:34257406 | Nature cell biology |
| 2025 | High | ATG9A facilitates autophagosome closure by partnering with IQGAP1 and the key ESCRT-III component CHMP2A. This function is distinct from its roles in phagophore initiation and expansion, making ATG9A a central hub governing all major stages of autophagosome membrane biogenesis. | PMID:39745851 | The Journal of cell biology |
| 2022 | High | TRAF6 E3 ubiquitin ligase mediates K48/K63-linked non-proteolytic ubiquitination of ATG9A in response to ROS. A20 deubiquitinase reverses this modification. Ubiquitinated ATG9A shows enhanced association with Beclin 1 and promotes assembly of the VPS34–UVRAG complex, stimulating autophagy. ATG9A ubiquitination mutants impair VPS34 activation and autophagy under oxidative stress. | PMID:35196483 | Cell reports |
| 2022 | High | ATG9A and FIP200 promote degradation of cytotoxic TNFR1 complex IIa through an LC3-independent lysosomal targeting pathway, constituting a cell-death checkpoint that prevents TNF-induced apoptosis. This mechanism counteracts TNFR1-mediated embryonic lethality and inflammatory skin disease in mouse models. | PMID:36520901 | Science |
| 2016 | High | ATG9A contains AP-2-binding sorting motifs in its N-terminal cytosolic stretch. Mutations in these motifs prevent autophagy and cause abnormal accumulation of ATG9A at recycling endosomes. Knockdown of TRAPPC8 (a TRAPPIII subunit) similarly causes ATG9A accumulation in recycling endosomes and autophagy defects, demonstrating that ATG9A trafficking through recycling endosomes is essential for autophagosome formation. | PMID:27587839 | Journal of cell science |
| 2018 | Medium | SNX18 regulates ATG9A trafficking from recycling endosomes by recruiting Dynamin-2. ATG9A is recruited to SNX18-induced tubules from recycling endosomes and accumulates in juxtanuclear recycling endosomes in cells lacking SNX18. SNX18–Dynamin-2 binding is required for ATG9A trafficking and for formation of ATG16L1- and WIPI2-positive autophagosome precursor membranes. | PMID:29437695 | EMBO reports |
| 2021 | Medium | ATG9A interacts with ATG13 and ATG101 (ULK1 complex members) independently of ULK1. Deletion of ATG13 or ATG101 causes aberrant ATG9A accumulation at stalled p62/SQSTM1–ubiquitin clusters. This ULK1-independent ATG13 complex regulates ATG9A distribution. | PMID:34369648 | EMBO reports |
| 2020 | Medium | The FTS-Hook-FHIP (FHF) complex interacts with AP-4 through direct binding of the AP-4 μ4 subunit to coiled-coil domains in Hook1 and Hook2. Knockdown of FHF subunits disperses AP-4 and ATG9A from the perinuclear region, consistent with FHF coupling AP-4/ATG9A vesicles to the microtubule retrograde motor dynein-dynactin. | PMID:32073997 | Molecular biology of the cell |
| 2021 | Medium | RUSC2 couples ATG9A-containing AP-4 vesicles to the plus-end-directed microtubule motor kinesin-1 via an interaction between a disordered region of RUSC2 and kinesin-1 light chain, driving peripheral distribution of ATG9A vesicles. WDR47 counteracts this interaction as a negative regulator. | PMID:34432492 | Molecular biology of the cell |
| 2017 | Medium | Small GTPase Rab1B associates with ATG9A vesicles. Knockdown of Rab1B suppresses autophagy and causes ATG9A accumulation in intermediate membrane structures at autophagosome formation sites, placing Rab1B upstream of proper ATG9A-dependent autophagosome development. | PMID:28522593 | FASEB journal |
| 2018 | Medium | In AP-4 ε KO mice, ATG9A is more concentrated in the TGN and depleted from peripheral cytoplasm in neurons. This mislocalization is associated with increased accumulation of mutant huntingtin aggregates in axons, linking AP-4-dependent ATG9A trafficking to autophagic clearance of protein aggregates in neurons. | PMID:29698489 | PLoS genetics |
| 2019 | Medium | In AP-4 KO neurons, ATG9A is retained in the TGN, depleting axonal ATG9A and causing defective axonal autophagosome generation, aberrant expansions of the distal axon, and impaired axonal extension. | PMID:31142229 | Autophagy |
| 2022 | Medium | Upon heat stress, the E3 ubiquitin ligase MARCH9 ubiquitinates ATG9A via K63-linked conjugation. Non-degradable ubiquitinated ATG9A disperses from the Golgi and inhibits GRASP55 oligomerization, causing Golgi fragmentation. ATG9A KO or MARCH9 KO prevents Golgi fragmentation under heat and other Golgi stresses, revealing a non-autophagic role for ATG9A in Golgi dynamics. | PMID:35977480 | Cell reports |
| 2021 | Medium | ATG9A acetylation within the ER lumen (regulated by AT-1/SLC33A1) controls reticulophagy induction. Despite luminal acetylation, ATG9A engages reticulophagy receptors FAM134B and SEC62 on the cytosolic side of the ER. Interactome analysis identified CALR and HSPB1 as ATG9A partners that regulate reticulophagy induction as a function of ATG9A acetylation state. | PMID:33870132 | iScience |
| 2021 | Medium | BECN2 recruits inflammasome sensors (NLRP3, AIM2, NLRP1, NLRC4) onto ATG9A+ vesicles forming a BECN2–ATG9A–sensor complex upon ULK1 activation, directing sensor degradation through a ULK1- and ATG9A-dependent but BECN1–WIPI2–ATG16L1–LC3-independent non-canonical autophagic pathway. SNARE proteins SEC22A, STX5, and STX6 mediate this pathway. | PMID:34152938 | Autophagy |
| 2022 | Medium | ATG9A plays a critical role in chemotactic migration of human cell lines including glioma cells. ATG9A-positive vesicles are targeted to the migration front of polarized cells, where their exocytosis correlates with protrusive activity. ATG9A is critical for efficient delivery of β1 integrin to the leading edge and normal adhesion dynamics. | PMID:35180289 | The Journal of cell biology |
| 2018 | Medium | VAMP7 localizes to ATG9A-resident vesicles at recycling endosomes. Hrb recruits VAMP7 and ATG9A from the plasma membrane to recycling endosomes. VAMP7 forms a SNARE complex with Syntaxin16 and SNAP-47, which mediates fusion of ATG9A-resident vesicles during autophagosome formation in pancreatic β-cells. | PMID:30215699 | Endocrinology |
| 2018 | Medium | Atg9a conditional KO in mouse brain causes progressive axonal degeneration with aberrant membrane structures and accumulation of SQSTM1/p62 and NBR1 at early postnatal stages. ATG9A is also required for neurite outgrowth independently of ATG7 and ATG16L1, demonstrating an autophagy-independent function of ATG9A in neurite extension. | PMID:28513333 | Autophagy |
| 2016 | Medium | Excess sphingomyelin (due to SMPD1 deficiency) causes ATG9A to concentrate in transferrin receptor-positive juxtanuclear recycling endosomes instead of its normal trafficking itinerary, impairing autophagosome maturation and closure. Ectopic ATG9A expression reverts this autophagy defect, and exogenous C12-sphingomyelin induces similar juxtanuclear ATG9A accumulation in healthy cells. | PMID:27070082 | Autophagy |
| 2016 | Medium | A conserved glycine residue (G516) in the C-terminal V515-C519 motif of human ATG9A is required for its transport from the ER to the Golgi apparatus. Mutation of this motif severely impairs ER-to-Golgi transport. ATG9A self-interacts, and this self-interaction promotes its trafficking through the Golgi, but the molecular mechanism of self-interaction differs from yeast. | PMID:27663665 | Biochemical and biophysical research communications |
| 2016 | Medium | Deletion of amino acids L340–L354 causes ER retention of ATG9A. Mutation of the L711YM713 sequence in the C-terminal region impairs ATG9A transport through the Golgi. Some newly synthesized ATG9A can bypass the Golgi to reach the plasma membrane. ATG9A oligomerization helps its sorting through biosynthetic compartments. | PMID:27316455 | Biochimica et biophysica acta |
| 2020 | Medium | The SNX4–SNX7 heterodimer is an autophagy-specific SNX-BAR complex required for efficient ATG9A trafficking from the Golgi region to sites of autophagosome assembly. SNX4 disruption causes mis-trafficking/retention of ATG9A in the Golgi region and impairs LC3 lipidation and autophagosome assembly. | PMID:32513819 | Journal of cell science |
| 2021 | Medium | SNX4 mediates recycling of ATG9A from endolysosomes to early endosomes, from where ATG9A is recycled to the TGN in a retromer-dependent (VPS35-dependent) manner. SNX4 depletion causes ATG9A accumulation on endolysosomes and inhibits starvation-induced autophagosome biogenesis and autophagic flux. | PMID:33468622 | Journal of cell science |
| 2020 | Medium | ATG9A localizes to neurons of the mouse CNS, particularly highly expressed in Purkinje cells where it is found in the ER, TGN, lysosomes/late endosomes, and axon terminals, as determined by immunohistochemistry with a specific antibody recognizing both non-glycosylated (~94 kDa) and glycosylated (~105 kDa) forms. | PMID:20124090 | The journal of histochemistry and cytochemistry |
| 2014 | Medium | miR-34a directly binds the ATG9A 3'-UTR but not a mutated version, inhibiting ATG9A protein expression and autophagic activity in cardiomyocytes. ATG9A overexpression or Ang II treatment upregulates autophagic activity and cardiomyocyte hypertrophy; ATG9A knockdown reverses these effects, placing ATG9A downstream of miR-34a in the regulation of cardiac hypertrophy. | PMID:24728149 | PloS one |
| 2020 | Medium | ATG9A interacts with F-actin and NMMHC IIA in response to oxygen-glucose deprivation/reoxygenation (OGD/R). NMMHC IIA-actin interaction contributes to ATG9A trafficking and autophagosome formation. Inhibition of NMMHC IIA (blebbistatin) or F-actin polymerization (cytochalasin D) suppresses ATG9A trafficking and autophagy induction. | PMID:32513915 | Cell death & disease |
| 2025 | Medium | ATG9A-containing vesicles deliver PI4K2A to damaged lysosomes, playing a critical role in lysosome repair. ARFIP2, a component of ATG9A vesicles, binds and sequesters PI4P on lysosomes, balancing OSBPL-dependent lipid transfer and promoting retrieval of ATG9A vesicles through AP-3 recruitment. | PMID:40460835 | Developmental cell |
| 2025 | Medium | ATG9A undergoes S-palmitoylation at Cys155 and Cys156 (2CS mutation abolishes this). S-palmitoylation coordinates ATG9A trafficking from the TGN to phagophores and is required for efficient autophagy initiation. | PMID:40394978 | Autophagy |
| 2025 | Medium | ATG9A vesicles function as carriers for galectin-9 unconventional secretion, independently of canonical autophagy, secretory autophagy, or LC3-dependent pathways. The N-terminus of ATG9A and both carbohydrate recognition domains of galectin-9 are critical for this process. TMED10 mediates incorporation of galectin-9 into ATG9A vesicles, which fuse with the plasma membrane via the STX13–SNAP23–VAMP3 SNARE complex. ATG9A also regulates secretion of galectin-4, galectin-8, and annexin A6 but not IL-1β, galectin-3, or FGF2. | PMID:40335523 | Nature communications |
| 2024 | Medium | SEC31a (outer coat protein of COPII vesicles) interacts with ATG9A of autophagosomal seed vesicles, mediating recruitment of COPII vesicles as a membrane source for autophagosome formation during osteogenic differentiation of mesenchymal stem cells. | PMID:39361436 | Advanced science |
| 2024 | Medium | IRP2 (but not IRP1) is required for ATG9A endosomal trafficking. IRP2 ablation results in defective AMPK activation and impaired ATG9A endosomal trafficking, leading to decreased engulfment of NCOA4-ferritin complex by endosomes and dysregulated endosomal microferritinophagy. | PMID:39276939 | The Journal of biological chemistry |
| 2024 | Medium | RHOD (atypical Rho GTPase) interacts with ATG9A upon starvation and accompanies ATG9A trafficking from the Golgi toward phagophores. RHOD promotes Golgi fragmentation to facilitate ATG9A vesicle export from the TGN. WHAMM forms a complex with RHOD and participates in ATG9A trafficking in a RHOD-dependent manner. RHOD mutants lacking the exon II effector region (required for ATG9A binding) or the CAAX box fail to stimulate ATG9A trafficking. | PMID:40143438 | Autophagy |
| 2020 | Medium | HIF-1 transcription factor binds the ATG9A promoter under hypoxia. Lentiviral knockdown of ATG9A in intestinal epithelial cells prevents epithelial barrier formation by >95% and causes significant mislocalization of tight junction proteins and defects in the actin cytoskeleton including mislocalization of vasodilator-stimulated phosphoprotein. | PMID:32726170 | Molecular biology of the cell |
| 2019 | Medium | ATG9A promotes HIV-1 infectivity in an envelope glycoprotein-dependent manner. ATG9A KO reduces infectivity of WT HIV-1 by ~4–8-fold in HeLa and Jurkat T cells without affecting virus release. Pseudotyping with VSV-G rescues infectivity, and the Nef–ATG9A interaction is not required for this function. | PMID:31269971 | Retrovirology |
| 2016 | Medium | Atg9a deficiency prevents a form of necrosis observed at the bone surface during mouse embryonic development. This necrosis is unaffected by Atg5 KO, establishing Atg9a-dependent necrosis as distinct from canonical autophagy-dependent cell death and indicating an active role for Atg9a in developmental morphogenesis of the bone surface. | PMID:27811852 | Nature communications |
| 2023 | Medium | In synaptic terminals, ATG9A does not co-assemble into synaptophysin-positive synaptic vesicle condensates but localizes on a distinct class of vesicles that assembles with synapsin into a separate phase. ATG9A undergoes activity-dependent exo-endocytosis at synapses, demonstrating differential sorting of ATG9A vesicles relative to synaptic vesicles. | PMID:36709207 | Nature communications |
| 2024 | Medium | Tepsin directly binds LC3B (but not other mammalian ATG8 family members) via a LIR motif, with micromolar affinity at the established LC3B LIR docking site. Loss of tepsin dysregulates ATG9A export from the TGN and ATG9A distribution at the cell periphery. Reintroduction of tepsin with mutated LIR or missing N-terminus fails to fully rescue ATG9A trafficking defects. | PMID:38381558 | Molecular biology of the cell |
| 2025 | Low | ATG9A virtually all resides within a subtype of intracellular nanovesicles (INVs), termed ATG9A-flavor INVs, which constitute ~20% of all INVs. Perturbing ATG9A-flavor INVs impairs the starvation-induced autophagy response. The INV proteome is enriched for transmembrane cargo molecules including integrins and transporters. | PMID:40067248 | Journal of cell science |
| 2023 | Low | HSF4 directly transcriptionally activates the ATG9a gene in the lens. ChIP assay and luciferase reporter assay confirm HSF4 binding to the ATG9a promoter. Loss of HSF4 reduces ATG9a expression, impairs autophagosome biogenesis, and causes defective organelle clearance in lens fibers. | PMID:37266953 | Investigative ophthalmology & visual science |
| 2023 | Low | ATG9A supports Chlamydia trachomatis infection via autophagy-independent mechanisms mediated by its binding ability to clathrin adaptor proteins, as shown by rescue experiments with ATG9A mutants defective in clathrin adaptor binding. | PMID:37707289 | Microbiology spectrum |
| 2025 | Low | ATG9A interacts with PLA2G6 (iPLA2β). ATG9A–PLA2G6 interaction accelerates phosphatidylcholine degradation, perturbing fatty acid metabolism and causing mitochondrial dysfunction. Liver-specific ATG9A overexpression enhances autophagic flux but impairs autophagosome degradation and disrupts hepatic lipid metabolism. | PMID:41358570 | Autophagy |
| 2024 | Low | ATG9A mRNA expression is regulated by m6A modification in arsenic-exposed microglia. FTO (m6A eraser) demethylates ATG9A mRNA, and its loss increases m6A modification and reduces ATG9A expression. ATG9A knockdown significantly attenuates ferritin degradation (ferritinophagy) in arsenic-treated microglial cells. | PMID:40816185 | Journal of hazardous materials |

## Citations

- PMID:19926846
- PMID:20124090
- PMID:24728149
- PMID:27070082
- PMID:27316455
- PMID:27587839
- PMID:27663665
- PMID:27811852
- PMID:28513333
- PMID:28522593
- PMID:29180427
- PMID:29437695
- PMID:29698489
- PMID:30215699
- PMID:30262884
- PMID:30917996
- PMID:31142229
- PMID:31269971
- PMID:32073997
- PMID:32513819
- PMID:32513915
- PMID:32556086
- PMID:32610138
- PMID:32726170
- PMID:33106659
- PMID:33468622
- PMID:33870132
- PMID:34152938
- PMID:34257406
- PMID:34369648
- PMID:34432492
- PMID:34799570
- PMID:35180289
- PMID:35196483
- PMID:35977480
- PMID:36347259
- PMID:36520901
- PMID:36709207
- PMID:36791199
- PMID:37266953
- PMID:37707289
- PMID:38381558
- PMID:39174844
- PMID:39276939
- PMID:39361436
- PMID:39745851
- PMID:40067248
- PMID:40143438
- PMID:40335523
- PMID:40394978
- PMID:40460835
- PMID:40816185
- PMID:41358570
