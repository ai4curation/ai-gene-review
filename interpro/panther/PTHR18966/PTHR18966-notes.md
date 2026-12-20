# PTHR18966 — IONOTROPIC GLUTAMATE RECEPTOR — curation notes

## 2026-12-19 — Are cnidarian members ligand-gated potassium channels?

### Why this was looked at

An AI-generated hypothesis catalogue (Claude Conjectures 271) proposed that cnidarian
relatives of excitatory ionotropic glutamate receptors may be ligand-gated **potassium**
channels, on the grounds that ten cnidarian genomes each contain dozens of
glutamate-receptor-like genes *most of which encode the complete selectivity filter motif
that potassium channels use to exclude sodium*, with supporting single-cell expression in
*Hydractinia* and *Hydra* neurons and mature nematocytes.

That page is **not literature**: it is AI-generated and not peer reviewed, and nothing in
it is cited as `supporting_text` anywhere in this repository. It is recorded here only as
the provenance of the question. Everything below rests on sequences, PAINT records,
QuickGO and primary papers.

For AIGR the interest was not the biology but the propagation pattern. If the claim held,
the family's propagated molecular function would be **wrong-branch** — a cation-channel
activity where a potassium-channel activity belongs — rather than merely over-broad, and
that is a different failure mode from the ones `projects/IBA_REVIEW.md` catalogues.

### What the corpus already had

Nothing. `genes/NEMVE/` holds three reviews (A7RHZ4 MyD88, G9JWI5 notch, G9JWI6 delta) and
no glutamate receptor; there are no *Hydra*, *Hydractinia* or *Clytia* organism folders.
`interpro/panther/PTHR18966/` held only the fetched `-entries.csv` and `-metadata.yaml`.
`PTHR18966-paint.tsv` and `PTHR18966-tree-nodes.yaml` were generated in this session with
`just fetch-panther-paint PTHR18966` and `just phylo-family PTHR18966` (PANTHER 19.0).

### Establishing the family

`PANTHER:PTHR18966`, official name `IONOTROPIC GLUTAMATE RECEPTOR`, read from
`interpro/panther/panther.obo` and matching `PTHR18966-metadata.yaml`. It is the only
top-level PANTHER family whose name denotes ionotropic glutamate receptors
(`PTHR36687` is `GLUTAMATE RECEPTOR IONOTROPIC, DELTA-2-RELATED`, `PTHR42643` is
`IONOTROPIC RECEPTOR 20A-RELATED`, `PTHR24060` is metabotropic). Membership is not
sensitive to the choice of signature: Cnidaria (taxon 6073) returns 338 entries by
PANTHER `PTHR18966`, 339 by InterPro `IPR015683`, 299 by Pfam `PF00060`.

### The residue-level test

Method and full results: `PTHR18966-bioinformatics/RESULTS.md`, reproducible with
`./fetch_inputs.sh work && python3 filter_scan.py work`; per-entry output in
`selectivity_filter_scan.yaml`.

Every cnidarian member and seven references were aligned to Pfam `Lig_chan` (PF00060),
which spans the iGluR M1–M2–M3 pore region *and* matches both GluR0 and KcsA, so one
profile frames eukaryotic receptors, the prokaryotic glutamate-gated K⁺ channel and a
canonical K⁺ channel together. The filter was read from HMM match-state coordinates, never
by counting along a sequence or an alignment row. The anchor is discovered at run time and
the script aborts if the references disagree; they agree exactly:

```
            PF00060 match states 56..59 (inserts lowercase)
  GluA2  P19491  Q.Q..G..C   -> QQGC     Q/R site Q607
  GluN1  P35439  N.S..G.iG   -> NSGIG    N site N616
  GluR0  P73797  T.V..G.yG   -> TVGYG    T208, glutamate-gated and K+-selective
  KcsA   P0A334  T.V..G.yG   -> TVGYG    T75
```

Result: of 338 cnidarian entries, 303 have the pore region covered, and **1** carries a
complete `[ST]xG[YF]G` filter. Two carry `G[YF]G`. The modal motif is the AMPA/kainate-like
`QQGx` (`QQGG` 46, `QQGA` 36, `QQGP` 19, `QQGS` 8; 111 entries carry `QQG`), then the
NMDA-like `NSGIG`/`NSGVG` (16). All 32 *Nematostella* entries were inspected individually;
none has a K⁺ filter.

