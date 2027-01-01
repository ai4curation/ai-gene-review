# How badly does the cheap sequence filter over-select?

Run `uv run python filament_baseline.py` in this folder to reproduce. The proteome
TSV is fetched from UniProt and cached under a git-ignored `.cache/`.

## Why run it

The project page argues that extracellular cytochrome nanowires cannot be found by
sequence, because the class is defined by heme geometry, and proposes a structural
route. Before building anything structural, the cheap alternative has to be
eliminated: a pure-sequence filter for **at least four covalent heme motifs, a signal
peptide, and no transmembrane segment** catches all three characterised filament
subunits. If that filter is specific enough on its own, the structural work is
unnecessary. If it is hopeless, the structural work has to carry everything. Either
way the number settles it, and it needs no structures.

Those were the opening conditions. Both the heme floor and the signal-peptide clause
were later **measured to be wrong** and have been changed — the sections below are in
the order the measurements happened, so the recommended setting is the one at the end
(`--min-hemes 3 --max-hemes 8 --refine --no-require-signal`), not the one named here.

## Result (run 2026-11-15, *G. sulfurreducens* PCA, UP000000577, 3,402 proteins)

| Filter stage | ≥4 motifs | 4–8 motifs |
|---|---:|---:|
| heme motifs in range | 63 | 36 |
| … and a signal peptide | 55 | 29 |
| … and no TM segment | **52** | **27** |

**Recall is perfect in both.** OmcS, OmcE, OmcZ and OmcT all pass. The inner-membrane
multiheme cytochromes that must not be caught — ImcH (`Q747K6`) and CbcL (`Q74GH2`) —
are both excluded by the transmembrane clause, and the periplasmic nitrite reductase
NrfA (`Q747W1`) is not: it has four motifs, a signal peptide and no TM segment, so it
survives this stage and is removed later, by the named-family rule alone.

**Precision is not.** 52 candidates against three characterised filament subunits is
17-fold over-selection. The upper bound helps, and it is not arbitrary: the known
subunits carry 4, 6, 6 and 8 motifs, while the false positives run to 34, 27 and 26
— they are the large outer-membrane polyheme cytochromes (OmcB, OmcC, OmcA-family) and
lipoprotein cytochromes. Capping at 8 motifs nearly halves the set, to 27, while keeping
4/4 recall.

Of those 27, four are members of CDD `cd21555`, the hand-curated OmcS-like model —
but two of those four are OmcS and OmcT, which are known positives rather than uncertain
hits, so the honest figure is **two** plausible extras (OmcJ and GSU2501). The
remainder are not plausible: the set still contains three nitrite reductases, including NrfA,
which is a well-characterised pentaheme enzyme and emphatically not a filament subunit.

### A second proteome

*S. oneidensis* MR-1 (UP000008186, 4,068 proteins), which has no known cytochrome
filaments, yields 10 candidates under the same 4–8 filter. That the filter returns a
non-empty set from an organism with no known members is the expected behaviour of a
recall-oriented screen, and is a reminder that a hit is a question, not an answer.

## What this settles

The filter is a **good candidate generator and not a classifier**. It cuts 3,402
proteins to 27, a 126-fold reduction, with no loss of the known subunits — which is
exactly what a first-stage screen should do. It cannot do the second stage: it keeps
nitrite reductases, and nothing in the sequence distinguishes them from a filament
subunit.

So the structural half is worth building, and the experiment that could have made it
unnecessary did not.

**What that second stage can be is narrower than this page first claimed.** The
original sentence here was that "what distinguishes them is where the hemes end up",
and the out-of-class measurement in [RESULTS.md](RESULTS.md) shows that the hemes end
up in the *same* place: three independent NrfA structures give a 9.7 Å median
nearest-neighbour Fe–Fe, inside the 8.7–10.4 Å filament band — and nearer its middle than
its edge, once the *Desulfuromonas* filament pulled the lower bound down. A spacing filter would
keep every nitrite reductase this screen keeps. What does separate them is whether the
heme chain is continuous *through the subunit interface*, which is a property of the
assembled polymer rather than of the subunit — so the second stage needs the filament,
not a monomer model of its subunit.

