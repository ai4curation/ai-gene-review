# C1QL3 (Complement C1q-like protein 3 / CTRP13, Q5VWW1) research notes

## Summary

C1QL3 is a 255-residue secreted protein (signal peptide 1-20, mature chain 21-255) of the
C1q/TNF superfamily, placed by PANTHER in the cerebellin/C1q-like synaptic-organiser family
PTHR22923 (subfamily SF96, with mouse C1ql3 Q9ESN4; InterPro IPR050822 "Cerebellin Synaptic
Organizer", C1q domain IPR001073, collagen repeat IPR008160). Domain layout from the UniProt
record: a short Cys-containing N-terminal region, a collagen-like Gly-Pro stretch (61-111,
disordered, Pro-biased 75-89) and a globular C1q (gC1q) domain (122-255).

**Every human GOA row is non-experimental.** Five IBA rows from GO_Central (GO_REF:0000033,
two PANTHER nodes) and seven IEA rows: six Ensembl-Compara transfers from mouse C1ql3
(GO_REF:0000107, donor UniProtKB:Q9ESN4 / ensembl:ENSMUSP00000056188) and one combined-IEA
location row (GO_REF:0000120). There are no PMID-backed rows, no ND rows, no Reactome rows
and no GO-CAM for the gene, so nothing was cached from GOA; every publication cited in the
review was fetched for it.

## Key papers

- **PMID:21262840** (Bolliger 2011, PNAS; abstract only cached). Biochemical identification of
  BAI3/ADGRB3 as the receptor: "all four C1ql proteins bind to the extracellular
  thrombospondin-repeat domain of BAI3 with high affinity", mediated by the globular C1q
  domains. Sub-micromolar recombinant C1ql *decreased* synapse density in cultured neurons,
  blocked by the BAI3 TSR fragment. Source of the mouse MGI rows GO:0050807 (regulation of
  synapse organization, IDA) and GO:0005576 (extracellular region, IDA), and of the IntAct /
  UniProt GO:0005515 rows with UniProtKB:O60242 (human ADGRB3).
- **PMID:25752542** (Ressl 2015, Structure; abstract only cached). Crystal structures of the
  gC1q domains of C1QL1, C1QL2 and C1QL3: "Each structure is a trimer, with each protomer
  forming a jelly-roll fold", four Ca2+ sites on the trimeric axis, and "C1QL trimers may
  assemble into higher-order oligomers". Source of the mouse IntAct GO:0042802 row
  (self-interaction, Q9ESN4 with Q9ESN4) that Ensembl transfers to human. The abstract does
  not state which species' C1QL3 was crystallised; PDB 4QQH is the representative structure
  for PTHR22923 in the InterPro metadata cached here, which also does not give the species,
  so no species claim is made in the review.
- **PMID:40316654** (Miao 2025, Commun Biol; full text). 2.8 A cryo-EM structure of the
  **mouse** C1ql3 gC1q trimer with the BAI3 N-terminal domain: "The structure reveals a
  hexameric configuration, where C1ql3 forms a central homotrimer that effectively captures
  three BAI3 molecules" (3:3 stoichiometry, Ca2+-mediated interfaces). The BAI3 NTD is an
  atypical CUB domain. Cell-surface staining on HEK293T: "Our results confirm that C1ql3 binds
  to BAI3 but not to BAI1"; interface mutants on both sides abolish binding. The authors
  propose, as a hypothesis, a hexagonal lattice and note "our findings indicate that C1qls may
  cluster synaptic BAI adhesion-GPCRs". They are explicit that the structure says nothing
  about signalling potency. "the BAI-binding residues of C1ql3 are fully conserved in the three
  other C1ql isoforms".
- **PMID:27478018** (Martinelli 2016, Neuron; full text). **Mouse** loss of function.
  Knockdown of C1ql1-3 in cultured hippocampal neurons lowers VGluT1 puncta with no change in
  VGAT puncta; "We conclude from these experiments that C1ql genes promote excitatory synapse
  density in cultured neurons, and exhibit an increase in expression upon synaptic silencing".
  Constitutive KO: "We found that C1ql3 KO mPFC had a significant partial reduction in
  excitatory synapse density, whereas inhibitory synapse density was unchanged"; BLA-specific
  conditional deletion "causes a loss of nearly all of the BLA output synapses in the mPFC and
  the N. accumbens"; fear-memory and other behavioural deficits. "we conclude that C1ql3
  promotes both excitatory synaptogenesis and synapse maintenance". Note the sign problem the
  authors themselves raise: exogenous recombinant gC1q fragment *reduced* synapse density
  (PMID:21262840), which they attribute to a dominant-negative effect of a truncated protein.
- **PMID:27133466** (Matsuda 2016, Neuron; abstract only cached). The mechanism behind five of
  the human IEA rows. "C1q-like proteins C1ql2 and C1ql3, produced by MFs, serve as
  extracellular organizers to recruit functional postsynaptic KAR complexes to the CA3
  pyramidal neurons"; "C1ql2 and C1ql3 specifically bound the amino-terminal domains of
  postsynaptic GluK2 and GluK4 KAR subunits and the presynaptic neurexin 3 containing a
  specific sequence in vitro"; "In C1ql2/3 double-null mice, CA3 synaptic responses lost the
  slow, KAR-mediated components". SynGO curated this paper on mouse Q9ESN4 (GO:0097107,
  GO:0099645, GO:0043083, GO:0098686, GO:0098978) and the full text, which our cache lacks, is
  what those IDA/IMP rows rest on.
