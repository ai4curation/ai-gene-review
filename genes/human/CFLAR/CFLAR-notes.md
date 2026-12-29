# CFLAR notes

## Manual apoptosis review, 2026-09-30

CFLAR encodes cellular FLICE-like inhibitory protein, a tandem-DED regulator of
FADD/CASP8 death-effector assemblies. It is not an active caspase: the original
Casper abstract explicitly states that "Casper is not a caspase" because it
lacks several conserved caspase residues [PMID:9208847, "Casper is a FADD- and
caspase-related inducer of apoptosis"], and the UniProt record likewise notes
that the caspase domain lacks catalytic active-site residues. I therefore
removed IBA and InterPro2GO cysteine endopeptidase / proteolysis rows that were
propagated from active caspases to catalytically inactive c-FLIP.

The core physical function is recruitment into death-effector-domain complexes.
The Irmler c-FLIP paper reports that "FLIPs and FLIP(L) interact with the
adaptor protein FADD and the protease FLICE" and inhibit death-receptor
apoptosis [PMID:9217161, "Inhibition of death receptor signals by cellular
FLIP"]. The 2024 structural paper directly solved human
FADD-procaspase-8-cFLIP DED complexes and shows how FADD and c-FLIP assemble
CASP8-containing complexes [PMID:38710704, "Deciphering DED assembly mechanisms
in FADD-procaspase-8-cFLIP complexes regulating apoptosis"]. Existing FADD,
CASP8, and CASP10 rows were therefore narrowed where possible from generic
`protein binding` to `GO:0035877 death effector domain binding`.

c-FLIP has isoform- and stoichiometry-specific outputs that should not be
flattened into a catalytic assertion. FLIP(L) contains a pseudo-caspase domain
that forms limited-activity CASP8 or CASP10 heterodimers, while DED-only
FLIP(S) blocks DISC-dependent CASP8 processing. The ripoptosome paper identified
a RIP1/FADD/CASP8/CASP10/cFLIP platform and reported that "cFLIP(L) prevents
Ripoptosome formation, whereas, intriguingly, cFLIP(S) promotes Ripoptosome
assembly" [PMID:21737330, "cIAPs block Ripoptosome formation, a RIP1/caspase-8
containing intracellular cell death complex differentially regulated by cFLIP
isoforms"]. I kept the bidirectional `GO:0060544 regulation of necroptotic
process` row, proposed the more specific FLIP(L)-leaning
`GO:0060546 negative regulation of necroptotic process`, and described FLIP(L)
versus FLIP(S) in `functional_isoforms`.

The broad `GO:0006915 apoptotic process`, `GO:0008625 extrinsic apoptotic
signaling pathway via death domain receptors`, and `GO:0030225 macrophage
differentiation` IBA rows are active-caspase family transfers rather than good
descriptions of CFLAR. CFLAR belongs to PANTHER:PTHR48169:SF3, distinct from
CASP8/CASP10 in PTHR48169:SF7, and the family contains catalytically active
caspases plus DED pseudoenzymes. I added structured propagation reviews marking
the catalytic and sign-leaking PAINT rows as pseudoenzyme loss, role conflation,
or term-scoping problems.

Most Ensembl Compara rows from rat and mouse describe tissue or stimulus
phenotypes rather than work done by human c-FLIP: hypoxia, insulin, hormone,
EGF, nitric oxide, hepatocyte/epithelial apoptosis, glomerular mesangial
proliferation, extracellular matrix, TGF-beta and ROS response, and skeletal
muscle regeneration / atrophy / myofibril / myoblast terms. These were marked
as over-annotations, preserving the direct DISC, CD95 DISC, cytosol, and
ripoptosome rows.

Several IntAct rows remain undecided because the cached abstracts do not expose
the individual partner edge even though the full-text curation may be valid:
CASP10 in the TNFR1 complex-II paper, CASP8 in the TRAIL/HUVEC proangiogenic
paper, CASP10 in the in situ PPI survey, and the HO-1 / Lifeguard
death-receptor-inhibition process rows. The old Casper
`GO:0008047 enzyme activator activity` and `GO:2001237 negative regulation of
extrinsic apoptotic signaling pathway` IDA rows are also left undecided because
the abstract mixes wild-type overexpression with C-terminal deletion mutant
effects.

## 2026-12-29 re-audit of the negative calls (REMOVE / MARK_AS_OVER_ANNOTATED)

CFLAR carried 37 substantive negatives — 5 `REMOVE`, 32 `MARK` — and they divide cleanly into a
well-evidenced minority that is right and a large cluster resting on a test GO does not apply.

### The pseudocaspase removals are right, and were already well supported

`GO:0004197` cysteine-type endopeptidase activity (IBA and InterPro2GO), `GO:0006508` proteolysis and
`GO:0008234` cysteine-type peptidase activity are removed because c-FLIP has the caspase fold and none
of the chemistry. **This argument was already on the record** in
`review.propagation_review.residue_claims` on the IBA row — both dyad substitutions, by pairwise
alignment "anchored on the KPKxFFIQ block", with target residues checked against the UniProt sequence.
The one-line `reason` fields badly understated what sat behind them.

I re-derived it independently and reached the same answer, which is worth recording because the
derivation has a trap in it:

- A BLOSUM62 **global alignment of the two full sequences reports CASP8 C360 → CFLAR S363**. That is an
  artefact: the aligner buys three residues of score elsewhere and misregisters the motif.
- The **anchor settles it**. Both proteins carry `C-P-x-L-A-G-K-P-K-x-F-F-I-Q` ungapped at 345–358
  (CFLAR `CPYLAGKPKMFFIQ`, CASP8 `CPSLAGKPKVFFIQ`), so CASP8 `Q358-A359-C360-Q361-G362` corresponds
  residue-for-residue to CFLAR `Q358-N359-Y360-V361-V362`. **The catalytic cysteine is Tyr360.**
- The His is the same story with a two-residue offset: CASP8 `ICCILSHGDKG` (311–321) against CFLAR
  `VCVLVSRGGSQ` (309–319) puts `S316-H317-G318` against `S314-R315-G316`. **Arg315.**
- Both checked with `ai-gene-review sequence-read residues`, written to
  `CFLAR-bioinformatics/sequence-read/residue-checks.md`. UniProt independently fixes residue 360 as
  Tyr by carrying `MUTAGEN 360 (Y->F)`.

Three UniProt observations are added as corroboration the record did not cite: the entry annotates the
caspase-like stretch only as `REGION 263..358 "Caspase"`, **ending immediately before the nucleophile
position**; it carries **no `ACT_SITE` feature anywhere** in 480 residues, unlike every competent
caspase; and the only two `SITE` features it does carry, at 369–370 and 376–377, are *"Cleavage; by
CASP8"* — c-FLIP_L is the protease's substrate.

**New: the three InterPro2GO mappings are now named as source defects.** The review removed the rows
without recording where they come from. They are:

| signature | → term |
|---|---|
| `IPR011600` Peptidase C14, caspase domain | `GO:0004197`, `GO:0006508` |
| `IPR001309` Peptidase C14, p20 domain | `GO:0004197`, `GO:0006508` |
| `IPR015917` Peptidase C14A, caspase catalytic domain | `GO:0008234` |

CFLAR's record genuinely matches all three, plus `Pfam PF00656 Peptidase_C14`, `SMART SM00115 CASc` and
`PROSITE PS50208 CASPASE_P20`. The signature match is correct; the mapping to a catalytic term is what
fails, and it will misfire on **every pseudocaspase in the family**. The condition that separates the
two classes is a point-residue test on the QACxG nucleophile — which is exactly what a `CuratedRule`
is for, and is the obvious follow-up to this review.

### The tree agrees, and PAINT got there first

The phylogeny was also already read: `propagation_review.paint_losses` records the IRDs. Confirming
them from `CFLAR-phylo.yaml`:

- `GO:0004197`: IBD at `PTN000047947`, *"a duplication node after Eumetazoa before Bilateria, with 342
  leaves in 32 species and 23 subfamilies"* — the whole caspase superfamily — with CFLAR *"18 steps
  below it, across 5 duplications"* and seeds that are *"4 orthologs across later duplications and 23
  paralogs"*, the nearest being CASP8 at 30% identity over 42% of CFLAR. Against the verdict, *"15 of
  them share CFLAR's own branch"* — but that branch carries the entire family. And *"PAINT IRD at
  PTN000047958 (20260828) removes this term on the path to CFLAR"*.
- `GO:0043525` positive regulation of neuron apoptotic process: same deep node, *"the seeds are 6
  paralogs of CFLAR"*, not one ortholog, sign opposite to c-FLIP's function, IRD on the path.
- **`GO:0030225` macrophage differentiation: `MARK` → `REMOVE`.** *"Seeds: 1 of 1"*, *"the seed is a
  paralog of CFLAR"* at 30% identity over 40% coverage, nothing in the tree against the verdict, and an
  IRD on the path. A single paralogous seed already withdrawn upstream.

### A PAINT prune at the same node that is wrong, and already contested

`PTN000047958` also carries an IRD against `GO:0031265` CD95 death-inducing signaling complex — which is
c-FLIP's defining location. The review ACCEPTs that row, and `just validate` flagged it
(`kept_under_paint_loss`). Checking before writing anything: the project **has already lodged the
correction** — `interpro/panther/PTHR10454/PTHR10454-review.yaml` assesses this exact node and term,
asks PAINT for `REMOVE_LOSS`, and notes that `PTN000047958` is the euarchontoglire CFLAR clade. So #58's
reason now cross-references it rather than duplicating it, which also clears the warning. Worth
noting that the node's prunings are being judged **individually**: three of them are sound and support
removals here, one is wrong and is being contested.

### The large cluster: "does not name a direct human CFLAR biochemical step"

Thirty rows were marked with variants of *"too distal from the direct DED-mediated CASP8 checkpoint"*,
*"does not name a direct human CFLAR biochemical step"*, *"CFLAR does not assemble myofibrils directly"*.
That test conflates two different questions — whether a term is the gene's **core function**, and
whether the gene is `involved_in` it **at all**. A regulator is involved in the processes its activity
gates; that is what regulation terms are for, and an IMP is how such a role is established. The right
action for a true but peripheral term is `KEEP_AS_NON_CORE`.

The donors bear it out. **Every one of the 31 projected marked rows has an experimental rodent donor**,
most of them `IMP`, and almost every donor paper names FLIP or c-Flip in its title:

- *"c-Flip overexpression affects satellite cell proliferation and promotes skeletal muscle aging"*
  [PMID:21364645] — **12 rows**, six muscle terms each as a Compara projection and an ISS
- *"TNFα induces survival through the FLIP-L-dependent activation of the MAPK/ERK"* [PMID:23412386] — the
  ERK1/2 row the reviewer called "not a core ERK activator"
- *"The death receptor antagonist FLIP-L interacts with Trk and is necessary for"* [PMID:20427667] —
  neuron projection development
- *"FLICE-like inhibitory protein blocks transforming growth factor beta 1-induced"* [PMID:18314484] —
  the TGF-β response and epithelial apoptosis rows
- *"FLIP protects cardiomyocytes from apoptosis induced by simulated ischemia/reoxygenation"*
  [PMID:14596792] — cardiac muscle cell apoptosis
- *"Dexamethasone protects primary cultured hepatocytes from death receptor-mediated"* [PMID:16167066] —
  dexamethasone response and hepatocyte apoptosis
- *"A role for caspase-8 and c-FLIPL in proliferation and cell-cycle progression"* [PMID:16033771]
- *"Androgen regulation of FLICE-like inhibitory protein gene expression"* [PMID:12811833]

**One caveat is stated rather than used to discount the rows.** The muscle evidence is *forced
overexpression* in transgenic mice — *"forcing c-Flip overexpression in undifferentiated skeletal
myogenic cells in vivo results in early aging muscle phenotype"* — which shows what excess c-Flip does
to muscle, not what endogenous c-FLIP is required for. The twelve muscle rows are kept as non-core and
would benefit from a loss-of-function test.

### One mark that stands

`GO:0005123` death receptor binding (#6). The rat IPI donor [PMID:17518537] reports that after spinal
cord injury *"Fas associates with the adaptor proteins Fas-associated death domain (FADD), caspase-8,
cellular FLIP long form"* and caspase-3, *"forming a death-inducing signaling complex (DISC)"* — five
proteins co-recruited, read from membrane-raft fractionation. It does not show c-FLIP contacting the
receptor; c-FLIP enters through DED–DED contacts with FADD and procaspase-8, already captured here as
`GO:0035877` (core) and as complex membership at `GO:0031264`/`GO:0031265`. **MODIFY to `GO:0035877` was
considered and rejected**: a co-IP from a whole complex does not establish which contact is direct, so
this row's own evidence does not support the replacement, which is what MODIFY requires.

### Cytoplasm policy

All three `GO:0005737` rows were `ACCEPT`ed as core, which `projects/CYTOPLASM.md` never allows in a
eukaryote. All three → `KEEP_AS_NON_CORE`. On the policy's qualifier rule the two `located_in` rows
would be `TOO_GENERAL` (cytosol is asserted `located_in` on thirteen retained rows and in all three
`core_functions.locations`) while the `is_active_in` row would not, since the policy says explicitly
that `located_in` cytosol does not make an `is_active_in` cytoplasm row redundant. I tried that split
first: the same-term consistency check groups by term alone and reported it as a contradiction, and
`consistency_exception` does not reach that check — it applies to the pairwise rule engine, and
declaring one produced a *second* warning ("declares a consistency_exception but is not in any
conflict"). Taking all three to `KEEP_AS_NON_CORE` removes the real violation without manufacturing
another. **The tension between the qualifier-sensitive cytoplasm policy and the qualifier-blind
same-term check is a tooling question, not a judgement about this gene.**

### Outcome

33 `KEEP_AS_NON_CORE` (30 from marks, 3 from the cytoplasm ACCEPTs), 6 `REMOVE` (5 standing, 1 raised),
1 `MARK` standing, 1 `ACCEPT` reason extended. 3 source defects to InterPro, 1 new reference, 82 quotes
verifying. `just validate` goes from 10 warnings to 6; the four cleared are the three cytoplasm ACCEPTs
and the `kept_under_paint_loss`. The remaining four are pre-existing and outside this audit: three
same-term inconsistencies on MODIFY/UNDECIDED/ACCEPT rows (`GO:0002020`, `GO:0008047`, `GO:2001237`) and
one ACCEPT lacking `supported_by` (#44, PMID:38710704).
