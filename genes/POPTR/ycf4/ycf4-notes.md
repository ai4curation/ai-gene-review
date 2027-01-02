# ycf4 notes

- Reviewed UniProt and GOA on 2026-05-10.
- UniProt identifies ycf4 as Photosystem I assembly protein Ycf4 [source: file:POPTR/ycf4/ycf4-uniprot.txt "RecName: Full=Photosystem I assembly protein Ycf4"].
- The function line supports photosystem I assembly rather than direct PSI structural membership [source: file:POPTR/ycf4/ycf4-uniprot.txt "Seems to be required for the assembly of the photosystem I complex."].
- Modified GO:0009522 photosystem I to GO:0048564 photosystem I assembly, and added GO:0048564 as a NEW supported annotation. Thylakoid/membrane terms were refined to chloroplast thylakoid membrane.

- Addressed PR #470 review on 2026-05-10: changed GO:0009522 photosystem I from cross-aspect MODIFY to REMOVE, while retaining separate NEW GO:0048564 photosystem I assembly.
- Addressed PR #470 third-cycle consistency suggestion on 2026-05-10: changed NEW GO:0048564 original_reference_id to the UniProt file because the term is absent from the GOA rows.

## Re-review, 2026-12-25

Re-reviewed alongside `genes/POPTR/petA`, `genes/MISSI/ycf4` and `genes/MISSI/petA`
as part of a re-review of PANTHER family PTHR33288. Earlier history: PR #470
(three review cycles, 2026-05-10).

### What changed and why

- **`GO:0015979` photosynthesis: `KEEP_AS_NON_CORE` → `TOO_GENERAL`.** The previous
  reason argued the term was "accurate pathway context but broad for a PSI assembly
  factor" while using an action that may not be paired with that argument
  (CLAUDE.md: never `ACCEPT` or `KEEP_AS_NON_CORE` while arguing the term is too
  general). Checked the ontology rather than assuming: `GO:0048564` photosystem I
  assembly has `GO:0015979` among its ancestors, through `GO:0019684` photosynthesis,
  light reaction (QuickGO ancestors call, relations `is_a,part_of`). Since this review
  asserts `GO:0048564` on another row with the same `involved_in` qualifier, the
  photosynthesis row is entailed and so uninformative, which is exactly `TOO_GENERAL`.
- **`GO:0016020` membrane: `MODIFY` → `TOO_GENERAL`.** `membrane` is the exemplar the
  2026-11-14 maintainer ruling names for this action ("which membrane?"), and
  `GO:0009535` is asserted on an accepted row with the same qualifier.
- **`GO:0009579` thylakoid: kept as `MODIFY`.** Deliberately not treated the same way
  as bare `membrane`. `thylakoid` names a specific organelle sub-structure and is
  informative by itself, and this row's own evidence resolves it one step further: the
  signature behind it annotates a polytopic protein and the entry's feature table gives
  two transmembrane helices, so the location is the thylakoid *membrane*; the gene is a
  plastid-genome ORF in an angiosperm, which has no non-plastid thylakoids, so the
  *chloroplast* qualifier follows too. The earlier review gave both rows `MODIFY` and
  so did not draw this line.
- **`GO:0009522` photosystem I: `REMOVE` retained, evidence replaced.** The previous
  support was the UniProt `DE` name (`RecName: Full=Photosystem I assembly protein
  Ycf4`), which validation flags as a label restating an annotation rather than
  evidence for it. Replaced with the curated `CC FUNCTION` line and with PMID:42759950.
  Added a `source_defects` entry against InterPro, because this is not a one-off: the
  same InterPro2GO mapping (IPR003359 → GO:0009522) puts the same row on Arabidopsis
  ycf4 (UniProtKB:P56788), where TAIR curators instead annotated the gene to
  photosystem I *assembly*. Confidence `PROBABLE`, `requested_change: REPOINT` to
  `GO:0048564` — filed as a query, not a correction, because the judgement rests on an
  abstract plus curated records rather than full text, and InterPro may have meant the
  term loosely.
- **`GO:0048564` photosystem I assembly: `NEW` retained, evidence and `evidence_type`
  changed.** Was `IEA` with the `DE` name as support; now `ISS` with PMID:42759950, the
  2026 Plant Cell paper on the Arabidopsis PSA4–YCF4 complex. `ISS` is the honest code:
  the evidence is a characterised ortholog, not a Populus measurement.
- Dropped `file:POPTR/ycf4/ycf4-goa.tsv` from `references`. A GOA file says what is
  annotated, never why it is true.
- Added `reference_review` to every reference, a `knowledge_gaps` entry (`BIOLOGY`,
  `MF_DARK`) for the unknown molecular activity, and `product_type`/`status` unchanged.

### The assembly-factor question: necessity or participation?