- **PMID:33337553** (Sticco 2021, FASEB J; full text). In vivo HA-C1ql3 interactome →
  "We demonstrate that C1QL3 mediates a novel cell-cell adhesion complex involving ADGRB3 and
  two neuronal pentraxins, NPTX1 and NPTXR"; SPR gives low-micromolar C1QL3-NPTX1 affinity;
  HEK293T aggregation assay: "The inclusion of C1QL3 caused an increase in both the number and
  the aggregate perimeter of events indicating increased cell-cell adhesion". Model:
  "C1QL3 bridges the post-synaptically localized ADGRB3 to the pre-synaptically localized
  NPTX1/NPTXR complex". **All C1QL3 constructs in this paper are mouse (Uniprot Q9ESN4)**; the
  NPTX1/NPTXR constructs are human in some figures and mouse in others. It also states the key
  fact for every ISS transfer here: C1QL3 "is remarkably evolutionarily conserved with only a
  single amino acid substitution between human and mouse".
- **PMID:42565524** (Armstrong 2026, J Comp Neurol; full text) — the peer-reviewed version of
  the bioRxiv preprint PMID:41959109 that the Affinage file cites. C1ql3-2HA knock-in **mouse**:
  "super-resolution STED microscopy localized C1QL3-2HA to hippocampal mossy fiber synapses,
  positioned between pre- and postsynaptic markers"; discussion, "localized C1QL3 protein to
  the synaptic cleft of mossy fiber synapses in the hippocampus"; and the endogenous oligomeric
  state, "we confirmed that native C1QL3 assembles into hexamers and dodecamers in vivo". Also
  a brain-wide expression atlas including retina, and a caveat the authors raise themselves:
  bivalent anti-HA antibodies against a doubly tagged protein could contribute to the apparent
  synaptic clustering. At the cell soma HA-IR separates from bassoon, which they read as C1QL3
  being intracellular there (i.e. in the secretory pathway).
- **PMID:28553739** (Chew 2017, J Biol Rhythms; full text). "C1ql3 knockout mice have a reduced
  density of excitatory synapses in the SCN"; disrupted circadian behaviour; the authors
  conclude "it contributes to the formation and/or maintenance of glutamatergic synapses".
  Second circuit, same phenotype as the BLA-mPFC projection.
- **PMID:41436737** (Wang 2025, Nat Commun; full text). Systematic BAI1/2/3 knockouts and
  rescue in mouse hippocampal cultures: "only BAI3 binds to both RTN4Rs and C1qls", and
  "C1ql-binding to BAI3 is only required for synapse organization as monitored in hippocampal
  neuron-glia cultures" — i.e. the C1ql arm of BAI3 function is specifically the synapse
  organisation arm, while arborisation is the RTN4R arm.
