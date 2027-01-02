# RAD52 (S. cerevisiae, P06778, YML032C) — curation notes

Reviewed for the yeast DNA-repair / chromatin cohort (issue 3963). The partner
subunits MRE11, RAD50 and SAE2 are already reviewed in this repository, and RAD51
is under review in a separate branch; judgments on shared rows (mitochondrial DNA
repair, mitochondrion, telomere recombination) are kept consistent with the MRE11
and RAD50 reviews.

No provider deep research could be generated in this environment (no Perplexity or
OpenAI key is present), so the synthesis below is my own reading of the cached
publications. The machine-fetched SGD curated gene description is in
`RAD52-deep-research-sgd.md` and is treated as an external, uncited source; its
claims are checked against primary papers here.

## What the protein is

471 aa, nuclear, 1080 molecules/cell in log phase
[source: file:yeast/RAD52/RAD52-uniprot.txt "Present with 1080 molecules/cell in log phase SD medium."].
UniProt states the function plainly
[source: file:yeast/RAD52/RAD52-uniprot.txt "Involved in DNA double-strand break (DSB) repair and recombination."]
and
[source: file:yeast/RAD52/RAD52-uniprot.txt "Promotes the annealing of complementary single-stranded DNA and by stimulation of the RAD51 recombinase."].
It belongs to the RAD52 family (PANTHER PTHR12132, Pfam PF04098 Rad52_Rad22,
NCBIfam TIGR00607, InterPro IPR004585/IPR007232) and has an N-terminal structured
DNA-binding half with two MobiDB-lite disordered regions (166–251, 417–471) in the
C-terminal third. The entry records three isoforms produced by alternative
initiation at Met-1, Met-5 and Met-7
[source: file:yeast/RAD52/RAD52-uniprot.txt "Produced by alternative initiation at Met-5 of isoform 1."];
none of the GOA rows is isoform-scoped, and no isoform-specific function has been
reported, so no `isoform:` qualifiers are used in the review.

The SGD description adds the oligomeric state and a cell-cycle regulation claim
[source: file:yeast/RAD52/RAD52-deep-research-sgd.md "forms a homodecameric ring; phosphorylation by Cdc28p in G2/M phase promotes Rad52p ring interaction that leads to superstructure formation"].
The ring is corroborated by the cached PDB entry on the UniProt record (8G3G, cryo-EM,
chains A–J = ten protomers of residues 1–471), so the decamer claim is sound; the
Cdc28 superstructure claim is not traceable to any paper in this gene's GOA set and
is recorded only as a question, not as an annotation.

## Core activities

**ssDNA annealing.** This is the biochemical activity the protein is named for
[source: PMID:11606529 "In vitro, Rad52 binds to single- and double-stranded DNA and promotes annealing of complementary single-stranded DNA."].
Both ends of the protein contribute: the N-terminal two thirds carries the main
DNA-binding and annealing function, and a second C-terminal DNA-binding region
contributes to efficient annealing in the yeast protein specifically
[source: PMID:27362509 "the N-terminal two thirds of both yRad52 and hRAD52 is essential for binding to and annealing ssDNA"],
[source: PMID:27362509 "the C-terminal region of yRad52, but not of hRAD52, is involved in ssDNA annealing"].
Rad59 has annealing activity of its own but cannot substitute in vivo
[source: PMID:11606529 "this activity is insufficient to promote strand annealing in vivo in the absence of Rad52"],
which is why Rad52, not Rad59, carries the annealing annotations.

**Rad51 recombination mediator (RPA displacement).** The second core activity, and
the one that distinguishes budding-yeast Rad52 from its human homolog
[source: PMID:27362509 "Yeast Rad52 (yRad52) has two important functions at homologous DNA recombination (HR); annealing complementary single-strand DNA (ssDNA) molecules and recruiting Rad51 recombinase onto ssDNA (recombination mediator activity)."].
In vivo, mediator mutants fail to assemble Rad51
[source: PMID:11459983 "mediator gene mutants display defects in Rad51 assembly after DNA damage and during meiosis"],
and the requirement differs between mitosis and meiosis
[source: PMID:11459983 "In meiosis, both Rad52 and Rad55/57 are required, whereas either Rad52 or Rad55/57 is sufficient to promote assembly of Rad51 in irradiated mitotic cells."].
The activity is reconstituted in vitro across species boundaries
[source: PMID:27362509 "yRad52 can load human Rad51 (hRAD51) onto ssDNA complexed with yeast RPA in vitro"],
and it depends on the C-terminal Rad51-binding region plus a functional Rad52–RPA
interaction, i.e. on exactly the two contacts the IPI rows report (Rad51 = P25454,
RFA2 = P26754). The complex is recorded in UniProt
[source: file:yeast/RAD52/RAD52-uniprot.txt "Part of a complex that includes RAD51, RAD52 and RAD59."]
and was first described genetically
[source: PMID:7624345 "the x-ray sensitivity of rad55 and rad57 mutant strains is suppressible by overexpression of RAD51 or RAD52"].

