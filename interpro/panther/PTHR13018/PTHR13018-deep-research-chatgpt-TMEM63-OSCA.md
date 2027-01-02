# TMEM63/OSCA: mechanosensitive ion channels, lipid scramblases and functional diversification

Research report, 2027-01-01. Scope: animal TMEM63 and plant OSCA proteins in PANTHER PTHR13018 (PROBABLE MEMBRANE PROTEIN DUF221-RELATED). This is a literature and curation research supplement, not a completed PAINT node assessment or a replacement for individual gene reviews.

## Executive summary

The 2024–2026 literature establishes a second transport activity for several members of this family: ATP-independent phospholipid scrambling. The ion and lipid pathways share a structural scaffold but can be differentially regulated and perturbed by mutations. The major immediate curation opportunity is human TMEM63A: the existing AIGR review accepts a NOT annotation for phospholipid scramblase activity even though it cites the 2026 demonstration of activity by purified wild-type human protein. The earlier negative cellular assay did not adequately test the protein's intrinsic capacity, partly because TMEM63A localized to lysosomes while the assay measured plasma membrane scrambling. Moreover, it was not merely an unstimulated assay. The two experimental results are compatible; the unconditional negative molecular function annotation is not justified by their combination.

TMEM63B has particularly strong evidence for both channel and scramblase activity. TMEM63C remains unresolved: simulations suggest a lipid pathway, but direct experimental evidence for intrinsic scrambling is lacking. Selected plant OSCAs also have positive reconstitution results. These findings motivate targeted gene re-reviews, source-level correction of annotation propagation, and consideration of a mechanically activated scramblase GO concept.

## 1. Family membership and evolutionary context

