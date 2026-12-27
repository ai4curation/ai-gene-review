# Shadow log: go-annotation 6716 — InterPro2GO issue, IPR014042 Glutathione synthase, alpha-helical

Worker: claude-opus-5. Blinding: PARTIAL, thread read as of 2026-12-15T07:29:50Z.
Kind: MAPPING_RULE (triaged 2026-12-10, in scope).

## What the opening post claims

IPR014042 carries both `GO:0004363` glutathione synthase activity and `GO:0016874`
ligase activity, and the second is redundant and should be removed.

## Blinding, stated plainly

This issue is `PROSPECTIVE`, so the protocol has the worker read the thread up to a
snapshot time rather than the opening post alone. The thread already contained the
resolution when it was read: an InterPro curator replied on 2026-12-10 agreeing and
saying ligase activity had been removed from the entry, to appear in InterPro release
112.0, and the issue was closed four minutes later. **So the agreement recorded below is
not independent of the resolution**, and a rater should discount it accordingly. What
the thread does not contain, and what the work below adds, is the evidence trail: the
ontology path, the sole-source and rule-cover checks, the second source on the human
row, and how common the shape is across the whole mapping file.

## Prior work in this repository, recorded before changing anything

Four reviewed genes carry `GO:0016874`, all of them glutathione synthetases, and the
repo had already reached three different verdicts on what is the same row:

| Gene | Accession | Row source | Action before this run | Introduced in |
|---|---|---|---|---|
| SCHPO gsa1 | P35669 | GO_REF:0000002, InterPro:IPR014042 | `TOO_GENERAL` | c1f79a9aeea |
| yeast GSH2 | Q08220 | GO_REF:0000002, InterPro:IPR014042 | `TOO_GENERAL` | c1f79a9aeea |
| rat Gss | P46413 | GO_REF:0000002, InterPro:IPR014042 | `MODIFY` → `GO:0004363` | f76206e29cd |
| human GSS | P48637 | GO_REF:0000120, InterPro:IPR014042 + UniProtKB-KW:KW-0436 | `ACCEPT` | c1349bc165d |

These are `COVERS_SUBJECT` prior work: each review was made for another reason (a
ferroptosis batch, a rat batch, a YeastPathways module batch), none names this issue.
I read all four before deciding, so `saw_prior_work` is true. Two of the four
independently reached the issue's conclusion — that the term is true but uninformative
— before the issue was opened, which is the most useful thing in this table.

## The ontology claim checks out

`GO:0016874` is an `is_a` ancestor of `GO:0004363`:

```
GO:0004363 glutathione synthase activity
  is_a GO:0016881 acid-amino acid ligase activity
    is_a GO:0016879 ligase activity, forming carbon-nitrogen bonds
      is_a GO:0016874 ligase activity
```

(oaklib `sqlite:obo:go`; `GO:0004363` also has a second parent, `GO:1904091`
non-ribosomal peptide synthetase activity, which does not bear on this.) The same entry
carries `GO:0004363`, so every protein that receives the broad term from IPR014042
receives the specific term from it in the same pass. The broad row adds nothing.

Current mapping file (geneontology.org, version date 2026/07/06, fetched 2026-12-15) —
still four rows, the removal not yet released:

```
InterPro:IPR014042 Glutathione synthase, alpha-helical > GO:glutathione synthase activity ; GO:0004363
InterPro:IPR014042 Glutathione synthase, alpha-helical > GO:ATP binding ; GO:0005524
InterPro:IPR014042 Glutathione synthase, alpha-helical > GO:ligase activity ; GO:0016874
InterPro:IPR014042 Glutathione synthase, alpha-helical > GO:glutathione biosynthetic process ; GO:0006750
```

## Removal, not narrowing — the two checks the project requires

Per `projects/INTERPRO/README.md`, a removal needs a sole-source check and a rule-cover
check.

**Sole source.** On rat Gss, yeast GSH2 and SCHPO gsa1 the `GO:0016874` row is
`GO_REF:0000002` with `InterPro:IPR014042` as its only source, so those three rows go
when the mapping goes. Human GSS is different: its row is `GO_REF:0000120` with
`InterPro:IPR014042|UniProtKB-KW:KW-0436`. **The keyword is a second, independent
source, so the InterPro fix will not clear the human row.** Clearing it is a separate
request about the Ligase keyword mapping, which this run does not make — the keyword is
defensible in general, because many proteins carry it with no specific activity term,
and only the co-assertion with a descendant makes it redundant. That is a filter
question for the annotation pipeline rather than a defect in the keyword mapping, so it
is recorded as `FLAG_FOR_CHECK` rather than as a removal.

**Rule cover.** The specific term survives through this entry's own `GO:0004363` mapping
and through four sibling entries that each carry `GO:0004363` — IPR004887 (Glutathione
synthase, substrate-binding domain), IPR005615 (Glutathione synthase), IPR014049
(Glutathione synthase, N-terminal, eukaryotic) and IPR037013 (Glutathione synthase,
substrate-binding domain superfamily). All four reviewed genes match several of these,
so none drops to zero sources for the activity. None of the four siblings carries
`GO:0016874`, which is why IPR014042 is the only entry needing the change. No UniRule
query was needed: the cover is inside interpro2go itself.

And no reviewer in this repository treats the term as informative, so the removal costs
no correct annotation.

## How the verdict is encoded, and where the scheme does not fit