## Refining it: two more rules, validated on held-out organisms (2026-11-15)

Run with `--refine`. The 27 survivors above were inspected for features the four
characterised subunits share and the rest do not, which gave two rules:

1. **Not a lipoprotein** (`--refine`). A lipid-anchored protein is tethered to a
   membrane; a filament subunit is a free polymer. None of OmcS, OmcE, OmcZ or OmcT
   carries a lipid anchor. This is mechanistically motivated rather than fitted.
2. **No named InterPro family.** The characterised subunits carry only homologous
   superfamilies (`IPR036280` multiheme cytochrome) and structural domains (Ig-like,
   IPT, doubled CXXCH), plus `IPR051174`, which is only the mirror of PANTHER
   `PTHR30333` — the family this project's own review records as heterogeneous, so it
   is excluded from the rule. A protein that *does* carry a family-level entry has
   already been classified as something else: Cytochrome c552, Octaheme c-type
   cytochrome, Cytochrome c550/c551-like.

The obvious risk is fitting two rules to four positives, so they were tested on two
Geobacteraceae not used to derive them, each with known OmcS-family members from CDD
`cd21555`:

| Proteome | proteins | base 4–8 | not lipo | no named family | known members kept |
|---|---:|---:|---:|---:|---|
| *G. sulfurreducens* (tuned on) | 3,402 | 27 | 21 | **17** | 4 / 4 |
| *C. bemidjiense* (held out) | 4,042 | 24 | 17 | **12** | 4 / 5 |
| *G. daltonii* (held out) | 3,798 | 19 | 18 | **14** | 2 / 2 |

The bolded column is the named-family stage, which is the one the drift note below found to be a
dated reading rather than a constant. This table was measured on 2026-11-16 and is not
re-measured here.

**The refinements cost no recall.** Precision improves by about a third, and every
known member that entered the refinement came out of it. The single miss, *C.
bemidjiense* `B5EHF0` (omcS-3), is lost by the **base** filter, not by either new
rule: its UniProt entry has no signal-peptide annotation at all, and running without
`--refine` loses it too. Its InterPro profile (`IPR051174`, `IPR036280`) is exactly
the positive profile.

### The signal-peptide clause should be dropped (measured, 2026-11-15)

The obvious reading of that miss was that the screen needs a real signal-peptide
prediction instead of UniProt's annotation, which would mean installing and running
SignalP over every proteome. Measuring first made that unnecessary. Running with
`--no-require-signal`:

| Proteome | signal required | signal dropped | known members kept |
|---|---:|---:|---|
| *G. sulfurreducens* | 17 | 21 | 4/4 → 4/4 |
| *C. bemidjiense* | 12 | 16 | 4/5 → **5/5** |
| *G. daltonii* | 14 | 17 | 2/2 → 2/2 |

Both columns pass through the named-family stage, so these too are a dated reading — measured on
2026-11-15; see the drift note below.

Dropping the clause costs about 25% more candidates and buys complete recall: 11/11
known members across the three organisms instead of 10/11, with `B5EHF0` recovered.

**It also excludes none of the known negatives**, which is the part worth recording,
because an earlier draft of this page asserted the opposite. Running the screen with and
without the clause leaves the verdict on every negative identical: ImcH and CbcL are
excluded because each *has a transmembrane segment* (CbcL also carries nine motifs, over
the upper bound), and NrfA is excluded by the named-family rule. None is excluded by the
signal-peptide test. The clause was costing a real positive and contributing nothing
against the negatives it was credited with catching.

Each attribution is checked by removing one clause at a time rather than asserted: NrfA
becomes a false positive as soon as `--refine` is dropped, and CbcL stays excluded even
with no upper bound, which is what pins its exclusion on the TM call.

The default still requires a signal peptide so the funnel above reproduces; use
`--no-require-signal` for the recommended setting.

