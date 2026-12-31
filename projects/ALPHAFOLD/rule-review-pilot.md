---
title: "Does AFDB structure change a rule verdict? Eleven members over four rules"
# "Mtr" is the methyltransferase complex, "RCK" the regulator-of-conductance domain,
# "PE" the UniProt protein-existence level, "put" the ordinary verb (not Drosophila
# *put*) — none of them gene symbols here.
autolink_exclude: [Mtr, RCK, PE, PLMT, CHAIN, put]
---

# Does AFDB structure change a rule verdict? Eleven members over four rules

Parent project: [AlphaFold Database Integration](../ALPHAFOLD.md).

The project's third action item asks whether structural evidence changes a review
outcome, on **ARBA/UniRule** cases as well as gene reviews. The
[ten-gene pilot](plddt-placement-pilot.md) answered the gene-review half and
explicitly left this half undone, because the CLI could only resolve an accession
from a gene folder. It now takes a bare accession, so a rule's member proteins can
be reported on, and this is that pass: eleven members of four finished rule
reviews, each picked because the review's verdict turns on something a model might
see. Every report is committed under
`projects/ALPHAFOLD/pilot-reports/rules/` and is reproducible:

```bash
uv run ai-gene-review alphafold fetch O27134
uv run ai-gene-review alphafold report O27134 --output /tmp/O27134.yaml
```

## Headline

**The report changed no rule verdict — but for the opposite reason to the gene
pilot.** There, eight of ten cases were silent because the decisive residue was not
in the record. Here the report *spoke* in three of the four rules, and what it said
agreed with the review every time: it **corroborated the discriminating feature**
that two reviews had derived from sequence alone, showed the third rule's defect
when a correct and an incorrect member were read side by side, and was silent only
on the fourth, where the defect is substrate specificity.

So the pipeline is a better fit for rule review than for gene review. Rules are
narrowed and split on **architecture** — anchored versus soluble, in-cis versus
standalone, domain present versus absent — and architecture is exactly the claim
pLDDT placement can address.

Two things make it harder to use here than the raw result suggests, and both are
new to this pass:

1. **The features a rule member carries are often asserted by the rule under
   review.** Six of the eleven draw their `TRANSMEM` and `BINDING` rows from the
   HAMAP rule the review is assessing. Reading those rows' confidence as a check on
   the rule is circular.
2. **Confidence does not separate a real membrane anchor from a helix buried in a
   folded domain.** Both score `well_ordered`, and in this cohort the false one
   scores *higher*. What separates them is where the segment sits in the model's
   span decomposition — a reading the report supports but does not perform.

## Cohort

Eleven members of four rule reviews. Where a rule's verdict rests on a split, the
cohort takes members from both sides of it.

