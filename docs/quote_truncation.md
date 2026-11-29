# Truncated quotes

A `supporting_text` quote copied out of a line-wrapped source is easy to stop at
the hyphen the wrap left behind:

```yaml
supporting_text: "FUNCTION: Catalyzes the NADPH-dependent reduction of 7-cyano-7-"
```

The substrate is 7-cyano-7-deazaguanine. Cut at the hyphen, the quote names no
substrate at all — and it was cited to support exactly that substrate's
reduction.

`just validate-quotes` cannot see this. That check collapses whitespace before
matching (`supporting_text.py`), so the quote genuinely *is* a verbatim substring
of its source; it is just not a complete one.

## Running it

```bash
just quote-truncation-audit                     # every file in scope (see below)
just quote-truncation-audit --kind mid_word     # only the certain cases
just quote-truncation-audit modules/notch_signaling.yaml
```

### Scope

With no arguments the audit scans `quote_check`'s default globs **plus**
`genes/*/*/*-ai-review.yaml`.

Gene reviews are deliberately outside `quote_check.DEFAULT_GLOBS`, on the grounds
that `validator.py` already checks their quotes. That rationale does not carry over
here: `validator.py` checks whether a gene-review quote *matches* its source, and
nothing checks whether it was *cut*. Inheriting the narrower scope silently excluded
the largest holder of `supporting_text` in the repository — and the first version of
this check did exactly that while reporting its count as "the corpus". The same
UniProt sentence was reported from `interpro/panther/PTHR43160` and missed in
`genes/yeast/ACO1`, because one was in scope and the other was not.

It reports and exits 0. Repairing a quote edits curated prose, and the extension
sometimes changes what the quote supports, so this is not a gate.

## The two kinds, which are not equally strong

**`mid_word`** — the source continues with a word character, so a word was broken
in half. There is no reading on which the quote is complete, and this is the great
majority of what the audit finds. No count is quoted here on purpose: run the audit.
A number written into prose goes stale silently, which is the same failure this
check exists to catch.

**`token_boundary`** — the source continues after a space, so the quote ends on a
real token: `remove glutathione from both (R)-` where the source reads
`both (R)- and (S)-isomers`. The quote is verbatim *and* ends where a token ends.
Whether it is *enough* is a judgement about the argument it supports — here, that
one enzyme handles both enantiomers, which the fragment does not convey — not a
mechanical defect.

A **suspended hyphen** — `in a CTP- and Mg2+-dependent manner`, `to Man3- and
Man4GlcNAc2-PP-Dol` — is this kind, decided by what follows rather than by
whitespace. It has to be: the hyphen is correct English whatever the source does at
that point, and two instances of the same construction in two files that wrap
differently were being classified as two different things.

The conjunction alone is **not** enough. `comm-` followed by `and` is the word
"command" split across lines, and reading that as punctuation is the mirror of
letting `andro-` read as `and`. So the test requires positive evidence of the
construction: a coordinating conjunction *and* a following word carrying its own
internal hyphen (`Mg2+-dependent`, `Man4GlcNAc2-PP-Dol`). Note the hyphen there is
preceded by `+`, not by a letter, which is why the test matches a word-internal
hyphen rather than a tokenised word.

## What it does not find

The check finds the one case that leaves a syntactic trace. A quote truncated at
a comma, a word or a sentence boundary looks exactly like a short quote, and
nothing distinguishes them mechanically. **A clean result is not evidence that the
corpus' quotes are complete.**

It also shares `source_renderings` with `validate-quotes` but not its matcher. A
quote written with an explicit `...` elision is matched there part by part and is
**not located here**, so such a quote is silently absent from this report rather
than reported as unchecked.

In particular, do not read the finding count as a measure of the problem, and be
careful which way round the error runs.

A hyphen at the end of a *physical line* in a YAML file is sometimes not the end of
a quote at all: a plain or quoted scalar can wrap, leaving the hyphen mid-value. That
is why this check parses the YAML instead of grepping lines, and the module file for
aspartate-to-threonine biosynthesis is the clear case — twelve lines begin with the
same sentence and only four end a scalar, so a line-based repair there would have
corrupted eight complete quotes to make four fixes.

