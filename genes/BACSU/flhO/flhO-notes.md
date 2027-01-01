# flhO (P39752, BSU36400, formerly yvyA) — curation notes

CACAO batch 4 (B. subtilis flagellar tranche). One CACAO row, IMP `GO:0071978`
bacterial-type flagellum-dependent swarming motility from PMID:22730131 — the
hook paper, not the operon-wide screen that supplies the rest of this batch.

## Why this gene was picked

It is the third of the three *B. subtilis* proteins homologous to the *Salmonella*
hook protein FlgE [source: PMID:22730131 "Bacillus subtilis encodes three proteins homologous to the flagellar hook protein from Salmonella enterica."], the other two
being FlhP and the protein this repository files as `flgG`. For `flgG` the
three-way homology led UniProt to describe the hook protein as a distal rod
protein (see `genes/BACSU/flgG/flgG-notes.md`). The question here was what the same
homology did to this entry.

The answer is different and worse. The entry carries no misassignment of the
protein's position — "Flagellar hook-basal body complex protein FlhO" is
deliberately noncommittal, and rightly so, because the position is genuinely
unresolved. What it carries instead is a flatly contradicted function statement.

## The UniProt FUNCTION line

P39752's only FUNCTION comment reads, in full:

```
CC   -!- FUNCTION: Not required for motility.
```

It carries **no evidence code at all** — no `ECO:0000269`, no `ECO:0000250`, nothing —
and the entry's only three references are the *mreB*-similarity paper
(PMID:7836311) and two genome sequencing papers (PMID:9353933, PMID:9384377), none
of which assays motility of an *flhO* mutant.

It is wrong. Courtney *et al.* made an in-frame markerless deletion of *flhO*
(strain DS5161) and found it abolished both swimming and swarming, and restored
both by ectopic complementation (DS5944) [PMID:22730131, Results; quoted from the paper, not in our copy: Mutation of any of the three genes abolished swimming in wet mounts as observed by phase-contrast microscopy and abolished swarming motility, defined as the ability to spread rapidly atop the surface of a 0.7% agar petri plate | We conclude that FlgE, FlhO, and FlhP are required for motility.] — read from PMC3415477, not cacheable.
The complementation is what makes this confident rather than a polarity artifact.
The abstract alone already carries the same conclusion in weaker form
[source: PMID:22730131 "two proteins of unknown function, FlhO and FlhP, and the putative hook cap, FlgD, were required for hook assembly"].

Recorded as a `WRONG_STATEMENT` source defect against UNIPROT with
`requested_change: REPOINT` and `confidence: CONFIRMED`. This is the kind of claim
CLAUDE.md says can be made confidently from the record itself: the unread part of
the paper cannot rescue a statement that has no evidence behind it and that a
later mutant-plus-complementation experiment directly contradicts.

## What position in the structure the evidence supports

Not the rod, and not the cap — the paper is explicit that it cannot tell.
FlhO and FlhP are required for hook polymerization (FlgE is secreted into the
supernatant instead of polymerizing in their absence), but Courtney *et al.* set
out **two models** and decline to choose between them on evidence: FlhO/FlhP as
the distal rod (Fig. 6A), or FlhO/FlhP with FlgD as an extended cap (Fig. 6B).
They state a preference for the distal rod on grounds of parsimony and consistency
with the *S. enterica* paradigm, not on grounds of data.

So this review asserts `GO:0009288` bacterial-type flagellum and stops there. That
is the most specific component term the evidence supports, and under CLAUDE.md's
rule — "If the general term is already as precise as the evidence allows, keep it" —
it is `ACCEPT` rather than `TOO_GENERAL`. No `GO:0030694` rod row is proposed. This
is the deliberate contrast with `flgB`, where the rod term is right and accepted,
and with `flgG`, where it is wrong and removed.

**Correction to the `flgG` review in this batch.** Writing that review I said the
rod of this organism "is built by FlhO and FlhP". That overstates the paper: it is
model 1 of two, the authors' stated preference rather than a result. Calvo & Kearns
separately assign "the rod (FlgB and FlgC)" (PMID:25313396, Discussion), which is
the proximal rod. The `flgG` review and notes have been amended to say that the rod
assignment of FlhO/FlhP is proposed and unresolved.

## Proposed new annotation

`GO:0044780` bacterial-type flagellum assembly, IMP from PMID:22730131. This is
the paper's central claim about the protein and the row is simply absent.
Comparator check within the same structure and the same organism: `flgB` (P24500)
and `flgG` (P23446) both carry `GO:0044780`, from the companion screen, and they
stand in the same relation to the process — structural components of the
hook-basal body whose loss stops it being completed. FlhO does part of the work
rather than merely being needed for it: under either of the two models it is
incorporated into the growing structure, and FlgE polymerizes onto it.

## Correction after review (PR #9419)

The migration to `full_text_request` keyed each request's note to the **publication**
rather than to the quote, so all four requests on this file inherited the sentence
"It states a model the authors prefer on grounds of parsimony, not a measurement: please
confirm the hedging survives in context." That is true only of the distal-rod model
quote. The other three — the swimming assay, the complementation control, and "FlgE is
secreted but not polymerized" — are measurements, and asking a reader to check hedging
that is not there is exactly the noise that makes a request queue stop being read. Each
note now names what its own quote needs checked.