The two activities are separable. Lao et al. used the Rad52-independence of Dmc1 to
show an annealing function acting after strand invasion
[source: PMID:18313389 "This activity resides in the N-terminal region of Rad52, which can anneal complementary DNA strands, and is independent of its Rad51-assembly function."].

## Processes

- **DSB repair by HR, and the surprise about spontaneous HR.** Lettier et al.
  separated the two by allele class
  [source: PMID:17096599 "we describe a class of rad52 mutants that are fully proficient in inter- and intra-chromosomal mitotic HR, yet at the same time fail to repair DNA DSBs"].
  Read carefully, that paper's headline conclusion is about the *lesion* that
  initiates spontaneous mitotic HR, not about whether Rad52 is needed for DSB
  repair — class C alleles are DSB-repair dead, which is what the GO:0000724 IMP row
  rests on.
- **Break-induced replication.** Absolute requirement
  [source: PMID:17096599 "we did not recover any transformants that result from BIR in the absence of Rad52"],
  quantified in the same passage as a 4,000-fold drop in rad52Δ
  [source: PMID:17096599 "the efficiency of BIR in this assay is reduced at least 4,000-fold in rad52Δ strains"].
- **Single-strand annealing.** The pathway that most directly reads out the annealing
  activity; Rad59 augments it
  [source: PMID:11606529 "Rad59 appears to augment the activity of Rad52 in strand annealing."].
- **Meiotic joint molecules.** Post-invasion role in both crossover and non-crossover
  pathways
  [source: PMID:18313389 "Rad52 promotes postinvasion steps of both crossover and noncrossover pathways of meiotic recombination in Saccharomyces cerevisiae"].
- **Telomere recombination.** Essential for telomerase-independent survivors
  [source: PMID:11238918 "RAD52 is essential for the generation of both types of survivors."],
  but only a minor contributor to Y' recombination while telomerase is present
  [source: PMID:25822194 "deletion of RAD52 modestly reduces such recombination"]. Both rows
  are about the same process at different telomerase states, so both are kept.
- **Postreplication repair / damage tolerance.** Old but clean genetics
  [source: PMID:7038396 "the rad18 and rad52 mutants show great inhibition while the rev3 mutation does not affect postreplication repair"];
  the recombinational arm of damage tolerance, hence non-core.
- **Sister-chromatid recombination.** Damage-induced only
  [source: PMID:24190138 "The rad52-1 mutation does not affect spontaneous sister chromatid recombination but greatly reduces the frequency of UV induced sister chromatid recombination."].
  GOA files this paper under GO:0000724; the distinction (UV-induced yes,
  spontaneous no) is worth keeping in the row's reason because it is the same
  spontaneous-versus-induced split that PMID:17096599 later made with alleles.
- **Small-fragment-driven gene amplification.** Rad52-dependent in an engineered
  oligonucleotide assay
  [source: PMID:23271978 "SFDA was completely dependent on Rad52 function both in the absence and in the presence of an induced DSB"],
  by annealing rather than invasion
  [source: PMID:23271978 "SFDA is Rad51 independent, but requires Rad52 and Rad59"].
  A downstream consequence of the annealing activity, not a dedicated function.

## Where the review disagrees with GOA

**`GO:0005739` mitochondrion (IEA, GO_REF:0000108) is not supported.** This row is
GO's inter-ontology logical inference from the `GO:0043504` mitochondrial DNA repair
IMP row, and that IMP comes from a paper that tested mitochondrial localisation
directly and reported it for Rad51p and Rad59p only
[source: PMID:26540255 "In this study, we have shown that the HR proteins Rad51p and Rad59p localize to the matrix of the mitochondria."].
The reason is that the protease protection assay was only ever run on the tagged
Rad51 and Rad59 strains
[source: PMID:26540255 "200μg of isolated mitochondria were used in each protease protection assay for both the ASY092 (Rad51-HA) and ASY127 (Rad59-HA) strains."],
so Rad52p localisation was never assayed, rather than assayed and found negative.
The authors do credit Rad52p with a role in mitochondrial break repair
[source: PMID:26540255 "This is the first study to demonstrate that Rad51p, Rad52p, and Rad59p impact the repair of specific mtDNA lesions."],
though the molecular readout in rad52Δ was wild-type
[source: PMID:26540255 "Surprisingly, in contrast to the genetic data, the proportion of the cut COX2 signal converted to deletion product, 55.9%"].
So the genetic requirement (fewer respiring colonies after a mtDNA break) stands and
`GO:0043504` is kept as non-core, but a `located_in mitochondrion` claim for the
Rad52 protein has no localisation evidence behind it — marked over-annotated rather
than removed, since the inference is a valid one from a row that is itself sound.

