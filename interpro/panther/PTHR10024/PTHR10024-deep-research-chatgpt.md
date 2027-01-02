> ChatGPT deep research · 1 January 2027 · PANTHER PTHR10024. This literature and annotation review covers the numbered mammalian synaptotagmins SYT1–SYT17 and selected animal homologs. It does not assign ancestral functions to every PANTHER member.

# Synaptotagmins: evolution of calcium coordination and consequences for GO annotation

[Family metadata](PTHR10024-metadata.yaml) · [Sampled proteins](PTHR10024-entries.csv) · [Human GO screen](#human-go-screen) · [Curation priorities](#curation-priorities)

## Principal findings

**A change at a calcium ligand can abolish coordination, change the sign of a membrane response, or leave an intact calcium-dependent output through the other C2 domain.** The most useful test of a proposed ancestral activity is the combination of a mapped residue, an appropriate biochemical assay and a physiological readout. For this family those three observations often come apart.

- **Start with human SYT11.** [NCBI Gene 23208](https://www.ncbi.nlm.nih.gov/gene/23208) displays both positive IBA and negative ISS for GO:0005544. It also pairs positive calcium sensor activity with negative calcium ion binding. Rat Syt11 binds acidic membranes, and raising calcium can displace it by screening membrane charge. The molecule that binds the ion matters.
- **Use SYT4 to test orthology transfer.** Fly and rat proteins share a C2A serine in a canonical aspartate position. Their C2B domains behave differently. Replacing that serine with aspartate confers calcium-triggered fusion on the rat construct, while the wild-type fly protein already drives it.
- **Use SYT8 to localize a candidate loss.** Its close relatives include SYT1, SYT2 and SYT5. Two altered ligand positions and negative cell-based tests make a loss on the SYT8 lineage plausible. This does not identify the exact ancestral branch.
- **Treat SYT6 as a check on negative evidence.** A negative IDA for calcium-dependent phospholipid binding and a positive IBA for sensing address different propositions. A later C2A lipid assay also warrants checking the experimental scope of the negative row.
- **Use SYT1 and SYT7 as positive controls with different mechanisms.** Both retain calcium coordination. The relative contributions of C2A and C2B to membrane engagement and cellular output differ, even when intrinsic ion binding looks similar.

## 1. What belongs in the comparison?

Classical synaptotagmins usually have a short luminal N-terminus, one membrane-spanning helix, a variable cytosolic linker and tandem C2A and C2B domains. The two C2 domains are homologous repeat units with different surfaces and functions. SYT17 lacks the usual transmembrane helix. Several other genes encode alternative transcripts with different N-termini. The physical presence of a C2 domain is poor evidence for a particular membrane compartment or for calcium sensing.

This report follows the 17 numbered mammalian genes used in the [comparative analysis of rat and human proteins, Fig. 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC12819558/). Extended synaptotagmins, DOC2, rabphilin and synaptotagmin-like proteins require separate orthology and architecture analyses. Restricting this comparison to the numbered genes also avoids silently conflating additional loci such as human SYT15B with SYT15.

The repository's [cached membership table](PTHR10024-entries.csv) illustrates the sampling problem. It includes 16 human rows, comprising 15 of these 17 symbols plus SYT15B. Human SYT14 and SYT16 are missing from that sample. A missing row is not evidence that a species lost a gene. The [metadata](PTHR10024-metadata.yaml) name a **lead-bound** Syt1 C2A structure, 5VFE, as representative. Use calcium-bound structures for calcium stoichiometry.

## 2. Duplication, speciation and direction of change

[Craxton (2010), Figs. 1–6 and supplementary alignments 9–29](https://doi.org/10.1186/1471-2164-11-37) compared gene structures, sequences and genomic neighborhoods across 46 metazoan genomes. Shared intron positions help distinguish paralogs in a family whose two C2 repeats can otherwise dominate similarity searches. The study's use of “parental” refers here to a lineage represented by a modern gene. Extant SYT1 is not literally the ancestor of SYT8.

| Comparative group | Duplication and speciation evidence | Functional interpretation |
|---|---|---|
| SYT1, SYT2, SYT5, SYT8 | Four related vertebrate genomic regions retain conserved neighbors in human, frog and zebrafish. The fish analysis places *syt1a/b* with SYT1 and *syt5a/b* with SYT5. A single best hit failed to recover all relationships. | The presence of an intact ligand set in Syt1-like outgroups and several vertebrate relatives makes secondary erosion in SYT8 more parsimonious than repeated independent assembly of all ten sites. |
| SYT4, SYT11 | Invertebrates already have Syt4-like genes. Vertebrate duplication produced the SYT4/SYT11 pair. The study also reports duplicated zebrafish *syt11*. | A shared C2A serine across the fly and vertebrate representatives is compatible with a change before the vertebrate duplication. Functional divergence of C2B requires a separate assessment. |
| SYT3, SYT6, SYT9, SYT10 | The Syt9-like lineage predates the vertebrate expansion. The published alignment reports retention of all ten coordinating positions in this group. Fish include further duplicates. | Conservation motivates biochemical tests. A shared role in release of the same cargo does not follow. The SYT5/SYT9 name reversal is especially consequential here. |
| SYT14, SYT16 | Shared gene structure supports related vertebrate paralogs, with invertebrate Syt16-like representatives. | General lipid binding is a separate proposition from ion sensing. Missing canonical positions alone cannot establish a gene-wide negative. |
| SYT7, SYT12, SYT13, SYT15, SYT17 | Distinct deeper lineages, grouped here only for convenience. The published comparison found additional fish copies of *syt7*. | Do not combine all poorly calcium-responsive proteins into one clade or place one loss at their apparent collective root. |

In the schematic, D means duplication and S means speciation. This is a partial reconciliation of the published synteny argument. It omits unresolved branching order and most taxa. The four daughter lineages compress several duplications.

```mermaid
flowchart TD
    A["Syt1-like lineage"] --> D["D · vertebrate expansion"]
    D --> S["S · SYT1 lineage"]
    D --> B["SYT2 lineage"]
    D --> C["SYT5 lineage"]
    D --> E["SYT8 lineage"]
    S --> H["Human SYT1"]
    S --> F["D · teleost lineage"]
    F --> X["Zebrafish syt1a"]
    F --> Y["Zebrafish syt1b"]
    E --> L["Candidate ligand loss"]
```

Human SYT1 and zebrafish Syt1a are orthologs, as are human SYT1 and Syt1b. The two fish copies are paralogs. Human SYT1 and zebrafish Syt8 are paralogs across species. Whole-genome duplication is a plausible context for retained blocks, but assigning a particular ligand change to a genome duplication requires a rooted tree with appropriate outgroups and explicit states on both sides of the event.

### Natural losses versus experimental gains

There are at least three separable characters to reconstruct: the amino acid in a homologous column, the ability of one domain to coordinate calcium, and the response of the tandem or intact protein. The SYT4/SYT11 substitution and SYT8 alterations affect different positions in distinct branches. Rat Syt4 also provides a candidate functional loss with largely retained acidic positions. Its direction relative to fly cannot be polarized from those two species alone.

The strongest gains identified here are **experimental**. S244D restores a response in rat Syt4, whereas a 29-residue exchange restores lipid binding in a different C2B background. Neither experiment demonstrates a naturally occurring evolutionary regain. Evidence for a regain would require an inferred nonbinding ancestor, a derived ligand or compensating structural change, and matched functional tests of the relevant homologs. This report finds no securely polarized natural regain meeting that standard.

## 3. A structural reference for scoring the loops

C2 domains fold into an eight-stranded beta sandwich. Loops 1 and 3 bring together acidic side chains that can share calcium ions. The five conventional positions D1–D5 are **ligand columns**, not five independent ion sites. Here D1 and D2 are on loop 1, D3–D5 on loop 3. Rat Syt1 numbering follows [the structural and membrane study, Fig. 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC7581758/).

| Rat Syt1, P21707 | D1 | D2 | D3 | D4 | D5 | Additional context |
|---|---|---|---|---|---|---|
| C2A | D172 | D178 | D230 | D232 | D238 | S235 also participates. A common solution model accommodates three Ca²⁺. |
| C2B | D303 | D309 | D363 | D365 | D371 | Two sites are commonly discussed in solution. Occupancy varies with ion and conditions. |

Coordination at the membrane can involve phospholipid oxygens. Calcium can neutralize the negative loop surface while anionic lipids stabilize the bound state. The basic side of C2B can also contact acidic lipids without classical loop coordination. An intrinsic ion dissociation constant, a calcium concentration producing half-maximal liposome binding, and a cellular release threshold measure different equilibria or outputs.

| Entry | Construct and method | What the structure can answer |
|---|---|---|
| [1BYN](https://www.rcsb.org/structure/1BYN) | Rat Syt1 C2A, calcium-bound solution NMR | Positions of converging ligands in a folded domain. A solution ensemble does not define membrane insertion depth. |
| [1UOW](https://www.rcsb.org/structure/1UOW) | Rat Syt1 C2B, X-ray, 1.04 Å | Local coordination in the crystal. Check ion identity and occupancy before extrapolating to physiological concentrations. |
| [1W16](https://www.rcsb.org/structure/1W16) | Rat Syt4 C2B, apo X-ray, 2.30 Å | Ligand orientations can be unfavorable despite a plausible sequence. The accompanying binding assays supply the negative functional evidence. |
| [6ANK](https://www.rcsb.org/structure/6ANK) | Rat Syt7 tandem, X-ray, 2.25 Å | Compare both domains with Syt1. Membrane affinity differences require measurements beyond the static fold. |

**Human SYT5 provides a directly curated comparison.** [PMID 27793683](https://pubmed.ncbi.nlm.nih.gov/27793683/) underlies an IDA for calcium ion binding. [5H4Y](https://www.rcsb.org/structure/5H4Y) contains calcium in an O00445 C2A construct at 1.90 Å. [5H4Z](https://www.rcsb.org/structure/5H4Z) is the S202G comparison at 3.01 Å. RCSB flags one and two sequence differences, respectively. Verify construct differences before treating either as an exact reference sequence. S202 is a loop serine being tested for effects on pocket conformation. Its presence is not equivalent to replacement of a canonical acidic position in Syt4.

Human SYT1 P21579 is 422 residues in the repository sample, rat P21707 is 421. Even a one-residue total length difference cannot be converted into a uniform offset. Align the local loops of the assayed isoform before mapping a rodent coordinate onto a human variant.

## 4. What the mutations actually establish

### 4.1 SYT1 and its fly and worm relatives

A [mouse knock-in study](https://pubmed.ncbi.nlm.nih.gov/11242035/) shifted apparent biochemical calcium affinity and the calcium sensitivity of neurotransmitter release by about twofold in the same direction, with no corresponding change in spontaneous release or readily releasable pool size. That linkage is stronger evidence for sensing than simple localization to synaptic vesicles. Domain-specific experiments explain why individual mutants can nevertheless give apparently inconsistent answers.

| System | Perturbation | Result and interpretation |
|---|---|---|
| *Drosophila melanogaster* Syt1, [Yoshihara et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC2930414/) | C2A D282N/D284N versus C2B D416N/D418N, each targeting D3/D4 | The C2A variant supported synchronous release but failed to suppress the asynchronous component. The C2B variant poorly rescued synchronous release. The two outputs separate. |
| Fly Syt1, [Striegel et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3567453/) | C2A D229E at D2 | The longer acidic side chain preserved negative charge while disrupting binding. Synchronous release fell about 80%. Neutralizing Asp to Asn can partly mimic electrostatic neutralization by calcium. Asp to Glu can preserve charge yet disrupt coordination geometry. |
| *Caenorhabditis elegans* SNT-1, [Figs. 4–7](https://pmc.ncbi.nlm.nih.gov/articles/PMC6596004/) | D3/D4 to Asn in C2A, C2B or both | The wild-type tandem gave an apparent ITC Kd of 15.6 ± 2 µM in the authors' fit (n = 2). Binding was undetectable in the double-domain mutant. Either intact pocket supported tonic event frequency. Evoked output depended particularly on C2B. Deleting either entire domain was more disruptive. |

The worm study also failed to detect the GFP-tagged variant with all five positions mutated in both domains. Loss of protein is an alternative explanation for failure of rescue. A domain deletion, a ligand substitution and loss of an expressed protein are three different perturbations. The fly D229E result is a warning against scoring every acidic D/E interchange as equivalent and every neutralizing mutation as pure loss of ion binding.

### 4.2 SYT4 and SYT11: a shared substitution with different consequences

The [fly literature review](https://pmc.ncbi.nlm.nih.gov/articles/PMC8164606/) and the [fly Syt4 mutational study, Fig. 4](https://doi.org/10.1083/jcb.200903098) identify the substituted C2A ligand as D3, corresponding to D230 in rat Syt1. Use the actual construct positions below when comparing papers.

| Construct | Change or natural state | Endpoint |
|---|---|---|
| Rat Syt4 P50232 | Native S244 at the homologous acidic site | Weak or undetectable conventional calcium-dependent activity in several assays. In a reconstituted SNARE system the tandem inhibited fusion. |
| Rat Syt4 | S244D | Gain of calcium-triggered phosphatidylserine liposome binding and stimulation of reconstituted fusion. Demonstrates sufficiency in this sequence background. |
| Fly Syt4 | Native S284, or S284D | Native tandem already stimulated calcium-dependent fusion. S284D had little effect on this endpoint. Isolated C2B was sufficient in this system. |
| Fly Syt4 | S284A, D292N in C2A or D427N/D429N in C2B | S284A eliminated the overexpression effect on neuromuscular junction growth, whereas S284D supported it. D292N retained partial activity. The C2B double substitution failed to drive growth. These tests do not establish physiological phosphorylation of S284. |
| Rat Syt11 O08835 | Native S247 versus S247D | Calcium inhibited wild-type lipid association. S247D removed that inhibition without yielding the clear calcium stimulation seen with Syt1. |

**Three different measurements explain why a blanket SYT4 negative would be premature.**

1. [Dai et al. (2004)](https://pubmed.ncbi.nlm.nih.gov/15311271/) found inefficient calcium and lipid binding for rat Syt4 and implicated incorrectly oriented ligands in C2B, despite preservation of predicted acidic ligands. Both isolated fly domains displayed calcium-dependent lipid binding in their study.
2. [Wang and Chapman (2010), Figs. 3–6](https://pmc.ncbi.nlm.nih.gov/articles/PMC2945570/) found robust fly C2B activity but little isolated fly C2A phosphatidylserine binding or fusion stimulation under their conditions. C2B activity is the more reproducible fly result. A positive for the tandem need not imply two working pockets.
3. [Fukuda et al. (1996)](https://pubmed.ncbi.nlm.nih.gov/8626542/) detected binding of Syt IV C2A with negatively charged phosphatidylserine or phosphatidylinositol. Mixing either 1:1 by weight with phosphatidylcholine or phosphatidylethanolamine removed the response. Record the lipid formulation, construct and actual response before generalizing the assay.

**Why SYT11 is particularly informative.** [Wu et al., published online in December 2025, Fig. 2 and Methods](https://doi.org/10.1038/s41467-025-67320-4) used rat Syt11 residues 154–430 and rat Syt1 residues 139–421 in co-precipitation experiments, with a longer Syt1 construct for competition. Syt11 associated with acidic lipids at low calcium and competed with Syt1. Calcium favored Syt1 membrane engagement and reduced Syt11 occupancy. The authors interpret the latter as electrostatic shielding of the lipid surface. This mechanism predicts calcium sensitivity without requiring direct ion binding by wild-type Syt11. Experiments with 20 µM calcium also abrogated competition. The mutant behavior above is a partial switch, not evidence for a naturally restored sensor.

### 4.3 SYT8 and SYT6: testing both directions of annotation error

[Monterrat et al. (2006)](https://doi.org/10.1016/j.bbamcr.2005.11.008) describe loss of the first canonical Asp in Syt8 C2A and replacement of C2B's third Asp by Ala. These are homologous to rat Syt1 D172 and D363, respectively. They are reference coordinates, not Syt8 residue numbers. Endogenous soluble Syt8 and a rat tandem reporter failed to translocate when cytosolic calcium rose under conditions where Syt2 responded. This is evidence against a conventional endocrine translocation mechanism. The [comparative rat C2AB analysis](https://pubmed.ncbi.nlm.nih.gov/14713287/) provides the broader biochemical context for separating lipid and protein interactions.

SYT6 poses the inverse problem. [The 1995 paper linked to the human negative IDA](https://pubmed.ncbi.nlm.nih.gov/7791877/) reported no calcium-dependent phospholipid binding by the first C2 domain of Syt VI in its assay. [The 1996 comparison](https://pubmed.ncbi.nlm.nih.gov/8626542/) found a positive result for VI. Historical clone identity, species, construct, lipid mixtures and titration should be checked against the source annotation. A single negative result on an isolated domain cannot exclude every lipid response of the intact protein. Retaining all ten canonical ligand positions is also insufficient to overturn a negative experimental result.

### 4.4 SYT5 and SYT9: the name can move the experiment to the wrong clade

| Current mouse locus | Repository mouse protein | Human counterpart in the repository | Historical ambiguity |
|---|---|---|---|
| [*Syt5*, Gene 53420](https://www.ncbi.nlm.nih.gov/gene/53420) | Q9R0N5, 386 aa | O00445, SYT5, SF282 | Called “SYT9” in the substance P paper below |
| [*Syt9*, Gene 60510](https://www.ncbi.nlm.nih.gov/gene/60510) | Q9R0N9, 491 aa | Q86SS6, SYT9, SF180 | Called “SYT5” in that paper's nomenclature note |

[The striatal neuron study](https://pmc.ncbi.nlm.nih.gov/articles/PMC9992334/) explicitly assigns its “SYT9” to **53420**. The C2A D197N/D199N mutant failed to rescue substance P release, whereas C2B D330N/D332N rescued it. The relevant secretion event is dense-core vesicle release. An effect on spontaneous neurotransmission can arise secondarily through peptide signaling. For curation use the gene identifier, verify the construct, and preserve the paper's name as a synonym in the evidence note.

[Shin et al. (2004), Fig. 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC356988/) studied a “Syt 9” C2B fragment spanning residues 238–386. Its calcium-dependent phospholipid binding was restored by replacing 29 residues encompassing loop 3 and adjacent strands with the Syt1 sequence. The size strongly suggests the short lineage. Verify the clone before asserting the modern locus independently. This is a gain of the measured membrane response in a chimera, without proof of a specific ligand reversion or a newly evolved physiological sensor.

### 4.5 SYT7: changing membrane affinity without deleting the ligands

[Voleti et al. (2017), Table 1 and Fig. 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC5635908/) compared rat Syt7 C2A (134–262), C2B (263–403) and the tandem. Solution calorimetry did not explain the large functional difference from Syt1. Under saturating calcium, Syt7 C2A dominated membrane binding with or without PI(4,5)P₂. In Syt1, C2B dominated on membranes containing this lipid.

The reciprocal changes **Syt7 F167M/R231K** and **Syt1 M173F/K236R** reduced the gap in apparent C2A membrane dissociation constants from over 200-fold to about 11-fold. These are membrane-facing determinants distinct from the five carboxylates. They explain part of the difference in membrane affinity, not a comparable change in intrinsic free-ion affinity.

[Jackman et al. (2016), Fig. 4](https://doi.org/10.1038/nature16507) found that presynaptic rescue of facilitation required an intact Syt7 C2A pocket. The rat alpha construct D225A/D227A/D233A failed to rescue. This is evidence for a calcium-dependent role in short-term facilitation in the tested circuits. Assigning every Syt7 function to synchronous vesicle triggering would obscure the result.

## 5. Cargo, compartment and alternative routes to regulation

| Product | Experimental observation | Annotation consequence |
|---|---|---|
| Syt2 | [Genetic analysis of inhibitory outputs](https://pubmed.ncbi.nlm.nih.gov/28363983/) found fast release supported redundantly with Syt1 at selected terminals. | A mild single knockout can conceal a genuine release sensor. Record the synapse and genetic background. |
| Syt3 | [AMPAR internalization](https://pubmed.ncbi.nlm.nih.gov/30545844/) and [asynchronous release with Syt7](https://pubmed.ncbi.nlm.nih.gov/39116209/) were demonstrated in different contexts. | Separate postsynaptic receptor endocytosis from presynaptic fusion. |
| Syt10 | In [mouse olfactory bulb neurons](https://doi.org/10.1016/j.cell.2011.03.034), wild type rescued stimulated IGF-1 secretion and a calcium-site mutant did not. Exogenous IGF-1 rescued the downstream phenotype. | Strong sensor evidence for a defined secretory cargo. A neuronal source alone does not establish synaptic vesicle fusion. |
| Syt12 | [The tandem failed to bind phospholipids over a calcium series](https://pmc.ncbi.nlm.nih.gov/articles/PMC2063632/) with Syt1 as control. [S97A knock-in and null mice](https://pmc.ncbi.nlm.nih.gov/articles/PMC3703303/) both showed impaired cAMP-dependent mossy-fiber potentiation. | PKA-dependent regulation can explain a synaptic phenotype without direct calcium sensing. S97 is a regulatory site outside the canonical calcium pocket. |
| Syt13 | [Recombinant C2B and C2AB bound selected phosphoinositides](https://doi.org/10.1038/s41467-022-31862-8) in a study of pancreatic endocrine cell egression. C2A bound weakly. | Preserve evidence for lipid recognition and morphogenesis. Require a calcium comparison before assigning a calcium requirement. |
| Syt14, Syt15, Syt16 | [Comparative review](https://pmc.ncbi.nlm.nih.gov/articles/mid/NIHMS464316/) and [sequence collection](https://doi.org/10.1186/1471-2164-11-37) identify divergent ligand patterns. The strongest matched ion-binding tests reviewed here concern other paralogs. | Treat 14/16 as comparators for generic lipid binding and 15 as a priority for checking positive sensor transfer. Do not extrapolate a uniform experimental negative. |
| Syt17 | [Fig. 1 and supplementary lipid tests](https://pmc.ncbi.nlm.nih.gov/articles/PMC6684635/) show no appreciable ITC signal for the 152–474 tandem, no detectable anionic phospholipid binding in the tested setting and no promotion of SNARE fusion. Golgi and early endosome pools had distinct functions. | Strong reason to question both sensor and calcium-dependent lipid transfer. Preserve independent evidence for trafficking and neurite growth. |

## Human GO screen

Four assertions were checked separately. The linked NCBI Gene records expose evidence codes and negative qualifiers. These are a screening snapshot of indexed records consulted 2027-01-01, not a synchronized GOA release. For SYT12, SYT15 and SYT16 the available evidence came from indexed record excerpts. Repeat the screen against the current GAF or GPAD before proposing edits. A dash means no matching row was observed in the material examined. It never means an experimental negative.

| Short heading | GO term | Discriminating question |
|---|---|---|
| Ion | [GO:0005509 calcium ion binding](https://www.ebi.ac.uk/QuickGO/term/GO:0005509) | Does the protein bind Ca²⁺ directly? A binding isotherm or supported coordination geometry is more informative than a downstream change after adding calcium. |
| Sensor | [GO:0061891 calcium ion sensor activity](https://amigo.geneontology.org/amigo/term/GO:0061891) | Does binding let the protein respond to changes in cellular calcium? The ontology connects this activity to ion binding through **has part**. A negative binding assertion deserves review even though this is not an is-a edge. |
| Lipid | [GO:0005544 calcium-dependent phospholipid binding](https://amigo.geneontology.org/amigo/term/GO:0005544) | Was lipid association compared with and without calcium? The definition mentions calcium's presence. Report the sign of the effect and distinguish an ion requirement from binding that persists despite inhibition. |
| Fusion | [GO:0099502 calcium-dependent activation of synaptic vesicle fusion](https://www.ebi.ac.uk/QuickGO/term/GO:0099502) | Is there evidence for activation of synaptic vesicle fusion, rather than a change in secretion, priming, recycling, or release of another cargo? This is a biological process. |

The SF numbers are subfamily suffixes within PTHR10024 from the repository CSV. They are **not** PAINT ancestral node identifiers. Evidence codes are deduplicated per term. IBA denotes inference from an ancestral biological aspect, ISS sequence or structural similarity, IDA direct assay, IEA electronic inference, and TAS/NAS traceable/non-traceable author statements. NOT is retained as an explicit qualifier.

| Human gene and source | UniProt / SF | Ion | Sensor | Lipid | Fusion |
|---|---|---|---|---|---|
| [SYT1](https://www.ncbi.nlm.nih.gov/gene/6857) | P21579 / SF239 | IEA | IBA, IEA | IBA, IEA, ISS, TAS | IBA, IEA |
| [SYT2](https://www.ncbi.nlm.nih.gov/gene/127833) | Q8N9I0 / SF223 | — | IBA | IBA, ISS | IBA |
| [SYT3](https://www.ncbi.nlm.nih.gov/gene/84258) | Q9BQG1 / SF176 | — | IBA | IBA, NAS | — |
| [SYT4](https://www.ncbi.nlm.nih.gov/gene/6860) | Q9H2B2 / SF114 | IEA | IBA | IBA, IEA | IBA |
| [SYT5](https://www.ncbi.nlm.nih.gov/gene/6861) | O00445 / SF282 | IDA | IBA | IBA, IEA | IBA |
| [SYT6](https://www.ncbi.nlm.nih.gov/gene/148281) | Q5T7P8 / SF45 | — | IBA | NOT IDA | — |
| [SYT7](https://www.ncbi.nlm.nih.gov/gene/9066) | O43581 / SF344 | IEA | IBA | IBA, IEA, ISS, NAS | IBA |
| [SYT8](https://www.ncbi.nlm.nih.gov/gene/90019) | Q8NBV8 / SF249 | — | IBA | IBA | IBA |
| [SYT9](https://www.ncbi.nlm.nih.gov/gene/143425) | Q86SS6 / SF180 | — | IBA | IBA | IEA |
| [SYT10](https://www.ncbi.nlm.nih.gov/gene/341359) | Q6XYQ8 / SF46 | IEA, ISS | IBA | IBA | — |
| [SYT11](https://www.ncbi.nlm.nih.gov/gene/23208) | Q9BT88 / SF115 | NOT ISS | IBA | IBA, NOT ISS | IBA |
| [SYT12](https://www.ncbi.nlm.nih.gov/gene/91683) | Q8IV01 / SF252 | — | IBA | IBA | — |
| [SYT13](https://www.ncbi.nlm.nih.gov/gene/57586) | Q7L8C5 / SF250 | — | IBA | IBA | IBA |
| [SYT14](https://www.ncbi.nlm.nih.gov/gene/255928) | outside sample | — | — | — | — |
| [SYT15](https://www.ncbi.nlm.nih.gov/gene/83849) | Q9BQS2 / SF234 | — | IBA | IBA | — |
| [SYT16](https://www.ncbi.nlm.nih.gov/gene/83851) | outside sample | — | — | — | — |
| [SYT17](https://www.ncbi.nlm.nih.gov/gene/51760) | Q9BSW7 / SF348 | — | IBA | IBA | — |

**Observed pattern.** Fifteen of 17 numbered genes have a positive sensor IBA in these records. Fourteen have a positive lipid IBA. Seven of the commonly grouped nine calcium-insensitive mammalian proteins (4, 8, 11, 12, 13, 15 and 17) have both. This is a count of candidates, not a count of proven errors. SYT14 and SYT16 instead show [generic phospholipid binding, GO:0005543](https://www.ebi.ac.uk/QuickGO/term/GO:0005543). Absence of an explicit ion-binding row is compatible with a sensor annotation. A NOT ion-binding row is a different matter.

The SYT11 record also displays a negative ISS for synaptic vesicle localization (GO:0008021). Do not infer a logical contradiction with a process annotation solely on that basis. A protein acting at a target membrane can participate in fusion without residing on the vesicle.

## Curation priorities

| Order | Product and assertion | Recommended evaluation |
|---|---|---|
| 1 | SYT11, GO:0005544 positive IBA and NOT ISS | Retrieve both complete rows including the ISS comparison protein. Check isoforms, qualifiers, contexts and supporting references. Prioritize reassessing the positive ancestral transfer. Evaluate generic lipid binding independently. |
| 1 | SYT11, GO:0061891 IBA versus NOT GO:0005509 ISS | Test whether any evidence shows direct Ca²⁺ recognition by human SYT11. Rat membrane charge screening alone cannot support the sensor term. Trace GO:0099502 separately. |
| 2 | SYT17, SYT8 and SYT12 | Test sensor and lipid transfers against the matched biochemical negatives. The SYT17 calorimetry result is the strongest direct test of the ion step here. Evaluate SYT8 fusion evidence separately. |
| 2 | SYT4 and SYT6 | Split by species, lipid composition, C2A versus C2B and tandem versus isolated domain. Check the negative SYT6 IDA against the original experiment and later positive work. Do not generalize one negative assay into a family-wide NOT. |
| 2 | SYT5 versus SYT9 | Resolve historical names using Gene IDs, clone accessions, lengths and alignments before moving evidence. Check the specific vesicle population behind both fusion annotations. |
| 3 | SYT13 and SYT15 | Seek direct ion or calcium-titrated lipid experiments. Preserve supported phosphoinositide binding for SYT13. For SYT15 leave unresolved if the only counterevidence is a motif prediction. |
| Controls | SYT1, SYT2, SYT7 and SYT10 | Retain well-supported sensing at the appropriate taxonomic level. Check that narrower process assertions are supported independently. |

### How to test placement in PAINT

1. **Freeze the inputs.** Save the GO and PANTHER releases, taxon, accession, isoform, evidence, relation, NOT, reference, with/from and assigned-by for each relevant row. Match each IBA to its actual ancestral node, including intervening losses. A gene summary cannot identify the source node.
2. **Build two alignments.** Keep C2A and C2B separate. Anchor the five positions in each to the rat Syt1 structures. Record the observed residue, coordinate, sequence version and alignment confidence. Distinguish an aligned substitution from a true deletion, truncated sequence or uncertain loop. Retain the extra S235 and membrane-contact positions separately.
3. **Reconcile the tree.** Include vertebrate duplicates, several arthropods, nematodes, other protostomes, nonvertebrate deuterostomes and suitable earlier outgroups. Use conserved neighboring genes for fish duplicates. Test whether the inferred state persists across plausible topologies. Distinguish preservation, independent losses and a possible gain. Do not infer that all unresolved branches share a loss.
4. **Map evidence by endpoint.** For each branch, compare intrinsic calcium binding, Ca²⁺-stimulated or inhibited lipid binding, fusion reconstitution and organismal rescue separately. Require expression and folding controls for negatives. A single functional domain can support protein-level activity, but the converse assignment to both domains is invalid.
5. **Decide each term separately.** If a source node is too deep, compare moving the gain toward experimentally supported descendants with retaining an ancestral gain plus supported losses. Do not infer an ancestral gain solely from a convenient topology. Removing an unsupported inference and adding a NOT assertion require different evidence. Keep generic functions where independently supported.

## Scope and limits

This is a literature-based research report for curation intake. It draws on accessible primary texts, figures, abstracts, structural records and gene-specific annotation summaries. The residue numbers above are source-specific. The schematic is an interpretation of published relationships. No new sequence alignment, ancestral sequence reconstruction, PAINT node audit or GO annotation edit is claimed. Source links point to the relevant assay or record throughout.
