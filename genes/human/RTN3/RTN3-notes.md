# RTN3 (Reticulon-3, O95197) — curation notes

Curated for the [ER-phagy project](../../../projects/ER_PHAGY.md) (issue 3957). These are my
own notes; no provider deep-research file exists for this gene (see "Research provenance"
at the end).

## What the protein is

Human RTN3 is one of four mammalian reticulons (RTN1-RTN4/Nogo). It was cloned from a
macula-minus-peripheral-retina subtraction as a new member of the neuroendocrine-specific
protein (NSP) / reticulon family, "widely expressed in human tissues with the highest
expression in the brain" [source: PMID:10331947 "Multitissue Northern blot analysis found this gene to be widely expressed in human tissues with the highest expression in the brain"]. It was
independently isolated as ASYIP, the ASY/Nogo-B-interacting protein [source: PMID:12811824 "we cloned a cDNA for the ASY-interacting protein from the human cDNA library using the yeast two-hybrid method, and obtained a cDNA we designated as ASYIP"].

The shared, defining part of the protein is the C-terminal **reticulon homology domain**
(RHD). UniProt annotates the displayed 1032-residue isoform with three intramembrane
helices (864-887, 948-968, 973-993) and four cytoplasmic topological domains, i.e. no
luminal or extracellular domain at all
[source: file:human/RTN3/RTN3-uniprot.txt "INTRAMEM 864..887"]. That prediction was tested
experimentally: "RTN3 adopts a omega-shape structure with two ends facing the cytosolic
side" and "the first transmembrane domain dictates membrane integration and its membrane
topology" [PMID:17699523]. This topology matters twice below — it is the reason the
`extracellular region` and `plasma membrane` rows cannot be right, and it is the mechanism
by which the RHD bends the bilayer (a double-hairpin wedge that occupies more volume in the
cytosolic leaflet).

UniProt lists **seven isoforms**. The variation is almost entirely in the N-terminal
region: the long isoforms (the displayed O95197-1 and its relatives) carry a large
cytosolic N-terminal domain, while the short ones (isoform 3, the 236-residue "RTN3A1/HAP"
originally cloned) are essentially RHD only. Grumati et al. state this explicitly: "The
large amino-terminal domain of RTN3, which is present in the long isoforms, contains
several LIR domains and confers this, newly-identified, biological function to RTN3"
[PMID:28617241]. The isoform split is functionally real and runs through the whole
annotation set:

| activity | isoform |
|---|---|
| ER tubule shaping (RHD) | all |
| ER-phagy receptor (6 LIRs in the N-terminal domain) | long isoforms (RTN3L) |
| BACE1/BACE2, BCL2, FADD binding | isoform 3 per UniProt SUBUNIT |

## Core activity 1: bending ER membrane into tubules

Reticulons are the canonical ER tubule-shaping proteins. For RTN3 specifically:

- Overexpression reshapes the ER and induces tubules. UniProt records "Induces the
  formation of endoplasmic reticulum tubules (PubMed:25612671)"
  [file:human/RTN3/RTN3-uniprot.txt]; this is the basis of the IDA for
  `GO:0071787 endoplasmic reticulum tubular network formation`.
- "Ectopically expressed RTN3 exhibited heterogeneous patterns; filamentous, reticular, and
  granular distributions. The ER morphology changed accordingly." [PMID:16054885]
- In the nuclear-envelope reformation assay, "Both V5-Rtn3 and V5-Rtn4 were expressed at
  the expected size and specifically localized to ER tubules" and reticulon overexpression
  or triple knockdown changed the kinetics of membrane flattening: "These data suggest that
  the inhibition in NE formation caused by the overexpression of reticulons is caused by a
  defect in membrane flattening and not membrane targeting to chromatin."
  [PMID:18779370] This is the IMP behind `GO:0071786`.