- **PMID:38772224** (Pan 2024, BBRC; abstract only). Mouse BLA: "Immunofluorescence analysis
  revealed the colocalization of C1QL3 and the G protein-coupled receptor, brain-specific
  angiogenesis inhibitor 3 (BAI3) in the BLA"; C1QL3 knockdown lowers conditioned place
  aversion and acts through ubiquitination-mediated turnover of PSD95.
- **PMID:21378161** (Wei 2011, JBC; abstract only). The CTRP13 identity. "In a heterologous
  expression system, CTRP13 is secreted as a disulfide-linked oligomeric protein"; heteromers
  with CTRP10; recombinant protein promotes glucose uptake via AMPK and suppresses JNK. This
  is the paper behind UniProt's TISSUE SPECIFICITY line, "CTRP13 is preferentially expressed by
  adipose tissue and the brain in mice and predominantly by adipose tissue in humans" — which
  sits oddly beside the HPA cross-reference in the same UniProt record ("Group enriched (brain,
  retina)") and beside the brain-wide neuronal expression of the knock-in mouse. Recorded as a
  question, not a defect: the two measurements are differently normalised and both could hold.
- **PMID:30228187** (Gupta 2018, JBC; abstract only). "We found that C1ql3 predominantly
  inhibits exendin-4- and cAMP-stimulated insulin secretion from mouse and human islets", and
  "incubating the soluble C1ql3-binding fragment of the BAI3 protein completely blocked the
  inhibitory effects of C1ql3 on insulin secretion in response to cAMP" — the same
  ligand-receptor pair acting outside the brain. Exogenous recombinant protein applied to
  islets, so it shows the activity, not that endogenous C1QL3 does this in vivo.
- **PMID:37844630** (Chen 2023, Mol Metab; full text). Ctrp13 KO mice: "Contrary to
  expectation, chow-fed Ctrp13-KO male mice had elevated physical activity, lower body weight,
  and improved lipid handling"; "Our results suggest that CTRP13 is a negative metabolic
  regulator, and its deficiency improves systemic metabolic profiles". This is the opposite
  direction from the insulin-sensitising recombinant-protein results of PMID:21378161, and it
  is why no metabolic process term is proposed here.

## The mouse donor (verified in QuickGO, 2026-12-22)

UniProtKB:Q9ESN4 (C1ql3, mouse) carries 33 annotations. The experimental ones, with the
assigner read off the `assignedBy` field rather than assumed:

| term | code | reference | assignedBy |
|---|---|---|---|
| GO:0050807 regulation of synapse organization | IDA (acts_upstream_of_or_within) | PMID:21262840 | **MGI** |
| GO:0005576 extracellular region | IDA (located_in) | PMID:21262840 | **MGI** |
| GO:0097107 postsynaptic density assembly | IDA + IMP | PMID:27133466 | **SynGO** |
| GO:0099645 neurotransmitter receptor localization to postsynaptic specialization membrane | IDA + IMP | PMID:27133466 | **SynGO** |
| GO:0043083 synaptic cleft | IDA | PMID:27133466 | **SynGO** |
| GO:0098686 hippocampal mossy fiber to CA3 synapse | IDA + IMP | PMID:27133466 | **SynGO** |
| GO:0098978 glutamatergic synapse | IDA + IMP | PMID:27133466 | **SynGO** |
| GO:0042802 identical protein binding | IPI (with Q9ESN4) | PMID:25752542 | **IntAct** |
| GO:0005515 protein binding | IPI (with O60242 = human ADGRB3) | PMID:21262840 | IntAct, UniProt |
| GO:0005515 protein binding | IPI (with P19324 = mouse Serpinh1/HSP47) | PMID:10862616 | MGI |

So the synaptic rows on the human entry are SynGO's work, not MGI's, and a defect report about
them would have to be routed to SynGO. Every Ensembl-Compara IEA row on the human entry has a
real mouse experimental row behind it; none is a phantom transfer.

**Curation gap (not a knowledge gap).** The mouse MGI row GO:0050807 was not transferred to
human by either route: Ensembl Compara does not propagate `acts_upstream_of_or_within`, and
neither PANTHER node carries the term. The human entry therefore has no annotation for the
best-supported thing the protein does — setting excitatory synapse number. This is the gap the
NEW GO:0050807 row fills.

## IBA nodes