**The premise is false as stated.** The motif is in a small minority, not most members.

The likely source of a "most" figure is a scan over whole proteins rather than the aligned
pore position. Such scans do reach high percentages here (`GYG` anywhere: 88/338, 26%;
`G[YF]G` anywhere: 107/338, 32%) but they are not merely noisier, they are wrong: rat and
human GluA2 (P19491, P42262) and mouse GluA1 (P23818) each match `[ST].G[YF]G` through an
`SKGYG` at position 750 (743 in GluA1), inside the S2 ligand-binding lobe about 140
residues from the pore, whose own motif is `QQGC`. A whole-protein scan scores a mammalian
AMPA receptor as having a potassium selectivity filter. This control is computed by the
script, not asserted.

### The real, much smaller finding

One cnidarian protein does carry the configuration:

- **UniProtKB:A0A7M5V5Q6** (*Clytia hemisphaerica*, 510 aa, sequence version 1) —
  `TVGYG` at **246–250**, context `MLGLYWSFVTM-T246-V247-G248-Y249-G250-DIVAVSFFGRVLSVIWMFVGL`,
  in a protein with the eukaryotic iGluR architecture: two Gene3D `3.40.190.10`
  (Periplasmic binding protein-like II) hits, `SUPFAM SSF81324` (Voltage-gated potassium
  channels), `Pfam PF07885` (`Ion_trans_2`), `InterPro IPR015683` + `IPR013099`, and
  predicted transmembrane segments at 197–218, 265–285 and 431–453. The last of these is
  an M4 *after* the S2 lobe, which rules out the two-transmembrane GluR0 arrangement. The
  S2 lobe is recognisable, carrying `EVAVVRD` where GluR0 carries `EVAVVRD`.
- **UniProtKB:A0A7M5WVY6** (*Clytia*, 580 aa) — `AVGYG` at **251–255**: the `GYG` is there
  but the filter threonine is **alanine (A251)**, and that threonine's hydroxyl forms the
  innermost K⁺ coordination site, so the filter is incomplete.

Both carry the 6-residue `TXVGYG` form (`T245-T246-V-G-Y-G` and `T250-A251-V-G-Y-G`).
Neither has a single GO annotation — *Clytia* is not in GOA.

Widening to InterPro `IPR015683` **plus** the K-channel domain `IPR013099` across Cnidaria
returns exactly three entries: those two plus `A7RKK2` (*Nematostella*, 283 aa), a partial
gene model whose pore motif is `VRSYG` and which contains no `GYG` at all — its
`IPR013099` hit is the generic pore-domain match that every iGluR gives.

### Why the functional inference does not follow

This configuration is not new and has been tested once. Janovjak, Sandoz & Isacoff reported
AvGluR1, "an ionotropic glutamate receptor that combines the typical eukaryotic domain
architecture with the 'TXVGYG' signature sequence of the selectivity filter found in K(+)
channels", and found that "This receptor exhibits functional properties intermediate
between bacterial and eukaryotic glutamate-gated ion channels" [PMID:21407198, abstract].
Intermediate is not potassium-selective.

Two 2025–2026 papers bear on the pore site directly. A placozoan epsilon receptor "bears an
atypical serine residue in its Q/R/N site, a region in the pore that defines cation
specificity and influences regulation by polyamines", and the measured consequence was
graded rather than categorical: "placing a serine in the GluA2 Q/R/N site does not impose
strong changes in monovalent ion selectivity, like GluE1αA" [PMID:40610563]. So even
substituting the pore site does not flip Na⁺/K⁺ handling; what changes is Ca²⁺ permeation
and polyamine block. And cnidarian receptors in this family are demonstrably
glutamate-gated: "we observed glutamate-gated currents with Nematostella 5513056 and
Exaiptasia 110238381" [PMID:42917139].

**Caveat on PMID:21407198.** `publications/PMID_21407198.md` is abstract-only
(`full_text_available: false`); the paper is not open access and `just fetch-pmid` found no
PMC record. The measured permeability ratios are in the full text and have **not** been
read here. A secondary source paraphrased them as poor K⁺ over Na⁺ selectivity similar to
vertebrate iGluRs; that paraphrase is deliberately not quoted or relied on anywhere. Anyone
with access should read the P_K/P_Na values before this family is revisited.

