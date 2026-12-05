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

A third class is dropped with no record: a remainder that opens on punctuation which
is not a chemical-name bracket. `+`, `=`, `;` and `{` all reach `find_truncation` as
a real cut and leave as `None`, because `_TOKEN` cannot match them and
`_delimited_token` takes only `(` and `[`. A bracket followed by whitespace joins
them: a bare opener names nothing, so `( ` is refused too. For the operators that is arguably right —
`= 2 Fe(III)-` completing to `+ 2 H2O` adds an operator, not the chemistry the cut
removed, which is a judgement about whether the clause is enough rather than a
mechanical defect — and for `{` there is no honest completion to offer at all. But
the drop is unreported either way, so the count understates by however many of these
exist, which nothing currently measures.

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
mid-name (`(S)-isomers`). Within a line the span is not whitespace-delimited, because
a closer may enclose a space and stopping at it would offer `[cytochrome`, which
reads as the free metal — the error the cut makes in the first place.

**The scan covers one line.** A closer further down the record is not this name's
closer, and the margin is stripped at position 0 only (see the section above), so a
span reaching across a break would carry the next line's margin — reintroducing the
very defect that section describes. The bound is also what makes the fallback
reachable: scanning the whole remainder nearly always finds *some* closer, so an
opener unbalanced within its line is the real case, not a completion running to the
end of the record. The fallback clears the same bar as a `_TOKEN` completion, which
never ends on a hyphen: a first token that is itself wrap-cut (`(5-phospho-`) offers
nothing rather than another hyphen-terminal string, which would be a repair that
repairs nothing.

That bar has one exception, and it is the same distinction the charge-sign section
below turns on. `_fold` maps U+2212 to a hyphen too, so testing the folded form alone
would refuse `(HCO3−` — a *charge*-terminal fallback, not a wrap-cut one. The guard
therefore reads the raw final character and keeps the charge signs, so `(HCO3−` is
offered and `(5-phospho-` is still refused.

The bound has a cost worth stating. A bracketed name whose closer falls on the next
line now gets the short completion argued against above — `[cytochrome` where the
wrap splits `[cytochrome c]`. That is still strictly better than the silent drop
which preceded it, and no corpus quote currently does this, so it is recorded rather
than fixed; scanning two lines with the margin stripped from each and joining on a
space would satisfy both constraints if a real case appears.

`{` is **not** a delimiter here. In a UniProt record it opens an evidence tag, never
a metabolite, and offering `{ECO:0000255|HAMAP-Rule:MF_00001}` would dress an
annotation artefact as the chemistry the cut removed. A remainder opening on one is
dropped with no record, which puts it in the same unreported class as `+`, `=` and
`;` — see "What it does not find".

Like the margin fix, this changes only the completion, never the kind: the gap has
already decided `MID_WORD` versus `TOKEN_BOUNDARY` before the remainder is read.

### What the margin fix and this one add up to

Measured on one tree with only the module swapped, which is the only way these
numbers are comparable:

| code | findings | |
|---|--:|---|
| pre-margin-fix | 1960 | but 133 completions carried the `CC` margin |
| margin fix only | 1887 | margins gone, 73 findings dropped |
| both | 1960 | **set-identical** to pre-margin-fix, 0 either way |

All 73 restored findings were margin-carrying before the margin fix, so the 133
split into 60 corrected in place and 73 dropped and now recovered. The two fixes
together restore pre-margin-fix recall exactly, with real chemistry where the
margins were.

The margin fix's own removal count is **73 on this tree and 72 on the older one** it
was first measured against. That gap is corpus drift, not an off-by-one: it is the
same code-versus-corpus conflation this document warns about under "Wrap artifacts",
and it is why the table above holds the tree fixed and swaps only the module.

## A quote whose source carries a charge sign

A quote is **not** reported when the source character at the cut is U+2212 MINUS
SIGN. `_fold` normalises it to a hyphen so the quote matches, which also makes a
trailing charge sign look like a wrap — `HCO3−`, `O 2 −`, `Psen1−/−;Psen2−/−` — but
what follows such a quote is apparatus rather than the rest of a name: a citation, a
measurement, the reference marker `[39]`.

The rule is keyed on the **source**, not the quote, and the distinction matters.
"A wrap hyphen is always ASCII" is a claim about the source; the quote is the one
string an agent typed or copied, and PDF extraction yields U+2212 over a page's
ASCII hyphen. Keyed on the quote, such a genuine mid-word cut would be dropped with
no trace — the failure this module exists to find, one layer along.

