---
title: "Does AFDB confidence change a review? A ten-gene pilot"
species: [human]
# "key residues" is a UniProt CAUTION quote, not the Drosophila gene *key*.
autolink_exclude: [key]
---

# Does AFDB confidence change a review? A ten-gene pilot

Parent project: [AlphaFold Database Integration](../ALPHAFOLD.md).

The project's third action item asks whether structural evidence changes a review
outcome. This is the first pass at answering it, run over the
`ai-gene-review alphafold` pipeline on ten finished human reviews. Every report is
committed under `projects/ALPHAFOLD/pilot-reports/` and is reproducible from the
cached UniProt record plus the AFDB model:

```bash
just fetch-gene human ART3                      # if the folder is not already there
uv run ai-gene-review alphafold fetch human ART3
uv run ai-gene-review alphafold report human ART3 --output /tmp/ART3.yaml
```

## Headline

**On ten reviews chosen because the call turned on a sequence feature, the
structural report changed no annotation action.** It corroborated claims the
review had reached on other grounds in two cases, was silent in six, added one
testable hypothesis, and in one case a naive reading of a confident model pointed
the wrong way.

That is a useful answer rather than a disappointing one, because most of the silent
cases are silent for the same reason. Four of the ten are pseudoenzymes whose
verdict rests on a **substituted catalytic residue** (ART3, CFLAR, EPHB6, PHLPP2),
and a fifth, UBAC2, is a rhomboid pseudoprotease on the same reasoning — precisely
the thing per-residue confidence cannot see. A dead active site folds as
confidently as a live one, and a residue the record no longer annotates as an
active site never enters a feature-driven report at all. The checks that do decide
these cases are the family alignment and the PAINT tree (`GENE-phylo.yaml`,
`residue_sites`), not the model.

Where the report did speak, the loss was **architectural** rather than
point-substitutional — a kinase domain truncated to a 65-residue remnant, a
transmembrane helix present or absent — and that is the shape of claim this
pipeline can address.

## Cohort

Ten reviewed human genes, picked so the review's molecular-function or
cellular-component call depends on a curated feature the model places. The
categories overlap: five pseudoenzymes or pseudoproteases, one kinase truncated to
a domain remnant, two membrane-topology cases, one secreted pro-protein, one small
mostly-disordered protein, one pseudogene-derived conceptual ORF, and one intact
enzyme as a positive control.

| Gene | Acc. | Len | Mean pLDDT | Claim at stake | What the model says | Effect on the call |
|---|---|---:|---:|---|---|---|
| ART3 | Q13508 | 389 | 74.0 | `REMOVE` two ADP-ribosyltransferase terms | TR mART core (64–251) at 90.9; both NAD-binding residues 92–98 | none — decisive residues absent from the record |
| CFLAR | O15519 | 480 | 78.3 | catalytically dead caspase homolog | "Caspase" region (263–358) at 93.6; no `ACT_SITE` in the record | none — confirms the fold, not the chemistry |
| EPHB6 | O15197 | 1021 | 80.3 | pseudokinase that still binds ATP | kinase domain (670–919) at 88.9, G-loop at 78.9 | none — a live and a dead kinase look identical |
| PHLPP2 | Q6ZVD8 | 1323 | 74.5 | `MARK_AS_OVER_ANNOTATED` on phosphatase activity | PPM-type domain (785–1033) at 90.1 | none — a confident fold does not rescue a contested activity |
| HYI | Q5T013 | 277 | 96.3 | `MARK_AS_OVER_ANNOTATED` on hydroxypyruvate isomerase activity | 96.8% very-high; both proton donor/acceptor residues at 98.8 | none — the dispute is the substrate, not the catalytic apparatus |
| PLK5 | Q496M5 | 336 | 68.1 | `REMOVE` ATP binding and the mitotic PLK1-branch terms | confident 1–78 and POLO box (255–336), disorder between | **corroborates** — no second kinase lobe to form an ATP site |
| UBAC2 | Q8NBM4 | 344 | 72.2 | multi-pass ER membrane protein; LIR-dependent adaptor | three TM helices at 86–89; LIR (275–278) at 58.5 | **corroborates** the topology; LIR confidence is neutral |
| ATP6AP1L | Q52LC2 | 224 | 74.4 | `REMOVE` four membrane terms (unitary pseudogene) | a single TM helix at 95.6 | **points the wrong way** — see below |
| ARTN | Q5T4W7 | 220 | 75.0 | secreted cystine-knot growth factor | signal 55.4 and propeptide 59.4; mature chain (108–220) at 91.1 | none — confirms the expected pro-protein split |
| ATXN7L3B | Q96GX2 | 97 | 67.4 | protein sequestering activity via ENY2 binding | the only ordered block is 4–45 (90.8) | **hypothesis** — a candidate ENY2-binding module |