## The archaeal test (2026-11-16)

Every measurement above is from one bacterial family. Baquero et al. 2023
(PMID:37290436) solved two archaeal ECNs by cryo-EM — PcECN (`A3MW92`) in
*Pyrobaculum calidifontis* and AvECN (`F2KMU8`) in *Archaeoglobus veneficus* — and,
unusually, **named every protein they considered in each proteome and why they rejected
it**. That makes these two the only proteomes with published negative reasoning, and the
sharpest available test of the filter: a different domain of life, no sequence homology to
*Geobacter*, and an independent ground truth.

It falsified one rule, confirmed another, and exposed two bugs in this script.

### First, it validated the motif counter

The paper states the CXXCH count for all four *P. calidifontis* proteins that have more
than two: `A3MW89` 4, `A3MW92` 3, `A3MW94` 8, `A3MW99` 8. Running `heme_motifs()` on
those four sequences reproduced **4, 3, 8, 8 exactly**, and the proteome-wide screen
reproduces the paper's own count of how many qualify, exactly (4 = 4):

[source: PMID:37290436 "only encodes four proteins having more than two CxxCH heme-binding motifs"]

That was an independent check on the counter against numbers nobody here chose.

**It now returns 4, 4, 8, 8, and that is intended.** The `CXCH` finding below showed the
paper's 3 for `A3MW92` counts *canonical* CXXCH while the structure shows a `CXCH` serving
its heme 3, so the counter deliberately exceeds the paper on that one protein. The
validation claim is therefore the narrower one: the counter reproduces the paper's canonical
CXXCH counts, and departs from them only where the record documents a non-canonical motif the
paper did not count.

It does not reproduce the second screen: the paper reports 17 *A. veneficus* proteins with
three or more CXXCH motifs, where this script finds 13. The gap is **not** a counting
convention (overlapping and non-overlapping CXXCH both give 13) and **not** UniProt
coverage (only five *A. veneficus* entries sit outside the reference proteome, and none
has a single CXXCH). The authors presumably screened their own gene calls rather than
UniProt's. Unexplained, and recorded as such; it does not affect the outcome, since
`F2KMU8` is found either way.

### A double-counting bug, caught by that validation

The counter initially gave `A3MW92` **4** motifs where the paper gives 3. The extra one is
not a heme: a long-linker match `C...16X...CH` starting at 69 ends on the **same histidine**
as the CXXCH at 85. The overlap check tested only whether a candidate match *started*
inside an already-claimed span, so a long match that ends inside one was accepted, and the
docstring's "non-overlapping" was false.

Fixed to reject any span overlap. The effect on earlier results is bounded and was measured
rather than assumed: **20 of 3,402** *G. sulfurreducens* proteins were mis-counted, **none**
of them crossed the ≥4 threshold, and every known positive and negative kept its count. The
`≥4` funnel (63 / 55 / 52) and every final candidate count in the tables above are
unchanged. One protein inflated 8 → 9 had been wrongly pushed out of the 4–8 window, so
four numbers in those tables moved by one and have been corrected in place: the 4–8 column
now reads 36 / 29 / 27, and the refinement table's *G. sulfurreducens* base column 27.

### A reproducibility bug, caught by a number that would not repeat

The named-family rule calls the InterPro API, and `interpro_type()` caught every exception
and returned `("?", "?")`. That is not a family, so a **transient network failure silently
made the filter more permissive and the candidate count larger** — one run put *G. daltonii*
at 31 where repeated runs give 24. Every number on this page was exposed to that.

Now: lookups are cached to `.cache/interpro_types.json`, retried three times with backoff,
and a lookup that still cannot be resolved **raises** instead of returning a value that
would quietly pass. A measurement that cannot resolve its inputs should stop, not report a
bigger number. The failure path was checked with a control arm — an unmutated run resolves
`IPR003321` (Cytochrome c552) and an unreachable endpoint raises — so the gate is known to
be able to fire. Every number in the table below was produced twice and is identical.