But that observation was then used here to dismiss a grep's magnitude, and the
dismissal was wrong. An earlier version of these docs said grepping "reports well
over a thousand such hyphens where there are two dozen truncated quotes". The two
dozen came from a parse whose scope excluded `genes/*/*/*-ai-review.yaml`; with gene
reviews in scope the parsed count is in the same order as the grep's. The grep was
approximately right and the parse was too narrow. **A more rigorous instrument
pointed at less of the data is not more trustworthy than a crude one pointed at all
of it** — check what your scope covers before using it to overrule a cruder count.

## Wrap artifacts inside a quote are a different problem

A quote whose *middle* reads `similarly low activ- ity` came from a source that
wrapped inside the word, and the cached source still contains the break. Such a
quote matches its source, and "repairing" it to `activity` would make it stop
matching. The artifact is in the cached publication, not in the review, so these
are out of scope here and are not reported.

This class is real but it is **not** an explanation for a large grep count; do not
reach for it as one, which is the mistake corrected above. Mid-value wrap artifacts
and value-final truncations are separate populations, and only measuring each
separately tells you how big either is.

## A quote that copied the flat file's margin

Some `supporting_text` values open with the UniProt line code they were copied
with, e.g. `CC   -!- FUNCTION: ... of fructose-l-`. Such a quote matches **only**
the raw rendering: the de-prefixed rendering no longer contains the `CC   ` it
begins with, so the most-processed-first loop in `scan_document` never reaches a
rendering whose next token is the record's own text.

The continuation therefore has to be de-prefixed where it is taken, which is what
`_LINE_CODE_MARGIN` does. Without it the completion offered is the left margin of
the wrapped line — `fructose-l-CC` instead of `fructose-l-phosphate` — which is
the one output `test_uniprot_line_code_is_not_offered_as_the_completion` forbids;
that test passes without the fix only because its fixture quote does not itself
begin with a line code.

The margin is stripped from the *remainder*, after the gap has already decided
`MID_WORD` versus `TOKEN_BOUNDARY`, so the kind is unaffected: the line break
before the margin is still what marks the cut as mid-word.

## A continuation that opens on a bracket

`_TOKEN` requires a word character first, so a remainder beginning `(` or `[`
matched nothing and the finding was discarded — silently, and for the cases where
the loss is worst, because what a bracket opens is a chemical name rather than
punctuation to step over:

```
CC   -!- PATHWAY: Purine metabolism; IMP biosynthesis via de novo pathway; N(1)-
CC       (5-phospho-D-ribosyl)glycinamide from 5-phospho-alpha-D-ribose 1-
```

Cut at `N(1)-`, the quote loses the identity of GAR; cut at `ribose 1-`, two lines
later, it loses the identity of PRPP. `2 Fe(III)-` loses `[cytochrome c]`, so a
peroxidase's protein-bound heme substrate reads as free ferric iron.

`_delimited_token` handles these. It runs to the **matching** closer, counting
nesting rather than assuming there is none, then takes any tail that belongs to the
same name — including one that starts on a hyphen, since the closer is usually
mid-name (`(S)-isomers`). The span is deliberately not whitespace-delimited: a
closer may enclose a space, and stopping early would offer `[cytochrome` and read
as the free metal, which is the error the cut makes in the first place. An
unbalanced opener falls back to the whitespace-delimited token, because a
completion running to the end of the record would be worse than a short one.

Like the margin fix, this changes only the completion, never the kind: the gap has
already decided `MID_WORD` versus `TOKEN_BOUNDARY` before the remainder is read.

This case interacts with the margin fix in a way worth knowing. Measured by a
per-finding diff across the corpus, the margin fix removed 72 findings and added
none — because the margin it stopped offering as a completion was masking a
remainder that began with a bracket. So that fix traded 72 misleading reports for
72 silent omissions, and these two together are what turn them into 72 correct
ones.

## Fixing one

`Truncation.completed` extends the quote by a single token, which is enough to
make the word whole and rarely enough to make the sentence so. Treat it as a
proposal:

1. Read the surrounding sentence in the source and take as much of it as the
   claim needs.
2. Check whether the completed quote still supports the row. Occasionally it does
   the opposite — a cut can hide a qualifier.
3. Re-run `just validate-quotes` on the edited file, and on anything that quotes
   it.