## The cases worth reading

### The pseudoenzyme blind spot (ART3, CFLAR, EPHB6, PHLPP2)

Four genes, four reviews that downgrade or remove a catalytic term, and four
confidently modelled catalytic folds. EPHB6 states the problem most directly: its
UniProt record records that the protein "lacks key residues required for catalytic
activity" yet "can bind ATP", and the model places the kinase domain at 88.9 with
the glycine-rich loop at 78.9. A reviewer reading only the structural report would
see an exemplary kinase.

ART3 shows the sharper version. The review removes
`GO:0003950` and `GO:0106274` because Leu185 and Ile222 replace the S-x-S serine
and the invariant catalytic glutamate of the R-S-EXE triad. Neither position
appears in the report — **not because the model is uncertain there, but because
UniProt does not annotate a substituted residue as an active site**, so a
feature-driven check has nothing to place. The blind spot is structural in the
pipeline, not just in the method: in a pseudoenzyme the decisive position is by
definition the one the record stopped annotating.

PHLPP2 and CFLAR round this out from the other direction. PHLPP2's PPM-type
phosphatase domain is modelled at 90.1 while UniProt's own CAUTION records that
purified protein "exhibits no detectable enzymatic activity against Akt in vitro".
CFLAR's caspase-fold region reaches 93.6 in a record that carries no `ACT_SITE` at
all.

### Where architecture is the claim (PLK5)

PLK5's UniProt record annotates `DOMAIN 1..65 Protein kinase; truncated`, and the
model agrees in a way a sequence signature does not: residues 1–78 are confident
(89.6), 79–148 collapse to 36.1, and the POLO box returns at 82.9. A protein
kinase binds ATP in the cleft between its two lobes; the model shows an N-lobe
remnant and no C-lobe to close that cleft. That is independent support for the
review's `REMOVE` on `GO:0005524` ATP binding, and it is exactly the case the
InterPro kinase signature gets wrong.

### Where topology is the claim (UBAC2)

UBAC2's three predicted transmembrane helices come back at 89.1, 86.4 and 89.4,
with the UBA domain at 81.0 — consistent support for the ER-membrane multi-pass
architecture the review's cellular-component calls rest on. Its LIR motif
(275–278) sits at 58.5, `partly_ordered`. **That is not evidence against the
adaptor function**: a short linear motif in a flexible cytosolic tail is expected
to model poorly, and the GO:0140506 call rests on LIR-dependence experiments. The
verdict has to be read against the feature type, which the tool reports but does
not interpret.

### The one that points the wrong way (ATP6AP1L)

ATP6AP1L's review removes four membrane terms because HGNC and NCBI Gene classify
the human locus as a catarrhine transcribed unitary pseudogene with only
non-coding transcripts. The AFDB model of the 224-residue conceptual sequence
places a transmembrane helix at pLDDT 95.6, the most confident multi-residue
feature in the whole cohort. Read naively it is clean support for the terms the
review removes.

**AFDB models the conceptual translation of every UniProt entry, whether or not a
protein is made, and folds a pseudogene ORF as confidently as anything else.** The
entry itself says so — `PE 2: Evidence at transcript level` — which is why the
report now carries that level as a caveat (below). This is the pilot's most
important negative result: the failure mode is not low confidence, it is high
confidence on a sequence that is not a product.

### The one that adds something (ATXN7L3B)

