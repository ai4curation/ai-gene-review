# Integrin α and β: two gene families, shared domain ancestry

> **Provenance and scope:** ChatGPT research report, 1 January 2027. This is a
> cross-family comparison of integrin alpha (PANTHER:PTHR23220) and integrin beta
> subunit (PANTHER:PTHR10082), focused on whole-chain versus domain-level homology.
> The original report is preserved below. This import does not constitute a new
> review of the families' GO or PAINT annotations.

**A critical reading of the evolutionary and structural evidence**

Research date: 1 January 2027

## Answer and scope

**Integrin α and β constitute two distinct sequence families with different domain architectures, but they share homologous domains. The evidence does not establish that duplication of one ancestral gene generated the two complete subunits.**

Thus, “integrin gene family” is useful as a collective label for the genes encoding an interacting receptor system. It should not imply that all α and β genes are members of one demonstrated full-length paralogous family. Conversely, “the subunits are unrelated” is too absolute. There are recognizable evolutionary relationships between parts of the two proteins.

This report separates three questions that are often compressed into one: whether the complete proteins form a single sequence family; whether particular domains share ancestry; and how those domains became assembled into the present receptors. The evidence is strongest for the first two classifications. The earliest assembly history remains unresolved.

| Question | Assessment | Basis |
|---|---|---|
| Do α subunits form a recognizable family, and β subunits another? | Yes. | Family-specific sequence conservation, architectures and phylogenies. [1,2,6,8,11] |
| Are α and β established whole-chain paralogues? | No such relationship is established in the papers examined. | No demonstrated ancestral duplication connecting the complete architectures. |
| Are the αI and βI domains homologous? | Yes, at the vWA-domain level. | Sequence and structural relationships within the von Willebrand factor A domain superfamily. [3,4] |
| Is that the only shared module? | No. | Structural classifications also group α leg domains and the β hybrid domain together. [13,14] |

The conclusions below are a literature synthesis and an inspection of structural classifications, not a new sequence-search or phylogenetic analysis. “Not established” means that the reviewed evidence does not resolve the claim; it is not proof that every possible remote evolutionary relationship is absent.

<!-- pagebreak -->

## 1. What is being compared?

Homology is a relationship of common ancestry. Sequence identity and structural resemblance are observations used to infer it. For a multidomain protein, the unit of comparison matters: two chains can contain homologous domains without sharing the same ancestry across their entire lengths.

The architectural contrast is clear in the structural work. The first αVβ3 ectodomain structure showed an α-chain propeller followed by three β-sandwich domains, alongside a very different β-chain scaffold. Its head interface joins the α propeller to the β A/I domain. It is not an interface between two copies of the same overall fold. [3] The table describes canonical metazoan receptors.

| Component | α subunit | β subunit |
|---|---|---|
| Head scaffold | Seven-bladed β-propeller | βI domain in the hybrid/PSI scaffold |
| A/I domain | Optional αI insertion in the propeller | βI insertion in the hybrid domain |
| Ig-like domains | Thigh, calf-1 and calf-2 | Hybrid |
| Lower extracellular region | Calf domains | Four I-EGF domains and β-tail domain |
| Membrane connection | Transmembrane helix and cytoplasmic region | Transmembrane helix and cytoplasmic region |

The table is a domain inventory, not a linear sequence map. In particular, the β chain has **PSI[hybrid[βI]]** nesting: parts of one structural domain occur on both sides of an inserted domain in the amino-acid sequence. The 2004 PSI structure established the outer insertion by resolving a disulfide linking residues separated by the hybrid domain. [5] The 2009 structure resolved previously missing I-EGF regions and helped complete the ectodomain architecture. [7]

This matters for evolutionary analysis. A global alignment that treats α propeller residues and β I-EGF residues as corresponding positions would not become biologically meaningful merely because software can produce it. The homologous regions must first be identified.

Three names are particularly easy to misread:

- **β-propeller** describes a fold made of β sheets; this propeller belongs to the **α** subunit.
- **αI/αA and βI/βA** are alternative names for the respective I/A domains. “I” denotes an inserted domain.
- **β-tail domain** is extracellular; it is distinct from the β cytoplasmic tail.