- The activity is negatively regulated by TMEM33, which "binds to reticulon 4C-binding
  protein ... reticulon 1A, -2B, -3C and a reticulon homology domain-containing protein
  Arl6IP1" and "suppresses the exogenously expressed reticulon 4C-induced tubulation of ER"
  [PMID:25612671].
- Flavivirus work calls RTN3.1A "the membrane-bending host protein Reticulon 3 (RTN3.1A)"
  and shows its knockdown "severely affected the stability and abundance of the NS4A
  protein, coinciding with a significant alternation and reduction of viral membrane
  structures in the endoplasmic reticulum" [PMID:29117567].

I propose `GO:0180020 membrane bending activity` as a NEW molecular function on **IC**, not
IDA: there is no published in-vitro proteoliposome-deformation assay with purified human
RTN3 (that assay exists for yeast Rtn1p and for Arl6IP1 [source: PMID:24262037 "Arl6IP1 constricted liposomes into tubules"], not for RTN3). The inference rests on the omega topology, the
cellular tubulation phenotypes above, and the fact that oligomerisation of RTN3L alone
fragments tubules [PMID:28617241]. RETREG1 carries the same term for the same kind of RHD
activity, so the usage is consistent within this project.

## Core activity 2: ER-phagy receptor for ER tubules

This is why RTN3 is on the ER-phagy seed list, and the key paper is **not cited by GOA**:

> "Here, we identified reticulon 3 (RTN3) as a specific receptor for the degradation of ER
> tubules. Oligomerization of the long isoform of RTN3 is sufficient to trigger
> fragmentation of ER tubules. The long N-terminal region of RTN3 contains several
> LC3-interacting regions (LIR). Binding to LC3s/GABARAPs is essential for the
> fragmentation of ER tubules and their delivery to lysosomes. RTN3-mediated ER-phagy
> requires conventional autophagy components, but is independent of FAM134B. None of the
> other reticulon family members have the ability to induce fragmentation of ER tubules
> during starvation." [PMID:28617241]

Mechanistic detail from the same paper: six functional LIR motifs, mapped by sequential
mutagenesis — "Complete lack of binding was obtained only after the mutagenesis of all six
LIR domains (∆6LIRs), indicating that each of the six identified LIR motifs is functional
and has the ability to bind LC3"; and "RTN3L is the only reticulon that directly binds to
the members of the LC3s/GABARAPs family". Endogenous RTN3-GABARAP co-immunoprecipitation
was done in A549 cells, so this is not only an overexpression result.

Independent confirmation and placement in the receptor set: "Three different conserved
mammalian receptors mediate autophagy in ER tubules: RTN3L, ATL3 and CALCOCO1 ... RTN3L
maintains proteostasis by targeting mutant aggregation-prone proteins for autophagy at
distinct foci in ER tubules that we named ERPHS (ER-reticulophagy sites)" [PMID:38818751].
ATL3 and CALCOCO1 already have reviews in this project, so RTN3 completes the
tubular-ER-phagy trio.

GOA's only reticulophagy row for RTN3 is an IMP from the **TEX264** paper
[PMID:31006538], with `acts_upstream_of_or_within`. That is appropriately cautious for a
knockdown in a paper about a different receptor; I accept it and add the molecular function
(`GO:0140506`) from Grumati rather than re-asserting the process term.

**Correction notice.** PMID:28617241 carries a 2025 correction [PMID:40231432]. I read it:
a vinculin loading-control panel in Figure 4 was duplicated and an RTN1A blot was shown
uncropped; the authors state "this mistake does not have impact on the interpretation or
integrity of the data" and "No text corrections are needed, these mistakes are not
affecting the results reported in the manuscript". Conclusions stand.

## Core activity 3: negative modulation of BACE1 and amyloid-beta production

Three independent groups, in vitro and in vivo:

- "reticulon family members are binding partners of BACE1 ... In brain, BACE1 mainly
  colocalizes with RTN3 in neurons ... lowering the expression of RTN3 by RNA interference
  increases the secretion of Abeta" [PMID:15286784] — the IDA behind
  `GO:1902430 negative regulation of amyloid-beta formation`.
- "a C-terminal QID triplet conserved among mammalian RTN members is required for the
  binding of RTN to BACE1 ... the negative modulation of BACE1 by RTN3 relies on the
  binding of RTN3 to BACE1" [PMID:16979658].
- Independent lab: "Overexpression of these reticulons (RTNs) resulted in a 30-50%
  reduction in the secretion of both Abeta40 and Abeta42 ... but did not affect Abeta
  secretion from cells expressing the APP beta-C-terminal fragment (beta-CTF), indicating
  that these RTNs can inhibit BACE1 activity" [PMID:16965550].
- Topology dependence: "Subtle changes in RTN3 membrane topology can disrupt its binding to
  BACE1 and its inhibitory effects on BACE1 activity" [PMID:17699523].
- In vivo: "RTN3 deficiency increased protein levels of BACE1. This elevation of BACE1
  levels correlated with enhanced processing of amyloid precursor protein at the
  β-secretase site. We also demonstrated that RTN3 deficiency in Alzheimer's mouse models
  facilitates amyloid deposition" [PMID:25319692].

This is the basis for MODIFYing the BACE1 protein-binding IPI row to
`GO:0019828 aspartic-type endopeptidase inhibitor activity`. The one caveat is mechanism:
He et al. favour steric blocking of BACE1's access to APP rather than active-site
inhibition, and Shi et al. see a change in BACE1 protein *level* on RTN3 loss, so part of
the effect may be on BACE1 stability or trafficking. GO:0019828's definition ("Binds to and
stops, prevents or reduces the activity of aspartic-type endopeptidases") covers
substrate-access blocking, and "inhibit BACE1 activity" is what the papers claim, so I use
it; the mechanistic reservation is recorded in the row's `reason`.

The pathological counterpart is aggregation, not function: RTN3 accumulates in
"RTN3 immunoreactive dystrophic neurites (RIDNs)", and "transgenic mice expressing RTN3
will develop RIDNs" with "impairments in spatial learning and memory, as well as synaptic
plasticity" [PMID:17476306]. I do not annotate that; it is a gain-of-function consequence
of over-expression.

## Activity 4: negative regulation of RIG-I signalling

A direct, mechanistic human-cell study with both gain and loss of function, absent from
GOA:

> "we demonstrated that RTN3 is strongly upregulated during RNA viral infection and acts as
> an inflammation-resolving regulator. Increased RTN3 aggregates on the endoplasmic
> reticulum and interacts with both TRIM25 and RIG-I, subsequently impairing K63-linked
> polyubiquitination and resulting in both IRF3 and NF-κB inhibition." [PMID:34313226]

Loss of function goes the other way: "the levels of IFNB1, IFIT2, IFIT1, TNF and the
proinflammatory cytokines CCL20 and IL6 were enhanced by RTN3 knockdown during VSV
infection". The TRIM25 interaction is RIG-I-independent ("RTN3 binds to TRIM25 independent
of RIG-I"), so RTN3 acts on the ubiquitin ligase rather than merely riding along with the
receptor. UniProt records the same function. I propose
`GO:0039536 negative regulation of RIG-I signaling pathway` as NEW.

This paper also has a figure correction [eLife 2021;10:e73737, PMID:34499032]: two blot
panels in Figures 2E and 5A were replaced; "These corrections do not change the
conclusions, figure legend and the text of the article."

## The neuronal annotation block