### The GO answer: no wrong-branch propagation exists

This is the part that matters for AIGR, and the answer is a clean negative.

Reading `PTHR18966-tree-nodes.yaml`, every ion-selectivity-committed molecular function in
this family is placed at Bilateria or deeper:

| PAINT node | taxon | ion-committed MF |
|---|---|---|
| PTN001451205, PTN000437928, PTN002708573 | Bilateria | `GO:0004972` NMDA glutamate receptor activity |
| PTN000438081 | Deuterostomia | `GO:0004971` AMPA glutamate receptor activity |
| PTN001826307 | Deuterostomia | `GO:0015277` kainate selective glutamate receptor activity |
| PTN002708879 | Endopterygota | `GO:0005272` sodium channel activity |

**Not one sits at a node cnidarians descend from.** The two that they do descend from carry
only terms silent about the permeant ion: `GO:0015276` and `GO:0038023` at
`PTN000437926` (Eukaryota), `GO:0008066` and `GO:1904315` at `PTN001826301` (Eumetazoa).

GOA agrees on the ion question. Across all 338 cnidarian members (2,105 annotations over
319 of them) the dominant terms are `GO:0015276` ligand-gated monoatomic ion channel
activity (325), `GO:0034220` (319), `GO:0016020` (319), `GO:0005886` (242), `GO:0038023`
(228), `GO:0005216` (222), `GO:0006811` (222), `GO:0045202` (66) — 27 distinct terms in
all, every one of them listed in `go_annotation_scan.yaml`.

The five terms that commit to **which ion passes** — `GO:0004971`, `GO:0004972`,
`GO:0015277`, `GO:0099094`, `GO:0005261` — are **zero** on these accessions, both as exact
ids and expanded to their descendants. A QuickGO query for `GO:0004970` and its
descendants across all of Cnidaria likewise returns zero.

That taxon-level query transitively covers three of the five ion-committed terms —
`GO:0004971`, `GO:0004972` and `GO:0015277` are descendants of `GO:0004970`, as is
`GO:0022849` glutamate-gated calcium ion channel activity — while `GO:0099094` and
`GO:0005261` are not in that subtree and are covered at accession level only.

Three further terms commit to the **gating ligand** rather than the ion, and are listed
separately for that reason: `GO:0004970` and `GO:0005234` (whose real label is
*extracellularly glutamate-gated ion channel activity*, sitting under `GO:0015276` and not
under `GO:0005261`) are also zero.

`GO:0008066` glutamate receptor activity is **not** zero — four members carry it by IBA
from the Eumetazoan node. It is defined by the gating ligand rather than the permeant ion,
so it does not bear on the selectivity question, and it is assessed `SOUND` in the review.

Per the comparator-check rule in `CLAUDE.md`, both negatives were confirmed answerable
before being believed: the same `GO:0004970`-with-descendants query returns 11,044
annotations with no taxon filter, and the same Cnidaria taxon filter returns 1,298,028
annotations overall and 14,667 for `GO:0005216` with descendants. The queries can return a
positive; the zeroes are real. `PTHR18966-bioinformatics/go_annotation_scan.py` re-derives
every figure in this section and **fails** if any control comes back zero.

Ten cnidarian members carry IBA rows, 40 in all: 22 from `PTN000437926` (Eukaryota) and 18
from `PTN001826301` (Eumetazoa).

**The term tail, and a lead it holds.** Emitting all 27 terms rather than a top-N view
surfaces rows that bear on nothing claimed here: `GO:0004930` G protein-coupled receptor
activity and `GO:0007186` on 4 members each, `GO:0046556` alpha-L-arabinofuranosidase
activity and `GO:0046373` on 4 each, plus `GO:0003676`, `GO:0008168`, `GO:0005789` and
`GO:0034702`. **All are IEA; none is IBA.** They are therefore InterPro2GO-class
electronic mappings rather than PAINT propagation, which is what the heading above is
about, so they falsify nothing stated here. A *metabotropic* molecular function on members
of an *ionotropic* family is nonetheless prima facie wrong-branch, and an
arabinofuranosidase activity on a receptor family is odder still: both are recorded as a
lead for a separate pass rather than left for a reader to find in the scan file.