<!-- pagebreak -->

## 2. The two cross-chain domain relationships

### A. The vWA relationship: αI and βI

Whittaker and Hynes’ domain-wide analysis is particularly useful because it changes the comparison from “α versus β proteins” to “vWA domains wherever they occur.” These domains occur in many protein architectures, including intracellular proteins, extracellular matrix proteins and integrin subunits. Their shared ancestry does not make all their host proteins members of one full-length gene family. [4]

All human β subunits contain βI, whereas only nine human α subunits contain αI. The latter are α1, α2, α10, α11, αL, αM, αX, αD and αE. [10] Consequently, an αI–βI relationship cannot by itself explain the origin of the α family: α chains without αI are already recognizably integrin α proteins.

The α and β I domains have related structures, including the metal-ion-dependent adhesion site, MIDAS. [3,4] That is evidence of domain ancestry, not merely a coincidence of ligand-binding function. However, common membership in the vWA superfamily does not specify which vWA-bearing ancestral protein donated an insertion, or whether one integrin chain directly donated it to the other.

### B. The Ig-like relationship: α leg and β hybrid domains

There is a second relationship that a simple “α and β have no homology” answer misses. **SCOPe 2.08 places the β hybrid domain and the α thigh, calf-1 and calf-2 domains in the same integrin-domain family, b.1.15.1**, within superfamily 69179. The assignments below were checked in the downloadable classification itself. [13]

| Structural domain in αVβ3 | SCOPe identifier | PDB 1JV2 residues | SCOPe family |
|---|---|---|---|
| αV thigh | d1jv2a1 | A:439–598 | b.1.15.1 |
| αV calf-1 | d1jv2a2 | A:599–737 | b.1.15.1 |
| αV calf-2 | d1jv2a3 | A:738–956 | b.1.15.1 |
| β3 hybrid | d1jv2b1 | B:55–106, 355–434 | b.1.15.1 |

CATH independently places β hybrid and α calf-1 in homologous superfamily **2.60.40.1510**, while separating the other α leg domains at that level. The classification systems differ in granularity. [14]

This is stronger evidence than simply observing a generic Ig-like fold. Nevertheless, a structural-family assignment does not reconstruct the relevant ancestral fusion or duplication events. A shared module could have been inherited from a common multidomain precursor or recruited into different precursor proteins. The classifications do not decide between those histories. They support partial common ancestry; they do not establish that the entire α and β architectures arose through one duplication.

<!-- pagebreak -->

## 3. What the evolutionary papers actually test

### Hughes 1992 and 2001: diversification and coevolution

Hughes’ 1992 paper is unusually direct about treating α and β as separate families. It constructs separate trees and asks whether the histories of interacting subunits are coordinated. A simple model in which corresponding α and β duplications generated matching pairs was not generally supported. The study concerns coevolution between families, not demonstration of a shared α–β ancestor. Its limited taxon sampling and early methods also make it inappropriate as a definitive test of arbitrarily remote homology. [1]

The 2001 follow-up likewise analyzes the α and β protein families separately. Only its abstract was accessible for this report, so it is supporting context rather than a basis for detailed methodological conclusions. [2] Huhtala and colleagues’ 2005 study explicitly distinguishes the two families and analyzes full α chains, full β chains and αI domains separately; its accessible introduction was read, but not the complete paper. [6]

**Interpretation:** coevolution does not imply homology. Binding partners can impose reciprocal selective constraints without descending from the same ancestral gene. Likewise, separate family trees are appropriate analyses, but their existence alone is not a statistical rejection of a much deeper shared precursor.

### Sebé-Pedrós 2010: the families predate animals

This comparative study identified α and β genes in unicellular relatives of animals, including Capsaspora and Amastigomonas. It used sequence searches, domain organization and diagnostic motifs, with separate α and β analyses. Its Figure 1 is useful for seeing that the two families remain distinguishable outside animals. A proposed Monosiga α candidate was rejected despite having FG-GAP repeats: a shared repeat was insufficient to establish membership in the complete family. [8]