`projects/INTERPRO/interpro2go.sssom.yaml` offers three verdict classes: `exactMatch`
(sound), `broadMatch` (retained but over-broad for a heterogeneous entry), and
`exactMatch` + `predicate_modifier: Not` (propose removal). `GO:0016874` is **true of
every member** — the alpha-helical domain is the ATP-grasp lid of a genuine C-N ligase —
but the recommendation is removal.

The row is filed in the removal class, `exactMatch` + `Not`. The first version of this
PR filed it as `broadMatch` instead, reading `Not` as an assertion that the term is false
of the entry. PR review pointed out that this put a removal recommendation under the
predicate every other row uses for "retain, demote", so a consumer filtering on the
predicate would read the verdict backwards; and that in SSSOM `Not` negates the
predicate ("IPR014042 is not an exact match for ligase activity"), which is true of an
entry this much narrower than the term and says nothing false about the members. Both
points hold. The set's header, its `mapping_set_description` and
`projects/INTERPRO/README.md` now say that a removal row may be a wrong mapping or a
true-but-redundant one, and the row's comment says which this is. A separate fourth
class remains possible if the 326 other scan candidates below turn into rows, but it is
not needed to encode this one correctly.

## The shape generalises

`redundant_ancestor_scan.py` in this folder asks how often interpro2go maps an entry to
both a term and an ancestor of it. In the 2026/07/06 release: **327 same-aspect `is_a`
pairs over 312 entries**, 201 more that need `part_of` (mostly CC: membrane, nucleus,
photosystem parts), and 1,144 cross-aspect pairs that are **not** redundancy and must not
be counted as such — an MF term being `part_of` a BP term is how GO relates the two
aspects, and GO annotation keeps both rows. IPR014042 contributes one pair to each of the
first and last classes: the `GO:0016874` pair at issue, and `GO:0004363` `part_of`
`GO:0006750`, which nobody is proposing to touch.

The dominant same-aspect offenders are `GO:0000166` nucleotide binding (54 entries,
mostly aminoacyl-tRNA synthetase entries carrying it beside `GO:0005524` ATP binding) and
`GO:0016020` membrane (41). Full numbers in `redundant-ancestor-scan-results.md`.

The honest caveat, stated there too: a hit is a candidate, not an established error. An
entry may carry a broad term for part of its membership and a specific term for another
part, which is exactly the situation the existing `IPR001128` cytochrome P450 rows
describe. That distinction was checked for IPR014042 and for none of the other 326. So
the scan is a worklist and a suggestion that a mechanical pre-filter would catch this
class before it reaches the tracker one entry at a time — not 327 removal requests.

## Changes made here

- `projects/INTERPRO/interpro2go.sssom.yaml`: new removal row (`exactMatch` +
  `predicate_modifier: Not`) for IPR014042 → `GO:0016874`, with the sole-source and
  rule-cover notes; the set's removal-class gloss (header, description, README) widened
  to cover true-but-redundant mappings. (`interpro2go.terms.yaml`
  regenerated by `just validate-interpro-mappings`; 69 mappings.)
- `genes/human/GSS/GSS-ai-review.yaml`: the `GO:0016874` row goes from `ACCEPT` to
  `TOO_GENERAL`. Its reason had argued "While more specific terms exist, this parent term
  is accurate", which is the combination `CLAUDE.md` forbids outright — "never `ACCEPT`
  or `KEEP_AS_NON_CORE` while arguing that the term is too general". The `supported_by`
  also cited only the title of PMID:10369661; it now quotes the UniProt `CC CATALYTIC
  ACTIVITY` reaction, which is tied to `ECO:0000269|PubMed:7646467` and
  `ECO:0000269|PubMed:9215686`.
- `genes/human/GSS/GSS-ai-review.yaml`: the `GO:0000166` nucleotide binding row, two rows
  above, had the identical defect ("While this is a broad term, it is accurate" +
  `ACCEPT`) and the identical shape — ancestor of `GO:0005524` ATP binding, which the
  review accepts. Also set to `TOO_GENERAL`. **This row is not the issue's subject**: its
  source is keyword `KW-0547`, not IPR014042. It was corrected because it is the same
  defect in the same file and because `GO:0000166`/`GO:0005524` is the single most common
  instance of this pattern in the scan.

Not changed: rat Gss (`MODIFY` → `GO:0004363`) and yeast GSH2 / SCHPO gsa1
(`TOO_GENERAL`). `MODIFY` and `TOO_GENERAL` land in the same place here — the broad row
goes, the specific term stays — and both are defensible under the 2026-11-14 ruling,
since IPR014042 is a glutathione-synthase-specific signature whose own evidence does
reach `GO:0004363`. `TOO_GENERAL` is the better fit for a term that is imprecise on its
own, which is why human GSS was set to it, but re-litigating three merged reviews to
match is corpus-consistency work, not this issue's work.

## What remains

- The keyword side. `KW-0436` Ligase keeps `GO:0016874` on human GSS after the InterPro
  removal. Whether `keyword2go` should be filtered the same way, and whether the GOA
  pipeline should drop any mapping-derived ancestor when a descendant comes from the
  same pass, is unexamined.
- Protein counts. The scan reports mapping pairs, not GAF rows. How many annotations the
  327 pairs actually produce needs the GOA release joined to InterPro matches.
- The other 326 candidates were not individually assessed.
- Whether the sssom verdict vocabulary should gain a redundancy class.
