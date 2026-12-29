# PLCB1 notes

Deep research providers were unavailable in this workspace on 2026-11-29: the
Falcon wrapper reported `Provider 'falcon' not available` and the configured
Perplexity Lite fallback reported `Provider 'perplexity' not available`. These
manual notes therefore record the primary evidence used for the PLCB1 review.

PLCB1 is a PLC-beta isozyme. UniProt summarizes the conserved reaction as
"Catalyzes the hydrolysis of 1-phosphatidylinositol 4,5-bisphosphate into
diacylglycerol (DAG) and inositol 1,4,5-trisphosphate (IP3)" and cites
PMID:9188725 for experimental support. That substrate-specific PLC reaction,
not generic phosphodiesterase or lipid metabolism, is the core molecular
function. The abstract of PMID:9188725 tested PLC-beta1, PLC-beta2 and
PLC-beta3 alongside PLC-delta1 and found that "no inhibition of PLC-beta1,
-beta2, or -beta3 activity was observed" under conditions where IP3 inhibited
PLC-delta1; this is abstract-only here, so no methods or result-panel details
from that paper are quoted.

PLCB1 also has a nuclear/nuclear-membrane branch in GOA. The human UniProt
entry explicitly localizes it to the nucleus membrane by similarity to rat and
notes that rat PLCB1 "Colocalizes with the adrenergic receptors, ADREN1A and
ADREN1B, at the nuclear membrane of cardiac myocytes." Those transferred
locations support keeping synthesis rows conservatively, but any cell-cycle,
transcriptional or fertility claims need their own direct papers rather than
being treated as catalytic-core functions.

Most of the numerous PLCB1 `GO:0005515` rows are IntAct or high-throughput
PDZ-fragment interactions. The UniProt interaction block lists DLG1, DLG2,
DLG3, DLG4, GRIP1, GRIP2, MAGI proteins, PATJ, SCRIB, TJP1 and related PDZ
scaffold hits, many sourced from PMID:36115835. Bare protein binding is not
informative for those rows under the protein-binding policy.

## 2026-12-29 re-audit of the negative calls (REMOVE / MARK_AS_OVER_ANNOTATED)

All 38 substantive negatives were `MARK_AS_OVER_ANNOTATED`, and the reasons ran to a formula: *"projects a
mouse/rat phenotype onto human PLCB1"*, plus *"not resolved as a direct PLCB1 catalytic step"* or *"broader
than the direct PLCB1 catalytic, GAP and nuclear phosphoinositide-signaling roles supported here"*.

**Both halves of that formula test something GO does not test.** Orthology transfer is not a defect — it is
what `GO_REF:0000107` (Ensembl Compara projection) and `GO_REF:0000024` (UniProt ISS) *are*, and PLCB1 is a
well-conserved one-to-one ortholog across human, mouse and rat; if transfer were itself grounds for marking,
every IEA and ISS row in the corpus would be over-annotated. And "not a direct catalytic step" is the test for
a molecular function, not for `involved_in`. Of the 38 marked rows, **37 have an experimental rodent donor,
and most are IDA rather than IMP** — so each donor was read against its term, which split them four ways.

### Raised (25 rows)

- **Sperm: acrosome reaction, fertilization, embryo development (6 rows).** The objection — *"PLCZ1 is the
  fertilization PLC"* — is true of a different step. PLC-ζ is the sperm-borne factor that activates the
  **oocyte** after fusion. The donor [PMID:11464583] assayed **Plcb1-null sperm**: *"The mouse sperm null for
  the PLC beta 1 gene showed a lower acrosome reaction rate than control sperm (69.2 vs 50.9%, P < 0.05)"*,
  and *"Mutation of the PLC beta 1 gene in the mouse sperm reduces the acrosome reaction rate, fertilization
  rate, and embryo development rate"*. An independent line agrees: the insertional disruption of
  [PMID:15474310] lists *"infertility"* among the most prominent traits. The two enzymes are not in
  competition.
- **β-cell secretagogues (4 of 6 rows).** [PMID:11377826] overexpressed PLCβ1 **or PLCδ1** in RINm5F cells and
  measured IP accumulation per stimulus. Gain-of-function is a real caveat, but PLCδ1 is an internal
  specificity control and the readout is the enzyme's own product, so *"glyceraldehyde can activate PLC beta 1
  but not PLC delta 1"* is a coupling demonstration. Monosaccharide, peptide hormone, vasopressin and
  glyceraldehyde kept.
- **Nuclear phosphoinositide cycle (11 rows).** G2/M [PMID:19028838: siRNA plus a route through PKCα to lamin
  B1 phosphorylation]; positive regulation of transcription [PMID:15849202: overexpression, silencing, **and a
  cytoplasm-only M2b mutant** showing the effect needs the nuclear pool]; IGF-I receptor signalling
  [PMID:9187110: antisense knockdown *and* overexpression]; G1/S via cyclin D3 [PMID:10913438]; negative
  regulation of transcription [PMID:12031797 + PMID:17022104, kept with the caveat that this direction rests
  on overexpression alone]; adipocyte differentiation [PMID:19385066, whose title says *"required for"*].
- **Developmental growth (2 rows)** — an insertional *Plcb1* null with *"a significant reduction in postnatal
  growth and adult body size"*. Caveat recorded: a transgene insertion, not a targeted deletion.