### Two of the three negatives were the wrong proteins

Found by review challenge, not by this screen, and the worst of the three errors because
it was invisible: the accessions registered as CbcL and GSU2359 were neither.

| registered as | accession | what it actually is | CXXCH |
|---|---|---|---:|
| ImcH | `Q747K6` | ImcH (GSU3259), multiheme c-type cytochrome | 6 |
| CbcL | `Q74FN7` | **nicotinamidase-related cysteine hydrolase** (GSU0569) | 0 |
| GSU2359 | `Q74EV9` | **DsbC/DsbG-like disulphide isomerase** (GSU0850) | 0 |

Neither wrong entry is a cytochrome, and neither has a single heme motif, so both were
excluded from the funnel before any clause of the filter applied — which is exactly why
nothing caught it: a negative that is correctly excluded for a nonsense reason looks
identical in the output to one correctly excluded for a real reason. The InterPro family
names quoted for them in an earlier revision of this page (Isochorismatase-like
hydrolase, DsbC/G disulphide bond isomerase) were read correctly off the records; the
records were the wrong proteins. **No claim about CbcL or GSU2359 on this page before
this revision was tested.**

Looking up the real ones changed the negative set substantively:

- **CbcL is `Q74GH2`** (GSU0274), named
  [source: file:GEOSL/cbcL/cbcL-uniprot.txt "Cytochrome c, and cytochrome b"], 619 aa, **nine**
  CXXCH motifs, with a TM segment — a genuine inner-membrane multiheme cytochrome, and
  still correctly excluded.
- **GSU2359 is `Q74AJ5`**, a family-57 glycoside hydrolase with no hemes. It was never a
  sensible negative for a cytochrome screen and is dropped rather than fixed.
- In its place, **NrfA `Q747W1`** (GSU3154), the periplasmic nitrite reductase this page
  has named as a false positive throughout. It is a far better negative: four motifs, a
  signal peptide and no TM segment, so every clause of the base filter passes it and it
  is removed **only** by the named-family rule.

The set is now built so each negative tests a different clause — ImcH the TM call, CbcL
the TM call with the upper bound as backup, NrfA the named-family rule alone — and each
attribution is verified by removing one clause at a time. That also answers a fair
objection to the named-family rule, that it drops the informative negatives before they
can be scored: with NrfA registered, the rule's one hard case is now scored explicitly
instead of being argued about in prose.

The conclusions this page draws survive the correction, and were re-run rather than
assumed: no candidate count depends on the negative list, and the signal-peptide verdict
is identical with the corrected set, since NrfA has a signal peptide and the other two
are excluded on topology.

### The falsification: a floor of four hemes lost the PcECN — for the wrong reason