Two PANTHER nodes are cited: PTN002340932 (extracellular region, the broad C1q/TNF node) and
PTN009055725 (the synaptic terms). `just phylo` could not be run and the nodes could not be
inspected: data.pantherdb.org is blocked in this environment, so there is no C1QL3-phylo.yaml.
No row is overruled on tree grounds, so the missing extract does not affect a verdict.

Of the WITH/FROM seeds, the UniProt ones were resolved: P23435 = CBLN1 (human), Q8IUK8 = CBLN2
(human), P60827 = C1QTNF8 (human), Q9BXJ1 = C1QTNF1 (human), Q9BXJ3 = C1QTNF4 (human) — the
first two from `interpro/panther/PTHR22923/PTHR22923-entries.csv`, Q9BXJ1 from the EBI proteins
API. The eleven MGI seed ids could **not** be resolved here: QuickGO does not index MGI gene
ids as gene products, the EBI proteins API ignores its `dbtype/dbid` filter, and MGI itself is
not reachable. They are therefore not named anywhere in the review rather than guessed.

`interpro/panther/PTHR22923/PTHR22923-entries.csv` is a 26-row representative subset, not a
PAINT extract (there is no PTHR22923-paint.tsv in this checkout). It shows the family contains
the four cerebellins and the four C1QLs together with C1QTNF1/4/8 — i.e. the synaptic node's
seeds are cerebellins, consistent with a synaptic function placed on the cerebellin/C1QL side
of the family rather than on the whole C1q/TNF clade. Cited as a lead, not as proof.

## Verdicts

- **ACCEPT (core):** extracellular region (IBA, IEA), synaptic cleft (IBA, IEA), glutamatergic
  synapse (IEA), trans-synaptic signaling modulating synaptic transmission (IBA), maintenance
  of synapse structure (IBA), postsynaptic density assembly (IEA), neurotransmitter receptor
  localization to postsynaptic specialization membrane (IEA), identical protein binding (IEA).
- **KEEP_AS_NON_CORE:** hippocampal mossy fiber to CA3 synapse (IEA) — true of mouse, and the
  circuit exists in humans, but it is a mouse-circuit-specific claim with no human data; the
  general glutamatergic-synapse claim carries the core location.
- **TOO_GENERAL:** synapse (IBA). Entailed, with the same `is_active_in` qualifier, by the
  glutamatergic synapse row this review accepts and by its mossy-fibre descendant. An
  InterPro/PANTHER-propagated row cannot be MODIFYed to a term its own evidence does not reach
  (2026-11-14 maintainer ruling), so TOO_GENERAL rather than MODIFY.
- **Extracellular region is not TOO_GENERAL** even though synaptic cleft is one of its
  children: the protein also circulates in blood as the adipokine CTRP13 and acts on pancreatic
  islets, so the parent term covers pools the cleft term does not. Said explicitly in the row.