In a 97-residue protein whose record annotates nothing but a disordered C-terminus,
the model finds one ordered block, 4–45 at pLDDT 90.8, with 46–97 a single
low-confidence span (below the tool's 70 cutoff, mean 48.7). The review's core function is protein sequestering activity
through ENY2 binding but maps it to no region. The ordered block is therefore a
candidate ENY2-binding module and a concrete thing to truncate in the
`suggested_experiments` sense. It is a hypothesis, not an annotation action, and it
is the only case in ten where the report told a reviewer something the record did
not already contain.

## What the pilot changed in the tool

Four defects surfaced while reading the reports against the reviews, all fixed in
the same change as this page:

1. **Cleaved pro-regions were invisible.** `PROPEP` and `CHAIN` were not placed, so
   ARTN's report showed only a low-confidence signal peptide and a MobiDB
   disordered region — and not that its propeptide sits at 59.4 while the mature
   artemin chain sits at 91.1. Both types are now placed, which is what makes the
   secreted-protein case readable at all.
2. **Whole-protein features drowned the table.** A feature covering the entire
   modelled sequence has the report's own `mean_plddt` by construction, so the row
   restates the global figure. UniProt annotates these freely: a full-length
   `CHAIN 1..N` sits on every entry that is not processed, which is five of the ten
   here — PHLPP2 `1..1323`, PLK5 `1..336`, HYI `1..277`, ATP6AP1L `1..224` and
   ATXN7L3B `1..97`. They are now left out.
3. **Nothing warned about conceptual ORFs.** The report now names the entry's
   UniProt `PE` level when it is not "evidence at protein level", so the
   ATP6AP1L trap is visible in the report rather than in the reviewer's memory.
4. **The cleaved-segment caveat said "N-terminal".** ART3's GPI-anchor propeptide
   (363–389, modelled at 39.9) is C-terminal; the wording no longer implies
   otherwise.

## What this pilot does not settle

- **Rule reviews.** The action item names ARBA/UniRule cases, and this pass covers
  gene reviews only: the CLI resolves an accession from a gene folder, so a rule's
  member proteins outside `genes/` cannot be reported on yet. Accepting a bare
  accession is the obvious next step and was deliberately left out of this change.
- **Catalytic-site geometry.** Every silent case above would need the one check
  pLDDT cannot give: are the catalytic residues present *and* positioned? That
  needs coordinates, not confidence — an active-site distance check, or Foldseek
  against a characterised active homolog.
- **Complex interfaces.** Untouched here. The AFDB quaternary-structure releases
  are the project's other half and need a different retrieval path.
- **Disulfide pairings.** ~~ARTN is a cystine-knot protein whose four annotated
  `DISULFID` bonds are a structural claim a model could check directly by Cα–Cα
  distance.~~ Settled since: `disulfide_placement` is a separate section of the
  report, read from the coordinates rather than from pLDDT, and
  [what it found](#what-the-disulfide-check-found) is written up below. `DISULFID`
  is still not in the placed feature set, for the reason given there.
- **Overlapping interaction regions.** CFLAR still reports nine nested `REGION`
  rows with means between 73.3 and 93.6. The full-length filter drops nothing for
  it: on a 480-residue sequence the widest of those regions is `REGION 1..435`
  (76.84) and the next `REGION 192..480` (76.42), so neither is full span. A
  reviewer still has to read past all nine.

## What the disulfide check found

The pairing check was the one item above with a clear answer, so it was built
first. UniProt writes a bond as the range between its two cysteines, which is
why `DISULFID` stays out of the confidence table: averaging pLDDT over `123..188`
scores the 66-residue loop between them. The geometric question is answerable
instead, and the report now carries the Sγ–Sγ and Cα–Cα distances per pairing
with a `bonded` / `adjacent` / `separated` / `unpaired` verdict.

ARTN is the worked case the item named. All three intrachain knot bonds come out
`bonded` at canonical geometry — 123–188 at 2.04 Å, 150–216 at 2.03 Å, 154–218 at
2.03 Å, Cα–Cα 5.45–5.73, both cysteines above pLDDT 96 in each — and the fourth
row, the interchain Cys187, is `unpaired` with its nearest modelled sulfur 7.62 Å
away, so the model leaves it free, which is what an interchain assignment
predicts. The check is therefore confirmatory on the gene the pilot picked for it,
and it confirms a pairing read off PDB 6Q2S, which AlphaFold trained on.

Running it over twelve disulfide-rich human entries (151 pairings; ENDOU, PLAU,
PLAUR, PROS1, C8B, TNFRSF1A, PSAP, GRN, F2, MATN3, WNT5A, PROC) gives the shape
of what to expect: 141 `bonded`, 7 `separated`, 2 `unpaired`, 1 `adjacent`. Two
things came out of that sweep rather than out of design, and both are now in the
code:

1. **Alternative connectivities are not failures.** Six of the seven separations
   were ENDOU, whose entry lists mutually exclusive pairings over the same
   cysteines as `/note="Alternate"`. A single model forms one of each set and must
   leave the other open, so those rows are marked `alternate: true` and kept out
   of the discrepancy caveat. Without this the check would read as finding six
   problems in one gene and none of them would be real.
2. **An interchain row needs a different measurement.** It has no second position
   to measure to, so it reports the distance to the nearest modelled cysteine —
   which answers the only question a monomer can, whether the model leaves that
   cysteine free. Read the distance and not the partner's name: the nearest
   cysteine is often already bonded elsewhere, as ARTN's Cys154 is.

That leaves exactly one flagged pairing in twelve entries: **PROS1 161–171**, an
EGF-like bond asserted from `PROSITE-ProRule:PRU00076` rather than from a
structure, which the model leaves 5.73 Å open with both cysteines at pLDDT 89.
That ratio is the useful result. The check is quiet almost everywhere, a `bonded`
row is the weakest kind of corroboration (the curated bonds are in the training
data), and where it does speak the row is a rule-derived pairing rather than a
curated one — which is the same place the pilot's other findings landed.