The important distinction is between finding two ancient families and identifying their common ancestor. The study addresses the former. It also initially inferred much of the ancestral machinery’s function from conservation rather than directly testing every proposed interaction.

### Kang 2021: a deeper and more diverse history

Kang and colleagues surveyed 113 amoebozoan datasets, detecting α homologues in 23 and β homologues in 19. Their separate α and β trees used 160 and 295 aligned sites, respectively. The analysis supports an origin of the machinery before the last common ancestor of Amorphea, rather than an animal-specific invention. Novel domain combinations further show that the canonical animal architecture is not the only form these families have taken. [11]

The paper does not infer a duplication connecting complete α and β chains. Its distributional reconstruction also depends on sequence detection and taxon sampling; absence from a transcriptome is not secure evidence of gene loss. More ancient occurrence of both families does not, by itself, reveal which was assembled first or how their interaction originated.

<!-- pagebreak -->

## 4. Where did the αI domain come from?

### The older evidence: a later insertion into an existing α lineage

Chouhan and colleagues’ 2014 study found that recognizable vertebrate-type αI lineages extend into early chordates. It combines comparative sequence analysis with experiments on lamprey collagen-binding I domains, including recognition of a collagen-derived GFOGER motif. This supports an early functional history for αI-containing receptors rather than a recent innovation restricted to mammals. [10]

The logical point is that the history of an inserted domain need not be identical to the history of the rest of its host protein. A tree of αI domains addresses the diversification of that insertion. It cannot automatically stand in for a tree of complete α subunits, much less complete α and β subunits together.

### Hollis 2025: a specific donor hypothesis and a mechanistic explanation

Hollis and colleagues compare αI-containing αEβ7 with αI-lacking α4β7. Their structures show an internal αI ligand engaging βI. Sequence-profile and phylogenetic analyses favor a collagen-related vWA donor; the authors infer that the insertion-site loop contributed the internal-ligand mechanism. [12]

Important qualifications: the broad domain tree has no explicit rooting described, βI inclusion is not documented, and this was not presented as a direct test against βI donation. The relevant donor branch has reported support 80.4/85; the proposed closest I-less α relatives have weaker support, 49/62. Support pairs are reproduced as labeled in the supplement: ultrafast bootstrap/SH-aLRT. The reconstructed ancestral domain oligomerized, but ancestral collagen binding and insertion into an ancestral complete receptor were not directly tested. This is a supported evolutionary hypothesis, not an experimentally established historical sequence. [12]

### Why the distinction is consequential

There are two different propositions:

1. αI and βI share ancestry as vWA domains.
2. The αI insertion was copied from the βI domain of an ancestral integrin partner.

The first is established; it does not entail the second. A domain can enter a receptor from another protein family while remaining homologous to a domain already present in that receptor’s partner. Receptor evolution is therefore better represented as a combination of family diversification and domain acquisition than as a single tree covering every residue of every subunit.

The bacterial propeller work offers a parallel caution. Chouhan and colleagues identified predicted integrin-type propeller domains in bacterial proteins, but those proteins lack the complete architecture of animal integrin α receptors. A domain homologue is not automatically a homologue of the entire receptor system, and does not by itself establish transfer direction or receptor function. [9]

<!-- pagebreak -->

## 5. What can—and cannot—be reconstructed

Recognizable α and β families existed early in eukaryotic evolution. They diversified, some α proteins later acquired αI, and domain shuffling contributed to further architectural changes. [8,10,11] The original construction of the two subunit architectures remains unresolved.

Three deeper models remain logically distinguishable:

| Model | What would be needed to support it |
|---|---|
| A shared precursor duplicated and diverged into α and β. | Homologous regions and architectural correspondences that reconstruct the precursor and subsequent changes. |
| Distinct precursors recruited shared modules. | Domain trees and fusion histories linking modules to different donors. |
| Both duplication and repeated recruitment contributed. | Reconciled domain and gene histories, retaining uncertainty about ancient events. |