- **NEW (3 rows, all ISS from UniProtKB:Q9ESN4):**
  - GO:0001664 G protein-coupled receptor binding — the ADGRB3/BAI3 interaction. The donor
    carries the parent GO:0005515 with O60242 (human ADGRB3) by IPI but not GO:0001664 or any
    descendant of it, so per the settled repo convention this stays ISS (a curator's inference
    from the donor's experimental data) rather than becoming ISO or IC. Chosen over its parent
    GO:0005102, which is the term MGI gave mouse C1ql1 for the same interaction
    (O88992, IPI, PMID:25611509), because the partner is a named adhesion GPCR and the
    structure resolves the interface.
  - GO:0030674 protein-macromolecule adaptor activity — bridging ADGRB3 on one membrane to
    NPTX1/NPTXR (and to GluK2/GluK4 plus neurexin-3) on the other. Deliberately at this level
    and not at its children GO:0098631/GO:0098632, whose definitions require "a cell-adhesion
    protein on a cell surface": C1QL3 is secreted and is not on either surface.
  - GO:0050807 regulation of synapse organization — the mouse MGI IDA row, with the unsigned
    regulation term kept rather than GO:0051965 positive regulation of synapse assembly,
    because the sign is genuinely contested (loss of function reduces excitatory synapse
    density, but exogenous recombinant gC1q fragment also reduces it).
- **Not proposed:** GO:0046676 negative regulation of insulin secretion. The activity is shown
  (mouse and human islets, BAI3-dependent) but only by adding exogenous recombinant protein,
  and the one whole-animal loss-of-function study points the other way (Ctrp13-KO mice are
  leaner with better glucose tolerance). Recorded as a suggested question and a knowledge gap
  instead. Also not proposed: separate binding terms for the kainate-receptor subunits
  (GO:0035255) and neurexin-3 (GO:0042043); the partners are named in the adaptor row's reason,
  and the cached Matsuda record is abstract-only.

## Affinage assessment

The narrative is largely accurate and its 19 PMIDs all resolve. Defects found:

1. **`localization: GO:0005886 plasma membrane`** is wrong for a secreted protein with a
   cleaved signal peptide and no transmembrane segment. C1QL3 binds receptors *at* the plasma
   membrane of other cells; it does not reside in it. Filed as a SCOPE_OVER_REACH defect
   against AFFINAGE on the extracellular-region IEA row.
2. **`molecular_activity: GO:0060089 molecular transducer activity`** names the receptor's
   activity, not the ligand's. ADGRB3 transduces; C1QL3 binds it. Filed as a defect against
   AFFINAGE on the new GPCR-binding row. `GO:0048018 receptor ligand activity` in the same list
   is also unestablished: the structure paper states outright that it gives no insight into
   signalling potency, and in islets the ligand *reduces* cAMP.
3. **Omits PMID:27133466 entirely.** That paper is the evidential basis of five of the twelve
   GOA rows (the kainate-receptor recruitment at mossy fibre synapses) and of the gene's only
   postsynaptic-assembly annotations. A reader relying on the Affinage record alone would not
   find the evidence behind most of the gene's annotations.
4. Omits the C1ql3-BAI3 complex structure (PMID:40316654, May 2025, before the 2026-06-09 run
   date), which is the strongest evidence for the one molecular function the gene has.
5. Minor: it cites the knock-in work as the bioRxiv preprint PMID:41959109 (now published as
   PMID:42565524) and dates it 2025 (Europe PMC: 2026); it dates PMID:38379452 to 2024 (Europe
   PMC: 2025); and it attributes the "localizes between pre- and postsynaptic markers"
   observation jointly to PMID:33337553, which does not report it.
6. Its "molecular_activity: GO:0098631 cell adhesion mediator activity" is the right idea at
   the wrong granularity — see the GO:0030674 NEW row above.

The claim this review does rely on it for is the composition of the trans-synaptic complex,
which it carries honestly and which PMID:33337553 independently supports.

## Open questions

- Does C1QL3 activate, inhibit or merely cluster ADGRB3? The cryo-EM paper is explicit that it
  does not address signalling potency; in beta cells the consequence of binding is *less* cAMP;
  the hexagonal-lattice clustering model is offered as a hypothesis.
- Is the sign of the synaptic effect settled? Loss of function and dominant-negative fragment
  both lower excitatory synapse density.
- Has the human protein ever been assayed? Every C1QL3 construct in the primary literature read
  here is mouse. Human and mouse differ by one residue, which is why the ISS transfers are
  sound, but no human-protein experiment underwrites any row.
- Is the metabolic arm a function of endogenous C1QL3, and why do the recombinant-protein and
  knockout phenotypes disagree?
- Which human tissue dominates expression: UniProt's TISSUE SPECIFICITY (adipose, two orders of
  magnitude above brain) or the HPA brain/retina enrichment cross-referenced in the same entry?
- Three isoforms are annotated (Q5VWW1-1/-2/-3; VSP_027130 removes 63-86, VSP_027131 removes
  87-104, both inside the collagen-like region). Nothing is known about whether shortening the
  collagen stalk changes oligomer size or trans-synaptic span; no row is isoform-qualified.

## Environment notes

`data.pantherdb.org`, `reactome.org`, `rest.uniprot.org`, `current.geneontology.org` and
`semanticsql.berkeleybop.io` are blocked here. Term labels, obsoletion status and ancestry were
checked against QuickGO's ontology service and the OLS MCP; `cache/go/terms.csv` in this
checkout is stale and was not used. No Reactome ids exist on this gene, so no
`reactome/R-*.md` file applies.