**`GO:0000150` DNA strand exchange activity (IDA) is an over-annotation.** Bi et al.
did measure strand exchange by purified yeast Rad52
[source: PMID:15205482 "indicate that the strand-exchange activity measured in vitro reflects a biologically significant property of Rad52 protein"],
but the reaction's dependence on base composition
[source: PMID:15205482 "the yield of strand-exchange reactions was proportional to the fractional A.T content of the DNA substrates"]
is what one expects if it proceeds by annealing transiently melted duplex rather than
by recombinase-style invasion, and the same paper frames Rad52's in vivo relationship
to Rad51 as auxiliary
[source: PMID:15205482 "both yeast and human Rad52 proteins play auxiliary roles with RPA in the action of Rad51"].
In the cell, Rad51 is the dedicated strand-exchange enzyme and Rad52 is what loads it.
This is the "real in vitro activity of unknown in vivo relevance" tier, so
`MARK_AS_OVER_ANNOTATED`, not `REMOVE`: the measurement is not disputed.

**Eleven bare `GO:0005515` rows are removed** under the project's protein-binding
policy. The interactions are real and every one of them is captured by a more
informative annotation or is itself a regulatory story: Rad51 (P25454) and RFA2
(P26754) are the mediator reaction (`GO:0140619`, `GO:0000730`); Rad59 (Q12223) is the
annealing partner; SMT3 (Q12306) is Rad52 SUMOylation; CDC48 (P25694) and UFD1
(P53044) are the segregase that limits the Rad52–Rad51 interaction
[source: PMID:23624404 "By acting on the Rad52-Rad51 complex, Cdc48 curbs their physical interaction and displaces the proteins from DNA."].
Removal does not mean the interactions are false.

**Three rows are too general** given what the review asserts: `GO:0000723` telomere
maintenance (IBA) against the `GO:0000722` rows, and `GO:0006281` DNA repair and
`GO:0006310` DNA recombination (both InterPro IEA) against the specific DSB-repair
and recombination terms.

## Localisation

Nucleus, with the functionally interesting resolution being the repair focus:
[source: PMID:11459964 "Rad52-GFP relocalizes from a diffuse nuclear distribution to distinct foci"],
[source: PMID:11459964 "Rad52 foci are formed almost exclusively during the S phase of mitotic cells"],
[source: PMID:11459964 "our data indicate that each Rad52 focus represents a center of recombinational repair capable of processing multiple DNA lesions"].
The foci were later shown to be at breaks
[source: PMID:12766777 "we demonstrate for the first time that Rad52 DNA repair foci and DSBs colocalize"],
and to serve several breaks at once
[source: PMID:12766777 "Rad52 foci are centres of DNA repair capable of simultaneously recruiting more than one DSB"],
which supports both `GO:0000228` nuclear chromosome (IDA) and the `GO:0035861` site of
double-strand break IBA row. The nucleus is not under the root-organelle policy and is
specific enough to keep as it stands; no sub-nuclear `NEW` row is added because the
focus is a transient assembly rather than a standing compartment, and `GO:0035861`
already names it.

## Not proposed

No `NEW` rows. GOA's coverage of this gene is already dense and every activity I can
support (annealing, mediator/adaptor, ssDNA binding, SSA, HR, BIR, recombinase
assembly, meiotic joint molecules, telomere recombination) already has a row. Two
things I considered and rejected:

- `GO:0033061` DNA recombinase mediator complex fits Rad52–Rad59 by its definition,
  but the term's own comment frames it around Rad51 paralogs ("Many paralogs of Rad51
  act as recombinase mediators"), and no cached paper here asserts the Rad52
  complex is that complex. Raised as a question instead.
- **Correction (2026-12-22, PR review follow-up).** An earlier draft of this review
  claimed GO has no molecular-function term for recombinase loading and raised minting
  one as a question. That was wrong: `GO:0140619` **DNA strand exchange activator
  activity** ("Binds to and increases a DNA strand exchange activity") already exists,
  is not obsolete, and is what this repository uses for the same RAD51-mediator role in
  human BRCA2, XRCC3, RAD51B and RAD51D. Checked against the live ontology, it sits
  under `GO:0098772` molecular function regulator activity / `GO:0008047` enzyme
  activator activity, i.e. a sibling branch of `GO:0030674` (`GO:0060090` molecular
  adaptor activity) rather than a descendant, so the `GO:0030674` IBA row is a lateral
  MODIFY to `GO:0140619` and `core_functions[1]` now carries `GO:0140619` directly. The
  ontology question has been dropped; the `GO:0033061` complex question above stands.
