# SLC1A1 (EAAT3 / EAAC1) — curation notes

UniProt: P43005 (EAA3_HUMAN), 524 aa. HGNC:10939. Chromosome 9p24.2.
Family: dicarboxylate/amino acid:cation symporter (DAACS, TC 2.A.23), SLC1A1 subfamily;
PANTHER PTHR11958:SF109. Mouse ortholog P51906, rat P51907, bovine Q95135 (all EAAT3/Slc1a1).

## Core biology (synthesized)

SLC1A1/EAAT3 is a sodium-dependent, high-affinity transporter of acidic amino acids
(L-glutamate, L-aspartate, D-aspartate) that also transports L-cysteine. It is a
secondary active transporter that couples uptake of one amino acid to symport of 3 Na+
and 1 H+ and counter-transport (antiport) of 1 K+, and additionally carries a
thermodynamically uncoupled anion (Cl-) conductance.

- Coupling stoichiometry established by flux measurements: [PMID:8857541 "three sodium ions and one proton are cotransported with each glutamate ion into the cell, while one potassium ion is transported out of the cell"]. Supports a transmembrane glutamate gradient >10^6.
- High affinity, electrogenic, plasma-membrane transport: [PMID:7914198 "High affinity transport of glutamate across plasma membranes of brain neurons and epithelial is mediated by a Na(+)- and K(+)-coupled electrogenic transporter"]; Km L-glutamate ~30 µM (Kanai), 18–97 µM across assays (Arriza [PMID:7521911]).
- Substrate range (UniProt FUNCTION): [file:human/SLC1A1/SLC1A1-uniprot.txt "Sodium-dependent, high-affinity amino acid transporter that mediates the uptake of L-glutamate and also L-aspartate and D-aspartate"]; [file:human/SLC1A1/SLC1A1-uniprot.txt "Can also transport L-cysteine"].
- Uncoupled chloride flux: [file:human/SLC1A1/SLC1A1-uniprot.txt "Mediates Cl(-) flux that is not coupled to amino acid transport; this avoids the accumulation of negative charges due to aspartate and Na(+) symport"]. This is a substrate-gated anion channel property of EAATs, not a coupled transport step; genuine but non-core.
- Structure: homotrimer, elevator mechanism; cryo-EM of hEAAT3 with Na+/aspartate [PMID:33658209]. UniProt SUBUNIT: [file:human/SLC1A1/SLC1A1-uniprot.txt "Homotrimer"].

## Physiological roles

1. Epithelial (kidney/intestine) reabsorption of glutamate/aspartate — the dominant role in humans:
   - [PMID:21123949 "SLC1A1 is the major renal transporter of glutamate and aspartate in humans"]; apical proximal tubule: [PMID:21123949 "In normal human kidney, SLC1A1 was distributed at the apical surface throughout the proximal tubule"].
   - [PMID:33658209 "It is the major glutamate and aspartate transporter outside of the central nervous system, including kidneys and intestines"].
   - Loss of function → dicarboxylic aminoaciduria (DCBXA, MIM:222730), autosomal recessive; variants R445W and I395del [PMID:21123949 "These mutations of conserved residues impeded or abrogated glutamate and cysteine transport by SLC1A1 and led to near-absent surface expression in a canine kidney cell line"].
2. Neuronal: somatodendritic glutamate transporter; buffers synaptic/perisynaptic glutamate (minor vs EAAT2). Immunolocalization: [PMID:9409715 "intense labeling of neuronal somata, dendrites, fine-caliber fibers and puncta"]; glia-negative: [PMID:9409715 "astrocytes were not co-labeled for EAAC1"]. Excluded from presynaptic membranes: [PMID:33658209 "excluded from presynaptic membranes"].
3. Neuronal cysteine uptake → glutathione / antioxidant defense: EAAT3 is the major neuronal Na+-dependent cysteine route: [PMID:21123949 "Neurons use sodium-dependent cysteine uptake as the major route for cysteine uptake (80%-90% of total uptake), most of which is handled by SLC1A1"]; [PMID:33658209 "transport cysteine, which is a rate-limiting intermediate in the biosynthesis of the antioxidant glutathione"]. NOTE: EAAT3 supplies the cysteine substrate; it does not itself catalyse any glutathione-biosynthesis step (GCL/GSS do). So GO:0006750 glutathione biosynthetic process is a substrate-supply/upstream role, not participation → over-annotation. Likewise superoxide metabolic process, neuron apoptosis protection are downstream of transport.

