# DedA superfamily: lipid transport, calcium homeostasis and the evolution of membrane biogenesis

Research and curation report, 2027-01-01. Scope: VMP1, TMEM41A/B, TMEM64 and bacterial DedA proteins. ATG2, ATG9 and DUF368 are included as mechanistic comparators, not as members of the DedA superfamily. This is a cross-family research supplement rather than a structured PANTHER node review. The report is placed under a named superfamily directory rather than assigning an unverified single PANTHER family identifier.

## Executive summary

- VMP1 and TMEM41B have direct biochemical evidence for ATP- and calcium-independent phospholipid scrambling. Changes in cellular cholesterol distribution do not establish cholesterol as a directly transported substrate.
- Ma et al. (2025, PMID:40038246) report direct calcium-permeable cation channel activity for purified TMEM41B, with a physiological role in steady-state ER calcium release and naive T-cell metabolic quiescence. This is an additional molecular function, not a reason to discard the independent scrambling evidence. The precise gating mechanism and relationship between activities remain unresolved.
- Liu et al. (2023, PMID:36971758) report VMP1-dependent ER calcium release and naive T-cell survival. This must be reconciled with earlier evidence that VMP1 promotes SERCA-mediated calcium uptake. Direct intrinsic VMP1 channel activity is not established to the same standard as TMEM41B.
- Chen et al. (2026) demonstrate partial, asymmetric and dose-dependent reciprocal complementation of Vmp1 and Tmem41b in mouse liver. Functional redundancy is context-specific, not evidence of identical molecular activities or obligatory heterodimerization.
- Bacterial DedA members include undecaprenyl phosphate (UndP) recycling proteins (UptA and relatives) and a phosphatidylethanolamine (PE) translocation protein (PetA). A 2026 study extends the UndP evidence to Pseudomonas aeruginosa PA4029, including selective lipid binding by native mass spectrometry. These findings support substrate diversification, not universal UndP transport or universal phospholipid scrambling.
- GO's ATP-dependent flippase terms are a poor match for bacterial proteins described as flippases in the literature when energy coupling is unknown or non-ATP-driven. This is a high-priority ontology and propagation audit.
- AIGR already contains a VMP1 review, but no review was found at the expected human TMEM41B, TMEM41A or TMEM64 paths. Prioritize TMEM41B, VMP1 re-review, and bacterial representatives.

## 1. Family boundaries and structural hypotheses