- **Monocyte extravasation (2 rows).** I checked this one *expecting* a mis-attribution, since the donor is a
  hypercoagulable-ApoE-null atherosclerosis study, and the expectation was wrong: PLC-β is in the title and in
  the mechanism, *"dependent on phospholipase-Cbeta, phosphoinositide 3-kinase, and nitric oxide signaling in
  monocytes but not in endothelial cells"*. Limit recorded: the paper names the family, not the isoform.

### One removal — a symbol collision

**`GO:0032735 positive regulation of interleukin-12 production` (#89, #90) → `REMOVE`.** The donor is
[PMID:9444325], *"The host response to **Listeria monocytogenes** mutants defective in genes encoding
phospholipases C (plcA, plcB)..."*. The abstract defines the gene: *"plcB gene encodes a broad-range
phospholipase C (PC-PLC)"* — bacterial, not mouse *Plcb1* — and the design is *"L. monocytogenes wild type
(LO 28) strain and two derivative mutants, plcA- (BUG 206) and actA-/plcB- (LUT 12)"*. The IL-12 reading is
the host's response to those strains. **An IMP requires a mutant of the annotated gene, and the mutants here
are bacteria.** Confident from the abstract alone: no unread part can make mouse *Plcb1* one of the mutated
genes. The reference-level check supports it — this paper has **exactly one annotation in all of GO**, this
row, so it is an isolated slip rather than a deliberate family-wide practice. `CONFIRMED` / `DELETE_ROW`.

### One wrong term

**`GO:0060466 activation of meiosis involved in egg activation` (#120, #121) → `MODIFY` → `GO:0001556 oocyte
maturation`.** Here the PLC-ζ point *is* relevant. `GO:0060466` is defined as starting meiosis *"after the egg
has been fertilized or physiologically activated"*; the donor [PMID:14499343] chelated Ca²⁺ *"at different
times after the release of the oocyte from the ovarian follicle"* and followed germinal vesicle breakdown —
meiosis I resumption during maturation, before any fertilization. What it establishes is real and
PLCβ1-specific: *"the PLC-beta1-dependent Ca2+ signals in both cellular compartments were equally necessary
for the resumption of meiosis"*. A lateral correction, not a refinement.

### The marks that stand (9 rows), on three grounds

1. **The reagent is not the stimulus.** `cellular response to fluoride` is AlF₄⁻, which the paper itself calls
   *"the G-protein alpha subunit activator"* — it switches on Gα directly, bypassing the receptor.
   `cellular response to ionomycin`: the paper's own conclusion is *"that increases in intracellular free
   calcium [Ca(2+)](i) can regulate PLC beta 1 but not PLC delta 1"*. Both facts are real and belong elsewhere.
2. **Marker, not participant.** `positive regulation of myoblast differentiation` rests on a localisation
   survey that perturbs nothing and states its conclusion as a hypothesis — *"we propose that the different
   subcellular expression of these PLC isoforms ... is related to a spatial-temporal signaling event"*.
   Contrast the adipocyte row, kept because its donor shows a requirement.
3. **The term over-reaches the finding.** `positive regulation of glycoprotein biosynthetic process` comes
   from CD24 mRNA going up. CD24 is a GPI-anchored glycoprotein, but `GO:0010560` covers *"the chemical
   reactions and pathways resulting in the formation of a glycoprotein"* — on this reasoning every
   transcriptional regulator of every glycoprotein gene would carry it. The real claim is the `GO:0045893` row.
   `extracellular exosome` is a shotgun saliva-proteomics hit, and notably the **only** marked row in the set
   with no experimental rodent donor at all.

### A planned correction that the evidence withdrew

I was about to `MODIFY` the two `GO:0000785 chromatin` rows to `GO:0005652 nuclear lamina`, reading them as a
mis-rendering of the paper's lamin B1 finding. **A reference-level view of [PMID:19028838] refutes that**:
BHF-UCL made nine annotations from it and recorded the interaction explicitly and *reciprocally* — Plcb1 →
`GO:0005521 lamin binding` (IPI) and Lmnb1 → `GO:0043274 phospholipase binding` (IPI) — **alongside** the
separate chromatin IDA. So chromatin rests on something else in the paper that the abstract does not show. The
marks stand on what the reviewed evidence supports (speckles, nuclear membrane, nucleoplasm), with **no claim
of curator error** and a `full_text_request` attached. "An annotation pattern is a lead, never the proof" cuts
both ways.

### A bonus from the same check

**`GO:0005521 lamin binding` (#43) was `UNDECIDED`** — the enum reserves that for evidence you cannot reach,
and this evidence was reachable: the same donor shows PLCβ1 *"colocalizes and physically interacts with lamin
B1"*, annotated reciprocally on both partners, with a functional consequence (silencing PLCβ1 lowers lamin B1
phosphorylation). → `KEEP_AS_NON_CORE`.

### Outcome

26 `KEEP_AS_NON_CORE` (including the resolved `UNDECIDED`), 9 `MARK_AS_OVER_ANNOTATED`, 2 `REMOVE`, 2
`MODIFY`; 14 new references, 4 source defects, 1 full-text request, 190 quotes verifying, `just validate`
unchanged at ✓ Valid with 3 warnings.