## Regulation / interactions

- ARL6IP5 / GTRAP3-18 (JWA): negative modulator of EAAT3 glutamate uptake [PMID:12562531 "GTRAP3-18 (JWA, Arl6ip5) is a novel protein that interacts with EAAT3 and negatively modulates EAAT3-mediated glutamate uptake"]. UniProt: "Negatively regulated by ARL6IP5."
- Caveolin-1: negative regulator, forms complexes with EAAT3 [PMID:26690923 "caveolin-1 is a powerful negative regulator of the excitatory glutamate transporters EAAT1, EAAT2, EAAT3, and EAAT4"].
- Numb: clathrin adaptor directing EAAT3 trafficking via YVNGGF (YxNxxF) motif [PMID:27358480 "Numb ... directly binds the YVNGGF motif and regulates the localization of EAAT3"]; EAAT3 "localizes primarily within the cell and at the apical plasma membrane" — intracellular recycling-endosome pool.
- Many PDZ scaffolds (DLG1-4/PSD-95, GRIP1/2, PDZK1, NHERF2/4, MPDZ, MAGI1/2, PATJ, TJP1, WHRN) and RNF5, RTN2, SORCS2 (UniProt SUBUNIT/INTERACTION). These are captured as regulation/trafficking context; bare GO:0005515 protein-binding rows are uninformative and removed per policy.

## Disease
- DCBXA (MIM:222730) — the established LoF phenotype [PMID:21123949].
- SCZD18 susceptibility (MIM:615232) — 9p24.2 deletion upstream of SLC1A1 [UniProt DISEASE; PMID:21982423, PMID:23341099]. Regulatory/dosage, not a transporter-function claim.

## Localization summary
Core: plasma membrane (GO:0005886), apical plasma membrane in epithelia (GO:0016324).
Non-core (genuine but peripheral): somatodendritic/synaptic neuronal compartments (soma,
dendrite/spine/shaft, perikaryon, axon terminus, synapse, perisynaptic), endosomal
recycling pool (early/late/recycling endosome membrane), membrane raft/caveolae,
cell surface, urinary extracellular exosome (HDA, [PMID:19056867 "Normal human urine contains large numbers of exosomes"]).
"Active in cytoplasm" is misleading (the transport activity is at the PM).
Glial cell projection ISS is at odds with the neuronal/epithelial expression and
Shashidharan's astrocyte-negative data → over-annotation (ortholog transfer).

## Annotation decisions (headline)
- Core MF: high-affinity L-glutamate transmembrane transporter activity (GO:0005314),
  glutamate:sodium symporter activity (GO:0015501), L-aspartate transmembrane transporter
  activity (GO:0015183), L-cysteine transmembrane transporter activity (GO:0033229).
- TOO_GENERAL: symporter activity (GO:0015293), amino acid transport (GO:0006865),
  import into cell (GO:0098657), cell periphery (GO:0071944) — all entailed by accepted specifics.
- MODIFY membrane (GO:0016020) → plasma membrane (GO:0005886).
- REMOVE: all bare protein binding (GO:0005515) rows (IntAct/IPI + MGI) per protein-binding policy.
- MARK_AS_OVER_ANNOTATED: Ensembl ortholog-projected behavioral/pharmacological/physiological
  phenotypes (response to amphetamine/morphine/cocaine, grooming/locomotory/motor/adult/exploration
  behavior, memory, conditioned place preference, heart-rate regulation, dopamine signaling/metabolism,
  gene expression, cytokine signaling, neurogenesis, brain/retina development, synapse organization,
  glutamate receptor signaling, neuron apoptosis +/- reg); downstream metabolic terms (glutathione
  biosynthetic process, superoxide metabolic process, zinc homeostasis/transport); BBB terms
  (transport across/maintenance of BBB, blood vessel morphogenesis); is_active_in cytoplasm;
  glial cell projection; presynapse.