Okawa et al. (2021, [PMID:33771928](https://pubmed.ncbi.nlm.nih.gov/33771928/)) use remote homology and phylogenetic analysis to group the TMEM41, VMP1, bacterial DedA and PF06695 families into a superfamily. The shared VTT/DedA domain contains opposing membrane-reentrant loops; coevolutionary models and cysteine accessibility experiments support the topology. A reentrant helix enters and exits on the same side of a membrane, unlike a full transmembrane helix. The arrangement resembles transport folds, but resemblance does not establish the transported substrate or energy coupling.

The bacterial DedA family includes multiple paralogs per genome. Todor, Herrera and Gross (2023, [mBio, doi:10.1128/mbio.00028-23](https://doi.org/10.1128/mbio.00028-23), [full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC10127716/)) identify three broad bacterial clades that largely correspond to COG0586, COG0398 and COG1238. Their phylogenetic distribution, genomic neighborhoods and putative substrate-interacting residues differ.

| Group | Representative evidence | Limits |
|---|---|---|
| COG0586 | UndP recycling; conserved acidic/basic residues at opposing reentrant tips | Proton coupling is a hypothesis; not every member tested |
| COG0398 | Includes PetA; related to eukaryotic DedA scramblases | Association with aerobic metabolism is not a molecular function |
| COG1238 | Enriched in certain Gram-negative groups | Substrate and transport mechanism unresolved |
| TMEM41 family | TMEM41B scrambling and calcium-permeable channel | A and TMEM64 activities need independent testing |
| VMP1 family | VMP1 scrambling and ER calcium homeostasis | Intrinsic ion channel not established by cellular release alone |
| PF06695-related clade | Remote homology | Function unresolved here |

The COG0586 model places acidic residues near one reentrant tip and basic residues near the other, consistent with proton interaction and binding of an anionic phosphate headgroup. COG0398 lacks some of these residues and is closer to eukaryotic phospholipid scramblases. COG1238 lacks the same basic pattern, suggesting alternative substrates. These are sequence/structure-based hypotheses, not experimentally verified substrate rules for each protein.

The 2026 preprint by Paige et al. ([doi:10.64898/2026.09.20.752871](https://doi.org/10.64898/2026.09.20.752871)) reports that E. coli YqjA is predominantly dimeric by analytical ultracentrifugation. Modeling, cysteine crosslinking, lipid-dependent thermal stabilization and mutagenesis support an interfacial lipid-binding site. This is useful structural evidence but not direct demonstration of lipid translocation, and the work is a preprint. Do not assign a specific substrate from binding-site modeling alone.

## 2. Transport mechanisms: distinguish substrate, direction and energy

| Activity | Substrate | Direction and energy |
|---|---|---|
| Phospholipid scramblase | Glycerophospholipids such as PC, PE, PS | Bidirectional equilibration; no ATP-driven pumping |
| UndP recycling | C55 isoprenoid phosphate carrier | Physiological net movement toward cytoplasmic leaflet; intrinsic directionality/coupling not resolved by genetics alone |
| PetA-dependent PE translocation | Phosphatidylethanolamine | Supports outward PE distribution in bacterial membrane; intrinsic directionality and energy dependence unresolved |
| Calcium-permeable cation channel | Ca2+, other permeant cations | Passive electrochemical flux; distinct from lipid transport |
| Intermembrane lipid transfer (ATG2) | Glycerophospholipids | Between separate bilayers, not between leaflets of one bilayer |
| SERCA | Ca2+ | ATP-driven pumping into ER lumen; VMP1/TMEM64 may regulate it |

UndP is a polyisoprenoid monophosphate, not a glycerophospholipid. A protein that transports UndP is not necessarily a phospholipid scramblase. Physiological net flux does not distinguish a directional transporter from a bidirectional catalyst operating under a metabolic sink. ATP independence also does not prove absence of proton coupling.

## 3. Eukaryotic primary evidence

### 3.1 Direct phospholipid scrambling (2021)

Li et al., [J Cell Biol, PMID:33929485](https://pubmed.ncbi.nlm.nih.gov/33929485/), [full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC8077175/), and Ghanbarpour et al., [PNAS, PMID:33850023](https://pubmed.ncbi.nlm.nih.gov/33850023/), independently establish scrambling by purified VMP1 and TMEM41B. Fluorescent phospholipids in proteoliposomes are exposed to membrane-impermeant dithionite. In the absence of transport, only the outer leaflet pool is quenched; additional quenching in protein-containing vesicles supports transbilayer movement. The experiments test fluorescent PC, PE and PS, with no demonstrated requirement for ATP or calcium under the tested conditions. The proteins can act separately in vitro.

Huang et al., [Cell Metab, PMID:34015269](https://pubmed.ncbi.nlm.nih.gov/34015269/), add cellular evidence: movement of newly labeled PC toward the luminal ER leaflet is impaired by TMEM41B deficiency. This supports native ER phospholipid equilibration rather than merely artificial vesicle activity.

Li et al. also report altered accessibility/distribution of cholesterol and PS in deficient cells. Total cholesterol does not change in parallel with the accessible pool. The authors explicitly leave the connection between phospholipid scrambling and cholesterol redistribution unresolved. These observations are not evidence of direct cholesterol translocation by VMP1 or TMEM41B. PS distribution, membrane packing, lipid trafficking and sterol accessibility can change without cholesterol being a transported substrate.

### 3.2 Autophagosome expansion: three complementary activities

Ghanbarpour et al. (PMID:33850023) identify a functional relationship between ER scramblases, ATG2 and ATG9. The model is:

1. Phospholipid synthesis predominantly supplies the cytosolic ER leaflet.
2. ATG2 bridges ER and growing phagophore, transferring lipid between their cytosol-accessible leaflets.
3. VMP1/TMEM41B equilibrate ER leaflets as ATG2 extracts lipid.
4. ATG9A equilibrates the receiving phagophore bilayer, permitting expansion without excessive leaflet imbalance.

This is a physically coherent model: sustained unilateral removal or addition of lipid creates area imbalance and membrane stress. Scrambling helps relax that imbalance. ATG2 is an intermembrane transfer protein, whereas the scramblases act within their respective membranes. ATG9 is not a DedA homolog. Physical association and functional cooperation do not establish a fixed obligatory complex or a fixed stoichiometry.

For GO-CAM, represent separate MF instances at the donor membrane, contact site and recipient membrane, contributing to autophagosome assembly (GO:0000045). Do not represent the scramblases as ATG2-like lipid bridges. A protein can be directly involved in membrane expansion without being a membrane tether, coat, fusion catalyst or cargo receptor. Distinguish phagophore formation/expansion from closure and autophagic flux; LC3 accumulation alone does not identify the blocked step.

### 3.3 VMP1, SERCA and calcium release: reconcile two models

Zhao et al. (2017, [PMID:28890335](https://pubmed.ncbi.nlm.nih.gov/28890335/)) report VMP1 interaction with SERCA and reduced association of inhibitory phospholamban/sarcolipin. This promotes pump activity and influences the dynamics of ER contacts, including those with the isolation membrane. It supports a regulatory role but does not show that the scramblase MF itself mediates the protein interaction or pump regulation.

Liu et al. (2023, [PMID:36971758](https://pubmed.ncbi.nlm.nih.gov/36971758/), [full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC10060355/)) report that VMP1 is required for steady-state ER calcium release. Vmp1-deficient naive T cells exhibit ER and mitochondrial calcium overload, ER stress and extensive apoptosis. A D272N knock-in (paper numbering) impairs calcium release and reproduces the T-cell phenotype. The study supports an ER calcium homeostasis role and a possible intrinsic channel; it does not provide the same purified-protein electrophysiological evidence as the subsequent TMEM41B study.

These findings are not necessarily contradictory: steady-state ER calcium is determined by both uptake and release, which may be differently regulated by VMP1 in different cell types or conditions. But it is mechanistically incorrect to assume that the same scramblase MF accounts for both observations without separation-of-function evidence. Measure both pump and leak fluxes independently, rather than infer them from a steady-state concentration.

### 3.4 Ma et al. 2025: TMEM41B is a calcium-permeable cation channel

[Cell Discovery 11:18, PMID:40038246](https://pubmed.ncbi.nlm.nih.gov/40038246/), [full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC11880246/).

This is the highest-priority new MF finding for AIGR. Evidence layers:

- Loss of TMEM41B increases ER calcium stores; overexpression depletes them. This occurs in HEK293T cells and is supported by T-cell-specific mouse genetics.
- A mutant redirected to the plasma membrane induces calcium entry even in STIM1- or ORAI1-deficient cells, distinguishing its effect from conventional store-operated calcium entry. This is an engineered localization assay, not evidence that WT protein normally acts at the plasma membrane.
- Purified recombinant TMEM41B produces discrete single-channel currents in planar lipid bilayers (Fig. 3). The channel conducts potassium as well as calcium; avoid assuming strict calcium selectivity.
- In calcium solution the authors report conductance of 59.55 ± 6.44 pS for WT and 33.75 ± 3.72 pS for the D91/93/94A mutant (paper numbering). The mutant also partially fails to rescue ER calcium overload.
- Calcium titration increases current amplitude, but the authors report no change in open probability in that titration experiment. Distinguish substrate concentration dependence/permeation from calcium-dependent gating. The discussion's stronger gating interpretation requires further experiments.

The authors propose that passive ER calcium release helps maintain naive T-cell metabolic quiescence. TMEM41B-deficient T cells remain immunophenotypically naive but exhibit increased metabolic activity and altered cytokine receptor signaling. ER calcium overload is linked to increased IL-2/IL-7 receptor expression, JAK-STAT/AKT-mTOR/MAPK signaling and reduced CD5, with a lower activation threshold. These are downstream mechanisms, not separate enzymatic activities of TMEM41B.

VMP1-deficient T cells differ: they exhibit mitochondrial calcium overload and marked cell death, unlike the predominant metabolic phenotype of TMEM41B deficiency. This argues against treating the proteins as physiologically interchangeable.

**Curation assessment:** direct channel evidence is strong enough to consider a calcium-permeable cation channel MF in addition to GO:0017128. Independently replicate and examine ion selectivity, gating, orientation, purification controls and conductance under physiological ionic conditions. The channel paper does not negate earlier scrambling experiments. A shared pore, separate pathways, or membrane-state-dependent modes are alternative models; the study does not establish which is correct. Do not propagate the channel annotation to VMP1, TMEM41A, TMEM64 or bacterial DedA proteins solely on homology.

### 3.5 Lipoprotein biogenesis and lipid droplets

Morishita et al. (2019, [PMID:31526472](https://pubmed.ncbi.nlm.nih.gov/31526472/)) show a requirement for VMP1 in release of lipoproteins from the ER membrane into the lumen. Huang et al. (2021, PMID:34015269) identify TMEM41B-dependent lipoprotein biogenesis and lipid homeostasis. The relevant physical problem is redistribution of phospholipid around neutral lipid lenses and budding particles, not synthesis of neutral lipid by the scramblase.

Chen et al. (2026, [Cell Mol Gastroenterol Hepatol, doi:10.1016/j.jcmgh.2026.101751](https://doi.org/10.1016/j.jcmgh.2026.101751)) compare hepatic single and double knockouts, knock-ins and reciprocal complementation. Key results:

| Intervention | Reported outcome |
|---|---|
| Tmem41b hepatic KO | Impaired VLDL secretion, steatosis, inflammation/fibrosis |
| Tmem41b/Vmp1 double KO | Further VLDL secretion impairment versus Tmem41b KO |
| VMP1 restoration in Tmem41b KO | Partial correction of VLDL secretion/steatosis; low but not high dose corrects autophagy defect |
| TMEM41B restoration in Vmp1 KO | Partial correction of VLDL secretion/steatosis; dose-dependent autophagy improvement |
| Either single KO | Reduced ER–mitochondrial contacts and altered phospholipid levels |

LC3B-II and p62 accumulation in both single knockouts did not further increase in the double KO. This is not proof of complete redundancy: pathway saturation, assay dynamic range and changes in flux can produce nonadditivity. The dosage asymmetry suggests differences in abundance, regulation, localization, partners or transport properties. The study does not directly compare intrinsic transport kinetics at matched membrane concentrations.

The 2026 review [Mechanisms of scramblases in regulating hepatic lipoprotein secretion and autophagy](https://pmc.ncbi.nlm.nih.gov/articles/PMC12887103/) discusses a model in which VMP1 supports budding into the ER lumen, whereas TMEM41B may additionally participate in export via SURF4/APOB-associated mechanisms. This is a working model, not a proven strict temporal ordering. Ultrastructural identification of stalled neutral lipid structures and luminal lipoprotein particles remains challenging; quantitative immuno-EM and pulse-chase experiments would be informative.

### 3.6 WNT signaling and primitive endoderm (2025)

[The scramblases VMP1 and TMEM41B are required for primitive endoderm specification by targeting WNT signaling](https://doi.org/10.1038/s41418-024-01435-x), Cell Death & Differentiation.

Mouse embryonic stem cells with combined Vmp1/Tmem41b mutations retain self-renewal and pluripotency markers but show exacerbated lipid droplet and LC3-positive structure phenotypes. Primitive endoderm-like differentiation is impaired. Cell-surface proteomics identifies reduced FZD2; transgenic Fzd2 rescues extraembryonic endoderm differentiation. This supports a causal role for receptor availability in the differentiation phenotype, not direct WNT receptor activity or WNT ligand binding by either scramblase. Whether scrambling, calcium homeostasis, receptor maturation or membrane trafficking is the immediate cause of reduced surface FZD2 remains unresolved.

### 3.7 Other human paralogs

TMEM64 has evidence for interaction with SERCA2 and promotion of calcium oscillations during RANKL-induced osteoclast differentiation (Kim et al., 2013, [doi:10.1016/j.cmet.2013.01.002](https://doi.org/10.1016/j.cmet.2013.01.002)). Knockout reduces SERCA-associated ATPase activity and osteoclast formation; competition with ERp57 and rescue experiments support regulation of the pump. Do not annotate TMEM64 as an ATPase or calcium channel on this basis. Intrinsic scrambling is unresolved.

TMEM41A is much less characterized; reported expression changes and cancer cell phenotypes do not establish a transported substrate. The recent [SLC-ome review](https://doi.org/10.1152/physrev.00001.2024) discusses the TMEM41A/B/TMEM64 grouping and the TMEM41B channel discovery. Treat review-level claims that the channel finding supersedes scrambling with caution: the primary experiments support coexistence of activities.

Viral host-factor findings are relevant to membrane biology but do not establish a normal physiological antiviral/proviral MF. Distinguish host dependence from direct molecular interaction and from a normal host biological process.

## 4. Bacterial DedA: cell envelope and phospholipid asymmetry

### 4.1 Undecaprenyl phosphate recycling

Roney and Rudner (2023, [PMID:36450357](https://pubmed.ncbi.nlm.nih.gov/36450357/), [Nature](https://doi.org/10.1038/s41586-022-05587-z), [full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC10184681/)) identify two distinct families contributing to UndP recycling: DedA-family UptA and DUF368-family PopT. Sit et al. (2023, [Nature](https://doi.org/10.1038/s41586-022-05569-1)) independently implicate these families in conditional cell-envelope fitness.

The biochemical cycle:

- Cytoplasmic UndP accepts precursors for peptidoglycan or other surface polymers.
- Lipid-linked intermediates cross the membrane; extracellular/periplasmic reactions transfer the precursor to the growing polymer.
- Released UndPP is dephosphorylated to UndP.
- UndP returns to the cytoplasmic leaflet for another cycle.

The final return step was a longstanding missing molecular component. Genetic perturbations, sensitivity to UndP-targeting compounds, surface accessibility, cytology, complementation and genomic associations implicate UptA and PopT. PopT is a distinct protein family, not a DedA paralog. UndP recycling should not be conflated with MurJ-mediated lipid II flipping, UndPP phosphatase activity or UppS-mediated synthesis.

The studies establish physiological recycling direction and strong evidence for transporter function. They do not directly resolve intrinsic transport directionality, stoichiometry or energy coupling. A bidirectional catalyst coupled to metabolic consumption is possible. pH-dependent genetic interactions are not alone proof of proton antiport.

### 4.2 PetA and PE distribution

Roney and Rudner (2023, [PNAS, PMID:37155911](https://pubmed.ncbi.nlm.nih.gov/37155911/), [full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC10193950/)) identify B. subtilis PetA (formerly YbfM). Loss reduces susceptibility to duramycin, which recognizes outward-facing PE. Complementation restores the phenotype; induction of PE synthesis and fluorescent duramycin measurements support a role in moving newly synthesized PE to the outer leaflet.

This is compelling cellular evidence for PE translocation, but it does not independently establish ATP use, proton coupling, unidirectionality or purified-protein transport. PetA belongs to the bacterial clade closer to eukaryotic scramblases. A common transbilayer lipid transport scaffold is plausible, but PE specificity and scrambling versus directed transport must be measured directly.

### 4.3 PA4029: new 2026 substrate-binding evidence

Sposato et al. (2026, [mBio, doi:10.1128/mbio.02408-25](https://doi.org/10.1128/mbio.02408-25)) identify P. aeruginosa PA4029 as a DedA protein involved in C55-P recycling. Deletion changes susceptibility to cell-envelope perturbation and limits emergence of spontaneous colistin-resistant mutants. Native mass spectrometry shows selective C55-P binding over tested membrane phospholipids; amphomycin disrupts the interaction. A DUF368 protein from another Pseudomonas lineage can substitute functionally.

The combination of selective binding and cellular recycling evidence is stronger than a generic resistance phenotype. However, binding is not a direct translocation measurement. Distinguish binding evidence from transport evidence, and resistance consequences from intrinsic drug efflux. The study supports a physiological C55-P recycling role rather than a general antibiotic transporter annotation.

### 4.4 Other bacterial paralogs and historical interpretations

E. coli has eight DedA paralogs; B. subtilis has six. Historical YqjA/YghB studies report pH, membrane potential, lipid composition, cell division and Tat export phenotypes. These can be downstream of envelope or lipid carrier homeostasis. Do not infer proton pumping, drug efflux, amidase activity or Tat translocase activity directly from such phenotypes.

InterPro [IPR032818 DedA-like](https://www.ebi.ac.uk/interpro/entry/IPR032818/) describes a range of these phenotypes and the UndP literature. Audit the actual InterPro2GO and PAINT mappings, not just the prose entry. A single broad family mapping to a specific lipid substrate or energy mechanism risks systematic error.

## 5. Annotation and ontology implications

### 5.1 Evidence hierarchy

| Gene/protein | Strongest relevant evidence | MF recommendation |
|---|---|---|
| VMP1 | Purified phospholipid scrambling; cellular calcium release and SERCA regulation | Retain GO:0017128; review calcium regulatory roles separately; channel MF unresolved |
| TMEM41B | Purified scrambling and purified single-channel currents | Review both MF activities independently; ER calcium release BP |
| TMEM41A | Homology and cellular phenotypes | Do not assign specific substrate/activity without evidence |
| TMEM64 | SERCA2 interaction and functional regulation | Evaluate transporter regulator MF/BP; intrinsic transport unresolved |
| UptA/selected COG0586 | Genetic and cellular UndP recycling evidence | UndP transporter candidate; coupling unresolved |
| PA4029 | Selective C55-P binding plus cellular recycling evidence | UndP transporter candidate; distinguish binding from translocation |
| PetA | Cellular PE distribution and complementation | PE transbilayer transport; no ATP-dependent MF assertion |
| COG1238 | Phylogeny, sequence and predicted structures | Substrate unknown |

### 5.2 Existing AIGR VMP1 review: concrete changes

The [VMP1 review](../../../genes/human/VMP1/VMP1-ai-review.yaml) includes GO:0017128 and describes scrambling of PC, PE, PS and cholesterol. It also uses phospholipid scramblase activity as the MF for a core function involving positive regulation of SERCA and organelle tethering.

1. Remove cholesterol from the list of directly scrambled substrates unless a direct substrate assay is identified. Retain the supported role in cholesterol distribution/homeostasis.
2. Retain phospholipid scrambling and autophagosome assembly. Qualify the mechanistic model and avoid assigning all downstream phenotypes to scrambling without evidence.
3. Separate SERCA regulation from the scramblase MF. Review whether a suitable transporter regulator MF is justified; retain supported BP GO:1901896 where warranted. Do not assign calcium ATPase activity to VMP1.
4. Add PMID:36971758 and evaluate ER calcium release/homeostasis and naive T-cell survival. Do not infer intrinsic channel activity from calcium release alone.
5. Incorporate the 2025 FZD2 and 2026 liver complementation studies; distinguish receptor trafficking and lipid distribution from direct molecular functions.
6. Reconcile the existing proposed ER phospholipid scrambling BP with current GO coverage and other AIGR proposals.

### 5.3 TMEM41B: priority new review

The [2025 channel paper](https://pubmed.ncbi.nlm.nih.gov/40038246/) must be included along with the 2021 scrambling papers. Candidate terms to check against the current ontology: GO:0017128 phospholipid scramblase activity, calcium-permeable cation channel activity (choose the most precise supported current term; GO:0015085 calcium ion transmembrane transporter activity is a broad fallback), ER membrane localization and ER calcium homeostasis/release. Do not assert a calcium-activated gating term solely from concentration-dependent current amplitude. Do not annotate plasma membrane as a native location based on the engineered retrieval mutant.

### 5.4 Bacterial nomenclature mismatch

[GO:0090555 phosphatidylethanolamine flippase activity](https://amigo.geneontology.org/amigo/term/GO:0090555) specifies ATP hydrolysis and movement from exoplasmic to cytosolic leaflet. PetA evidence supports outward PE distribution and does not establish ATP use. The corresponding ATP-dependent floppase terms also add an unsupported mechanism. The literature uses flippase more broadly than GO. Avoid both lexical overmapping and unqualified scramblase assignment.

Evaluate the current ontology for mechanism-neutral intramembrane lipid carrier terms (GO:0140303 is a candidate parent), substrate-specific PE transbilayer transport and UndP transbilayer transport. If appropriate concepts are missing, propose them without assuming ATP dependence, proton coupling or obligatory directionality. A process for UndP recycling may capture physiological net direction separately from MF. Check definitions and current equivalents before filing term requests; no new GO IDs are invented here.

### 5.5 Propagation and GO-CAM

Separate ancestral transport scaffold from derived substrate specificity and ion conduction. Audit release-specific family membership and PAINT nodes before proposing gain/loss events. Do not use COG assignment alone as proof of a precise activity. A comparative GO-CAM could model donor/recipient scrambling and ATG2 transfer in autophagosome expansion, and separately model UndP recycling in bacterial envelope biogenesis. The models should not imply that all participating proteins belong to one homologous family.

## 6. AIGR coverage and prioritized work

Checked expected paths on main:

| Target | Status |
|---|---|
| VMP1 | Existing review |
| TMEM41B, TMEM41A, TMEM64 | Not found at expected human paths |
| ATG9A, ATG2A | Existing reviews |
| B. subtilis uptA/yngC, petA/ybfM; E. coli dedA, yqjA, yghB; P. aeruginosa PA4029 | Not found at tested organism/gene paths; aliases and strain directories need further checking |

| Priority | Task |
|---|---|
| P0 | Create TMEM41B review, including both transport activities and 2025–2026 evidence |
| P0 | Re-review VMP1, correct direct cholesterol substrate claim and separate calcium regulation |
| P0 | Review bacterial UptA, PetA and PA4029 as distinct substrate exemplars |
| P1 | Review TMEM64 and TMEM41A independently |
| P1 | Audit bacterial DedA mappings and GO lipid flippase definitions; assess candidate substrate-specific terms |
| P1 | Reconcile ATG2/ATG9/VMP1/TMEM41B mechanistic model with existing reviews and modules |
| P2 | Review YqjA/YghB and COG1238 representatives; separate predictions from direct evidence |
| P2 | Reconstruct cross-family phylogeny and map reentrant-loop residues with sequence-version provenance |

## 7. Experimental and computational follow-up

- Purified TMEM41B: assay ion conduction and lipid scrambling in matched membrane compositions; measure ion selectivity and open probability independently of current amplitude. Identify separation-of-function mutants with normal folding, expression and localization.
- Purified VMP1, TMEM41A and TMEM64: test direct ion and lipid transport rather than relying on calcium store or lipid droplet phenotypes.
- VMP1/SERCA: quantify pump and leak independently, including partner dependence and lipid composition.
- Mouse liver and stem-cell rescue: match expression levels, distinguish secretion/trafficking from lipid synthesis, and test channel-selective versus scrambling-selective alleles.
- Bacterial UptA/PetA/PA4029: reconstitute transport with substrate-specific leaflet-accessibility assays, measure direction and coupling under defined gradients, and distinguish binding from transport.
- Evolution: collect sequence-version-pinned representatives across COGs, VMP1/TMEM41/PF06695; align reentrant tips and compare predicted structures. Do not use AlphaFold conformations as evidence of transport activity.
- Public dataset: [GSE285373](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE285373), single-cell RNA-seq from the TMEM41B naive T-cell study. Analyze differential cell-state programs with mouse-level replication and distinguish metabolic activation from immunological activation. The dataset cannot by itself establish channel mechanism.

## 8. Recommended reviews

- [Regulation of ER-derived membrane dynamics by the DedA domain-containing proteins VMP1 and TMEM41B](https://pmc.ncbi.nlm.nih.gov/articles/PMC8811646/) (2022): foundational scramblase and autophagy model.
- [Lipid Transport from Endoplasmic Reticulum to Autophagic Membranes](https://pmc.ncbi.nlm.nih.gov/articles/PMC9620852/) (2022): complementary ATG2/ATG9 mechanisms.
- [VMP1: a multifaceted regulator of cellular homeostasis with implications in disease pathology](https://pmc.ncbi.nlm.nih.gov/articles/PMC11294092/) (2024): calcium homeostasis and broader cell biology.
- [Scrambling stem cell development](https://pmc.ncbi.nlm.nih.gov/articles/PMC12087649/) (2025): FZD2 and lineage specification commentary.
- [Mechanisms of scramblases in regulating hepatic lipoprotein secretion and autophagy](https://pmc.ncbi.nlm.nih.gov/articles/PMC12887103/) (2026): liver physiology, mechanistic uncertainties and lipid droplet interpretation.
- [The SLC-ome of membrane transport](https://doi.org/10.1152/physrev.00001.2024) (2026): TMEM41 family and calcium channel finding; assess primary evidence rather than treating new activity as replacement of older evidence.

## Limitations

Targeted literature review, not a systematic review or a complete live GOA audit. Primary sources and indexed full-text sections were examined, but not every figure, supplementary dataset or original paper was independently reanalyzed. No sequence alignment, new phylogeny, structure determination, GO-CAM or release-pinned PAINT assessment was performed. The YqjA 2026 study is a preprint. Existing coverage checks are path-specific and may miss aliases. This report proposes curation changes; it does not modify individual gene review YAML or claim the proposed annotations have been applied.

The central lesson is that homologous transport scaffolds can diversify by substrate, energy coupling, regulation and physiological deployment. TMEM41B may additionally combine ion conduction and lipid scrambling. These distinctions are essential for accurate molecular-function annotation and should not be collapsed into a generic membrane-homeostasis label.
