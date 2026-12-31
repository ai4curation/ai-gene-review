# N-terminal presequence survey of PTHR21052

Run for go-annotation 6737. Script: `nterm_targeting.py`; output: `nterm_targeting.json`.
Reproduce with `uv run python issues/go-annotation/6737/analysis/nterm_targeting.py`
after `just fetch-panther-release` (PANTHER 19.0, the release pinned in
`src/ai_gene_review/etl/panther_families.py`).

## Question

Does the mitochondrial-matrix claim that PAINT is propagating from PTN000471721 rest on a
feature that is restricted to the clade the experiments come from? A matrix protein made
in the cytosol needs a cleavable N-terminal presequence: a positively charged, amphipathic
helix essentially free of acidic residues. Human ALKBH7 has one
(`FT TRANSIT 1..20`, predicted, with a mature chain 21..221); fission yeast Ofd2 has none
(`FT CHAIN 1..225`) and is experimentally nuclear.

## Method

For every leaf of the family tree (62 in PANTHER 19.0), the first 30 residues of the
PANTHER sequence were scored for basic (R, K) and acidic (D, E) content, net charge, and
the position of the first acidic residue. A terminus was called *presequence-like* on a
deliberately simple, stated rule: net charge at least +2 over the window and no acidic
residue within the first 15 residues, the stretch read by the import receptors. Leaves
were grouped by the clade they sit in, read off the tree itself.

This measures composition, nothing more. It is not a targeting prediction: TargetP or
MitoFates would be the next step, and neither was available offline here.

## Result

| Clade | leaves | presequence-like | median net charge |
|---|---|---|---|
| Mammalia (PTN008368303) | 12 | 11 | +4 |
| Metazoa-Choanoflagellida, non-mammal (PTN001078030) | 21 | 16 | +4 |
| Fungi (PTN001078047) | 7 | 4 | +2 |
| Bikonts (PTN007684737) | 21 | 4 | −5 |

The presequence-like N-terminus is not a mammalian innovation. It is the normal state
across the opisthokont half of the family and is present in some bikont members too
(both *Leishmania major* entries, the second *Trypanosoma brucei* entry Q383D9, and
*Phytophthora ramorum*). What stands out instead is where it is *absent*:

- the two *Schizosaccharomyces* members, Q9UT12 (*S. pombe* Ofd2, net −8, first acidic
  residue at position 4) and B6JV21 (*S. japonicus*, net −8, first acidic at position 2),
  together with *Ustilago maydis* A0A0D1BY85 (net −8);
- every plant and green-alga member, which share a conserved acidic N-terminal motif of
  the form `...ALREAFGDSS...` (*Arabidopsis* Q1ECQ5 net −8, rice Q2R067 net −5, maize
  A0A804MVY1 net −5, *Physcomitrium* A0A2K1IYQ8 net −8, *Selaginella* D8QT65 net −9).

## What follows for the issue

Two things, and the second is the one that changes the recommendation.

1. The complained-of mitochondrial assertion must not sit at the Eukaryota node. The two
   members with contrary experimental localisation, Ofd2 and its *S. japonicus* sister,
   are also the two whose N-termini most clearly cannot be presequences, so sequence and
   assay agree.
2. Moving the assertion down to Metazoa would be the obvious fix and is not well founded.
   Mammals are not distinctive here: three of the seven fungal members and four bikont
   members carry presequence-like termini too, so the ancestral state of the family is
   unresolved by this measurement, and a curator who moved the row to Metazoa would be
   asserting a loss in *Cryptococcus*, *Puccinia* and the trypanosomatids that the data do
   not support. The defensible placement is the one the experiments reach, with an
   explicit loss on the branch that contradicts it.

The same reading applies in reverse to the chromatin and nucleus rows that PAINT currently
propagates *from* Ofd2 onto the mammalian members: a composition difference this localised
is evidence about the *Schizosaccharomyces* branch specifically, not about fungi or
eukaryotes.