## 2026-12-29 re-audit of the negative calls (REMOVE / MARK_AS_OVER_ANNOTATED)

36 `MARK_AS_OVER_ANNOTATED` rows; the 35 `REMOVE`s are all bare `GO:0005515`. This is the clearest instance in
the sweep of one error repeated at scale, and also the clearest case of **a single boilerplate reason covering
rows that split on the term**.

### Two sentences carried 23 of the 36 marks

> **A** *"Reflects the physiological consequences of EAAT3-mediated amino-acid transport (and its loss in KO mice)
> rather than a step the transporter itself carries out. Pleiotropic/indirect; over-annotation for the molecular
> transporter."*
> **B** *"Downstream, pleiotropic phenotype of altered neuronal glutamate/cysteine handling rather than **a
> molecular function the transporter performs**; an IEA ortholog projection of a KO phenotype. Over-annotation for
> a transporter."*

Both judge **biological-process** rows by whether the gene performs a molecular function, which `involved_in` has
never required, and *"over-annotation for a transporter"* would exclude transporters from the processes their
transport serves. The donor scan settles the factual half: **33 of 36 marked rows have an experimental rodent
donor**, almost all IMP, and the donors are overwhelmingly dedicated EAAC1 studies **with the gene in the title** —
*"OCD candidate gene SLC1A1/EAAT3 impacts basal ganglia-mediated activity and stereotypic behavior"*,
*"Glutamate transporter type 3 knockout leads to decreased heart rate"*, *"EAAC1 gene deletion reduces adult
hippocampal neurogenesis"*, *"Glutamate transporter type 3 participates in maintaining morphine-induced
conditioned place preference"*.

### The comparator check refuted the glutathione call in one query

`GO:0006750 glutathione biosynthetic process` was marked with a careful participation argument — the synthetic
steps belong to GCL and GSS, and EAAT3 only imports cysteine. That reasoning predicts transporters are absent from
the term. Experimentally evidenced annotations in human/mouse/rat (**44 hits**) include the enzymes (GCLC, GCLM,
GSS, GGT1, HAGH, MGST2), the regulators (NFE2L2, EIF2AK3) — **and three substrate transporters: `Slc7a11` by IMP,
`Slc1a1` and `Slc1a2` by IDA.** xCT is the canonical member and this gene's two siblings sit beside it. The donor
names exactly those two: *"The glutamate transporters EAAT2 and EAAT3 mediate cysteine uptake in cortical neuron
cultures"*. → `KEEP_AS_NON_CORE`.

### One reason, five BBB rows, three different answers

The five blood-brain-barrier rows all got *"Supported only by NAS statements in BBB review articles and ISS
ortholog transfer... EAAT3 is not a recognized BBB-endothelial transporter"*. Two of them have a mouse IMP from
[PMID:25350110], *"EAAC1 gene deletion increases neuronal death and blood brain barrier disruption after transient
cerebral ischemia in female mice"*, whose full text is cached — IgG extravasation, CD31 staining, and an NAC
rescue of both. That full text also contains the sentence that **vindicates the instinct behind the reason while
refuting its verdict**:

> *"EAAC1 is not known to be expressed in any blood vessels and EAAC1 gene deletion mice and wild-type mice had
> similar gross cerebral vasculature."*

- **`maintenance of blood-brain barrier` → `KEEP_AS_NON_CORE`.** The term records that losing the gene degrades
  barrier maintenance; it never required the gene to sit in the endothelium. A neuron whose glutathione supply
  fails can compromise the barrier from outside it.