This is the row that needed the most thought, because "required for X" is exactly the
shape of a necessity claim, and CLAUDE.md is explicit that being required for a process
is not participating in it.

Ycf4 passes the participation test on the 2026 evidence. In Arabidopsis, both of its
termini face the thylakoid lumen and "directly interact with four proximal luminal loops
of the PsaA/PsaB heterodimer", and the PSA4–YCF4 complex "promotes the assembly of the
PsaA/PsaB heterodimer during the early steps of PSI biogenesis" [PMID:42759950]. Holding
the two reaction-centre subunits and promoting their pairing is doing some of the work of
assembling, not merely being needed for the outcome. So `involved_in` is warranted, not
only `acts_upstream_of_or_within` — which is, notably, the qualifier TAIR used, from a
2003 TAS that predates all of this mechanism.

### Comparator check, and proving the query can return a positive

CLAUDE.md warns that a clean negative from a comparator query is the fragile result and
must be shown to be capable of returning a positive. The query here returned positives,
so the warning does not bite, but recording the numbers:

- `GO:0048564` by term id, all organisms: 3723 annotations.
- `GO:0048564` restricted to *Arabidopsis thaliana* (taxon 3702): 45 annotations,
  including **ycf4 itself** (`UniProtKB:P56788`, `acts_upstream_of_or_within`, TAS,
  PMID:14645254, assigned by TAIR) and ycf3, alongside PYG7, PPD1, PSA2, PSA3, Y3IP1,
  ATAB2, FTSH2/FTSH5 and others.

So the term is already GO's own choice for this gene in a reference plant. Proposing it
for the Populus plastid entry fills a curation gap rather than inventing a claim — the
opposite situation from the AGT case CLAUDE.md uses as its worked example, where the
comparator check showed a convention against the proposal.

### Topology: membrane, lumen or stroma

Worth being precise, since plastids are outside the root-organelle policy and the
sub-compartment matters here. Ycf4 is a **multi-pass membrane protein** (UniProt
`TRANSMEM 22..42` and `57..77`), so `GO:0009543` chloroplast thylakoid lumen would be a
false claim about it, not a refinement — a two-helix integral protein is not in the
cavity. But its *functional surfaces* are lumenal: both termini face the lumen and that
is where it grips PsaA/PsaB. There is no chloroplast-specific "lumenal side of thylakoid
membrane" term to move to, so `GO:0009535` stands as accepted and the sidedness is
recorded in prose rather than forced into a component term.

### Observation not acted on

Arabidopsis ycf4 carries `enables GO:0044183` protein folding chaperone (TAS,
PMID:14645254, TAIR). That term's definition is "Binding to a protein or a
protein-containing complex to assist the protein folding process", which is folding, not
complex assembly — and what YCF4 is now shown to do is promote subunit *pairing*. I have
**not** proposed `GO:0044183` for this gene: it would be asserting an activity the
evidence does not establish. Raised instead as a `suggested_questions` entry about
whether GO needs a distinct assembly-chaperone function for factors of this kind.

### Family assignment (see `interpro/panther/PTHR33288/PTHR33288-review.yaml`)

PTHR33288 is an unnamed PANTHER family that contains exactly two subfamilies: SF4
(Ycf4, this gene) and SF10 (cytochrome f, petA). The two proteins share no domain, fold
or signature. The family assignment on this entry is *not* an error in UniProt's
cross-reference — PANTHER's own classification, member list and reference tree all place
ycf4 and petA together. The incoherence is PANTHER's, and the family review documents it.
No PAINT node-level annotation exists for the family, so nothing propagates from it and
none of this gene's GOA rows come from it.

## PR #9814 review follow-up, 2026-12-26

`ai4c-reviewer[bot]` requested changes on one item (in the family review, not here) and
made seven suggestions. Addressed here:

- **Comparator qualifiers recorded (suggestion 6).** The reviewer's sharpest point: the
  `GO:0048564` row turns on `involved_in` versus TAIR's `acts_upstream_of_or_within`, and
  I had recorded the comparator *counts* but not their *qualifiers* — which is the actual
  convention question. Re-queried QuickGO. Across the distinct Arabidopsis genes carrying
  the term, **24 carry `involved_in` and 12 `acts_upstream_of_or_within`** (several carry
  both; 31 distinct genes in all). The same-role comparators sit on the `involved_in`
  side: PSA2 and ATAB2 carry it alone; PYG7, PPD1, PSA3 and Y3IP1 carry both.

  **Correction, in two rounds.** My first wording said "only ycf4 and ycf3 carry
  `acts_upstream_of_or_within` and nothing else". That was wrong: **seven** genes carry it
  alone. My first fix then stated the seven and named the five both-genes — and reproduced
  the original's omission of OTP51, the fifth, because I carried the enumeration forward
  without re-checking it against my own count. The coordinating session found that from the
  passage's own arithmetic rather than from any query.

  **The second fix is structural rather than another patch**, on the coordinating session's
  observation that a prose claim restating structured data should be checkable against the
  rows rather than a recount that drifts. The reason now names the population and the query
  date, gives the counts over it, and characterises the groups by kind — "all but ycf3 and
  ycf4 are proteases, a pentatricopeptide-repeat protein or an Fe-S scaffold" — instead of
  listing members. Exemplars are marked as exemplars ("PSA2 and PYG7 among them"). Nothing
  claims to be exhaustive, so nothing can omit a member, which is what made both earlier
  versions wrong. The sentence also says why it is written that way.

  Worth recording that the coordinating session offered two fixes — name OTP51, or write
  "four of the five" — and this is a third that makes both unnecessary. The argument is
  unchanged: the cautious qualifier on ycf4 is the legacy of one shared 2003 TAS, not a
  convention against `involved_in` for assembly factors.
- **GO_REF convention made explicit (suggestion 5).** The reviewer noted `GO_REF:0000002`
  is `MISCITED` here but `VERIFIED` in `genes/POPTR/petA` while a row from it is MODIFYed
  there. The distinction I intended is now written into the petA note: a term that is
  correct but one step too general is not a mapping that fails to support its claim,
  whereas a mapping yielding a term of the *wrong aspect* (a component term for an
  assembly factor) is.

Declined, with reasons given on the PR: adding `NEW` rows to the MISSI reviews
(suggestion 7). The MISSI entries have no GOA rows at all, and counted on the branch
**92 of the 100 MISSI gene reviews carry `existing_annotations: []`** (the 8 populated
ones confirm the count discriminates; POPTR, by contrast, has 142 reviews and none
empty, so the pattern is specific to the MISSI plastid corpus rather than an artifact of
how reviews are written). Changing two of them would make them outliers against
ninety-two siblings, and changing all is a corpus-wide convention question outside this
PR's slice. Raised with the coordinating session, which has put it to the maintainer as
its own item.

Two further reasons worth recording, which sharpen the point: adding rows so that a
validator warning clears would make **the warning the justification rather than the
evidence**, inverting the bar CLAUDE.md sets for `NEW` (the participation test, the
comparator check, "use this conservatively"). And the warning in question fires *by
construction* for every entry whose GOA file is header-only — a signal that cannot do
otherwise across a whole class of entry is not evidence of a defect in any member of it.

## PR #10447 review follow-up, 2026-12-27

`ai4c-reviewer[bot]` requested changes on one point, and it was right on a rule I had
got wrong — twice, with the coordinating session agreeing both times.

**I read "append-only" too broadly.** I took it to mean a published history record is
never rewritten, so a false statement in one is remedied only by a new record.
`docs/history.md` § *Correcting a record's prose* says otherwise, and draws the line on
exactly this case: prose that was **accurate when written and later superseded** is
appended to, but prose that was **never true** — "a miscount, a wrong identifier" — is
**corrected in place**, because appending "would leave a falsehood in the chain and add a
correction the reader has to find". Its worked example is the same shape as mine: a
spot-check recorded as "53 entries" when it always had 52.

CLAUDE.md's own wording is in fact narrower than my reading of it — "never rewrite an
existing record's `target.slug`/`target.path`" — and it points at `docs/history.md`, which
I did not open. I reasoned from a plausible general principle instead of reading the
referenced document, and the principle happened to be wrong at exactly the point that
mattered. The coordinating session and I then reinforced each other's reading, which is
how it survived two rounds.

So `history/genes/POPTR/ycf4/2026-12-26T011821Z-claude-code-de9e54.yaml` is now corrected
in place, with the reason the error arose kept in the corrected text so the figures are
not "corrected" back — as that section instructs. `target.slug` and `target.path` are
untouched.

Also taken from the same review:

- **The PMID is now in the reason.** The qualifier argument ended on "one shared 2003 TAS"
  with the identifier only in the history record, making it the single claim in a passage
  rewritten for checkability that a reader could not check. It now names PMID:14645254.
- **The residual-group characterisation is sharper.** "Rather than dedicated assembly
  factors" was doing the argument's work, and NIFU3/NFU3 is awkward under it — a plastid
  Fe-S scaffold delivering clusters to the PSI acceptor side could fairly be called a
  dedicated PSI maturation factor. The distinction actually meant is narrower, so the text
  now says none of them *holds nascent reaction-centre subunits*, and names what they do
  instead (proteolysis, RNA processing, cofactor delivery). That is the reviewer's
  formulation and it is better than mine.
- **`links.prs`** on all three new records now lists the PR delivering the correction
  alongside the one being corrected.
