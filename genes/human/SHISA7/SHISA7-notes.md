# SHISA7 (human, UniProtKB:A6NL88) — curation notes

## 1. What the entry is

- `A6NL88`, `SHSA7_HUMAN`, **538 aa, 56,214 Da** (read off the `SQ` line of
  `SHISA7-uniprot.txt`: `SEQUENCE   538 AA;  56214 MW;`). Note that the AltName
  `CKAMP59` was coined from the **predicted** mass of the mouse protein
  (Farrow et al. named the CKAMPs "according to the predicted molecular weight of
  their corresponding protein products"), so the "59 kDa" in the name is not the
  human chain's mass.
- Single-pass **type I** membrane protein: `SIGNAL 1..19`, `TOPO_DOM 20..186`
  Extracellular, `TRANSMEM 187..207` Helical, `TOPO_DOM 208..538` Cytoplasmic.
  C-terminal `MOTIF 535..538` PDZ-binding (sequence ends `...ASKNEVTV`, i.e. the
  EVTV PDZ ligand described in mouse).
- Family: shisa / CKAMP. `PANTHER; PTHR31774:SF2; PROTEIN SHISA-7` and
  `PANTHER; PTHR31774; PROTEIN SHISA-9-RELATED`; `Pfam PF13908 Shisa_N`;
  `InterPro IPR026910 Shisa`, `IPR053891 Shisa_N`.
- `PE 1: Evidence at protein level`; `HPA` records brain-enriched tissue
  expression. Every functional `CC` line on the human entry carries
  `ECO:0000250|UniProtKB:Q8C3Q5`, i.e. **by similarity from mouse Shisa7**.
  There is no experimental work on the human protein.
- NCBI Gene 729956 (queried through eutils `esummary`, 2026-12-24) gives
  `SHISA7`, "shisa family member 7", chromosome 19, with **CKAMP59** as its only
  other alias — so CKAMP59 is a sanctioned alias, not a loose nickname.

## 2. The GOA file: what is actually there

`SHISA7-goa.tsv` holds **28 annotation rows** (29 lines with the header) and
**no experimental row at all**. By reference:

| reference | code | rows |
|---|---|---|
| `GO_REF:0000024` | ISS | 14 (`grep -c GO_REF:0000024`) |
| `GO_REF:0000107` | IEA (Ensembl Compara) | 7 |
| `GO_REF:0000033` | IBA (PAINT) | 6 |
| `GO_REF:0000044` | IEA (Swiss-Prot subcellular-location mapping) | 1 |

14 + 7 + 6 + 1 = 28. Six of the 28 are **NOT** rows, all ISS, all transferred
from `UniProtKB:Q8C3Q5`. No two rows are byte-identical
(`tail -n +2 ... | sort | uniq -d` is empty), so there is no duplicate-assertion
defect to file. There are **no Reactome `TAS` rows on this gene**, so the local
`reactome/` cache has nothing to adjudicate for any row; the two Reactome ids
that the Affinage file names are discussed in §7.

Terms, grouped (rows in brackets):

- CC: `GO:0014069` postsynaptic density [3: IBA, IEA, ISS],
  `GO:0098839` postsynaptic density membrane [2: IEA, ISS],
  `GO:0045211` postsynaptic membrane [1: IBA],
  `GO:0099634` postsynaptic specialization membrane [1: IEA],
  `GO:0032591` dendritic spine membrane [1: IBA],
  **NOT** `GO:0098978` glutamatergic synapse [1: ISS],
  **NOT** `GO:0098985` asymmetric, glutamatergic, excitatory synapse [1: ISS],
  **NOT** `GO:0032281` AMPA glutamate receptor complex [1: ISS].
- MF: `GO:0050811` GABA receptor binding [3: IBA, IEA, ISS],
  **NOT** `GO:0035255` ionotropic glutamate receptor binding [1: ISS].
- BP: `GO:0007214` GABA signaling pathway [3: IBA, IEA, ISS],
  `GO:0097112` GABA receptor clustering [3: IBA, IEA, ISS],
  `GO:0007613` memory [2: IEA, ISS],
  `GO:1900273` positive regulation of long-term synaptic potentiation [2: IEA, ISS],
  `GO:0106040` regulation of GABA-A receptor activity [1: ISS],
  **NOT** `GO:1904717` regulation of AMPA glutamate receptor clustering [1: ISS],
  **NOT** `GO:2000311` regulation of AMPA receptor activity [1: ISS].

## 3. The donor, and the assigner of every donor row (QuickGO, 2026-12-24)

Every ISS and Ensembl-IEA row on this entry names `UniProtKB:Q8C3Q5` as the
donor. `Q8C3Q5` is **mouse Shisa7**, 558 aa, 58,334 Da (EBI proteins API). I
queried its 43 annotations in QuickGO and read the `assignedBy` field on each
rather than assuming MGI — the brief's warning is well founded here, because a
large block of them is **SynGO**, not MGI, and **not one** of the 43 is assigned
by MGI:

- `UniProt`: the `GO:0007214` IDA, `GO:0097112` IDA, `GO:0106040` IDA,
  `GO:0050811` IDA, `GO:0035255` IDA and `NOT` IDA, `GO:0032281` `NOT` IDA,
  `GO:2000311` `NOT` IDA, `GO:1904717` IMP and `NOT` IDA, `GO:0007613` IMP,
  `GO:1900273` IMP, `GO:0014069` IDA, `GO:0098839` EXP ×2, `GO:0098978` `NOT`
  IDA, `GO:0098985` `NOT` IDA and IDA, `GO:0005515` IPI (with `Q62108`, Dlg4),
  and the `GO:0098839` `GO_REF:0000044` IEA.
- `SynGO`: **all** of the `GO:0098978` glutamatergic-synapse `is_active_in`
  rows (ten, IDA/IMP/IEP, all on `PMID:29199957`) and **all seven**
  `GO:0099634` postsynaptic-specialization-membrane `is_active_in` rows (also all
  on `PMID:29199957`).
- `GO_Central`: the four IBA rows (`GO:0007214`, `GO:0097112`, `GO:0050811`,
  `GO:0014069`, `GO:0032591`, `GO:0045211`).

Consequence for `source_defects`: the only thing the human `GO:0099634` row
rests on is **SynGO**'s reading of the 2017 AMPAR paper. Any defect about the
*content* of the mouse rows that drive the ISS block goes to **UNIPROT** (they
are UniProt's own rows), not to MGI; a defect about the glutamatergic-synapse /
postsynaptic-specialization-membrane block would go to **SynGO**. I file nothing
against MGI.

### Donor annotations that the ISS rows do *not* carry

Checked in QuickGO for the three terms this review adds as `NEW`:
`Q8C3Q5` does **not** carry `GO:0099602`, `GO:0030165` or `GO:0032228`, nor any
descendant of them. Per the settled repo convention (batch-5 lesson), the `NEW`
rows stay **ISS** (`ECO:0000250`, a curator's inference from a similar protein's
experimental data) rather than being recoded to `ISO`, and each row's reason says
so. The missing mouse annotations are a **curation gap on `Q8C3Q5`**, recorded
here and raised in `suggested_questions`, not as a `knowledge_gaps` entry
(`CURATION` alone is not a knowledge gap).

### The two PAINT nodes

Both PANTHER hosts are blocked here, so no `SHISA7-phylo.yaml` exists and no
node could be inspected directly; `just phylo` was not run, and the
`missing_tree_evidence` warning on the one over-annotated IBA row is expected.
As an offline substitute I queried QuickGO by `withFrom` for each node:

- **`PTN002838860`** (the node behind the three GABA rows: `GO:0007214`,
  `GO:0050811`, `GO:0097112`) — 66 annotations, and every gene product under it
  is a *shisa7* orthologue (`shisa7.S`, `SHISA7`, `shisa7b`, `LOC105355947` …).
  A Shisa7-specific node carrying only the three GABA terms: exactly what the
  2019 mouse work would license. The human row's `WITH/FROM` is
  `MGI:MGI:3605641|PANTHER:PTN002838860`, and `MGI:3605641` resolves through
  NCBI Gene (eutils) to **mouse Shisa7** (gene 232813, alias ckamp59) — i.e. the
  gene's own orthologue is the seed. Per CLAUDE.md that is the legitimate
  self-seed case, never `CIRCULAR_OR_REDUNDANT`.
- **`PTN000779584`** (the node behind `GO:0014069`, `GO:0045211`, `GO:0032591`)
  — 451 annotations over **26 distinct symbols** spanning *shisa6*, *shisa7*,
  *shisa8* and *shisa9*, and carrying `GO:0014069`, `GO:0032591`, `GO:0045211`,
  `GO:0048172` regulation of short-term neuronal synaptic plasticity and
  `GO:0032281` AMPA glutamate receptor complex. This is the whole CKAMP clade,
  and the terms on it are the **AMPAR-auxiliary** profile of Shisa6/Shisa9.
  The seeds resolve (eutils) to: `MGI:1919805` = **Shisa9** (gene 72555, alias
  Ckamp44), `MGI:2685725` = **Shisa6** (gene 380702, alias ckamp52),
  `MGI:3605641` = **Shisa7**.

  The `GO:0014069` and `GO:0045211` rows carry all three seeds (Shisa9, Shisa6,
  Shisa7) plus the node. The **`GO:0032591` dendritic spine membrane row carries
  only `MGI:MGI:1919805` (Shisa9) and the node** — no Shisa7 or Shisa6 seed.
  That single-paralogue seeding is the basis of the one
  `MARK_AS_OVER_ANNOTATED` in this review (§5). Note the brief's batch-6 lesson:
  I have *not* claimed the node's seed list matches the row's `WITH/FROM`; the
  QuickGO view gives the node's annotations, not PAINT's dated seed export, and
  no `interpro/panther/PTHR31774/` directory exists in this checkout, so there is
  neither an `-entries.csv` nor a `-paint.tsv` to read. Everything above about
  the nodes is a **lead**, not the tree.

## 4. The literature

All primary work is **rodent** (mouse, except the two drug papers, which are
rat). I cached and read seven papers plus the 2015 family paper. Full text is
available for all but `PMID:36216503`
(`grep full_text_available publications/PMID_*.md`: `36216503` is the only
`false`).

### 4.1 Han et al. 2019, Science — the GABA-A story (`PMID:31601770`, full text)

Mouse. Overexpressed Shisa7 "largely colocalized with GABAAR, vesicular GABA
transporter (vGAT), or gephyrin puncta" and an antibody "confirmed robust
colocalization of endogenous Shisa7 with gephyrin"; super-resolution put Shisa7
with GABAARs "in the nanometer range". Co-IP in HEK cells: "α1, α2, and γ2
subunits, but not β2 and β3 subunits, coimmunoprecipitated with Shisa7", and
"cell adhesion assay results supported a direct interaction between Shisa7 and
GABAARs". A 22-residue N-terminal domain (the **GRID**) is "critical for the
Shisa7-GABAAR interaction". Loss of Shisa7 "significantly reduced surface
expression levels of α1, α2, and γ2 GABAAR subunits in hippocampal neurons" and
the same subunits "were significantly decreased in postsynaptic fractions
prepared from Shisa7 KO mice". Functionally, Shisa7 "decreased the weighted time
constant of deactivation" of α1β2γ2 and α2β3γ2 in outside-out patches, and
diazepam "enhanced currents of α2β3γ2/Shisa7 complexes to a greater degree";
"the action of DZ was severely blunted in Shisa7 KO mice".

The negative half, which is what the six `NOT` rows rest on: overexpressed
Shisa7 did not colocalize "with vesicular glutamate transporter 1 (vGluT1),
PSD-95, Homer1, or GluA1 puncta", and "IPSC paired-pulse ratios and excitatory
transmission were not altered in neurons expressing sgRNA#1".

### 4.2 Schmitz et al. 2017, eLife — the AMPAR story (`PMID:29199957`, full text)

Mouse, and it says the opposite about the glutamatergic synapse. "[S]ubcellular
fractionation of hippocampal proteins revealed that Shisa7 was highly enriched in
the Triton-X100-insoluble postsynaptic density (PSD) fraction, in which it
co-purified with PSD-95, GluA2 and GluN2A". Native hippocampal IP-MS: "Shisa7
formed a stable association with AMPAR subunits GluA1, GluA2, and GluA3", and
"we furthermore identified Shisa6 in these native Shisa7 complexes"; PSD-95 was
"the most prominent PDZ domain-containing interactor", confirmed by direct
two-hybrid, and "the association between Shisa7 and PSD-95 is dependent on the
Shisa7 type II PDZ-ligand motif". Shisa7 colocalized with Homer1 along dendrites.

Function: KO accelerated AMPAR current decay in CA1 ("the decay of mEPSCs was
slower than in Shisa7 KO"), while in HEK cells "Shisa7 slowed down recovery from
desensitization" and lowered desensitization on long applications — **but** it
"did not alter AMPAR deactivation, rise time, or rectification". Importantly for
the clustering rows, immunoblotting of the synaptic membrane fraction "revealed
no difference in the levels of (subunits of) the AMPAR, NMDAR, PSD-95, TARPs,
CNIH, Shisa9 or Shisa6 present at the synapse". Phenotypes: "Shisa7 KO mice
showed a decrease in the maintenance phase of hippocampal LTP compared with WT
littermates" and "mice lacking the Shisa7 protein show reduced acquisition and
expression of a contextual fear memory, but no difference in auditory fear
learning or anxiety".

### 4.3 Farrow et al. 2015, eLife (`PMID:26623514`, full text)

The family paper, and UniProt's other `CC` reference. CKAMP59 = Shisa7. "[A]ll
novel CKAMPs bind to GluA1 and GluA2 in a heterologous expression system"
(anti-flag co-IP, HEK293/T17), but "[i]n contrast to the other auxiliary
subunits, CKAMP59 did not modulate GluA1- or GluA2(Q)-mediated current
kinetics". So Farrow supports AMPAR **binding** and contradicts AMPAR **gating
modulation** — the mirror image of Han 2019, which contradicts the binding.
Farrow also records an alternatively spliced exon: "Exon 3 of CKAMP52 and exon 4
of CKAMP59 encode 32 and 17 intracellular amino acids, respectively, downstream
of the AMPAR-interacting domain and upstream of the PDZ motif", inserted at
position 280 of CKAMP59. UniProt's mouse entry carries this as
`VAR_SEQ 280..296` with `ECO:0000269`; the human entry **has no `VAR_SEQ` and no
alternative products**. I did not file a `MISSING_ISOFORM` defect: the splice
is documented in mouse only, Ensembl is blocked here, and the human chain (538
aa) is not simply the mouse canonical (558 aa) minus the 17-residue insert, so I
cannot show that the human gene has the same alternative exon. Raised as a
question instead.

### 4.4 The Lu-lab GABA-A follow-ups

- `PMID:33761345` (Cell Reports 2021, full text), mouse: "Shisa7 KO reduces tonic
  inhibition mediated by α5-GABAAR, but not δ-GABAARs, in hippocampal CA1
  neurons"; "in Shisa7 KO hippocampal neurons, surface and total α5-GABAARs as
  well as tonic inhibition are significantly decreased";
  "Shisa7-dependent regulation of tonic inhibition requires protein kinase A
  (PKA) that phosphorylates Shisa7 at serine 405 (S405)"; "the increase of tonic
  inhibition in the wake state is abolished in Shisa7 KO mice".
- `PMID:35534528` (Neuropsychopharmacology 2022, full text), mouse S405A
  knock-in: "α1/α2/α5-GABAAR surface expression and GABAergic inhibition were
  decreased in hippocampal neurons in KI mice"; "we have discovered that
  NMDAR-dependent iLTP in hippocampal neurons requires Shisa7 S405
  phosphorylation"; the behavioural readout is "locomotor hyperactivity, longer
  grooming periods and impaired sleep homeostasis".
- `PMID:36216503` (J Neurosci 2022, **abstract only** — the cache has
  `full_text_available: false`, so every quote from it in the review is from the
  abstract and is labelled as such): in HEK293T, Shisa7 "does not change channel
  slope conductance, it reduced the frequency of receptor openings" and
  "modulates GABAAR gating by decreasing the duration and open probability within
  bursts", so that it "accelerates GABAAR deactivation by governing the time spent
  between close and open states during gating".

**Residue caution.** The papers' functional site is mouse **S405**. UniProt's
mouse entry annotates `MOD_RES 438` phosphoserine and `MOD_RES 532`
phosphothreonine, both from `ECO:0007744` (large-scale phosphoproteomics), and
the human entry mirrors them at 417 and 512 by similarity (human 417 is indeed a
serine in the `SQ` line; the 21/20-residue offsets match the 558→538 length
difference). 438 − 17 (the exon-4 insert) = 421, not 405, so **UniProt's
annotated phosphosites are not demonstrably the papers' S405**, and I make no
residue mapping claim in the review. The human equivalent of the functionally
characterised S405 is not individually annotated — a question for UniProt.

### 4.5 The rat drug papers, and the only human data

- `PMID:39725299` (Biol Psychiatry 2025, full text). Machine learning on the
  **human** orbitofrontal-cortex transcriptome of opioid users picked SHISA7;
  "Consistent with the trend observed in the human heroin users, Shisa7
  expression in the rat OFC was downregulated following repeated heroin
  self-administration"; rat OFC overexpression augmented heroin seeking. This is
  the only human-derived datum anywhere in the corpus, and it is transcript
  abundance, not protein function — nothing GO-annotatable for the human protein.
  Its co-IP/MS is relevant to the discrepancy: "Expanded insight about Shisa7 was
  obtained from the co-immunoprecipitation/mass spectrometry that illuminated the
  SHISA7 protein complexes as containing both GABA- and glutamatergic proteins,
  thus unifying previous conflicting reports". **But read the partner list before
  taking that as support for ionotropic glutamate receptor binding**: the named
  partners are "GABA (Gabbr1, Gabrb2) and glutamate receptors (Grm3, Gripap1)" —
  a GABA-**B** receptor, a GABA-A β2 subunit (which Han 2019 reports does *not*
  interact), a **metabotropic** glutamate receptor and a GRIP-associated protein.
  No GluA subunit. So it does not settle the AMPAR-binding question, and the
  Gabrb2 hit actually sits against Han 2019's β2/β3 negative.
- `PMID:41242192` (JPET 2025, full text), rat knockdown: Shisa7 "plays a crucial
  role in mediating the discriminative-stimulus effects of ethanol, alprazolam,
  and pentobarbital, as well as the reinforcing effects of ethanol".

## 5. The AMPAR/GABA-A discrepancy, and how this review handles the six NOT rows

UniProt states the problem itself, in `CC CAUTION` on both the human and the
mouse entry: SHISA7 "has been reported to interact with AMPAR subunit GRIA1 in
heterologous conditions and in the brain… However, it was later demonstrated
that SHISA7 does not colocalize neither interact with AMPAR, but with
GABA(A)R… Therefore additional experiments are needed to understand the
discrepancy for SHISA7 function." On the **mouse** donor, QuickGO shows both
polarities side by side for four of the six negated terms (`GO:0035255`,
`GO:1904717`, `GO:0098978`, `GO:0098985`), with the positive side from
`PMID:29199957` and the negative side from `PMID:31601770`. UniProt's ISS
transfer carried **only the negative side** to human, so the human entry asserts
as settled what the mouse record and UniProt's own caution both call unresolved.
That one-sided transfer is filed as a defect.

Row by row, and the verdicts are deliberately *not* uniform:

- `GO:1904717` **regulation of AMPA glutamate receptor clustering** (NOT) →
  **ACCEPT**. This is the one negative on which both papers agree: Schmitz
  reports "no difference in the levels of (subunits of) the AMPAR, NMDAR,
  PSD-95, TARPs, CNIH, Shisa9 or Shisa6 present at the synapse" in the KO, and
  Han reports excitatory transmission unaltered. The anomaly is on the *mouse*
  entry, which also carries a positive `involved_in` IMP keyed to
  `PMID:29199957` — the very paper whose result is negative. Filed as
  `MISSING_NEGATION` against UniProt, record `UniProtKB:Q8C3Q5`.
- `GO:2000311` **regulation of AMPA receptor activity** (NOT) → **REMOVE**.
  Removing a NOT row doubts the negative without asserting the positive, which
  is exactly the position here. Han's support for this negative is that evoked
  excitatory transmission was unchanged after acute single-cell deletion — an
  amplitude measurement, not a gating one. The matched experiments say
  otherwise: in the KO "the decay of mEPSCs was slower than in Shisa7 KO" (i.e.
  faster without Shisa7), and in HEK cells "Shisa7 slowed down recovery from
  desensitization". UniProt's own `CC FUNCTION` simultaneously says Shisa7 "May
  affect channel kinetics of AMPA-type glutamate receptors", which the NOT row
  contradicts. The distinction from the row above in one sentence: the two
  papers agree that Shisa7 does not change how many AMPARs sit at the synapse,
  and disagree about whether it changes how those receptors gate. No positive
  `GO:2000311` row is added — the validator forbids `NEW` on a term already in
  GOA, and the claim is not established anyway.
- `GO:0035255` ionotropic glutamate receptor binding (NOT), `GO:0032281` AMPA
  glutamate receptor complex (NOT), `GO:0098978` glutamatergic synapse (NOT),
  `GO:0098985` asymmetric, glutamatergic, excitatory synapse (NOT) →
  **UNDECIDED** ×4. Here the two papers performed the *same* assays and got
  opposite answers (co-IP both ways; colocalisation with PSD-95/Homer1/GluA1
  both ways), the 2025 rat co-IP/MS does not adjudicate because its glutamate-side
  partners are metabotropic, and the curated source itself says more experiments
  are needed. These are not `UNDECIDED` for want of access — all the relevant
  full texts were read — but because the claim genuinely is not clear.

Nothing in the kept set conflicts by ancestry with a kept NOT: I checked in
QuickGO that `GO:0098978` and `GO:0098985` are not ancestors of `GO:0014069`,
`GO:0098839` or `GO:0032591`, and that `GO:1904717` and
`GO:2000311` are not in an ancestor/descendant relation with each other or with
`GO:0106040`.

## 6. The location rows, and one ontology wrinkle worth flagging

Ancestry over `is_a`/`part_of` alone, checked in QuickGO
(`ontology/go/terms/GO:0098839/ancestors?relations=is_a,part_of`, 18 ancestors):
the ancestors of `GO:0098839` postsynaptic density membrane include `GO:0045211`
postsynaptic membrane, `GO:0014069` postsynaptic density, `GO:0099634`
postsynaptic specialization membrane, `GO:0098794` postsynapse, `GO:0097060`
synaptic membrane, `GO:0098590` plasma membrane region and `GO:0016020` membrane.

**OLS returns a narrower closure for the same term** — 12 ancestors, with neither
`GO:0045211` nor `GO:0014069` among them. The two services disagree, and this
review relies on QuickGO, which is what the repository's own checks use. The
disagreement is recorded here because an earlier pass over this file took the OLS
answer and marked `GO:0045211` as entailed by nothing; that was wrong, and a later
reviewer meeting the OLS answer should know which closure was relied on.

`GO:0032591` dendritic spine membrane is in none of those lines (it sits under
`GO:0043197` dendritic spine / `GO:0030425` dendrite / `GO:0032589` neuron
projection membrane). So the two broad membrane rows get the same verdict, by the
same route:

- `GO:0099634` is entailed by `GO:0098839`, which the review keeps and names as
  the location of both core functions (a core-function location counts as
  `is_active_in`, the qualifier this row carries) → `TOO_GENERAL`, which is the
  test the batch-3 lesson sets.
- `GO:0045211` is entailed by `GO:0098839` on the same QuickGO closure, and its
  row carries the same `is_active_in` qualifier → `TOO_GENERAL`. It is not a
  `MODIFY` candidate: the row is propagated and stops at this granularity by
  construction (2026-11-14 ruling).

`GO:0032591` **dendritic spine membrane** (IBA) is the over-annotation. Its only
seed is mouse **Shisa9**, the paralogue whose glutamatergic-synapse localisation
Han 2019 explicitly contrasts with Shisa7's ("Whereas overexpressed Shisa6 and
Shisa9 were localized at glutamatergic synapses… overexpressed Shisa7 largely
colocalized with GABAAR, vesicular GABA transporter (vGAT), or gephyrin
puncta"). Dendritic spines carry excitatory synapses; the GABAergic inputs
Shisa7 is established to serve are on shafts and somata, and Han's immunogold
work is at "somatic symmetric synapses". `MARK_AS_OVER_ANNOTATED`, not `REMOVE`,
because Schmitz's Homer1 colocalisation and spine-loss-on-overexpression are a
real counter-observation and are quoted against the verdict in the row.

**The wrinkle.** `GO:0014069` postsynaptic density is defined, verbatim from
QuickGO, as "An electron dense network of proteins within and adjacent to the
postsynaptic membrane of an asymmetric, neuron-neuron synapse. Its major
components include neurotransmitter receptors and the proteins that spatially and
functionally organize them such as anchoring and scaffolding molecules, signaling
enzymes and cytoskeletal components." — note the word *asymmetric* — and QuickGO
confirms it is under `GO:0032279` asymmetric synapse; `GO:0098839` is `part_of`
it. `GO:0032280` symmetric synapse is defined, again verbatim, as "A synapse that
lacks an electron dense postsynaptic specialization. In vertebtrates, these occur
primarily on dendrite shafts and neuronal cell bodies and involve persynapses
containing clusters of predominantly flattened or elongated vesicles and are
typically inhibitory." (the misspelling is GO's). So UniProt's curated `SUBCELLULAR LOCATION` for this protein —
"Postsynaptic density membrane", with the note "Localizes at GABAergic inhibitory
synapses and colocalizes with gephyrin in hippocampal neurons" — pairs a term
restricted to the *asymmetric* synapse with a note about the *symmetric* one. I
have kept the PSD and PSD-membrane rows (the Triton-insoluble PSD fraction is
direct evidence in both papers, and that fraction does not resolve symmetric from
asymmetric postsynapses) and added the inhibitory counterpart term rather than
substituting it, so the file records both reported sites. This is raised as a
question for the ontology editors and for UniProt rather than as a defect: the
PSD claim is not false, and GO offers no "inhibitory postsynaptic density".

The counterpart term does exist at the membrane level: **`GO:0099164`
postsynaptic specialization membrane of symmetric synapse**, a child of
`GO:0099634` and a sibling (not an ancestor or descendant) of `GO:0098839`.
Verified non-obsolete in QuickGO, with ancestors
`GO:0099629, GO:0099634, GO:0045211, GO:0099572, GO:0032280, GO:0097060,
GO:0098590, GO:0098794, GO:0098984, GO:0005886, GO:0016020, GO:0030054,
GO:0045202, GO:0043226, GO:0071944, GO:0110165`.

**It cannot be added, and an earlier draft of this review wrongly added it.**
`GO:0099634` and `GO:0045211` are both in that ancestor list and both are GOA
rows on this gene, so a `NEW` `GO:0099164` row is a descendant of two terms the
gene already carries. CLAUDE.md: "Reject a term that is an ancestor or
descendant of another you are proposing, or of one the gene already carries.
That is redundancy, not added coverage." That bullet's lead-in is about `NEW`
process terms and `GO:0099164` is a cellular component, but the bar reaches CC
terms all the same: the stated reason is redundancy, which does not depend on
the aspect, and the repo's only carve-out from the bar — the root-organelle
lumen case in `projects/ORGANELLES.md` rule 7 — is itself a CC rule, which would
be unnecessary if CC terms sat outside the bar. That carve-out is scoped to the
five root organelle terms and does not reach synapse terms. So the row is gone,
the two core functions take `GO:0098839` as their location, and what the gene
thereby cannot say is filed as a `suggested_questions` entry to the GO CC
editors, SynGO and UniProt.

## 7. The Affinage record

`SHISA7-deep-research-affinage.md` (provider file, never edited). Its narrative
and its seven dated findings are **accurate** against the papers I read: the
GABA-A auxiliary-subunit account, the single-channel gating mechanism, the S405
story, the KI phenotypes and both rat drug papers all check out, and it is
correctly explicit that the AMPAR and GABA-A lines of work both exist. Two
problems in its machine-readable grounding block:

1. `molecular_activity: GO:0098772 molecular function regulator activity,
   GO:0060089 molecular transducer activity`. `GO:0060089` **molecular
   transducer activity** is wrong: Shisa7 is not a receptor or a transducer; it
   is an auxiliary subunit that modulates another protein's receptor activity.
   `GO:0098772` is right but generic; the fitting term is `GO:0099602`
   neurotransmitter receptor regulator activity, which this review adds. Filed
   as `WRONG_STATEMENT` on `slot: molecular_activity` (the PSPN review records
   the identical `GO:0060089` error against the same provider).
2. `partners: GABRA5, GABRA2, GABRA1`. `GABRG2` is missing although it is one of
   the three subunits Han 2019 shows co-immunoprecipitating, and GABRA5 is listed
   as a partner although what the α5 paper shows is that Shisa7 controls
   α5-GABAAR **exocytosis**, not that the two bind. Recorded in the
   `reference_review` notes rather than as a second defect, because partner lists
   are summaries and the α5 relationship is real.

Its Reactome grounding (`R-HSA-112316` Neuronal System, `R-HSA-9609507` Protein
localization) could not be confirmed: both entries are cached locally and
**neither names SHISA7** (`grep -c "SHISA7\|Shisa7"` returns 0 for each). Those
cached entries hold pathway summaries rather than participant lists, so this is
not proof of absence, and there is no Reactome row on this gene to judge; I quote
nothing from them.

## 8. Other source defects filed

- **UNIPROT, `CC SUBUNIT`, record `UniProtKB:A6NL88`.** The sentence "May
  interact with AMPAR subunits GRIA1, GRIA2 and GRIA3 and AMPAR auxiliary
  proteins SHISA6 and SHISA7." lists **SHISA7 as an interactor of SHISA7**. The
  mouse entry carries the same sentence, keyed to `PMID:26623514` and
  `PMID:29199957`, and I read both in full: Farrow shows CKAMP-GluA co-IPs only,
  and in Schmitz the only Shisa paralogue found is Shisa6 ("we furthermore
  identified Shisa6 in these native Shisa7 complexes") — Shisa7 appears in that
  table as the **bait**. So the self-listing looks like the bait being read out
  of its own IP-MS table; `SHISA9` is the plausible intended value but neither
  cited paper tests a Shisa7–Shisa9 interaction, so I name it as a candidate
  only. A second, smaller problem in the same sentence on the mouse entry: the
  Shisa6 association was found in **native hippocampal complexes**, not "in
  heterologous cells". `requested_change: CHECK`, `cause: OTHER`.
- **UNIPROT, record `UniProtKB:Q8C3Q5`, `MISSING_NEGATION`** on the mouse
  positive `GO:1904717` IMP row (see §5).
- **UNIPROT, record `UniProtKB:A6NL88`, `Qualifier`** — the one-sided ISS
  transfer of the contested negations (see §5). `requested_change: CHECK`,
  `confidence: PROBABLE`, `cause: CONTEXT_NOT_ASSAYED` does not fit; recorded as
  `OTHER` with the mechanism named. Two points the explanation has to get right,
  both re-checked in QuickGO (`geneProductId=UniProtKB:Q8C3Q5`, 43 rows).
  First, only **three** of the four human rows left `UNDECIDED` sit on a donor
  term that carries both polarities: `GO:0035255`, `GO:0098978` and
  `GO:0098985`. `GO:0032281` has a single donor row, `NOT|part_of` IDA on
  `PMID:31601770`, and no positive row at all, so nothing was selected away when
  it was transferred; it is named in the defect as a row left `UNDECIDED` but not
  as a one-sided transfer. Second, the positives are **not** all UniProt's: the
  `GO:0035255` and `GO:0098985` positives are UniProt's own rows, while every
  `GO:0098978` positive is an `is_active_in` row assigned by **SynGO** (§3). That
  distinction decides routing — `docs/source_defects.md` keeps `SYNGO` separate
  from UniProt and from `GO_CENTRAL` — so the explanation states it rather than
  writing "every one of them assigned by UniProt".
- **ALLIANCE, record `HGNC:35409`, `MOD_provided_gene_description`.** The
  automated description served for human SHISA7 (NCBI Gene 729956, "provided by
  Alliance of Genome Resources, Oct 2026", retrieved through eutils on
  2026-12-24) **drops the NOT qualifier on three rows**: it says "Predicted to
  enable GABA receptor binding activity and ionotropic glutamate receptor binding
  activity", "Predicted to be located in asymmetric, glutamatergic, excitatory
  synapse and postsynaptic density membrane" and "Predicted to be active in
  glutamatergic synapse; postsynaptic density; and synaptic membrane" — while
  GOA's only rows for `GO:0035255`, `GO:0098985` and `GO:0098978` on this entry
  are `NOT|enables` and `NOT|located_in`. The description therefore states the
  opposite of the annotation for all three, and converts `located_in` to "active
  in" for the third. `confidence: CONFIRMED`, `requested_change: CHECK`. Note
  that no `supported_by` can be attached: the evidence is the gene's own GOA
  file, and CLAUDE.md makes citing a GOA file a blocking error, so the comparison
  is written out in the explanation instead.

## 9. NEW rows added (three, all ISS from `UniProtKB:Q8C3Q5`)

| term | aspect | why | donor carries it? |
|---|---|---|---|
| `GO:0099602` neurotransmitter receptor regulator activity | MF | The MF the whole GABA-A story needs and GOA lacks: Shisa7 binds GABAARs and changes their deactivation, single-channel burst kinetics and benzodiazepine sensitivity. The definition explicitly covers "changes in desensitization rate, ligand affinity, ion s[electivity]". | no |
| `GO:0032228` regulation of synaptic transmission, GABAergic | BP | KO selectively reduces mIPSC frequency, evoked IPSCs and unitary IPSCs at two interneuron inputs; tonic inhibition and iLTP are Shisa7- and S405-dependent. Sibling of `GO:1900273` under `GO:0099177`, not an ancestor or descendant of anything on the gene. | no |
| `GO:0030165` PDZ domain binding | MF | Direct two-hybrid with PSD-95 PDZ1-2, dependent on the C-terminal PDZ ligand; the motif (`EVTV`, `MOTIF 535..538`) is conserved in the human sequence and sits in the cytoplasmic topological domain. Non-core. | no (`Q8C3Q5` carries only bare `GO:0005515` IPI with `Q62108`/Dlg4) |

`GO:0099645` neurotransmitter receptor localization to postsynaptic
specialization membrane was considered and **not** added: `GO:0097112` GABA
receptor clustering already carries that claim on this gene, and a second
localization process term would be redundant coverage rather than added
information.

`GO:0098982` GABA-ergic synapse was considered and **not** added either. The
original reason was that the membrane-level `GO:0099164` is more specific and
matches a single-pass membrane protein better, so adding both whole-synapse and
membrane terms would be over-annotation. With `GO:0099164` now barred (§6) that
reason no longer stands on its own, but the term is still not added: it is not a
descendant of anything on the gene, so the redundancy bar does not reach it, and
it is left out on its own merits instead — a whole-synapse term for a
single-pass membrane protein says less about where the protein sits than the
membrane rows already on the entry do, and the inhibitory localisation it would
record is the thing the `suggested_questions` entry asks GO about rather than
something to assert sideways here.

## 10. Open questions carried into the review

1. Does human SHISA7 protein do any of this? Nothing beyond transcript abundance
   and a brain-enriched expression pattern has ever been measured on the human
   protein, and the whole annotation set is `by similarity` from mouse.
2. The AMPAR/GABA-A discrepancy (§5) — unresolved at the source.
3. Why does `Q8C3Q5` carry neither `GO:0099602` nor `GO:0032228` nor
   `GO:0030165` when the mouse experiments that establish all three are the ones
   UniProt already cites? A curation gap on the donor.
4. Should GO offer an inhibitory counterpart of `GO:0014069`, or should
   `GO:0014069`'s asymmetric-synapse restriction be revisited, given that the
   biochemical "PSD fraction" every paper uses does not separate the two?
5. Does human SHISA7 have the mouse exon-4 equivalent splice variant, and which
   human residue corresponds to the functionally characterised mouse S405?