| Rule | Accession | Entry | Len | Mean pLDDT | Side of the rule's split | What the model says | Effect on the verdict |
|---|---|---|---:|---:|---|---|---|
| UR000100608 | O27227 | MTRA1_METTH | 238 | 89.9 | anchored, correct | `TRANSMEM` 219–237 at 92.4, in its own ordered block 204–238 after a 43.8 linker | **corroborates** |
| UR000100608 | Q58261 | MTRA_METJA | 241 | 89.1 | anchored, correct | `TRANSMEM` 221–241 at 91.9, ordered block 187–241 after a 38.8 linker | **corroborates** |
| UR000100608 | O27134 | MTRA2_METTH | 183 | 92.6 | soluble, incorrect | `TRANSMEM` 102–118 at 97.1, inside the single ordered block 4–170 | **corroborates** |
| UR000100608 | D9PXT1 | MTRA2_METTM | 185 | 92.2 | soluble, incorrect | `TRANSMEM` 22–38 at 98.5, inside the single ordered block 5–171 | **corroborates** |
| UR000100608 | D3E0P6 | MTRA2_METRM | 193 | 93.0 | soluble, incorrect | `TRANSMEM` 39–58 at 98.5, inside the single ordered block 1–173 | **corroborates** |
| UR000414538 | P0AGI8 | TRKA_ECOLI | 458 | 91.5 | standalone subunit, correct | four RCK domains at 89.7–94.7, **no** membrane segment, no low-confidence span | **corroborates** |
| UR000414538 | A0A085G8L6 | YfbS (Buttiauxella) | 610 | 79.2 | in-cis transporter, incorrect | ten `TRANSMEM` helices in two blocks flanking two RCK domains | **corroborates** |
| UR000414538 | D8RMS5 | Selaginella DASS-related | 660 | 72.2 | in-cis transporter, incorrect | same architecture: ten helices, RCK pair between the blocks | **corroborates** |
| ARBA00035068 | Q13615 | MTMR3_HUMAN | 1198 | 65.8 | phosphatase present, correct | `DOMAIN` myotubularin phosphatase 155–576 at 89.6; `ACT_SITE` 413 at 96.8 | — |
| ARBA00035068 | Q9VB70 | LST2_DROME | 989 | 59.5 | phosphatase absent, incorrect | no phosphatase domain or active site in the table; FYVE finger 909–969 at 91.3 | silent alone, **corroborates** against Q13615 |
| UR000345849 | Q9SAH5 | PLMT_ARATH | 164 | 95.7 | plant branch, incorrect | four membrane segments at 95.4–98.0, both binding sites above 91 | none — the defect is the substrate |

## The circularity trap

This is the finding that most changes how the report should be read on rule
members, and it does not arise on gene reviews at all.

UR000100608 is the UniRule form of HAMAP rule MF_01093, and the rule's
`TRANSMEM` and `BINDING` statements are among the things the review assesses. Every
one of the five Mtr members above carries its `TRANSMEM` and `BINDING` features
with evidence `ECO:0000255|HAMAP-Rule:MF_01093` — placed there **by the rule under
review**. The same holds for Q9SAH5, whose `INTRAMEM`, three `TRANSMEM` and two
`BINDING` rows are all `ECO:0000255|HAMAP-Rule:MF_03216`, the rule UR000345849
derives from.

A reviewer who reads "`TRANSMEM` 102–118, `well_ordered`, 97.1" as structural
support for the membrane claim has checked the rule against itself. The feature's
*existence* is the rule's assertion; only its *placement in the model* is
independent. Six of eleven members are in this position, and nothing in the report
says so — the evidence tag is printed, but the report does not know which rule is
being reviewed.

The five remaining members are clean: Q13615's phosphatase domain is
`PROSITE-ProRule:PRU00669` with its active site from `PRU10044`, Q9VB70's FYVE
finger is `PRU00091`, P0AGI8's four RCK domains are `PRU00543` and `PRU00544`, and
the two unreviewed transporters carry `SAM:Phobius` helices with `PROSITE:PS51202`
domains. On these the report is an independent line.

Worth recording against a prediction that turned out wrong: the two **unreviewed**
members were expected to be feature-poor, since a rule's population is mostly
TrEMBL. They are not. A0A085G8L6 and D8RMS5 carry twelve placed features each, all
from automatic pipelines — more than seven of the nine reviewed members in this
cohort manage, and plenty to read an architecture from.

## Anchor or buried helix? Not confidence — position

The Mtr case is the cleanest architecture split in the cohort, and it is where
confidence alone fails outright.

UR000100608's review separates the operon-encoded, membrane-anchored MtrA from a
cytoplasmic paralog by length and C-terminal hydropathy, and notes that the rule's
own prediction misfires on the soluble class:
[source: file:rules/unirule/UR000100608/UR000100608-review.yaml "In the three reviewed homologues (O27134, D9PXT1, D3E0P6) the triggered transmembrane prediction places a helix inside the soluble cobamide domain."]
The models test that claim directly, and confirm it — but not through the verdict
column, which calls all five segments `well_ordered`:

| Accession | Class | `TRANSMEM` | pLDDT there | Residues after it | Ordered blocks | Linker before it |
|---|---|---|---:|---:|---:|---|
| O27227 | anchored | 219–237 | 92.4 | 1 | 3 | 169–183 at 43.8 |
| Q58261 | anchored | 221–241 | 91.9 | 0 | 2 | 170–186 at 38.8 |
| O27134 | soluble | 102–118 | 97.1 | 65 | 1 | none |
| D9PXT1 | soluble | 22–38 | 98.5 | 147 | 1 | none |
| D3E0P6 | soluble | 39–58 | 98.5 | 135 | 1 | none |

Note the inversion: the three **false** helices score 97.1–98.5 and the two real
anchors 91.9–92.4. A confidence threshold set anywhere would keep the wrong three
and could drop the right two. A real anchor is a short helix on a flexible tether,
so the model is less sure of it than of a helix packed into a domain core.

What does separate the classes, 5 for 5, is the architecture around the segment.
The anchored pair put the helix in a **separate ordered block at the very
C-terminus**, reached across a very-low-confidence linker — the model's rendering of
a tethered anchor. The soluble trio put it **inside the single ordered block**, 65
to 147 residues from the end, with no linker anywhere and the only low-confidence
region a short C-terminal tail. That is the same conclusion the review reached from
length and hydropathy, from independent coordinates.

All five are read off the committed reports, and all five follow from the
`ordered_spans` / `low_confidence_spans` decomposition the report already emits. A
reviewer has to do the comparison by eye. Making the tool say it — is this segment
solvent-exposed and appended, or buried in a domain? — is a coordinate question of
exactly the kind the disulfide check now answers, and it is the action item this
pass opens.

## In cis or standalone: the clearest corroboration

UR000414538 assigns potassium channel regulator activity through an RCK domain
wherever it occurs, and its review narrows the rule partly on a reading of what the
term means: it fits a standalone regulatory subunit, and on a protein carrying the
RCK module in cis
[source: file:rules/unirule/UR000414538/UR000414538-review.yaml "it would make the channel a regulator of itself."]
That distinction was drawn from InterPro signature co-occurrence. The models make it
visible:

- **P0AGI8 (TrkA)**, the standalone case the review names, is 458 residues of four
  tandem RCK domains at 89.7–94.7, with **no membrane segment at all** and no
  low-confidence span in the whole model. A soluble cytoplasmic subunit.
- **A0A085G8L6 (YfbS)** and **D8RMS5** are both polytopic: ten predicted helices in
  two blocks (5–195 and 464–608; 12–216 and 425–577), with the two RCK C-terminal
  domains sitting between them. The RCK module is in cis on a transporter, exactly
  as the review argues.

This is the cohort's strongest result, because the architecture claim is the premise
of the verdict and the model supports it from coordinates rather than from signature
bookkeeping. It does not change the verdict; it is the independent corroboration a
rule review otherwise lacks.

One figure not to over-read: the transporters' RCK domains score 63.4–72.4 against
TrkA's 89.7–94.7. Comparing confidence across a Swiss-Prot entry and two
unreviewed entries measures alignment depth as much as anything structural, and
neither unreviewed entry has protein-level evidence — A0A085G8L6 is `PE 3` and
D8RMS5 `PE 4`.

## A missing domain is invisible on its own

ARBA00035068's defect is architectural in the other direction: a FunFam of the FYVE
region selects insect Lst2 proteins that have no phosphatase domain and gives them a
phosphatase activity.

Read alone, Q9VB70's report does not say this. It shows four ordered blocks, the
largest 9–299 at pLDDT 90.5, a FYVE finger at 909–969 (91.3) with eight zinc-ligand
residues at 94.8–96.9, and three MobiDB disordered regions. Nothing marks the
absence of a phosphatase domain, and a reviewer could read that confident
291-residue N-terminal block as the domain in question. The report cannot say what
that block is; identifying a fold needs a structural search, not confidence.