These are alternative models, not equally supported published conclusions. Shared Ig-like modules make a shared precursor plausible but do not distinguish it from recruitment. The later αI insertion does not resolve the initial α–β split.

A persuasive analysis would identify domain boundaries, use family-specific profiles and structural comparisons, and align only homologous regions. It should sample diverse unicellular eukaryotes, account for loss and incomplete transcripts, and test alternative placements and roots. A global α+β alignment alone would be inadequate. This is a proposed evidential standard, not analysis performed here.

## 6. Consequences for annotation and knowledge representation

For a gene-family catalogue, retain **integrin α** and **integrin β** as separate sequence-family entries. A broader “integrin subunit” grouping remains useful if its membership criterion is explicitly functional or compositional.

For a receptor ontology, the integrin complex is a distinct entity assembled from α and β products. “Part of the same complex” and “homologous to” are different relations. For domain annotations, αI/βI membership in the vWA superfamily and the Ig-like integrin-domain relationships should be recorded separately from whole-protein family membership.

Functional transfer also needs the correct unit. A conserved MIDAS-containing domain can support a domain-level mechanistic hypothesis. It does not alone establish the ligand specificity, interaction partner, tissue role or biological process of a newly identified full protein. Conversely, finding a familiar α- or β-family sequence is stronger evidence for subunit identity than finding a short motif in isolation.

**Recommended wording:** “Integrins are heterodimeric receptors assembled from two distinct subunit gene families. Their α and β chains have different overall architectures but share homologous domains; a single ancestral duplication producing the two complete chains has not been established.”

<!-- pagebreak -->

## References and reading audit

“Full text” below means the main article was read; it does not imply that every supplementary file or raw dataset was examined. The report prioritizes original structural and comparative analyses, with the domain-wide synthesis in [4] and curated structural classifications providing complementary evidence. Access limitations are explicit.