> **Correction, 2026-12-19.** This section first reported 1,554 annotations over 255
> entries, 6 IBA rows, and zero for all eight committed terms including `GO:0008066`. That
> came from an unpaginated QuickGO read which stopped silently at 200 rows per batch — a
> confident, wrong negative of exactly the kind `CLAUDE.md` warns about, produced by the
> half of this analysis that had no committed script. The conclusion about ion selectivity
> survives unchanged; the count did not. Writing `go_annotation_scan.py` in response to
> review is what surfaced it, which is the argument for holding the GO half of an analysis
> to the same reproducibility bar as the sequence half.

### The postsynaptic density term is pruned inconsistently

This is the one PAINT change the review requests, and it is not about ion selectivity.

`PTN001826301` also exports `GO:0098839` postsynaptic density membrane. PAINT stops it
with leaf IRDs at `PTN001056293` and `PTN001056711`. But reading the PANTHER 19.0 tree, every cnidarian
leaf that descends from `PTN001826301` sits in `PTN008567312` — a duplication node after
Eumetazoa before NEMVE with **four** leaves in one species:

| AN | PTN | accession | `GO:0098839` IRD? |
|---|---|---|---|
| AN1123 | PTN001056668 | A7RPU4 | no → inherits the term |
| AN1124 | PTN001056711 | A7RLA0 | yes |
| AN1125 | PTN001056293 | A7SFF8 | yes |
| AN1126 | PTN002317370 | A7T1G4 | no → inherits the term |

All four are in the same subfamily, `PTHR18966:SF422`, so the two-of-four split is not a
subfamily distinction — that alternative was checked and fails.

`PTN008567312` is *not* the family's whole cnidarian presence in the tree, and the
distinction matters because this reasoning is exported to PAINT curators. PANTHER 19.0
places **12** *Nematostella vectensis* leaves in this family; the other eight sit outside
`PTN001826301` entirely — six in `PTHR18966:SF377` (GLUTAMATE RECEPTOR IONOTROPIC, NMDA 1)
and two in `PTHR18966:SF598` (SUBFAMILY NOT NAMED) — so they never receive `GO:0098839`,
nor `GO:0008066`, `GO:1904315`, `GO:0035249` or `GO:0050804`, which is exactly what their
GOA rows show: IBA from `PTN000437926` only. That reconciliation detail strengthens the
negative rather than weakening it. The remaining 326 of the 338 entries are not PANTHER
tree leaves at all and receive IEA only.

**What this rests on.** The 12-leaf breakdown is read from the PANTHER release tree, which
is git-ignored here (~1.3 GB). It is re-derivable with
`PTHR18966-bioinformatics/tree_leaf_scan.py` after `just fetch-panther-release`, and that
script aborts unless the leaf counts it parses match the committed
`PTHR18966-tree-nodes.yaml` (576 under the Eumetazoan node, 4 under the cnidarian branch)
— the guard exists because the first version of this query returned "not under this node"
for all ten accessions, columns inverted, and only the leaf count gave it away. Six of the
eight out-of-clade leaves are independently corroborated by committed data; the `SF598`
pair rests on the tree read alone, since neither accession carries any annotation to
corroborate it with. And the term does
materialise: QuickGO returns `GO:0098839` IBA on exactly `A7RPU4` and `A7T1G4` and on no
other cnidarian member of the family.

So the argument given for the two existing IRDs — the postsynaptic density is a bilaterian
structure, and the term's 21 donors at `PTN001826301` are vertebrate throughout (10 MGI,
10 RGD, human GRID2 `O43424`; **no** invertebrate donor) — either holds for the clade or
does not hold at all. The review therefore adds a `NEEDS_PRUNING` assessment at
`PTN001826301` with `paint_action: ADD_IRD` and `target_node_id: PANTHER:PTN008567312`:
one IRD at the branch, replacing the two leaf rows.

This is a parsimony and consistency request about PAINT's own judgement, not a new
biological claim. No cnidarian postsynaptic density has been assayed either way.

The tree placement was checked offline against the pinned `.cache/panther_release/`
PANTHER 19.0 tree (`PTN008567312` = `AN1122`, a direct child of `PTN001826301` = `AN72`).
`family_residue_validator` reports this target as unresolved rather than confirmed,
because the live PANTHER API now serves release 20 while this repo is pinned to 19.0.

### Terms the review did not assess

