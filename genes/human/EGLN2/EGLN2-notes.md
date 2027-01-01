# EGLN2 (PHD1 / HPH-3 / EIT-6) review notes

UniProt Q96KS0. One of the three HIF prolyl-4-hydroxylases. 46 GOA rows, only
six of them bare protein binding, so nearly the whole set is substantive.
Reviewed alongside HIF1AN to complete the `hif_oxygen_sensing` module's gene
coverage. All 14 cited publications are cached.

No provider deep research exists for this gene and none was generated:
perplexity is not configured in this environment, and the asta run attempted for
HIF1AN in the same session returned 20 papers with no connection to the gene, so
it was not repeated here. Everything below comes from the cached publications and
the UniProt record.

## Core activity

PHD1 hydroxylates conserved prolines in the oxygen-dependent degradation domains
of HIF-1alpha and HIF-2alpha, creating the hydroxyproline that the von
Hippel-Lindau ubiquitin ligase complex recognises.

- The family and its catalytic site
  [source: PMID:11595184 "In mammalian cells, we show that the HIF-prolyl hydroxylases are represented by a series of isoforms bearing a conserved 2-histidine-1-carboxylate iron coordination motif at the catalytic site."].
- The oxygen-sensor argument, made on recombinant enzyme
  [source: PMID:11595184 "Direct modulation of recombinant enzyme activity by graded hypoxia, iron chelation, and cobaltous ions mirrors the characteristics of HIF induction in vivo, fulfilling requirements for these enzymes being oxygen sensors that regulate HIF."].
- Mechanism, on PHD1 specifically
  [source: PMID:12039559 "Mutation of the arginine proposed to bind 2-oxoglutarate and of the 2His-1-carboxylate iron(II) binding motif in PHD1 dramatically reduces its activity. The source of the oxygen of the product alcohol is (>95%) dioxygen."].
- The degradative consequence
  [source: PMID:11595184 "Recent studies have defined posttranslational modification by prolyl hydroxylation as a key regulatory event that targets HIF-alpha subunits for proteasomal destruction via the von Hippel-Lindau ubiquitylation complex."].

## Why GO:0031545 is kept at full strength, not treated as a parent term

`GO:0160082` hypoxia-inducible factor-proline dioxygenase activity is the
HIF-specific term, and `GO:0031545` peptidyl-proline 4-dioxygenase activity is
its parent. The parent is not redundant here, because PHD1 has substrates that
are not HIF-alpha subunits:

- IKKbeta, hydroxylated in its activation loop
  [source: PMID:17114296 "Within its activation loop, IKKbeta contains an evolutionarily conserved LxxLAP consensus motif for hydroxylation by prolyl hydroxylases (PHDs)."]
  [source: PMID:17114296 "Conversely, overexpression of PHD-1 decreases cytokine-stimulated NFkappaB reporter activity, further suggesting a repressive role for PHD-1 in controlling the activity of NFkappaB."].
- Cep192, hydroxylated at Pro1717
  [source: PMID:23932902 "We show that PHD1 function is required for centrosome duplication and maturation through modification of the critical centrosome component Cep192. Importantly, PHD1 is also required for primary cilia formation. Cep192 is hydroxylated by PHD1 on proline residue 1717."].
- UniProt also lists ATF4 among the targets, recognised through a LXXLAP motif.

So the two terms say different things and both are accepted. By the same logic
`GO:0005506` iron ion binding and `GO:0016705` (generic oxidoreductase) *are*
uninformative once the specific terms are on the record, and are marked
`TOO_GENERAL`; `GO:0016706` is kept, because the 2-oxoglutarate dependence is a
separately measured property rather than a vaguer restatement.

## Localisation: PHD1 is the nuclear isoform

This is one of the better-established facts about the gene and it separates PHD1
from its paralogs.

- [source: PMID:12615973 "Three-dimensional 2-photon confocal fluorescence microscopy showed that PHD1 was exclusively present in the nucleus, PHD2 and FIH-1 were mainly located in the cytoplasm and PHD3 was homogeneously distributed in cytoplasm and nucleus."]
- A mechanism for it
  [source: PMID:19339211 "PHD1 possessed at least one nuclear localization signal (NLS), and PHD2 contained a region as essential for nuclear export in their N-terminal region."]
- And on first characterisation
  [source: PMID:11850811 "Here we report the identification and initial characterization of EIT-6 (Estrogen Induced Tag-6), a novel nuclear protein and a new member of the evolutionarily conserved SM-20 family of growth regulatory immediate-early genes."]