- **`blood vessel morphogenesis` → mark stands.** What was measured is adult, injury-induced *disorganization*,
  and baseline vasculature was indistinguishable between genotypes. A developmental term for adult barrier
  breakdown.
- **`transport across blood-brain barrier` (×3) → mark stands.** These are **the only three of the 36 rows with no
  experimental donor at all**; they rest on NAS from review articles, and the term asserts the protein itself
  carries something across a barrier it is not in.

The same split logic resolved zinc: two papers titled *"EAAC1 gene deletion alters zinc homeostasis"* support
`intracellular zinc ion homeostasis` (**raised** — altered zinc handling in a knockout is what a homeostasis term
records, via glutathione's zinc buffering), while `zinc ion transmembrane transport` **stands marked**, because
nothing shows EAAT3 carrying zinc and zinc's documented relationship to it is inhibitory.

### A sign inversion

**`GO:0051402 neuron apoptotic process` → `MODIFY` → `GO:0043524`.** Every EAAC1 deletion study in the donor set
reports *more* neuronal death without the transporter: *"Decreased cysteine uptake by EAAC1 gene deletion
exacerbates neuronal oxidative stress and neuronal death after traumatic brain injury"*. An `involved_in` row on
the apoptotic process says the gene helps kill neurons; the evidence says it protects them. The counterpart term
is already on this gene and is raised to non-core here. (Same shape as PRNP `GO:0051402` earlier in this sweep.)

### Two reasons contradicted by their own donors

- **`glial cell projection`.** The reason: *"Contradicted by immunolocalization showing EAAC1 is neuronal and that
  astrocytes are not labeled."* The donor is an IDA from [PMID:9542890], titled *"EAAC1 ... **is localized to
  astrocytes** and gabaergic neurons besides pyramidal cells in the rat cerebral cortex"* — the immunolocalisation
  reports the glial signal, it does not deny it. There is a real disagreement in this literature; recording the
  conflict is honest, asserting one side was not.
- **`presynapse`.** Called *"An ISS ortholog transfer"*; the donor is an IDA from [PMID:10701825], *"Differential
  synaptic localization of the glutamate transporter EAAC1..."* — a study whose whole subject is where EAAC1 sits
  relative to the synapse. The presynaptic pool also has a rationale the same donor set supports: EAAC1 in
  GABAergic neurons supplies glutamate for GABA synthesis, a presynaptic job.

### Marks that stand (7) and one policy fix

`superoxide metabolic process` (the chemistry is right — cysteine supply feeds glutathione-dependent defence
against peroxides, not superoxide dismutation; a response-to-oxidative-stress term is what the donor supports and
this review carries none, which is a gap to propose rather than a MODIFY to improvise), `blood vessel
morphogenesis`, `zinc ion transmembrane transport`, the three `transport across blood-brain barrier` rows, and
`retina development in camera-type eye` — whose donor, *"Edaravone suppresses retinal ganglion cell death in a
mouse model of normal tension glaucoma"*, uses the EAAC1-null mouse **as the model** while the drug is the
subject, and **is GO's only annotation from that paper**.

`GO:0005737 cytoplasm` `is_active_in` → **`TOO_GENERAL`** per `projects/CYTOPLASM.md`, with the policy's test met
rather than assumed: the review asserts `GO:0055037 recycling endosome` with the same qualifier, and I verified in
QuickGO — with plasma membrane, dendrite and neuronal cell body as negative controls — that recycling endosome is
under cytoplasm while those three are not. Not `MODIFY`: the transport happens at the plasma membrane and the
intracellular pool is a Rab11-dependent trafficking reservoir, as its own donor describes.

### Outcome

27 `KEEP_AS_NON_CORE`, 7 `MARK_AS_OVER_ANNOTATED`, 1 `MODIFY`, 1 `TOO_GENERAL`; 17 new references, 2 source
defects, 223 quotes verifying, `just validate` ✓ 2 warnings (unchanged from baseline).