**The diagnosis below was wrong and is corrected further down.** `A3MW92` carries four
hemes per subunit but only three *canonical* CXXCH motifs, and the floor of 4 therefore
returned nothing from its proteome. That much is right, and it is why the floor is 3. But
the cause was not that motif count must underestimate heme count in a filament: it was that
this counter's pattern vocabulary had a hole. See
[the correction](#heme-3-is-attached-by-a-cxch-and-the-blind-spot-was-the-patterns)
below; the floor stays at 3 as the safe setting, and no candidate count in this section
changes.

| floor | *P. calidifontis* candidates | PcECN found |
|---|---:|---|
| `--min-hemes 4` | **0** | **MISS** |
| `--min-hemes 3` | **1** | PASS |

This table was measured with the **old pattern set**, before `CXCH` was added; with `CXCH` a
floor of 4 finds the PcECN too, and the floor of 3 is kept as the conservative setting rather
than as a requirement (see the `CXCH` section below). As measured then, a floor of 4 did not
merely rank the answer badly, it returned nothing at all
from a proteome that demonstrably contains an ECN. At a floor of 3 it returns **one
candidate, and that candidate is the PcECN** — 2,151 proteins to 1.

Lowering the floor costs about 20% more candidates elsewhere and loses no recall anywhere,
so **3 is now the default**.

### The six-proteome result

Recommended setting, `--min-hemes 3 --max-hemes 8 --refine --no-require-signal`, read on
2026-12-30 (the three bacterial counts were 24, 18 and 24 on 2026-11-16; see the drift note
below, which is InterPro's classification moving, not this screen changing):

| Proteome | proteins | 3–8 motifs | no TM | final | reduction | known kept |
|---|---:|---:|---:|---:|---:|---|
| *G. sulfurreducens* PCA | 3,402 | 45 | 42 | **25** | 136× | 4 / 4 |
| *C. bemidjiense* Bem | 4,042 | 36 | 33 | **19** | 213× | 5 / 5 |
| *G. daltonii* FRC-32 | 3,798 | 36 | 33 | **25** | 152× | 2 / 2 |
| *P. calidifontis* VA1 | 2,151 | 4 | 1 | **1** | 2151× | 1 / 1 |
| *A. veneficus* SNP6 | 2,065 | 10 | 9 | **7** | 295× | 1 / 1 |
| *D. soudanensis* WTL | 3,469 | 22 | 16 | **7** | 496× | 1 / 1 |

**14 / 14 recall**, across two domains of life, at 136–2151× reduction. The
*D. soudanensis* row was added last, after a third solved filament turned up during the
geometry work — the bundled antiparallel ECN of PDB
[`9YUQ`](https://www.rcsb.org/structure/9YUQ) (`A0A0M4DKA8`, which UniProt names `omcE`),
deposited under the title (read from the PDB entry, not cached here) A Bundled
Antiparallel Cytochrome Nanowire Produced by *Desulfuromonas
soudanensis* WTL", 64 hemes over 16 chains by electron microscopy. That gene name is not evidence of family, and the checkable signature is
better: `A0A0M4DKA8` carries `IPR036280`, the same multiheme cytochrome homologous superfamily
as all five other solved subunits — read from UniProt online on 2026-12-30, not from a cached
record, since this accession has no gene folder here and so, unlike the other five, is not
checkable in the tree. Neither the rules nor the thresholds were
touched for it, so it is a clean out-of-sample test, and its candidate set is the
cleanest of the six: all seven survivors carry a putative multiheme cytochrome c
annotation (read from the proteome at screening time; not cached here, so the wording
is described rather than quoted), with the named-family rule removing five others. The two
*G. sulfurreducens* rules derived from four bacterial positives were never tuned on an
archaeon, and both survive it: all seven proteins the paper considered carry **only**
`IPR036280` (multiheme cytochrome, a homologous superfamily) and no named family, so the
family rule keeps every one of them; the TM clause does the real work in
*P. calidifontis*, excluding `A3MW89`, `A3MW94` and `A3MW99`; and the lipoprotein rule
drops two in *A. veneficus*.

### The 2151× row rests on a gap in UniProt, not on biology

This is the most fragile number on the page and it was presented without the caveat until
2026-12-30. The *P. calidifontis* funnel is four proteins in the 3–8 motif window, of which
the TM clause removes three, leaving exactly one — the real subunit. So the whole 2151×
reduction is that one clause, and `A3MW92` survives it **only because UniProt records no
transmembrane feature for that entry**. Its cached record carries `SIGNAL 1..20` and
`CHAIN 21..385` and nothing else.

The paper this project now curates says otherwise:

[source: PMID:37290436 "Notably, PcECN has a predicted C-terminal transmembrane domain (residues 361-380), which was not present in our cryo-EM map, suggesting it has been proteolytically processed prior to ECN assembly"]

That is five
residues from the Phobius call at 356–374 on which
[`structural_exclusions.yaml`](structural_exclusions.yaml) drops `A3MW89` — two proteins in one
proteome with a C-terminal TM in nearly the same place, one annotated and one not.

Were UniProt to annotate it, the no-TM count would be 0, the candidate set would be 0 and recall
would be 0/1: the screen would return **nothing** from a proteome that demonstrably contains an
ECN, which is the same failure the heme floor produced at `--min-hemes 4`. The biology makes it
worse rather than better, because the TM is real and is removed before assembly, so the mature
subunit genuinely has none — the screen reads the precursor, and gets the right answer for the
wrong reason.

A screen for filament subunits that must exclude transmembrane proteins cannot be applied to
precursors whose anchors are cleaved during maturation, and this class cleaves them: OmcZ needs
OzpA, and the same arrangement is reported here. The honest reading of the 2151× row is that it
is an accident of annotation coverage, and the fix is not a threshold but a feature — the clause
should test the *mature* chain, which needs the cleavage site, which is exactly what is not
predictable from sequence alone.

The caveat on the held-out Geobacteraceae still applies and is now explicit in the script:
their "known members" are CDD `cd21555` homologs — membership in a hand-curated model, not
a solved filament. Counting strictly, **six** of the fourteen are solved filaments — OmcE
(7TFS), OmcS (6NEF), OmcZ (7LQ5, 8D9M), PcECN, AvECN and DsECN (9YUQ) — and all six are
recovered, so the honest recall figure on solved structures is 6 / 6. OmcT is a characterised tandem
paralog of OmcS with no structure of its own, and the remaining seven are cd21555 model
members.

### What the filter provably cannot do

The best evidence for the structural second stage comes from the paper's own negatives.
In *A. veneficus*, `F2KMU7` and `F2KPF5` both **pass this filter** and are retained among
the seven candidates. The authors excluded them only after building them into the cryo-EM
map: `F2KMU7` has a helix-rich region at 120–150 that the map cannot explain, and `F2KPF5`
has a loop (131–151) too short to fit where `F2KMU8` needs 136–164. In *P. calidifontis*,
`A3MW89` — the *only* protein in that proteome with four CXXCH motifs, and so the obvious
sequence-level candidate — was excluded because its AlphaFold fold does not match the map.

Nothing in the sequence separates these from the real subunit. They are tracked as
`near_misses` rather than negatives for that reason: counting them as false positives would
blame the filter for the one thing a sequence filter cannot be expected to do, and would
understate what the structural stage is for. An independent group needed cryo-EM to make
exactly the discrimination this project proposes to make computationally.

### Heme 3 is attached by a CXCH, and the blind spot was the patterns

Found by review challenge on 2026-12-30, and settled entirely from files already in this
repository. The PcECN review had concluded that its heme 3's *covalent* attachment was
unaccounted for, since no canonical motif serves it. It is accounted for, in the cached
UniProt record the review already leans on. Grouping that record's `BINDING` features by
`ligand_label` gives four hemes, and heme 3 is the one in question:

| heme | residues (all `ECO:0007829|PDB:8E5F`) |
|---|---|
| 1 | H30 `axial`+`covalent`, C88 `covalent`, H89 `axial`+`covalent`, R234 (no note) |
| 2 | C34 `covalent`, C37 `covalent`, H38 `axial`+`covalent`, W82 (no note), H120 `axial`+`covalent` |
| **3** | H73 `axial`+`covalent` (the neighbour's), **C113 `covalent`, C115 `covalent`**, H116 `axial`+`covalent` |
| 4 | H104 `axial`+`covalent`, K152 (no note), C307 `covalent`, H308 `axial`+`covalent` |

Every position in the record's heme groups is shown, with its notes, so the grouping can be
checked rather than taken from this table. The three carrying no note are R234, W82 and K152 —
arginine, tryptophan and lysine, so not ligating residues; heme 3 has none.

The sequence at 113 reads `C-A-C-H`: a **`CXCH`**, one residue shorter than canonical, whose
histidine is one of the two the paper names as coordinating this heme. Reading it as the
*proximal* ligand, rather than His73 from the next subunit, is this project's inference from the
motif geometry and not something either source states: the paper uses neither word, and the record
annotates His73 and His116 with the same two notes apiece. The attachment claim does not rest on
it, since both cysteines are intra-subunit.

**Read the `covalent` note carefully, because on its own it proves nothing.** Of the positions
appearing in this record's heme `BINDING` features, every one of the eight histidines (30, 38,
**73**, 89, 104, 116, 120, 308) carries both `axial binding residue` and `covalent`, and every
one of the six cysteines (34, 37, 88, 113, 115, 307) carries `covalent` alone. Those are counts
within the features: the 385-residue sequence itself holds eleven histidines and twelve
cysteines. So `covalent` on a His marks the modelled Fe–N bond, not a
thioether — including on His73, the residue the paper places on the *neighbouring* subunit.
The thioether evidence is the two cysteines, and the conclusion rests on them: Cys113 and
Cys115 are intra-subunit, so the covalent attachment is, whatever the His annotations say.
`F2KMU8` annotates identically, 8/8 and 6/6, which is why His165 can be the distal ligand
there and still carry `covalent`. So the attachment is intra-subunit
and fully in the sequence; the next subunit contributes H73 and nothing else. Which of H73 and
H116 is the distal ligand is a reading from the motif, not a statement of either source: the paper
uses neither word and the record annotates the two identically.

That changes the lesson, not the result. The screen's pattern set covered `CXXCH`, `CXXXCH`
and `C.{4,20}CH` — everything longer than canonical and nothing shorter — so the hole was in
the vocabulary, not in what sequence can express. `CXCH` is now in the set, tried after
`CXXCH` so it cannot claim a canonical motif's residues.

Measured before adopting it, because a pattern change could have moved every table. What it
does **not** move is the load-bearing part: no proteome's 3–8 window (45/36/36/4/10/22 either
way), no candidate count, no recall figure. What it does move is 24 of the 18,927 proteins
across the six proteomes — 3, 3, 7, 2, 4, 5 respectively — which is what a motif this common
should do. **All 24 moved up, none down**, which was worth measuring rather than assuming: `CXCH`
is matched second, so a 4-residue span can in principle block two later non-overlapping candidates
and net a protein −1, and the floor of 3 only tolerates undercounting by one. The arrangement
that would do it (`C x x x C H C H … C … C H`) does not occur in these six proteomes; an earlier revision of this section said "one count anywhere", which was wrong and
came from checking only the known positives. The count that matters is `A3MW92`'s own, 3 → 4,
and that alone is enough to make a floor of 4 return the PcECN instead of nothing. The floor
stays at 3, which is conservative and loses nothing, but the published reason for lowering it
was wrong.

**AvECN is the contrast that makes this interesting.** Its record groups the same way, and all
four of its hemes use canonical motifs (`CEKCH`, `CGECH`, `CMACH`, `CIACH`); the paper's
"heme 1" is attached by `CEKCH` at 46–50 and the adjacent subunit contributes only the (on the
motif reading, distal)
axial ligand H165. So of the two archaeal filaments, only PcECN needs a non-canonical motif,
and whether `CXCH` attachment is general in this class is now the open question — a better one
than the review was asking.

### The named-family rule drifted by one in two days

Noticed while re-measuring for the pattern change above, and worth recording because it is the
documented weakness happening rather than being predicted. Re-running the six proteomes on
2026-12-30 gives candidate sets of **25, 19, 25, 1, 7, 7** where the same commands on
2026-11-16 gave 24, 18, 24, 1, 7, 7. The tables above now carry the 2026-12-30 reading. The three that moved each moved by +1, and recall is
14/14 either way.

The cause is not the `CXCH` pattern: reverting it reproduces the same 25. For
*G. sulfurreducens* the 3–8 window is still 45 and the no-TM stage still 42, matching the
table; the whole difference is in the named-family stage, which drops 10 now where it dropped
11 then. That stage reads InterPro's live classification, so one protein has stopped being
assigned a named family since November. Nothing in this repository changed.

This is the rule's documented dependence, measured: its output is a function of what InterPro
has curated *today*. Treat the per-proteome candidate counts as a reading with a date on it,
not a constant.

## Honest limits

- **Six solved filaments is still a small positive set.** Precision measured against
  six positives across six proteomes is a weak estimate, and the true positive set in
  any of these organisms is unknown and plausibly larger — which is the point of the
  cd21555 overlap above. The seven cd21555 homologs in the held-out Geobacteraceae are
  model members, not solved structures, so they test propagation rather than truth.
- **Motif counting is a proxy for heme count, and the counter's pattern list is the
  limit, not the sequence.** `A3MW92` binds four hemes through three *canonical* motifs,
  and an earlier revision of this page concluded that a heme coordinated across a subunit
  interface "is invisible to any single-sequence rule". That was wrong: its heme 3 is
  attached by a `CXCH` that is fully in the sequence, and only its other axial ligand comes
  from the neighbouring subunit. The pattern set now includes `CXCH`. A counter is only as
  good as its vocabulary, and the next hole will look exactly like this one did.
- **A motif is not necessarily a heme.** `CXXCH`, `CXCH`, `CXXXCH` and long-linker variants
  are counted canonical-first and non-overlapping; a motif present but not used for heme
  attachment still counts, and an unusual attachment chemistry would be missed. The `CXCH`
  case above is the one concrete, structure-backed instance of that caveat.
- **Signal-peptide and TM calls are UniProt's**, largely from SignalP and Phobius for
  unreviewed entries, so the filter inherits their error rates. The signal clause is now
  off by default, so only the TM call is load-bearing — and in *P. calidifontis* it is
  load-bearing on its own, excluding all three of that proteome's other multiheme
  candidates.
- **The named-family rule is still the weakest**, and two specific things make it so.
  It survived an archaeal test it was never tuned on, which is real evidence, but it remains
  close to "the positives are unclassified" — partly a fact about what InterPro has curated
  rather than about the biology. If InterPro ever builds a family for this class, the rule
  inverts. **A second objection recorded here was wrong and is withdrawn.** It said the rule
  excludes candidates for carrying Cytochrome c552 while PMID:37290436 derives AvECN from the
  c552 family, so the screen discards a family a true positive descends from. Those are two
  families sharing a trivial name. The entry the screen removes is `IPR003321` Cytochrome c552
  (`PF02335`, `PTHR30633`, `cd00548`) — the NrfA catalytic family, carried by our own
  `DESPS/nrfA` control alongside `EC=1.7.2.2`. The paper's c552 is the *T. tepidum*
  reaction-centre cytochrome, whose N-terminal domain it names as Pfam-13435; a live InterPro
  lookup on 2026-12-30 resolved `PF13435` as Cytochrome c554 and c-prime (read from Pfam
  that day; not cached here), integrated into
  `IPR023155`, not `IPR003321`. The screen therefore does not discard the family AvECN is argued
  to descend from, and the objection as written was false. **A weaker form of it does survive,
  though**, and is not the same point from the other side: the paper's conclusion is that at least
  some nanowires evolved from non-filamentous multiheme cytochromes, and the *T. tepidum* c552 it
  points to is itself a classified family, whatever entry it carries. So rule 2 discards classified
  multiheme cytochromes while a true positive is argued to descend from a classified multiheme
  cytochrome lineage. That is a real tension. What was false was never that the screen
  removes `IPR003321` — it does, as above — but the identification of
  `IPR003321` as the family AvECN descends from. Rule 2's other weakness is the one above —
  it keeps a protein because InterPro has not named it. And its one tunable element,
  the `IPR051174` exemption, is fitted on the training positives and is also exactly what
  retains the held-out `B5EHF0`, so the held-out test does not independently validate it.
  The project page carries the narrative version and the surviving c552 tension; the `IPR051174` sub-point above, that the rule's one tunable element is fitted on the training positives and is also what retains held-out `B5EHF0`, is recorded here only.
- **Two domains, six proteomes.** The *S. oneidensis* run is a sanity check, not a
  measurement. Untested: the ANME and Methanoperedenaceae OmcZ-type cytochromes, where
  there is no solved filament to score against.
