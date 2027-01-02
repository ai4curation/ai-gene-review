---
provider: chatgpt
scope: NCAM subset of PTHR12231
added_to_repo: '2027-01-01'
---

> This report covers only the NCAM subset of PTHR12231, not the whole family. It came from ChatGPT deep research.

# The NCAM gene family

[PTHR12231 family metadata](PTHR12231-metadata.yaml) · [PAINT annotations](PTHR12231-paint.tsv)

This literature synthesis covers the NCAM branch of the broader PANTHER family PTHR12231. Page references refer to the numbered sections: page 1 is section 01, and so on.

## 01 / Evolution, structure and functional divergence

**The mammalian pair is a useful starting point, but a poor template for counting NCAM genes across animals.** Human NCAM1 and NCAM2 share an extracellular scaffold and can each be attached to the membrane in two fundamentally different ways. Their best-established biochemical difference lies in how a glycosyltransferase recognizes that scaffold. In zebrafish, even two closely related proteins that both accept the same glycan have different functions in particular cells and developmental windows.

| Human locus | Common names and major forms | What distinguishes the experimental literature |
|---|---|---|
| [NCAM1, HGNC:7656](https://www.ncbi.nlm.nih.gov/gene/4684) · 11q23 | N-CAM, CD56. NCAM120 is GPI-linked. NCAM140 and NCAM180 span the membrane. | Dominant neural polysialic acid carrier, migration and tract formation, signaling in neurite growth. Also expressed outside neural tissue, including on natural killer cells. |
| [NCAM2, HGNC:7657](https://www.ncbi.nlm.nih.gov/gene/4685) · 21q21.1 | OCAM, RNCAM, NCAM21. NCAM2.1 spans the membrane and NCAM2.2 is GPI-linked in the experimental convention. | Olfactory circuit organization, dendrite maintenance and synaptic adhesion. The corresponding Ig5 glycans normally lack the long polysialic acid chains found on NCAM1. |

### Three findings that change how to interpret a gene record

**1 · An alias can point to a different gene.** The original zebrafish cloning literature described three molecules. Current databases contain five NCAM-named loci. In particular, an old *ncam3* annotation can refer to *ncam1b*. A modern *ncam3* record can denote an entirely different locus. See pages 2–3.

**2 · A biochemical phenotype can depend on an adjacent domain.** The principal glycan attachment sites are conserved between the mammalian paralogs. Local amino acids, the orientation of two domains and enzyme recognition jointly determine whether a polymer is added. Pages 4–6 distinguish structural contacts from functional tests.

**3 · The answer depends on what is measured.** A secreted fly protein can rescue viability. Normal initial synapse formation can coexist with subsequent synapse loss. In fish, compensation during development can disappear during regeneration. Pages 7–9 compare those experiments and their implications for annotation.

### Scope and reading guide

This is a critical literature synthesis with linked primary studies, sequence records and PDB entries. It uses published phylogenies and experimental structures. No new gene tree, ancestral reconstruction or sequence alignment was computed. Evidence includes accessible full texts, figures and methods, supplemented by indexed abstracts and database records. References are linked at the relevant claims. The [family review](https://pmc.ncbi.nlm.nih.gov/articles/PMC8471948/) provides background on nomenclature and splice forms. The mass-based names describe major protein classes, not an exhaustive transcript inventory.

## 02 / What duplicated, and when?

**A duplication separates paralogs. A speciation separates orthologs.** The same gene can therefore have two orthologs in another species. The key question is which event is the most recent common ancestor of the particular sequences being compared.

### The sampled gene tree

[Langhauser et al. (2012), Fig. 1 and methods](https://znbio.zoo.kit.edu/downloads/Langhauser2012.pdf) compared NCAM proteins from zebrafish, medaka, stickleback and two pufferfishes with frog, chicken, mouse and human sequences. They checked sequence identities by reciprocal searches, aligned proteins with ClustalW and compared neighbor joining, minimum evolution and maximum parsimony with 1,000 bootstrap replicates. The published tree is unrooted. The event labels below come from reconciling its sampled groups with the species tree.

| Event in relative order | Descendants represented in that study | What the topology implies |
|---|---|---|
| D1 · ancient duplication | NCAM1 and NCAM2 clades, each with fish and tetrapod representatives | Both copies already existed by the last common ancestor of the sampled ray-finned fishes and tetrapods. |
| S1 · split of the ray-finned and lobe-finned lineages | Each clade contains a ray-finned branch and a branch represented by tetrapods | Human NCAM1 and chicken NCAM1 are orthologs. Human NCAM1 and chicken NCAM2 are paralogs despite coming from different species. |
| D2 · duplication on the teleost side within NCAM1 | Two groups, each containing multiple teleost species | Zebrafish *ncam1a* and *ncam1b* are paralogs and both are co-orthologs of human NCAM1. |
| S2 · subsequent teleost speciations | Separate zebrafish, medaka, stickleback and pufferfish descendants in each group | Zebrafish *ncam1a* and medaka *ncam1a* are orthologs. Zebrafish *ncam1a* and medaka *ncam1b* are out-paralogs relative to that split. |

### How strongly can we date the events?

The two fish NCAM1 groups are consistent with retention following the teleost genome duplication. The study reports strong support for the fish NCAM1 grouping (99/99/97 across the three methods), but some internal relationships vary. Its synteny discussion is qualitative and the underlying comparison is not shown. The tree alone cannot identify a specific whole-genome duplication as the cause of D1, or establish that one fish copy retained the ancestral function.

The [wiring receptor review](https://pmc.ncbi.nlm.nih.gov/articles/PMC10084454/) favors an early vertebrate origin for the mammalian pair. Dating D1 more narrowly requires broader sampling around the vertebrate stem. The 2012 figure includes only one NCAM2 per sampled teleost. It cannot date the split between the two currently recognized zebrafish NCAM2 genes. Additional loci are considered separately on page 3.

```text
D1
├── S1
│   ├── D2
│   │   ├── Teleost ncam1a
│   │   └── Teleost ncam1b
│   └── Tetrapod NCAM1
└── S1
    ├── Teleost NCAM2 sampled in 2012
    └── Tetrapod NCAM2

D = Duplication, S = Speciation. Schematic only. Lengths arbitrary.
```

## 03 / Zebrafish nomenclature and missing branches

[Mizuno et al. (2001)](https://pubmed.ncbi.nlm.nih.gov/11461158/) cloned **zNCAM, zPCAM and zOCAM**. The first two shared 66% amino acid identity. The early paper found two kinds of variable exon insertion in zPCAM, segmental zPCAM expression in neuromeres, and early zOCAM expression in selected forebrain neuron clusters. These names describe the sample available then.

### Crosswalk for literature and data integration

| Current zebrafish gene | Stable record and historical handle | Evidence and interpretation |
|---|---|---|
| *ncam1a* | [ZDB-GENE-990415-31](https://zfin.org/ZDB-GENE-990415-31) · zNCAM · [HM467818](https://www.ncbi.nlm.nih.gov/nuccore/HM467818) | NCAM1 branch. One of two experimentally established major neural polySia carriers. |
| *ncam1b* | [ZDB-GENE-010822-2](https://zfin.org/ZDB-GENE-010822-2) · zPCAM · [HM467819](https://www.ncbi.nlm.nih.gov/nuccore/HM467819) | NCAM1 branch. ZFIN lists *ncam3* among its previous names. The two HM accessions identify the 140-kDa classes in the 2012 work. |
| *ncam2a* | [Gene 767777](https://www.ncbi.nlm.nih.gov/gene/767777) · ZDB-GENE-060929-856 | Annotated ortholog of human NCAM2. The classic zOCAM experiments cannot be assigned to it just because its suffix is “a”. |
| *ncam2b* | [Gene 114441](https://www.ncbi.nlm.nih.gov/gene/114441) · ZDB-GENE-010822-1 · zOCAM | The record retains the old *ncam2* and zOCAM names and links AY029403. This is the direct bridge to the older cloned molecule. |
| *ncam3* | [ZDB-GENE-131127-340](https://zfin.org/ZDB-GENE-131127-340) · formerly *si:dkey-77d17.6* | Separate chromosome 16 locus. Neural rod expression is recorded. The adhesion annotation is predictive. Do not transfer zPCAM experiments here. |

### Is there a third ancestral vertebrate lineage?

The [spotted gar record for *ncam3*](https://www.ncbi.nlm.nih.gov/gene/102687927) makes this worth investigating. Gar diverged before the teleost genome duplication, so **if** these gar and zebrafish genes are orthologs, the lineage must predate that event. Matching gene symbols alone cannot establish orthology, assign the locus to a particular ancient duplication or demonstrate its loss in mammals.

A discriminating analysis would include gar, bowfin, several teleosts, a cartilaginous fish, coelacanth, amphibians and amniotes. Reconcile full-length and domain-specific trees with conserved flanking genes. One gar locus matching two duplicated teleost neighborhoods would support retention after genome duplication. A tandem arrangement or a different domain tree would prompt a different interpretation. Until then, retain *ncam3* as a separate candidate and keep its functional evidence distinct.

## 04 / How NCAM molecules bridge cells

The extracellular chain runs from five immunoglobulin-like domains (Ig1–Ig5) to two fibronectin type III repeats (FN1, FN2) near the membrane. Here **FN1** means the first repeat of an NCAM protein. The distal domains engage other molecules. The membrane-proximal region constrains the angle, spacing and accessibility of the interaction.

| Crystal structure | Fragment and species | Resolution | Interpretation |
|---|---|---|---|
| [1QZ1](https://www.rcsb.org/structure/1QZ1) | Rat NCAM1 Ig1–3 | 2.00 Å | Crystal contacts underlying the double-zipper proposal |
| [3MTR](https://www.rcsb.org/structure/3MTR) | Human NCAM1 Ig5–FN1 | 1.80 Å | Relative positions of glycan acceptors and recognition surface |
| [2XY2](https://www.rcsb.org/structure/2XY2) | Human NCAM2 Ig1–2 | 1.82 Å | Distal dimer interface |
| [2WIM](https://www.rcsb.org/structure/2WIM) | Human NCAM2 Ig1–3 | 3.00 Å | Extension of the distal segment across Ig3 |
| [2JLL](https://www.rcsb.org/structure/2JLL) | Human NCAM2 Ig4–FN2 | 2.30 Å | Membrane-proximal bends and comparative Ig5–FN1 geometry |

### NCAM1 has more than one experimentally accessible binding mode

In the [rat Ig1–3 model](https://pubmed.ncbi.nlm.nih.gov/14527396/), Ig1 and Ig2 pair molecules on the same membrane (*cis*). Ig3 engages Ig1 and Ig2 on the facing membrane (*trans*). A crystal lattice supplies plausible contacts, while assignment to a particular membrane requires additional evidence.

[Johnson et al. (2004), Figs. 3–6](https://pmc.ncbi.nlm.nih.gov/articles/PMC406449/) measured forces between surface-tethered chicken NCAM120-derived ectodomains. Adhesion failed at **31 and 39 nm** for the full ectodomain and at **18 and 29 nm** for Ig1–5. Removing Ig3 left one interaction near 37 nm. Removing Ig1–2 retained the 31 nm interaction. This supports an Ig3-dependent inner contact and an alternative, longer-range Ig1–2 trans contact. These separations describe the experimental surfaces, not invariant synaptic distances.

[Atkins et al. (2001)](https://pubmed.ncbi.nlm.nih.gov/11469865/) found that **F19S** in Ig1 disrupted Ig1–Ig2 association in solution yet preserved adhesion of cells expressing full-length N-CAM. Isolated chicken Ig3 showed no detectable self-association in solution. Multiple contacts, surface confinement and avidity can explain why loss of an isolated interaction has a smaller effect in cells.

### NCAM2 illustrates the importance of construct length

[Isolated Ig1](https://pubmed.ncbi.nlm.nih.gov/18706912/) exchanged two N-terminal β-strands in a crystal and dimerized in solution. [Longer fragments](https://pubmed.ncbi.nlm.nih.gov/21300289/) supported stable Ig1–2 dimers, an almost linear Ig1–5 segment and bends at Ig5–FN1 and FN1–FN2. An assembled model can span roughly 20 nm with the distal segment almost parallel to the membrane. This is an inferred assembly of fragments. Whether strand exchange is obligatory in native junctions remains open.

## 05 / Why NCAM1 accepts polysialic acid

ST8SIA2 and ST8SIA4 extend α2,8-linked sialic acid polymers on selected glycans. On mammalian NCAM1, a large hydrated polymer can limit close membrane apposition and alter the behavior of neighboring receptors. Developmental changes in glycosylation can therefore change cell interactions even if the amount of protein remains constant. See the [biochemical review](https://doi.org/10.1177/1759091416679074).

### Residue map for the Ig5–FN1 tandem

The experiments below use **human NCAM140 and mouse OCAM** unless indicated. Numbers follow the [2013 substrate comparison, Figs. 4–7](https://pmc.ncbi.nlm.nih.gov/articles/PMC3591636/). N denotes asparagine. An N-linked glycan attached at a residue is the polymer acceptor. The enzyme does not polymerize directly on the amino acid.

| Feature | Human NCAM1 | Mouse NCAM2 / OCAM | Evidence |
|---|---|---|---|
| Principal Ig5 sites | N449, N478 | N445, N474 | Equivalent sites exist in both. Only NCAM1 is normally a major polySia acceptor. |
| Nearby Ig5 residues | S448, N476 | K444, R472 | Substituting the OCAM residues strongly reduced human NCAM1 modification. N476 and N478 have different roles. |
| Core FN1 patch | D520, E521, E523 within DEPE | N517, K518, E520 within NKPE | Reconstituting the acidic patch improves modification of a chimera already carrying NCAM1 Ig5. |
| Additional determinants | D506, PYS 510–512, QVQ 516–518 | Distinct local context | Loop and patch experiments distinguish effects on recognition, conformation and positioning. |

**Numbering crosswalk.** [The enzyme study, footnote 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC2708847/) explicitly maps D497/D511/E512/E514 to **D506/D520/E521/E523**. The latter convention includes the 19-residue signal peptide and excludes the 10-residue VASE splice insert. The net change is +9 downstream of both features. It is unsafe to apply that shift elsewhere without checking the isoform. Human OCAM in 2JLL has Asp at the position labeled Glu520 in the mouse comparison.

### What the structure rules out

In [3MTR](https://www.rcsb.org/structure/3MTR), the two principal acceptor positions face away from the FN1 patch. A simple model in which all determinants form a flat adjacent surface is inadequate. Glycan flexibility, interdomain orientation and enzyme engagement can bridge the separation. N423 provides a useful control. It is glycosylated but usually does not carry the polymer, possibly because its glycan undergoes insufficient terminal processing.

The [interface study, Figs. 3–7](https://pmc.ncbi.nlm.nih.gov/articles/PMC3039361/) implicated PSSP, GGVPI and NGKG near the domain junction. Substitutions compromised Ig5 N-glycan modification, but replacing GGVPI or NGKG spared O-glycan modification in an Ig5-deleted substrate. This favors a role in positioning Ig5 relative to FN1.

## 06 / From residue effects to mechanisms

### Enzyme binding and glycan extension can be separated

The [2013 study, Figs. 4–6](https://pmc.ncbi.nlm.nih.gov/articles/PMC3591636/) compared recombinant proteins expressed with ST8SIA4 in COS-1 cells. Mutants reached the cell surface and retained the relevant N-glycans. PolySia immunoreactivity and enzyme co-precipitation were measured separately. Values are relative to the corresponding wild-type human NCAM1 assay.

| Human NCAM140 substitution | PolySia signal | Enzyme association | Interpretation |
|---|---|---|---|
| S448K | 15% | 52–55% for the single mutants | Partial association persists despite reduced product. |
| N476R | 3.4% | 52–55% for the single mutants | A residue near the second acceptor has a disproportionate effect. |
| S448K plus N476R | 3.6% | 26% | The effect on product is already close to the assay floor with N476R alone. |

These are relative assay signals. They do not measure site occupancy, polymer length, equilibrium affinity or catalytic rate directly. The reciprocal OCAM substitutions only partially restored modification even when an extra glycosylation site was removed. Transplanting the entire human Ig5 domain was much more effective. In that chimera, adding N517D/K518E to OCAM FN1 increased the signal **by 66% relative to the chimera**. Two permissive residues alone cannot explain the paralog difference.

### Two distinct proteolysis results

| Experimental context | Position and observation | Supported conclusion |
|---|---|---|
| Mouse NCAM1-180 and NCAM2-TM, [BACE1 study, 2021](https://doi.org/10.1016/j.jbc.2021.100372) | NCAM1 E669–Y670 ↓ E671–V672. NCAM2 G661–Y662 ↓ E663–V664. | Mass spectrometry and mutagenesis map the scissile bonds in FN2. The arrow marks the bond. |
| Human NCAM2, [Leshchyns’ka et al., 2015, Figs. 2 and 10](https://doi.org/10.1038/ncomms9836) | D693A reduced cleavage of a membrane-proximal peptide. Full-length D693A protected cultured neurons against Aβ-associated loss of GluR1-containing contacts. | D693 is a functional determinant of this cleavage-sensitive phenotype. These assays do not identify BACE1 as its protease. |

Regional evidence reinforces that distinction. Both BACE1 products were detected in mouse olfactory bulb at postnatal day 10, four months and twelve months. The authors found no BACE1-dependent NCAM2 processing in hippocampus at those ages. In contrast, the human Alzheimer study found altered hippocampal NCAM2 distribution and increased extracellular fragments. Tissue, disease state and assay all differ.

**Curation consequence.** Record the protein accession or construct, the source organism, the assay and the measured effect. A residue required for a cleavage phenotype and an experimentally mapped peptide bond support different assertions.

## 07 / What invertebrate experiments establish

### Drosophila melanogaster · Fasciclin 2

The [classical neuromuscular junction study](https://www.sciencedirect.com/science/article/pii/S089662730080197X) separated the establishment of contacts from their persistence. Motor neurons formed boutons on muscles 6 and 7 in *Fas2* null animals. Boutons subsequently retracted. Expressing Fas2 on both sides of the junction rescued the stabilization defect under the tested conditions. Expression confined to one side was insufficient. This is strong evidence for a role after the first contact has formed.

[Neuert et al. (2020)](https://pubmed.ncbi.nlm.nih.gov/31862845/) examined seven major forms, two GPI-linked and five transmembrane. Animals restricted to individual isoforms could survive. Remarkably, glia supplying secreted Fas2 could rescue viability. The endpoints matter. Secreted protein can supply a life-sustaining function even if a specialized junction still depends on its local presentation. A viability assay alone cannot demonstrate that every cytoplasmic-tail interaction is dispensable.

### Aplysia · apCAM

In [sensory neurons during long-term facilitation](https://www.sciencedirect.com/science/article/pii/S0896627300803311), serotonin exposure promoted internalization of transmembrane apCAM, while GPI-linked apCAM remained at the surface. Disrupting MAP kinase consensus sites in the transmembrane construct blocked that response. This is direct evidence that the mode of anchoring and the cytoplasmic segment let a neuron regulate one surface pool selectively. It does not establish conservation of those specific phosphorylation sites in mammals.

### Caenorhabditis elegans · ncam-1

An [olfactory conditioning study](https://doi.org/10.1038/s41398-020-00899-y) found impaired long-term associative memory in loss-of-function animals despite intact acquisition, sensory performance and short-term memory. Both worm *ncam-1* and human NCAM1 rescued the deficit. Cross-species rescue demonstrates functional compatibility for this endpoint. It cannot identify the ancestral cellular mechanism, show that human NCAM2 would fail the test or establish a one-to-one orthology relationship.

### Tunicates · when gene names invert the inference

The [ascidian study, Fig. 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC4688226/) compared the N-terminal Ig domains. The *Ciona intestinalis* sequence then annotated **HMCN1** grouped with vertebrate NCAMs, prompting the name **NCAM1/2**. The sequence labeled **Ci-NCAM** lacked FNIII repeats and grouped closer to NrCAM/DSCAM relatives. The authors called it **ACAM**. Its anterior neural tube closure phenotype should stay attached to that gene.

Together these studies support ancient roles in contact regulation and plasticity. The precise ancestral balance between direct adhesion, extracellular signaling and intracellular trafficking remains uncertain.

## 08 / Zebrafish duplicates in different tissues

### A single tract separates bundling from directional growth

[Langhauser et al., Figs. 4–9](https://doi.org/10.1093/glycob/cwr129) combined spatial expression, morpholino knockdown, glycan detection and enzymatic removal of polySia. PolySia on Ncam1a predominated rostrally and that on Ncam1b caudally. This gradient concealed local differences. In spinal cord neurons, roughly two thirds of polySia was attributed to Ncam1b. In the floor plate, polySia on Ncam1a exceeded that on Ncam1b by more than sevenfold.

| Perturbation or location | Observation | Mechanistic inference |
|---|---|---|
| *ncam1a* knockdown in the posterior commissure | PolySia decreased on axons. Multiple tight bundles crossed instead of a consolidated tract. | Axonal Ncam1a supplies a glycan-dependent function in bundling. The phenotype differs from wholesale loss of axon–axon cohesion. |
| *ncam1b* knockdown in the same circuit | Many axons stopped laterally before reaching the dorsal midline. Midbrain cells along their route express Ncam1b. | Ncam1b in the environment supports directional extension. A direct receptor for this cue remains unidentified in these experiments. |
| Broad polySia removal | Bundles split, yet axons could still extend dorsally. | The growth-supporting function of Ncam1b may persist without its polymer. |
| Spinal motor projections | Motor axons themselves carried Ncam1b and required it for normal trajectories. | Assigning Ncam1b exclusively to surrounding cells would fail in another circuit. |

### Stable mutations reveal context-dependent compensation

[Lange et al. (2025)](https://pubmed.ncbi.nlm.nih.gov/40570383/) examined the migrating lateral-line primordium. Acute *ncam1b* depletion had produced severe migration, proliferation and deposition defects. Stable mutants instead showed subtler changes in FGF and Wnt signaling and in the distribution of dividing cells. Their *ncam1a* transcript increased. Reducing either *ncam1a* or the compensation factor *upf3a* in the mutant background recovered a phenotype resembling the acute knockdown.

The [2026 neuromast study](https://pubmed.ncbi.nlm.nih.gov/41898600/) found a different outcome after hair-cell loss. Ncam1b returned strongly in regenerating hair and support cells. Mutants had more proliferating support cells but delayed differentiation and hair-cell replacement. Ncam1a failed to show a compensatory return. The authors implicate FGF-dependent *atoh1a* induction and Notch regulation.

**Interpretation.** Expression partitioning and conditional redundancy coexist. These findings support regulatory divergence. They do not by themselves prove that Ncam1a protein would fail to replace Ncam1b if expressed in the same cells at the same abundance. The compensation result concerns the lateral line and does not independently validate every earlier commissural knockdown phenotype.

## 09 / Mammalian genetics and annotation

### Mouse NCAM1 · deleting the carrier can suppress a defect

[Cremer et al. (1994)](https://pubmed.ncbi.nlm.nih.gov/8107803/) found viable, fertile mice with roughly 10% lower brain weight and a 36% reduction in olfactory bulb size after *Ncam1* disruption. Spatial learning was impaired. Protein-bound polySia nearly disappeared, so this allele removes both a membrane protein and most of its attached polymer.

[Weinhold et al. (2005)](https://pubmed.ncbi.nlm.nih.gov/16267048/) separated these effects genetically. Deleting both *St8sia2* and *St8sia4* leaves NCAM1 present without polySia. Severe wiring defects, hydrocephalus, growth retardation and early death emerged. Additional deletion of *Ncam1* selectively suppressed the severe phenotypes. [Thalamocortical tracing](https://pmc.ncbi.nlm.nih.gov/articles/PMC6623622/) localized an early pathfinding defect preceding degeneration of the reticular thalamic nucleus.

Two causal classes follow. For rescued defects, unmodified NCAM1 contributes actively to pathology. For [shared mossy-fiber and neuroblast migration defects](https://doi.org/10.1152/physrev.00033.2013), independent glycan removal also produces the phenotype, supporting a requirement for polySia itself. The triple knockout cannot be summarized as a complete return to wild type.

### Mouse NCAM2 · organization at two scales

[Walz et al. (2006)](https://www.sciencedirect.com/science/article/abs/pii/S1044743106000297) found that sensory axons still converged into glomeruli after OCAM loss. The arrangement of axonal and dendritic compartments within each glomerulus was disrupted. [Paired recordings](https://pmc.ncbi.nlm.nih.gov/articles/PMC3090595/) found preserved evoked excitatory input and dendrodendritic inhibition alongside reduced electrical coupling and less synchronous mitral-cell firing. Gross targeting and local organization are separable phenotypes.

[Parcerisas et al. (2020), Figs. 3, 7 and 8](https://pmc.ncbi.nlm.nih.gov/articles/PMC7233011/) reported shortened dendrites, excess short processes, altered polarity and migration after NCAM2 depletion. Transmembrane NCAM2.1 rescued dendritic architecture more effectively than GPI-linked NCAM2.2. Microtubule stabilization partially rescued morphology. Co-immunoprecipitation and rescue implicated MAP2 and 14-3-3 proteins, with particularly strong effects of MAP2C, 14-3-3γ and 14-3-3ζ on primary dendrite number. Complex membership does not establish a direct binary contact.

### What can reasonably transfer across species?

**Family level:** homophilic adhesion and regulation of contact stability are plausible ancestral capabilities. **Gene-product level:** specify splice form for tail-dependent signaling, glycoform for polySia effects and tissue for proteolysis. **Process level:** preserve the experimental distinctions between initiation and maintenance, targeting and compartmentalization, proliferation and differentiation. These distinctions carry more biological information than a single broad annotation to neuronal development.