**[1] Hughes AL (1992).** Coevolution of the vertebrate integrin alpha- and beta-chain genes. *Molecular Biology and Evolution* 9:216–234. [DOI: 10.1093/oxfordjournals.molbev.a040715](https://doi.org/10.1093/oxfordjournals.molbev.a040715). **Read:** full article PDF; separate alignments/trees, coevolution analysis and discussion.

**[2] Hughes AL (2001).** Evolution of the Integrin α and β Protein Families. *Journal of Molecular Evolution* 52:63–72. [DOI: 10.1007/s002390010134](https://doi.org/10.1007/s002390010134). **Read:** abstract only; full text unavailable.

**[3] Xiong JP et al. (2001).** Crystal Structure of the Extracellular Segment of Integrin αVβ3. *Science* 294:339–345. [DOI: 10.1126/science.1064535](https://doi.org/10.1126/science.1064535). **Read:** complete author-manuscript text, captions and crystallographic table; supplements not examined. PDB: [1JV2](https://www.rcsb.org/structure/1JV2). Used for architecture, not its early activation-model speculation.

**[4] Whittaker CA, Hynes RO (2002).** Distribution and Evolution of von Willebrand/Integrin A Domains: Widely Dispersed Domains with Roles in Cell Adhesion and Elsewhere. *Molecular Biology of the Cell* 13:3369–3387. [DOI: 10.1091/mbc.E02-05-0259](https://doi.org/10.1091/mbc.E02-05-0259). **Read:** abstract and selected indexed article text; complete article unavailable through the retrieval routes used.

**[5] Xiong JP et al. (2004).** A Novel Adaptation of the Integrin PSI Domain Revealed from Its Crystal Structure. *Journal of Biological Chemistry* 279:40252–40254. [DOI: 10.1074/jbc.C400362200](https://doi.org/10.1074/jbc.C400362200). **Read:** complete article text and captions; PSI connectivity and nested insertions. PDB: [1U8C](https://www.rcsb.org/structure/1U8C).

**[6] Huhtala M et al. (2005).** Integrin evolution: insights from ascidian and teleost fish genomes. *Matrix Biology* 24:83–95. [DOI: 10.1016/j.matbio.2005.01.003](https://doi.org/10.1016/j.matbio.2005.01.003). **Read:** publisher introduction and abstract; full text unavailable. No detailed result depends solely on this source.

**[7] Xiong JP et al. (2009).** Crystal structure of the complete integrin αVβ3 ectodomain plus an α/β transmembrane fragment. *Journal of Cell Biology* 186:589–600. [DOI: 10.1083/jcb.200905085](https://doi.org/10.1083/jcb.200905085). **Read:** introduction, results, discussion and their captions; not complete methods or supplements. PDB: [3IJE](https://www.rcsb.org/structure/3IJE).

**[8] Sebé-Pedrós A et al. (2010).** Ancient origin of the integrin-mediated adhesion and signaling machinery. *PNAS* 107:10142–10147. [DOI: 10.1073/pnas.1002257107](https://doi.org/10.1073/pnas.1002257107). **Read:** full author-posted article, including methods and Figure 1; supplementary trees described in the article, not separately inspected.

<!-- pagebreak -->

## References and reading audit, continued

**[9] Chouhan BS et al. (2011).** Conservation of the Human Integrin-Type Beta-Propeller Domain in Bacteria. *PLoS ONE* 6:e25069. [DOI: 10.1371/journal.pone.0025069](https://doi.org/10.1371/journal.pone.0025069). **Read:** full main text, methods and captions; supplementary alignments not separately inspected. Predicted bacterial folds were not experimental structures in this study.

**[10] Chouhan BS et al. (2014).** Early Chordate Origin of the Vertebrate Integrin αI Domains. *PLoS ONE* 9:e112064. [DOI: 10.1371/journal.pone.0112064](https://doi.org/10.1371/journal.pone.0112064). **Read:** full main text, methods, tables and captions; Word supplement downloaded but only partly extractable and not completely read.

**[11] Kang S et al. (2021).** The integrin-mediated adhesive complex in the ancestor of animals, fungi, and amoebae. *Current Biology* 31:3073–3085.e3. [DOI: 10.1016/j.cub.2021.04.076](https://doi.org/10.1016/j.cub.2021.04.076). **Read:** full author-posted paper and methods, Figures 2–6 and relevant supplementary captions. Figures 2 and 4 are separate α and β phylogenies.

**[12] Hollis JA et al. (2025).** Molecular exaptation by the integrin αI domain. *Science Advances* 11:eadx9567. [DOI: 10.1126/sciadv.adx9567](https://doi.org/10.1126/sciadv.adx9567). **Read:** full main text/methods; Figure 4, supplementary S9/S11 and sequence data S3–S5 inspected. No reanalysis of raw simulations or trees.

**[13] SCOPe 2.08 structural classification.** Family **b.1.15.1**, superfamily **69179**, “Integrin domains.” The 1JV2 records were checked in the [downloadable classification](https://scop.berkeley.edu/downloads/parse/dir.cla.scope.2.08-stable.txt). Corresponding annotations are exposed for [PDB 1L5G at RCSB](https://www.rcsb.org/annotations/1L5G). Database inspection date: 1 January 2027.

**[14] CATH structural classification.** Superfamily **2.60.40.1510**, including α calf-1 and β hybrid domains. [CATH classification](https://www.cathdb.info/version/v4_4_0/superfamily/2.60.40.1510/classification); corroborating domain assignments at [RCSB 1L5G](https://www.rcsb.org/annotations/1L5G). Database inspection date: 1 January 2027. Used for domain classification, not a resolved duplication chronology.

## Limits of this report

This was a focused investigation of α–β homology, not a systematic review of every integrin paper. Some classic evolutionary papers were inaccessible beyond introductory material. The central conclusion is supported by accessible structural work, comparative studies and independently checked domain classifications. No new ancestral reconstruction, structural alignment, sequence search or statistical test of competing origin models was performed.

The unresolved question is therefore narrower than “are integrins homologous?”: **what sequence of duplication, fusion, insertion and loss assembled the earliest α and β architectures from their partly shared domain repertoire?** The existing evidence warrants the domain relationships and the two-family classification; it does not yet warrant a single definitive reconstruction of that initial assembly.