Read **beside Q13615**, the difference is the whole verdict: MTMR3 carries `DOMAIN`
myotubularin phosphatase 155–576 at 89.6 with `ACT_SITE` 413, the phosphocysteine
intermediate, at 96.8. Q9VB70's table has no `DOMAIN` and no `ACT_SITE` row at all.
A feature-driven report cannot report an absence, but a *diff of two reports* makes
the absence the first thing you see.

That is a cheap and generalisable recipe, and it is the one practice change this
pilot recommends: for a rule review that turns on domain architecture, report a
named correct member and a named incorrect member and compare the feature tables.
Both are already in the review's `annotation_assessments`.

## Where structure cannot speak

UR000345849 is the control. Its defect is that one condition case gives plant
PLMTs the phosphatidylethanolamine methylation step, which they cannot perform —
they methylate the mono- and dimethyl intermediates instead. Q9SAH5's model is the
most confident in the cohort (mean 95.7, 96.3% very high, one ordered block 2–162,
four membrane segments at 95.4–98.0, both binding sites above 91) and says nothing
whatever about which substrate enters the site. This is the gene pilot's
pseudoenzyme blind spot in another costume: the model resolves the apparatus and is
mute on the chemistry, and the deciding evidence is an assay.

## What this changes

Nothing in a rule review's recorded verdict. Four reviews, eleven members, no
action, confidence or assessment altered — the `rules/` files are untouched by this
pass, as they were by the gene pilot. The value is in how the next rule review is
run:

- **Check whose feature it is before reading it as evidence.** If the `evidence` tag
  names the rule under review, the row's presence is the claim, not a check on it.
  Only the placement is independent.
- **Read the span decomposition, not the verdict**, for any membrane or anchor
  claim. `well_ordered` is true of a buried helix and of a tethered anchor alike.
- **Report a correct and an incorrect member together** when the verdict turns on
  domain architecture. One report cannot show an absence; two make it obvious.
- **Do not take a confidence difference between a Swiss-Prot and a TrEMBL member as
  structural.** It mostly tracks alignment depth.

## Action items opened

- **Decide whether a `TRANSMEM` segment is appended or buried**, from coordinates:
  relative solvent accessibility of the segment, and whether it sits in its own
  ordered block or inside a larger one. The Mtr five are the worked case, and they
  show that confidence alone gets the answer backwards. This is the membrane
  analogue of the disulfide geometry check.
- **Identify what an unannotated ordered block is.** Q9VB70's 9–299 block is the
  case: a rule review that turns on a missing domain needs fold identity, which
  means a structural search (Foldseek) against the family the rule claims.
- **Flag self-referential features in the report.** The CLI cannot know which rule
  is under review, but a `--rule MF_01093` option could mark every feature whose
  evidence tag names it, so the circularity is visible in the output instead of
  resting on the reviewer noticing.

## What this pilot does not settle

- **Complex membership**, still the project's untouched half. UR000100608 asserts
  membership of the eight-subunit MtrA-H complex, and that is precisely the
  statement the review finds wrong for the soluble class — yet a monomer model
  cannot address it, and the architecture reading above only shows that the soluble
  paralogs lack the anchor, not that they are outside the complex. The rule reviews
  with a complex term as their consequent (ARBA00087037 laminin-121 trimer,
  ARBA00027169 Sm-like family complex, ARBA00035048 spliceosomal complex) were not
  sampled here for the same reason.
- **Whether a structural field belongs in rule-review YAML.** On this evidence, no:
  every corroboration above is of a premise the review already established on other
  grounds, and the one case where the report could have misled a reviewer (Q9VB70's
  confident N-terminal block) argues for keeping it an input a reviewer reads.
- **Coverage.** Eleven members of four reviews, out of 83 rule reviews in `rules/`.
  The four were chosen because structure had a chance of speaking, so the hit rate
  here is an upper bound, not a sample.