"The two nodes cnidarians descend from carry only terms silent about the permeant ion" is
a statement about the **molecular function** aspect only, and a reader could take it for
more. The Eumetazoan node also exports `GO:0035249` synaptic transmission, glutamatergic
and `GO:0050804` modulation of chemical synaptic transmission, each reaching four
cnidarian members by IBA. Both are outside the ion-selectivity question this review
scoped itself to, and neither was assessed.

### One node worth recording honestly

`PTN001826301` / `GO:0008066` (Eumetazoa) is the only glutamate-committed MF reaching
cnidarians, and the tree does not support its cnidarian recipients directly: "They all sit
in one branch below the node: their common ancestor is PTN008567313, a duplication node
after Eumetazoa before Bilateria". The only cnidarian leaves under this node are the four
*Nematostella* leaves of the seedless sister branch `PTN008567312`. Assessed `SOUND`
anyway, for two reasons given in `PTHR18966-review.yaml`: glutamate gating in
*Nematostella* iGluRs is experimentally established [PMID:42917139], and `GO:0008066` is
defined by the ligand, not the ion ("Combining with glutamate and transmitting the signal
from one side of the membrane to the other"), so a glutamate-gated K⁺ channel like GluR0
satisfies it. The K⁺ hypothesis would not make this term false even if it were true.

PAINT did not ignore cnidarians here: `PTN001056293` and `PTN001056711` are
*Nematostella* leaves carrying IRDs that stop this same node's `GO:0098839` postsynaptic
density membrane assertion.

### Verdict

- Premise **refuted** for this entry set: 1 of 303, not most.
- Underlying phenomenon **real but rare**, and already published (PMID:21407198).
- Functional inference **does not follow** from the motif; electrophysiology would settle it.
- Predicted wrong-branch propagation **absent**, because PAINT placed every ion-committed
  term below the cnidarian split. On the question the conjecture asked, the resource was
  already right.
- One **unrelated** PAINT inconsistency found along the way: `GO:0098839` postsynaptic
  density membrane is pruned on two of the four cnidarian leaves and not the other two,
  which the review asks to fix with a single IRD at the branch. Gap-finding of this kind
  is what the conjecture was actually worth here.

### What was deliberately not done

- **No `NEW` GO row and no gene review** for A0A7M5V5Q6 or A0A7M5WVY6. Both have zero GOA
  rows, so a review would be entirely `NEW` assertions, and the only evidence is a sequence
  motif whose one characterised instance behaved intermediately. The `NEW` bar in
  `CLAUDE.md` is not met.
- **No PAINT change request on any ion-selectivity row.** `proposed_action` is absent
  from every molecular-function assessment, because none of them needs changing; asking
  PAINT to alter a correctly placed row would be worse than silence. The one
  `proposed_action` in the review is the `GO:0098839` pruning above, which is a cellular
  component and has nothing to do with the conjecture.
- **No *Hydractinia* analysis.** It has no UniProt proteome, so the genome the conjecture's
  expression evidence came from is not covered here; *Hydra vulgaris* contributes only 5
  UniProt entries, far fewer than its genome holds. A reviewer wanting to close that gap
  would need NCBI/Ensembl Metazoa protein sets rather than UniProt. The 13 species sampled,
  including 32 *Nematostella* and 31 *Clytia* entries, show no trace of the pattern.
- **No expression reanalysis.** The single-cell claims were not tested. They would not
  change the conclusion: neuronal expression is equally consistent with a conventional
  glutamate-gated receptor, which is what the annotation already says.

### If anyone picks this up

1. Read the full text of PMID:21407198 and record the measured P_K/P_Na for AvGluR1.
2. Two-electrode voltage clamp on A0A7M5V5Q6 in *Xenopus* oocytes, with reversal-potential
   measurement under Na⁺/K⁺ substitution, is the experiment that would settle it. The Wang
   et al. 2026 oocyte pipeline [PMID:42917139] already covers cnidarian receptors from this
   family and would need no new method.
3. If it does prove K⁺-selective, the annotation would be a *conjunction* — glutamate (or
   other amino-acid) gating plus potassium selectivity — and GO has no precomposed term for
   that. `GO:0008066` plus `GO:0005267` would cover it; whether a precomposed
   glutamate-gated potassium channel activity term is wanted is a question for GO, and is
   not worth raising before there is a measurement.