This leaves the single `GO:0005737` cytoplasm row (IBA) in tension with the
literature. It is kept as non-core rather than challenged: disputing a PAINT row
means arguing with the node placement, which needs the tree extract from
`just phylo`, and that was not run for this review. The plausible reading is
that the family-level cytoplasmic claim holds at the ancestral node while this
paralog has become nuclear — a question for a family review, not a verdict to
assert from here.

## Two rows that over-read their source

**`GO:0030520` estrogen receptor signaling pathway (NAS, PMID:11850811).** The
cited paper is a SAGE screen for estrogen- and tamoxifen-regulated genes, and
what it establishes is that PHD1 sits *downstream* of the receptor
[source: PMID:11850811 "EIT-6 appears to be a direct transcriptional target of the estrogen receptor and constitutive expression of EIT-6 promotes colony growth in human breast cancer cells."].
Being a transcriptional target of a pathway is not participating in it: the gene
is the thing the pathway acts on, and nothing in the paper shows PHD1 doing any
of the work of estrogen receptor signalling. The authors' own claim is about
estrogen-induced cell growth, which is annotated separately as `GO:0001558` and
is kept (as non-core — it rests on constitutive overexpression in one breast
cancer line). Marked over-annotated with a `WRONG_TERM` / `CHECK` source defect;
not removed, because only the abstract is cached and a feedback role on receptor
signalling cannot be excluded from it.

**`GO:0045454` cell redox homeostasis (IDA, PMID:11595184).** Nothing in that
paper concerns maintenance of the cellular redox environment. Its redox-adjacent
content is the use of iron chelation and cobaltous ions as tools to modulate
enzyme activity, which is the likely source of the row. Consuming O2 and
ascorbate in a catalytic cycle is not maintaining cellular redox state. Marked
over-annotated with a `SUSPECTED` defect and a check request, deliberately
weaker than the estrogen one, because the curator read a full text that is not
available here.

## Proposed additions

- **`GO:0010824` regulation of centrosome duplication** (IDA, PMID:23932902).
  PHD1 installs the hydroxyproline that SCF(Skp2) reads, so Cep192 is degraded
  and centriole duplication and centrosome maturation are set by its levels;
  PHD1 does the work of the regulation rather than being its substrate. The
  comparator check returns positives, so the absence on this gene is meaningful:
  the term and its descendants carry 123 human annotations, including PLK4 (IDA
  and IMP) and the SCF substrate-recognition subunit CCNF — both enzymes or
  adaptors that control centrosome duplication by modifying or degrading a
  centrosome component, the same role PHD1 occupies. EGLN2 carries no cell-cycle
  or centrosome term at all and appears in no GO-CAM
  (`gocams/index.tsv` has no entry for it). UniProt states the mechanism
  directly in its curated FUNCTION text.
- **`GO:1902072` negative regulation of hypoxia-inducible factor-1alpha
  signaling pathway** (IC). The same gap found for HIF1AN in this batch, and the
  same comparator settles it: EGLN1 carries the term by IDA from PMID:16956324,
  while EGLN2 has four EXP rows for HIF-proline dioxygenase activity and no
  HIF-pathway process term. It is in a different branch from the kept
  `GO:0045732`, which states the catabolic consequence rather than the pathway.

## Other calls

- `GO:0019826` oxygen sensor activity is kept as non-core, the same call made for
  HIF1AN in this batch: the evidence is direct and the term is a fair reading of
  the biology, but it restates the oxygen-dependence of a reaction that the
  hydroxylase terms already name.
- `GO:0043523` regulation of neuron apoptotic process is kept as non-core.
  PMID:19587290 shows iron chelators protect neurons specifically by inhibiting
  PHD1, independently of HIF and CREB
  [source: PMID:19587290 "iron chelation protects, rather unexpectedly, by inhibiting the hypoxia-inducible factor prolyl 4-hydroxylase isoform 1 (PHD1)"],
  but the relevant substrates were not identified, so this is a physiological
  consequence rather than a function.
- `GO:0031418` L-ascorbic acid binding is an InterPro2GO inference with no
  measurement on PHD1. Ascorbate dependence is well established for this enzyme
  family, so the inference is sound, but it is a maintenance cofactor rather than
  part of the catalytic cycle: kept as non-core.
- The six bare `GO:0005515` rows are removed per the protein-binding policy. Four
  name HIF1A, whose relationship to PHD1 is stated informatively by the
  hydroxylase terms; three come from the LIMD1 scaffold study
  (PMID:22286099), which is mechanistically interesting but whose complex and
  scaffold relationships a bare binding row does not record.