| Member | Identifier | AIGR coverage at time of review | Distinguishing evidence |
|---|---|---|---|
| Human TMEM63A | [O94886](https://www.uniprot.org/uniprotkb/O94886/entry) | [COMPLETE](../../../genes/human/TMEM63A/TMEM63A-ai-review.yaml) | Mechanosensitive channel; WT scrambling in vitro |
| Human TMEM63B | [Q5T3F8](https://www.uniprot.org/uniprotkb/Q5T3F8/entry) | [COMPLETE](../../../genes/human/TMEM63B/TMEM63B-ai-review.yaml) | Channel and membrane-responsive scramblase |
| Human TMEM63C | TMEM63C | No review found at expected path | ER/contact-site localization; transport activity unresolved |
| Arabidopsis OSCA1.1, 1.2, 2.2 | Plant homologs | Not audited | Direct lipid scrambling evidence in 2026 |
| Drosophila TMEM63 | Animal homolog | Not audited | Mechanosensation including intracellular membranes |

The committed UniProt records classify A and B in PTHR13018, subfamilies SF24 and SF38 respectively; these are snapshot assignments, not release-tree node assessments. Shared InterPro signatures include IPR045122 (Csc1-like), IPR003864 (CSC1/OSCA1-like 7TM), IPR027815 (cytosolic domain) and IPR032880 (N-terminal region).

TMEM63/OSCA, TMEM16/ANO and TMC proteins are structurally related but distinct families. Do not infer that all three belong to PTHR13018. Within TMEM63/OSCA, the membrane-spanning transport scaffold is more conserved than other regions. Miyata et al. (2025, [PMID:39716028](https://pubmed.ncbi.nlm.nih.gov/39716028/)) report human A–B and B–C full-length identities of 53.1% and 41.7%, respectively, versus 74.3% and 62.2% for the transmembrane domains. Human and mouse B are 98.2% identical. These are literature-reported values, not recalculated here.

The demonstration of lipid scrambling in animal and plant homologs makes ancestral dual activity plausible. It does not resolve whether an ancestral protein was bifunctional, primarily a channel or primarily a scramblase. A broad phylogeny, ancestral reconstruction and functional assays would be required. Structural conservation alone is insufficient for family-wide propagation of both activities.

## 2. Mechanism

### 2.1 Two different transport activities

| Property | Ion channel | Phospholipid scramblase |
|---|---|---|
| Substrate | Inorganic ions | Membrane lipids |
| Movement | Down electrochemical gradient across membrane | Between leaflets of one bilayer |
| Readout | Electrophysiological current | Lipid accessibility or translocation |
| Energy | Passive | ATP-independent, passive |
| Regulation | Mechanical/osmotic stimulus | Membrane physical state, composition and gating |

Scrambling differs from ATP-dependent directional flippase/floppase activity and from intermembrane lipid transfer. A membrane-facing polar groove can facilitate passage of the hydrophilic lipid headgroup while the acyl chains remain in the membrane. The same conformational rearrangement can open a conducting pathway for ions, but the two functions are not synonymous.

### 2.2 Architecture and mechanical gating

Zheng et al. (2023, [PMID:37543036](https://pubmed.ncbi.nlm.nih.gov/37543036/)) characterized eleven transmembrane helices (TM0–TM10) with a transport region formed by TM3–TM7. Mammalian TMEM63 proteins can function as monomers, unlike the commonly dimeric plant OSCAs. Oligomerization can depend on experimental context.

Reported maximum stretch-activated macroscopic currents in heterologous cells were 33.5 ± 7.5 pA (TMEM63A, n=6), 17.4 ± 2.3 pA (TMEM63B, n=5), and 310.2 ± 85.1 pA (OSCA1.2, n=8). These are not single-channel conductances. TMEM63A/B currents showed little inactivation during sustained stimulation. Charge reversal of pore-lining acidic residues reduced currents without comparable changes in surface expression.

Han et al. (2024, [Nature](https://doi.org/10.1038/s41586-024-07256-9)) identified a lipid-lined pore in mechanically activated OSCA1.2. Lipids contribute to the boundary of the conducting pathway. This provides a structural rationale for dual activity, but a lipid-lined ion pore is not by itself evidence of scrambling.

Membrane tension, curvature, thickness, packing and cholesterol content are interdependent. Cholesterol depletion, phospholipase treatment, osmotic changes and applied strain need not perturb these variables independently. Avoid specifying a universal physical gating variable without discriminating experiments.

## 3. Critical primary literature review

### 3.1 Murthy et al. 2018 and Zheng et al. 2023: channels

[Murthy et al., eLife 41844, PMID:30382938](https://pubmed.ncbi.nlm.nih.gov/30382938/) established mechanically activated currents across selected plant and animal homologs, including reconstitution of OSCA1.2. Mouse TMEM63C did not give detectable stretch-activated currents in the tested system; trafficking, stimulus requirements and sensitivity are possible explanations. This is not proof that C cannot conduct ions.

[Marques et al. 2019, PMID:31243992](https://pubmed.ncbi.nlm.nih.gov/31243992/) reported TMEM63B-dependent calcium influx in response to hyperosmolarity in HEK293T cells. Calcium permeability is not equivalent to calcium gating. [Zheng et al. 2023, PMID:37543036](https://pubmed.ncbi.nlm.nih.gov/37543036/) provides stronger mechanistic support from electrophysiology, mutagenesis and cryo-EM.

### 3.2 Niu et al. 2024: calcium-responsive transporter complex

[Nat Commun 15:7566, PMID:39217145](https://pubmed.ncbi.nlm.nih.gov/39217145/); [full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC11366033/).

A CRISPR-based screen identified mouse Tmem63b as required for a cellular calcium-stimulated scrambling response. A second screen implicated Slc19a2, a thiamine transporter, and Kcnn4, a calcium-activated potassium channel. Interaction and functional experiments support a TMEM63B–SLC19A2 complex and KCNN4-dependent contribution to the response.

This does not establish direct calcium gating of TMEM63B, intrinsic scramblase activity for SLC19A2, or lipid transport by KCNN4. Later purified TMEM63B experiments show that SLC19A2 is not universally required for intrinsic activity, although it may be important in the cellular assay. Determine whether the complex affects localization, membrane physical properties, gating or substrate availability, and whether thiamine transport is required.

### 3.3 Miyata et al. 2024/2025: membrane-responsive TMEM63B scrambling

[Nat Struct Mol Biol 32:185–198, PMID:39424995](https://pubmed.ncbi.nlm.nih.gov/39424995/); [full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC11753361/).

The authors demonstrate inward and outward lipid movement after perturbations of membrane physical properties, including cholesterol depletion and phospholipase treatment. TMEM63B localizes to plasma membrane and lysosomes. Loss of TMEM63B alters outer-leaflet phosphatidylcholine (PC) and sphingomyelin (SM) distribution in mouse pro-B cells. Cryo-EM structures in different detergent and antibody environments reveal closed and lipid-accessible conformations; mutagenesis implicates groove-lining residues and palmitoylated intracellular regions.

These results support phospholipid scramblase activity and a role in membrane lipid homeostasis. Changes in PC and SM distribution do not support intermembrane lipid transfer activity. Antibody-stabilized structures do not directly establish physiological gating thresholds.

### 3.4 Miyata et al. 2025: paralog comparison and limits of the negative result

[FEBS Lett 599:656–666, PMID:39716028](https://pubmed.ncbi.nlm.nih.gov/39716028/); [publisher](https://doi.org/10.1002/1873-3468.15084).

The authors expressed human TMEM63 paralogs in Tmem63b-deficient mouse Ba/F3 pro-B cells. B restored membrane structure-responsive plasma membrane scrambling; A and C did not. Tested vertebrate B orthologs retained activity. Nine of ten tested pathogenic human B variants produced constitutive scrambling.

Two details are crucial for curation. First, TMEM63A was localized to intracellular lysosomal membranes rather than the plasma membrane being assayed, limiting the interpretation of the negative result. Second, the experimental comparisons included cholesterol depletion and other membrane perturbations. Describing the earlier study simply as an assay of resting cells is misleading. The negative C result is more informative where C reaches the plasma membrane, but still conditional on the activation regime. Divergence of intracellular regulatory regions is a plausible explanation, not proof of absence of activity.

### 3.5 Zheng et al. 2025: separation of transport activities

[Neuron 113:2474–2489.e5, PMID:40480214](https://pubmed.ncbi.nlm.nih.gov/40480214/); [full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC12445292/).

The disease-associated human B V44M substitution and homologous tested A V53M substitution produce constitutive scrambling and increased cytotoxicity without comparable increases in mechanically activated currents. Cryo-EM of the A mutant shows rearrangement of pore-lining helices and a lipid-accessible cleft. Simulations support lipid movement through this conformation. A conserved hydrophobic latch is proposed to regulate opening.

The result demonstrates activity-specific gain of function, not increased transport of all substrates. Do not infer that the homologous A substitution is a confirmed patient allele solely from this experiment. Nor does constitutive mutant activity establish absence of WT activity under appropriate stimulation.

### 3.6 Lin et al. 2026: decisive WT evidence across the family

[Nat Commun 17:2717, PMID:41617699](https://pubmed.ncbi.nlm.nih.gov/41617699/); [full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC13013810/).

**Biochemical evidence (Fig. 1, Supplementary Fig. 2).** Purified proteins were reconstituted into giant unilamellar vesicles containing NBD-PC and a Rhod-PE fluorescence reference. Bovine serum albumin removes/quenches externally accessible NBD-lipid. Further loss of normalized fluorescence beyond the outer-leaflet pool indicates transbilayer movement. Empty vesicles and TREK2, a mechanically activated channel not known to scramble, serve as negative controls. TMEM16F with or without calcium supplies an additional activity control.

Positive results were obtained for WT human TMEM63A/B and OSCA1.1/1.2/2.2. Human A was tested in five independent reconstitutions (56 vesicles), B in four (24 vesicles). OSCA2.2 had fewer independent reconstitutions and merits replication. This is direct evidence of intrinsic activity, not inference from a mutant or homolog.

**Regulation (Figs. 5–6).** Cholesterol inhibits scrambling. Simulations suggest stabilization of closed states and slowed lipid movement through the open pathway. Membrane perturbation can overcome inhibition in some conditions. The GUV preparation itself may impose stress, so activity in this assay should not be called constitutive in intact cells.

**Cellular evidence (Fig. 6J–L).** Cyclic stretch of PIEZO1-deficient HEK293T cells expressing mouse TMEM63A increased annexin V labeling relative to controls including human PIEZO1 expression. Propidium iodide measurements addressed membrane damage/cell death. This supports mechanically responsive scrambling in cells but is not a direct measurement of endogenous human lysosomal activity.

**Separate bottlenecks (Fig. 3).** Simulations and mutagenesis distinguish residues limiting ion flux from residues limiting lipid movement. In the paper's numbering, human W613 corresponds to mouse W612, and human W473 to mouse W472. Substitution of the former increases current density, while substitutions at the latter increase PS exposure. The authors acknowledge that expression differences could contribute to current-density changes. These are paper-reported positions, not sequence-version-validated feature mappings.

**TMEM63C.** Predicted open conformations and coarse-grained simulations suggest C could scramble lipids. Direct reconstitution results in this paper concern A/B and selected OSCAs, not C. Prediction is not IDA evidence.

**Physiological interpretation.** The study supports a role for scrambling in membrane remodeling and mechanical resilience. Its contribution to myelination, surfactant secretion or lysosomal phenotypes remains to be determined.

### 3.7 Nishimura et al. 2026: C-terminal autoinhibition

[J Biol Chem 302:113223, PMID:42248451](https://pubmed.ncbi.nlm.nih.gov/42248451/); [full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC13332465/).

An additional paper identified during repository verification maps the conformation-stabilizing antibody epitope to the intracellular C-terminal tail of mouse TMEM63B. An AQV motif is important for antibody binding, while an adjacent LQD segment contributes to autoinhibition. Deleting the latter or substituting its leucine produces constitutive scrambling measured by PS exposure and fluorescent PC incorporation. Structural analysis places the tail near intracellular helices. This suggests an additional regulatory element beyond the membrane-embedded latch and cautions against interpreting antibody-stabilized conformations as unperturbed native states.

### 3.8 Lowry et al. 2026: distinct pathogenic transport phenotypes

[J Gen Physiol 158:e202614003, PMID:42573579](https://pubmed.ncbi.nlm.nih.gov/42573579/); [full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC13519930/).

| Human TMEM63B variant (paper notation) | Constitutive scrambling | Channel phenotype |
|---|---|---|
| V44M | Yes | No obvious increase in mechanically activated currents |
| T481N | Yes | No obvious increase in mechanically activated currents |
| I475del | Yes; further enhanced under hypotonic stress | Basal leak, enhanced currents and elevated mechanosensitivity |

The authors propose graded destabilization of the hydrophobic gate. A generic GOF label loses the distinction between ion and lipid transport, and the disease cannot uniformly be classified as either a channelopathy or a pure scramblase disorder.

## 4. Physiological roles and disease

**TMEM63A.** Heterozygous variants cause transient infantile hypomyelinating leukodystrophy ([PMID:31587869](https://pubmed.ncbi.nlm.nih.gov/31587869/)). Dereddi et al. (2026, [PMID:41483808](https://pubmed.ncbi.nlm.nih.gov/41483808/)) report that oligodendrocyte TMEM63A-dependent mechanotransduction helps match myelin sheath geometry to axon caliber. Loss produces insufficient myelination of large axons, ectopic myelination of very small axons and increased sheath retractions. The proposed mechanism involves calcium signaling and MYO5A-dependent Mbp mRNA targeting. The cached paper is abstract-only; inspect full text before detailed GO-CAM modeling. Endolysosomal localization also makes scrambling-dependent regulation of organelle morphology plausible, but this has not been isolated from ion transport.

**TMEM63B.** Animal studies implicate B in osmosensation, thirst, hearing and tissue homeostasis. Both hyperosmotic and hypotonic responses are reported depending on assay context; do not treat one direction as a universal activating stimulus. Vetro et al. (2023, [PMID:37421948](https://pubmed.ncbi.nlm.nih.gov/37421948/)) associate heterozygous variants with developmental and epileptic encephalopathies and progressive neurodegeneration. Some patients have hematological abnormalities. Constitutive PS exposure could promote erythrocyte clearance or destabilize membranes, but the causal chain to patient anemia is not established by transport assays alone.

**Shared pulmonary role.** Chen et al. (2024, [PMID:38127458](https://pubmed.ncbi.nlm.nih.gov/38127458/)) implicate A/B in lung inflation-induced surfactant secretion from alveolar type II cells. Both are associated with lamellar bodies; mechanically induced ion signaling and ATP release contribute to exocytosis. This partly redundant role does not demonstrate that scrambling is required. Separation-of-function rescue could test contributions to fusion or fusion-pore expansion.

**TMEM63C.** Biallelic variants are associated with hereditary spastic paraplegia and altered ER/mitochondrial morphology; the protein has been reported at ER–mitochondrial contact sites. See the clinical literature discussed in Zheng et al. (2023) and its references. The localization and phenotypes do not identify the transported substrate. Reconcile earlier osmotic channel studies with negative stretch-current assays by checking constructs, membrane insertion, activation and selectivity. Do not simply copy A/B molecular functions to C.

## 5. Comparative evidence matrix

| Protein | Channel evidence | Intrinsic WT scrambling | Cellular scrambling |
|---|---|---|---|
| Human A | Direct electrophysiology | Direct GUV assay | Negative Ba/F3 PM assay; positive mouse ortholog stretch assay |
| Human B | Direct electrophysiology | Direct GUV assay | Positive human/vertebrate expression and mouse genetic evidence |
| Human C | No detectable stretch current in selected systems; earlier osmotic evidence requires audit | Predicted open-state simulation only | Negative tested Ba/F3 PM assay |
| OSCA1.1 | Experimental | Direct GUV assay | Native plant role not established here |
| OSCA1.2 | Direct reconstitution/electrophysiology | Direct GUV assay | Native plant role not established here |
| OSCA2.2 | Experimental | Direct GUV assay; limited replication | Not established here |
| Fly TMEM63 | Experimental | Not established here | Not established here |

The table is qualitative, not a quantitative confidence score. Negative results are assay-specific; missing evidence is not evidence of absence.

## 6. Annotation implications

### 6.1 Priority correction: TMEM63A NOT scramblase

The [existing TMEM63A review](../../../genes/human/TMEM63A/TMEM63A-ai-review.yaml) accepts NOT enables GO:0017128 (IDA, PMID:39716028). It acknowledges PMID:41617699 but argues that the earlier negative and later positive observations differ by gating state. This reconciles the experiments but does not justify retaining the unconditional NOT.

A negative observation in one cellular assay does not establish absence of a molecular capability. Otherwise every regulated enzyme could be annotated NOT on the basis of its inactive state. Here, localization also limits the original assay, and purified WT human protein gives a positive result with appropriate controls.

| Record | Recommended action | Reason |
|---|---|---|
| NOT enables GO:0017128, IDA, PMID:39716028 | REMOVE | Assay scope and localization; subsequent direct positive evidence |
| enables GO:0017128, PMID:41617699 | NEW, IDA candidate | Direct purified WT human protein lipid translocation |
| GO:0140135 mechanosensitive monoatomic cation channel activity | Retain | Established channel function |
| Native lysosomal/myelin-related scrambling BP | Defer | Physiological role of scrambling not isolated from channel activity |

Preserve the negative experimental observation and its conditions in the narrative. Revise the description, rationale, core-function discussion and suggested questions consistently. The positive MF is supported by controlled biochemical evidence, mechanically responsive cellular activity of the mouse ortholog and structure-function work; it is more than a prediction of promiscuous activity. Native physiological deployment and core status remain a separate question. Qualify any UniProt statement of absent activity accordingly.

### 6.2 Calcium-permeable versus calcium-activated

GO:0005227 calcium-activated cation channel activity describes gating by calcium, not permeability to calcium. A/B reviews already identify this error in IBA, IEA and experimental rows. IPR045122 and plant OSCA PAINT propagation are candidate sources. Trace the release-pinned mappings and inspect the actual source experiments before proposing node changes. Where supported, use GO:0140135 and a calcium channel term without implying calcium gating. Calcium-stimulated scrambling in the Niu complex does not rescue an erroneous ion-channel gating annotation.

### 6.3 Intramembrane scrambling versus intermembrane lipid transfer

The [TMEM63B review](../../../genes/human/TMEM63B/TMEM63B-ai-review.yaml) correctly identifies the mismatch in GO:0120019 phosphatidylcholine transfer activity and GO:0140338 sphingomyelin transfer activity. These describe intermembrane transfer, not movement between leaflets. Agree with correction to GO:0017128 and retention of experimentally supported GO:0017121 plasma membrane phospholipid scrambling. Lipid distribution changes alone do not establish direct substrate specificity for each lipid species.

### 6.4 Fold-based nucleic acid binding

TMEM63A carries GO:0003676 nucleic acid binding derived from InterPro structural-superfamily matches, including IPR035979 and IPR012677. An RRM-like alpha/beta scaffold is not evidence of nucleic acid binding. Agree with REMOVE absent supporting biology. Investigate systematic mapping effects beyond this gene.

### 6.5 Complex-dependent functions and candidate GO terms

Review SLC19A2 and KCNN4 separately; complex dependence does not establish intrinsic lipid transport by each subunit. A scoped BP or complex-level assertion may be appropriate depending on the evidence.

Candidate concepts for ontology development (not new identifiers): mechanically activated phospholipid scramblase activity, substrate-specific PC/SM scramblase activity, and membrane mechanical resilience as a potential BP. The first is the highest priority because it captures a mechanistic distinction analogous to mechanically gated channels. Check current ontology coverage and distinguish processes from physical properties or phenotypes before requesting terms.

## 7. Variant and structural follow-up

Represent variant effects separately for ion conduction, ion gating, basal leak, lipid translocation and lipid activation threshold. The same variant may alter multiple activities; measured changes are not automatically the causal mechanism of every associated clinical phenotype.

Representative PDB entries cited in Lin et al. (2026):

| Entry | Context |
|---|---|
| [8EHW](https://www.rcsb.org/structure/8EHW) | Closed human TMEM63A |
| [8EHX](https://www.rcsb.org/structure/8EHX) | Human TMEM63B |
| [8K0B](https://www.rcsb.org/structure/8K0B) | Human TMEM63C |
| [8XNG](https://www.rcsb.org/structure/8XNG) | Closed OSCA1.2 |
| [8XAJ](https://www.rcsb.org/structure/8XAJ) | Open OSCA1.2 |
| [4WIS](https://www.rcsb.org/structure/4WIS) | nhTMEM16 scramblase comparison |

The Miyata study also provides raw cryo-EM, lipidomics and proteomics data; use its Data Availability section for accession metadata. Verify PDB chains, species, constructs and sequence versions before mapping residues. A reproducible analysis should align canonical and experimental sequences, compare open/closed structures, map ion and lipid bottlenecks, hydrophobic latch, palmitoylated hooks and C-terminal regulatory region, then overlay experimentally characterized variants. Distinguish paper construct numbering from canonical UniProt positions. Do not infer rates or activities directly from static geometry.

## 8. Discriminating experiments

| Question | Proposed experiment |
|---|---|
| Does native A scramble lysosomal lipids? | Organelle-targeted leaflet-accessibility assay under controlled membrane stress, with WT rescue and trafficking controls |
| Is C intrinsically a scramblase? | Purified WT C reconstitution across lipid composition, cholesterol and mechanical conditions; A/B and empty controls |
| Does C conduct ions? | Verify insertion/orientation and measure osmotic and mechanical currents in reconstituted and organellar systems |
| Is scrambling required for myelination? | Rescue Tmem63a-null oligodendrocytes with validated separation-of-function alleles; measure calcium signals and sheath geometry |
| Does scrambling contribute to surfactant release? | Separation-of-function rescue in alveolar cells; measure lipid asymmetry, ion signals and exocytosis independently |
| How does SLC19A2 regulate B? | Reconstitute B with/without SLC19A2; test transport-deficient SLC19A2 and control voltage/ionic conditions |
| What was the ancestral function? | Test both activities in deep-branching homologs and reconstructed ancestors |

Verify expression, folding, localization, gating threshold and both transport activities of candidate separation-of-function mutants before interpreting physiological rescue.

## 9. Prioritized curation work

| Priority | Task | Deliverable |
|---|---|---|
| P0 | Re-review human TMEM63A | Correct NOT assertion; propose positive IDA and consistent narrative |
| P0 | Review human TMEM63C | Independent literature/GOA review, distinguishing prediction from evidence |
| P1 | Review OSCA1.1/1.2/2.2 | Incorporate direct 2026 scrambling evidence |
| P1 | Trace calcium-activated annotation | Release-pinned InterPro2GO and PAINT source audit |
| P1 | Review SLC19A2/KCNN4 | Distinguish intrinsic functions from complex/regulatory roles |
| P2 | Map functional residues | Version-pinned structural and sequence evidence |
| P2 | Evaluate GO term candidates | Check current coverage and define mechanically activated scrambling if needed |

## 10. Further reading

- Jan and Jan (2025), [Wide-ranging cellular functions of ion channels and lipid scramblases in the structurally related TMC, TMEM16 and TMEM63 families](https://doi.org/10.1038/s41594-024-01444-x). Comparative structural context, predating the decisive 2026 findings.
- Sakuragi and Nagata (2023), [Regulation of phospholipid distribution in the lipid bilayer by flippases and scramblases](https://pubmed.ncbi.nlm.nih.gov/?term=Regulation+of+phospholipid+distribution+in+the+lipid+bilayer+by+flippases+and+scramblases). Background on distinct lipid transport mechanisms.
- [TMEM63B-focused review, Biochemical Pharmacology (2026)](https://doi.org/10.1016/j.bcp.2026.118582). Recent reading lead; not the basis for annotation decisions.
- [Lipid scrambling: New players, new questions, new opportunities (2026)](https://doi.org/10.1016/j.sbi.2026.103227). Broader reading lead.

## Scope and limitations

Targeted narrative review, not systematic literature review or complete live GOA audit. The key Lin, Zheng, Niu, Miyata TMEM63B, Nishimura and Lowry papers were checked against repository-cached full text; the FEBS paralog comparison was examined in the earlier literature search, while its repository cache is abstract-only. Dereddi was evaluated from its abstract and the existing review. Peripheral physiological claims and review leads require further primary-source checking. Coverage was checked at expected human gene paths only. No new alignment, phylogeny, molecular dynamics, release-specific PAINT assessment, or structured gene-review edit is included. The report is a single Markdown research supplement; the existing gene reviews are unchanged.

The principal finding is that TMEM63A's unconditional negative annotation is not justified by the combined evidence. Uncertainty about native physiological deployment should not be conflated with absence of intrinsic molecular activity.