Only U+2212 reaches the rule. U+207B SUPERSCRIPT MINUS is absent from `_FOLD`, so a
quote ending in one never folds to a hyphen and the candidate gate rejects it first;
it is named in `_CHARGE_SIGNS` so the set states the category rather than the current
fold table. The dash punctuation — ASCII `-`, U+2010 to U+2015, U+00AD — all keep
reporting, which `test_a_retyped_unicode_hyphen_is_still_a_cut` pins.

This suppression is deliberate and silent, which is why it is written down: a reader
who finds an unreported U+2212 cut should be able to tell a decision from a miss.

## Any decision about dash flavour must read the raw character

`_fold` exists to make *matching* insensitive to dash flavour: a quote re-typed with
U+2010 still finds its ASCII-hyphen source. That is the right behaviour for matching
and the wrong input to every decision *about* dash flavour, because folding is
precisely what destroys the distinction such a decision needs.

Two defects on this branch came from testing a folded form where the claim was about
the raw character, and the margin fix was a third in its own way:

- the charge rule, first written against `quote[-1]` when its own justification —
  a wrap hyphen in a source is always ASCII — is a claim about the **source**;
- the fallback's no-hyphen guard, which used `_fold` and so refused a charge-terminal
  token as though a wrap had cut it.

What made the first reachable at all is the mechanism rather than a third instance:
U+2212 *is* in `_FOLD`, so the quote matched its source and the cut looked real.

Each was a silent drop, which is the failure this module exists to find. The rule to
carry forward: fold to match, read raw to decide. A fourth instance is likelier than
it looks, because the folded form is always the one already in hand.

`_fold` had a second trap in the same family, and it is instructive that the first
fix for it was the wrong shape. `str.lower()` expands U+0130 to two code points, so an
offset found in the fold stops indexing the original once such a character appears —
and the charge rule *decides* on one of those characters rather than merely slicing at
it. The first fix compared the two lengths and abstained for the **whole document**,
which meant one Turkish surname in a cached reference list silently cost every finding
in that file: a wider drop than any this branch had closed. Mapping the character in
`_FOLD`, which is applied before `.lower()`, makes the fold length-preserving instead,
so such a document keeps reporting its cuts. One entry is enough for a reason, not because a
sweep found nothing: Unicode gives `str.lower()` exactly one context-sensitive rule,
Final_Sigma, and both of its outputs are single code points (`σ` and `ς`), so no
context can change a length. U+0130 is then the only length-changer, which a sweep of
every code point confirms.

That distinction took a round to get right, and it is the same error one level up. A
per-character sweep cannot observe Final_Sigma at all, so a second sweep inside a
two-character string was added — but it fixes the leading character rather than
exhausting contexts, since all pairs would be about 1.2 × 10¹² strings. So the sweeps
corroborate the rule and do not establish it, and saying they did was a claim about a
method that the method did not support.

No shrinkers is also what makes equal lengths *sufficient* rather than merely
necessary: a grower cannot be cancelled out, so equal totals force a 1:1
correspondence everywhere. The length check stays as a backstop against a future
Python widening that set — or, likelier, against a one-to-many entry being added to
`_FOLD`, which is edited here where CPython's data is not;
`test_every_fold_entry_maps_one_character_to_one` is what catches that. The entry also
widens matching, symmetrically — a dotless `I` in a quote finds an `İ` source and an
`İ` in a quote finds a plain-`I` source — in the same direction as the dash entries
beside it.

## Verify the set a claim covers, not the edit you made

The rule above is about the code. This one is about the claims made for it, and it
produced more rounds of review on this module than the code did.

Seven assertions in this module's history outran the change they described. Each time
the edit was right and the sentence about it was wrong, and each time the sentence
checked the thing just written rather than the set it quantified over: *"hoisted"*
examined the local variable added and not the remaining call sites; *"two tests"*
counted the assertions written and not the functions; *"narrowed"* checked the two
files touched and not the four places the phrase appeared; *"verified exhaustively"*
described a sweep that fixed one character of a pair rather than exhausting contexts.

The remedy is not more care — five rounds of intending to be more careful did not
work. It is to grep for the claim before pushing it:

```bash
grep -rn "<the phrase the claim is about>" src/ docs/
```

Scope it to `src/` and `docs/`. **Not `history/`**: retracting a phrase requires
quoting it, so an append-only record accumulates quotations of exactly the claims it
retracts, and the audit over `history/` reports a permanent false positive. That
scoping error happened too — inside the sentence asserting the audit, which is the
eighth instance and the only self-refuting one.

Note that this rule and the dash-flavour rule above are counted separately and are
not the same thing. The dash rule counts *defects in the code* (two, plus the
mechanism that made the first reachable). This one counts *claims about changes*. A
reader meeting both should not try to reconcile the totals.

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