Five rows place RTN3 in neurons: `GO:0043005 neuron projection`,
`GO:0014069 postsynaptic density`, `GO:0030182 neuron differentiation`,
`GO:0007420 brain development` (all IBA) and `GO:0045202 synapse` (IEA from mouse Rtn3).
RTN3 is genuinely a brain-enriched protein ("Isoform 3 is widely expressed, with highest
levels in brain, where it is enriched in neuronal cell bodies from gray matter (at protein
level)" [file:human/RTN3/RTN3-uniprot.txt]), so the question is granularity, not whether
RTN3 is neuronal at all.

Gene-specific evidence for a neuronal role exists but is redundancy-masked:

- Single knockout: "Mice with complete deficiency of RTN3 grow normally and have no
  obviously discernible phenotypes." [PMID:25319692]
- Double knockout with Rtn1: "Rtn1-/-;Rtn3-/- (brief as R1R3dKO) mice exhibited neonatal
  lethality ... We also observed significantly impaired axonal growth in a
  regional-specific manner ... Ultrastructural examination by electron microscopy revealed
  a significant reduction in synaptic active zone length in the hippocampus"
  [PMID:37228035].

So "neuron projection", "neuron differentiation", "brain development" and "synapse" are
defensible but peripheral and non-core: `KEEP_AS_NON_CORE`.

`GO:0014069 postsynaptic density` is different, and the PANTHER tree is what separates it.
`just phylo human RTN3` shows the PAINT node for that row sits at Euteleostomi, but both
seeds (mouse and rat Rtn4) sit together in a two-leaf Murinae clade in the **RTN4**
subfamily, eight steps below the node, and RTN3 is outside that clade
[source: file:human/RTN3/RTN3-phylo.yaml "GO:0014069 (postsynaptic density): ... their common ancestor is PTN000107488, a speciation node at Murinae, covering 2 leaves, 8 steps below the PAINT node; RTN3 is outside that clade"]. That is the pattern of an IBD placed deeper
than its seeds justify, and the function it carries (Nogo/RTN4 at the postsynaptic
density) is RTN4-specific. No human or mouse RTN3 study localises the protein to the PSD.
`MARK_AS_OVER_ANNOTATED`.

Contrast the two rows that the tree *does* support: for `GO:0005789` and `GO:0071787` RTN3
is itself among the seeds ("RTN3 is itself a seed: its own experimental annotation is among
the evidence for the node"), and for `GO:0071787` the nearest seed is mouse Rtn3, a
one-to-one ortholog at 65% identity.

The one thing that could be read as PSD evidence is the SALM interaction: "A clone encoding
full-length reticulon 3A1 was isolated" from a yeast two-hybrid screen using "the
extracellular domain of SALM1 as bait", and in brain "A 19-kDa band, identified as
reticulon 3C, bound to all four SALMs" [PMID:19681166]. SALMs are postsynaptic adhesion
molecules, but the bait was their **ectodomain**, which the omega topology above puts on
the wrong side of the membrane from any part of RTN3; the authors' own reading is
trafficking: "These results show that reticulon 3 may play a role in the trafficking of the
SALM family of adhesion molecules."

## Two location rows that are wrong

- **`GO:0005576 extracellular region`**, TAS, PMID:10331947, assigned by the legacy PINC
  group. RTN3 is a multi-pass intramembrane protein with every topological domain
  cytoplasmic, no signal peptide, and ten independent experimental papers placing it in ER
  and Golgi membranes. The cited paper is the 1999 cDNA-cloning and chromosomal-mapping
  study; its abstract makes no localisation claim (I read the abstract only — no full text
  is cached). Whatever the full text says, "located_in extracellular region" is not a
  tenable location for this protein. REMOVE, with a `WRONG_TERM` source defect.
- **`GO:0005886 plasma membrane`**, TAS, Reactome:R-HSA-8849882. That Reactome event is
  "SALMs 1-4 bind reticulon 3" [Reactome:R-HSA-8849882], the SALM interaction discussed
  above; the compartment is the SALMs' compartment, and RTN3 inherits it from the reaction
  rather than from any evidence of its own. REMOVE, with a `WRONG_TERM` source defect
  filed as a query (PROBABLE, REPOINT to ER membrane) since I have read only the abstract
  of the underlying paper.

## Golgi

Four EXP rows and one IDA put RTN3 in the Golgi membrane and Golgi apparatus, and UniProt
records "Golgi apparatus membrane" as a location with four references
[file:human/RTN3/RTN3-uniprot.txt]. The functional claim attached to it is early-secretory
trafficking: "In cells where RTN3 displayed a filamentous/reticular distribution, protein
transport between the ER and Golgi was blocked, and Golgi proteins were dispersed ... These
results suggest that RTN3 plays a role in membrane trafficking in the early secretory
pathway." [PMID:16054885] — but that is an overexpression phenotype, and an ER-shaping
protein that distorts the ER will secondarily disturb ER-to-Golgi traffic. So the Golgi
rows are kept as non-core locations and no trafficking process term is proposed.

## Things deliberately not annotated

- **Apoptosis / FADD / BCL2.** RTN3 overexpression recruits FADD to the ER and triggers the
  caspase-8 cascade [PMID:17031492], and ER stress-induced RTN3 shifts BCL2 to mitochondria
  [PMID:17191123]. Both rest on ectopic expression; UniProt hedges them as "May induce
  caspase-8 cascade and apoptosis. May favor BCL2 translocation". Recorded here, not
  annotated.
- **Host factor for viral replication.** RTN3 is required for enterovirus 71 replication
  and binds enteroviral 2C [PMID:17182608], and is recruited to flavivirus replication
  complexes via WNV NS4A [PMID:29117567]. Real, but host-pathogen process terms for a
  remodelled replication organelle are a poor fit and the existing ER-shaping terms already
  cover the mechanism RTN3 contributes.
- **Peripheral organ phenotypes.** RTN3 has a large recent literature in liver, kidney,
  heart and fibrosis (e.g. PMID:38017147 lipid droplets and cardiac dysfunction;
  PMID:35596061 chronic kidney disease; PMID:33303565 hepatocellular carcinogenesis). These
  are mostly single-lab, mostly overexpression or organ-specific knockout, and downstream of
  ER structure. Noted for future revisits, not annotated.
- **`GO:0005515 protein binding`** rows. Twenty of them, mostly from proteome-scale
  interactome screens (PMID:16189514, PMID:25416956, PMID:33961781, PMID:35271311,
  PMID:31515488, PMID:29892012). Removed as uninformative per project policy; removal does
  not dispute the interactions. The BACE1 row is MODIFYed instead, because that row's own
  paper also establishes the inhibitory function.

## Research provenance

`just deep-research human RTN3 --provider perplexity` was attempted and failed in this
environment ("Provider 'perplexity' not available. Available: claude_code"), so there is no
`RTN3-deep-research-*.md` file. This notes file is my own synthesis from the cached
publications, the UniProt record, the PANTHER 19.0 tree extract (`RTN3-phylo.yaml`) and
PubMed searches; per project rules I have not named it as provider research. A provider
deep-research file should be generated when credentials are available, and its claims
checked against this file.

## Open questions

1. Which long isoform(s) carry the six LIRs, and is the short isoform 3 (which binds BACE1)
   ER-phagy-incompetent? Grumati's constructs are described as "RTN3L" without an isoform
   identifier, and UniProt's seven isoforms are not mapped onto that split.
2. Is the BACE1 effect catalytic inhibition, substrate occlusion, or stabilisation? The
   three published readouts (Abeta secretion, beta-CTF insensitivity, BACE1 protein level)
   are each compatible with more than one mechanism.
3. Do the ER-phagy and BACE1 activities ever operate on the same pool of protein? BACE1 is
   itself an ER/Golgi membrane protein, and RTN3 aggregation in RIDNs coincides with
   amyloid pathology, but no study has asked whether RTN3-dependent ER-phagy turns over
   BACE1.
