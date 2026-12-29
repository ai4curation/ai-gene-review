# MAPK1 notes

Initial Falcon pass, 2026-05-12. MAPK1/ERK2 started as a fully pending review
with 276 existing annotations, so this pass focuses on the safest term-level
curation rather than attempting a primary-source review of every substrate,
interaction, Reactome, and phenotype annotation.

Core molecular function: MAPK1 is ERK2, an ATP-dependent serine/threonine MAP
kinase. Falcon summarizes the core enzymology as direct ATP-dependent
phosphotransfer [file:human/MAPK1/MAPK1-deep-research-falcon.md "ERK2 is a
Ser/Thr MAPK that transfers the γ-phosphate of ATP to Ser/Thr-Pro motifs; like
other protein kinases it binds ATP in an active-site cleft, with MgATP2−
serving as the relevant phosphoryl donor in vitro."]. I therefore accepted MAP
kinase activity, protein serine/threonine kinase activity, ATP binding, and
protein phosphorylation, while modifying broader or incomplete kinase terms to
the specific MAP kinase/serine-threonine kinase terms.

Core process: the most defensible biological process is canonical ERK/MAPK
cascade signal transduction. Falcon places ERK2 downstream of Ras-RAF-MEK and
growth-factor inputs [file:human/MAPK1/MAPK1-deep-research-falcon.md "ERK2 is
consistently positioned as a downstream effector in the Ras–Raf–MEK–ERK signal
transduction cascade, converting extracellular cues (including growth
factors/serum) into intracellular phosphorylation events and responses."]. I
accepted ERK1 and ERK2 cascade, MAPK cascade, and intracellular signal
transduction, and kept receptor-specific contexts such as EGFR/ERBB/insulin
signaling as non-core.

Core localization: the best-supported localizations are cytoplasmic/cytosolic
localization in unstimulated cells plus stimulus-dependent nuclear
accumulation. Falcon states that ERK is mainly cytoplasmic in quiescent cells
and accumulates in the nucleus after activation
[file:human/MAPK1/MAPK1-deep-research-falcon.md "ERK is predominantly
cytoplasmic in quiescent cells and accumulates in the nucleus after activation
by certain stimuli; nuclear ERK phosphorylates nuclear targets and contributes
to induced gene expression programs."]. Cytosol and nucleus are the core locations.
The cytoplasm rows are TOO_GENERAL because cytosol entails cytoplasm. Nuclear
and nucleoplasm localization carry the stimulus-dependent caveat. Most repetitive
Reactome cytosol/nucleoplasm rows and more specific compartments remain pending
unless later primary-source review supports a stronger decision.

Over-annotation cautions: Falcon explicitly warns that downstream proliferation,
differentiation, apoptosis, migration, developmental, transcriptional, and
disease terms are often ERK pathway outcomes rather than direct MAPK1
functions [file:human/MAPK1/MAPK1-deep-research-falcon.md "Many sources link
ERK signaling to proliferation/differentiation and disease contexts, but these
are typically emergent outcomes of the pathway rather than direct MAPK1
enzymatic functions."]. I marked a small set of automated broad developmental
or transcriptional annotations as over-annotated and retained some source-backed
downstream processes as non-core.

Review follow-up: stress-activated MAPK cascade terms should not be treated as
valid non-core ERK2 biology, because GO:0051403/GO:0032872 are JNK/p38-oriented
stress MAPK terms rather than canonical ERK cascade terms. I marked the
automated stress-cascade rows as over-annotated and left the PMID-backed rows
UNDECIDED pending source-level review.

Protein binding: MAPK1 has many reported interacting partners, but the generic
GO:0005515 term is not useful for this gene. Falcon notes that ERK docking is
motif/exosite-mediated and that generic protein binding risks over-annotation
[file:human/MAPK1/MAPK1-deep-research-falcon.md "Because docking is
motif-driven and structurally/biochemically dissectable, using only “protein
binding” is typically uninformative and risks over-annotation."]. I left the
generic protein-binding rows pending for partner-specific follow-up, while
keeping the more informative phosphatase-binding term as non-core.

Left for later: a source-level review should triage individual substrates,
protein interactions, Reactome location rows, and old TAS/NAS phenotype rows.
Several annotations remain PENDING where I did not inspect the primary
publication.

Follow-up pass, 2026-09-30. `just fetch-gene human MAPK1` backfilled
qualifiers/supporting entities and added a block of 49 new pending rows. I
reviewed the newly pending set: 48 rows were generic GO:0005515 protein-binding
IPI assertions from PMID-supported interaction studies, and one was a rat
MAPK1-supported ISS row for GO:0035094 response to nicotine.

The GO:0005515 backfill rows were removed rather than retained as non-core
because the current review policy treats bare protein binding as uninformative
for a multi-partner kinase. ERK2 clearly uses partner docking and binds many
substrates, phosphatases, scaffolds, and regulators, but a generic GO:0005515
row cannot distinguish those mechanisms and should only be reintroduced through
a more specific, source-backed term when one exists.

The duplicate GO:0035094 response to nicotine row was kept as non-core,
matching the already reviewed mouse/rat-supported nicotine response rows:
nicotine is an upstream stimulus context that can recruit ERK signaling, not
MAPK1's primary conserved function.

## 2026-12-13 MECHANOBIOLOGY pass

Both GO:0005925 focal-adhesion rows are KEEP_AS_NON_CORE. The IEA location is
transferred from mouse Mapk1 (P63085). The TAS cites a review whose cached
abstract describes ERK signaling across compartments [PMID:19565474
"targets at distinct subcellular compartments"].
Yin et al. detected both activated ERKs together at focal adhesions after EGF
stimulation [PMID:15923189 "Immunofluorescence showed that GIT1 co-localized with phospho-ERK1/2 in focal adhesions after epidermal growth factor stimulation."].
GIT1 knockdown reduced that local pool [PMID:15923189 "GIT1 small interfering RNA significantly inhibited ERK1/2 recruitment to and activation in focal adhesions."].
This supports stimulus-dependent recruitment. The imaging does not resolve the two kinases.

Hu et al. measured ERK1/2 phosphorylation downstream of MEK in stretched human
umbilical vein endothelial cells (Fig. 3C) [PMID:23977025 "PD98059, a selective inhibitor of MEK1/2, inhibited stretch-induced phosphorylation of Erk1/2 in a dose-dependent manner"].
This experiment does not establish a force-detection role for ERK2.

## 2026-11-03 ORGANELLES batch 4 (mitochondrion rows)

Rows: GO:0005739 IEA (GO_REF:0000107, Ensembl projection from mouse Mapk1 P63085) and TAS (PMID:19565474),
both located_in, both MARK_AS_OVER_ANNOTATED before. No sub-compartment rows.

Checks:
- QuickGO (2026-11-03): mouse Mapk1 mitochondrion rows are MGI IDA PMID:11884367 and UniProt TAS PMID:19565474.
  The IDA is Baines et al. 2002, abstract-only [PMID:11884367 "MAPK co-localized with cardiac mitochondria"];
  projection not circular, ER control of the fraction not checkable.
- TAS review PMID:19565474 is abstract-only and does not mention mitochondria.
- Primary studies: PMID:18545666 (full text, mouse LP07) [PMID:18545666 "caused ERK2 retention in mitochondria"],
  subfractionation to OMM and IMS (no ER marker); PMID:15030409 (rat brain, abstract-only) [PMID:15030409 "outer
  membrane/intermembrane space fraction"]; PMID:19847302 (HeLa, ERK1, full text) with ER contamination indexes
  [PMID:19847302 "5′ nucleotidase and glucose-6-phosphatase were determined in mitochondria from HeLa cells"].

Outcome: both rows MARK_AS_OVER_ANNOTATED -> KEEP_AS_NON_CORE (minor stimulus-dependent pool; the earlier
action read the term as a core-location claim). Stays at root: transient trafficking (TRAF3/BRAF precedent), no
targeting signal, OMM vs IMS split, antibodies do not separate ERK1/ERK2. References added: PMID:11884367,
PMID:18545666, PMID:15030409, PMID:19847302.

## 2026-11-18 ORGANELLES Golgi batch 3 (Golgi apparatus rows)

- Two GO:0005794 rows: IEA GO_REF:0000117 (ARBA00028708) and TAS PMID:19565474 (UniProt), both
  `located_in`. Both stay MARK_AS_OVER_ANNOTATED; reasons rewritten (the old reason argued
  "non-core", which is a different action).
- Check: no readable paper places ERK2 at the Golgi with a marker. The marker-controlled study of the
  Golgi ERK pool, PMID:16533948 (full text cached; Shaul and Seger 2006, PMC2063732), finds the pool is
  the ERK1 splice form ERK1c ["Interestingly, these ERKs were not found to be associated with the
  fragmented Golgi"; "the monophosphorylated ERK colocalized with ERK1c but not with ERK1/2"].
  PMID:23241949 notes MEK1-driven Golgi fragmentation reported independent of ERK1/ERK2. ERK2
  phosphorylates GRASP55 in mitotic extracts (PMID:11408587, abstract only) - a Golgi substrate, not a
  localization.
- PMID:19565474 (the TAS source, a Seger-lab review) is abstract-only and its abstract does not name
  the Golgi; no PMCID. UNDECIDED was the close alternative for the TAS row.
- Newly cached and cited: PMID:16533948, PMID:11408587.

## 2026-12-29 re-audit of the negative calls (REMOVE / MARK_AS_OVER_ANNOTATED)

All 38 substantive negatives were `MARK_AS_OVER_ANNOTATED` (the 34 `REMOVE`s are all bare `GO:0005515`,
which is routine policy). The marks divided into two formulas.

**Formula A — the localisation rows (~18).** *"Falcon synthesis supports cytoplasmic/cytosolic and
stimulus-dependent nuclear localization as core; the X location is a context-/pathway-specific or
high-throughput-derived assignment that should not be promoted to a core ERK2 localization."* That reason
**argues for `KEEP_AS_NON_CORE` and then takes a different action** — "context-specific, not core" is what
non-core means, while `MARK_AS_OVER_ANNOTATED` says the claim is probably not true. Two further problems:
the source is mischaracterised (PMID:19565474 is *"The ERK signaling cascade — views from different
subcellular compartments"*, a narrative review of exactly this question, and a TAS from such a review is
the code's intended use), and the authority invoked is a deep-research file — a synthesis is not evidence
that a reported localisation is wrong.

**Formula B — the stress-activated cascade rows (4).** *"GO:0051403 refers to stress-activated MAPK
cascade biology associated with JNK/p38 signaling, not the canonical ERK1/ERK2 cascade."* **The ontology
does not say this.** `GO:0051403` is *"A MAPK cascade that starts with the activation of a stress-activated
MAP kinase cascade"* — keyed on the activating stimulus, not on which MAPK — and sits under `GO:0031098`
and `GO:0033554`. GO keys the kinase-specific cascades separately and *by membership*: `GO:0007254` is *"A
MAPK cascade containing at least the JNK (MAPK8) MAP kinase"*, `GO:0038066` names p38MAPK, `GO:0070371`
names ERK1/ERK2. Neither JNK cascade nor p38MAPK cascade is a child of `GO:0051403`; its children are the
regulation terms plus the *fungal* filamentous-growth and cell-integrity cascades. The comparator check
settles it: `GO:0051403` exact in human+mouse+rat returns **127 annotations across 25 gene products, 21 of
them IDA**, including MAPK3/Mapk3 (ERK1, 10 rows) and MAPK1/Mapk1 itself (10 rows) alongside MAPK8,
MAPK11, MAPK13, MAPK14, MAP2K6 and MAP2K7 — so the query returns the JNK/p38 components it should, and the
negative the claim needs is simply not there.

### Three mis-attribution suspicions, withdrawn by the reference-level check

This is the gene where "an annotation pattern is a lead, never the proof" did most of the work — in the
direction of **dropping** accusations.

| Row | What looked wrong | What the reference-level view showed |
|---|---|---|
| `myelination`, `Schwann cell development` | PMID:10704452 mutates *erbB2*, and its **cached full text never mentions ERK or MAPK** | MGI made **28 annotations** from it — Egr2, Map2k1, **Mapk1**, Erbb2 all to `GO:0014044`/`GO:0042552` by IMP. PMID:18760695 is clearer still: 26 annotations covering Erbb2, **Grb2**, **Hras**, Map2k1, Mapk1. Grb2 and Hras are plainly not mutated either — deliberate pathway-level annotation, not a slip |
| `skeletal muscle tissue growth` | PMID:38198890 is an STX11/CD36 fatty-acid paper whose abstract never mentions ERK | UniProt made **30 annotations** from it, including mouse Mapk1 → `GO:0004707` **MAP kinase activity by IDA**. The full text contains ERK work the abstract does not summarise |
| `RNA Pol II CTD kinase` | PMID:12721286 is a CTD **phosphatase** paper; zero ERK/MAPK mentions in the cached entry | UniProt gave `GO:0008353` to **CDK1, CDK7, CDK9 and Mapk1 alike** — four kinases assayed to generate differently-phosphorylated CTD substrate. ERK2 *was* assayed |

A reminder about substring searches: my grep found three `erk` matches in PMID:18760695 — all inside the
author name *Verkhratsky*.

### Raised (28 rows)

The compartment rows each have a **dedicated scaffold study** behind them, which is the opposite of
"high-throughput-derived": MURC/Cavin-4 recruiting ERK to cardiomyocyte caveolae [PMID:24567387, rat IDA];
β-arrestin scaffolding MAPK in pseudopodia during PAR-2 chemotaxis [PMID:12821670, mouse IDA]; MP1/p14 and
Sef via the compartments review. Also raised: centrosome, spindle, mitotic spindle, synapse, plasma
membrane; Pol II transcription (`GO_REF:0000108` is logical inference from annotations this review already
accepts); the four stress-cascade rows; `phosphotyrosine residue binding` (the objection was about
structural mechanism, but `GO:0001784` names the binding activity, and PMID:14636584 shows *"the tyrosine
phosphorylation-dependent association of inactive ERK and ... paxillin"* with the site mapped — kept
non-core because the same complex holds Raf and MEK, so the phospho-dependence could act through assembly);
and the neuroinflammation rows, where ERK1/2 is the assayed node and *"a specific ERK1/2 activator (ceramide
C6)"* reverses the rescue [PMID:31898284].

### The marks that stand (10 rows) — and MAPK1 is the gene where most of them do

1. **Topology.** ERK2's UniProt record carries a single `CHAIN 2..360` and **no `SIGNAL` or `TRANSMEM`
   feature**, so it is translated into the cytosol and cannot reach a secretory-granule lumen.
   `azurophil granule lumen`, `ficolin-1-rich granule lumen` and the two `extracellular region` rows come
   from Reactome neutrophil-degranulation exocytosis reactions whose granule populations are *defined* by
   proteomics — the ficolin entry cites *"(Rorvig et al. 2009, 2013)"* outright.
2. **Pathogen-imposed, and the wrong side of the membrane.** `endoplasmic reticulum lumen` traces to
   Reactome `R-HSA-9636296`, the reaction **"Mce3E binds MAPK1"**: an *M. tuberculosis* lipoprotein
   translocates to the phagocyte ER and holds newly made MAPK1 there. A cytosolic kinase tethered by an
   ER-membrane bacterial protein is on the **cytoplasmic face** (`GO:0098554` per `projects/ORGANELLES.md`),
   not in the lumen — recorded as a `PROBABLE` `CHECK` to Reactome. No `NEW` cytoplasmic-side row, because
   the tether is a bacterial effector, not this gene's biology.
3. **Measured activity of unclear relevance.** The CTD kinase rows keep their marks, but **the original
   reason is backwards and was replaced**: the CTD heptad is YSPTSPS, so its Ser5/Ser2 sites are Ser-Pro
   and a proline-directed kinase is chemically *well suited* to them. The real objection is that ERK2 was
   phosphorylating CTD in a tube as a reagent, beside CDK7 and CDK9 — the dedicated cellular CTD kinases,
   which the same paper annotates identically.
4. **Provenance with nothing behind it.** `ciliary tip` is `GO_REF:0000117` (ARBA, an unvetted prediction)
   with only an ISO behind it in rodent — no primary study and no topic review, so there is nothing to
   promote to non-core.
5. **A reason that needed no repair.** The `telomere maintenance` rows: an RNAi screen hit
   [PMID:21531765] carrying `acts_upstream_of_or_within`, the weakest qualifier, with only ISO rows in
   rodent. Worth stating explicitly in a set where most reasons did need repair.

One reference problem was recorded **as a defect rather than through the action**: `GO:0051403` row #138
cites PMID:11096076, whose cascade is ASK1→JNK/SAPK and which never mentions ERK — but the entry is
abstract-only, so it is a `SUSPECTED` `CHECK` with a full-text request, and the row is kept because the
claim it makes is independently sound.

### Outcome

28 `KEEP_AS_NON_CORE`, 10 `MARK_AS_OVER_ANNOTATED`, no removals and no term changes; 8 new references, 4
source defects, 2 full-text requests, 450 quotes verifying, `just validate` unchanged at ✓ Valid with 2
warnings.
