# Notes: blaOXA-400

UniProt accession: A0A097A0C1 (**unreviewed**, TrEMBL; PE 4, predicted; 274 aa).
Source organism: *Acinetobacter baumannii*. CARD/ARO: `ARO:3001586` OXA-400; mechanism `ARO:0001004`
**antibiotic inactivation**.

## Identity, and why the OXA-51-like group needs a caveat

Matches the curated NCBIfam `bla_class_D_main` model and the **`blaOXA-51_like`** subfamily model.
That subfamily is worth noting carefully: OXA-51-like enzymes are **intrinsic and chromosomally
encoded** in *A. baumannii* — essentially every isolate carries a member, and the gene is used as a
species marker. Members confer clinically significant carbapenem resistance mainly when an **insertion
sequence supplies a strong promoter** upstream. So presence of the determinant and its phenotypic
effect are separate questions, which is why the review's `GO:0046677` row is `ISS` and is about the
enzyme's role rather than about an observed MIC in this isolate.

## Curation decisions (2026-12-26)

### `GO:0008658` is kept, not replaced

The draft `MODIFY`ed penicillin binding to `GO:0008800` beta-lactamase activity. Checked against
QuickGO: `GO:0008800`'s `is_a` ancestors are `GO:0016812`, `GO:0016810`, `GO:0016787`, `GO:0003824`,
`GO:0003674` — all **hydrolase** terms — and `GO:0008658` is **not** among them. The two sit on
different axes (binding vs catalysis) and neither entails the other, so replacing one with the other
would discard a true claim rather than refine it. A class D enzyme really does bind penicillin and
form a covalent acyl-enzyme with it. Row `ACCEPT`ed; the catalytic term is asserted on its own row.

The draft also carried `GO:0008800` twice — once as the MODIFY target and once as a `NEW` row. That
duplication is gone.

### `GO:0008800` is no longer a gap — checked against live data, not the snapshot

The committed `-goa.tsv` has the penicillin-binding row alone, and the project's annotation-gain
report counted 448 beta-lactamase entries as lacking `GO:0008800`. A QuickGO query **on this
accession** on 2026-12-26 returns:

| term | evidence | reference | WITH/FROM | date |
|---|---|---|---|---|
| `GO:0008658` | IEA | `GO_REF:0000002` | `IPR001460` | 2026-07-27 |
| `GO:0008800` | IEA | `GO_REF:0000117` | **`ARBA00086318`** | 2026-07-27 |

So the ARO→GO candidate was **correct**, and UniProt has since supplied the same term by a different
route. Two consequences, both recorded in the review:

1. The gain report's count is partly stale for the β-lactamases. Worth distinguishing candidates that
   are still missing from those a prediction pipeline has since supplied, so the number measures
   curation gain rather than prediction coverage.
2. The evidence behind the new annotation is an **ARBA association rule** — an unvetted prediction.
   The term is right, but its support is weak, so this review cites the firmer basis instead: the
   curated NCBIfam `bla_class_D_main` model, the subfamily model, and CARD's assignment to a named
   OXA variant.

The committed GOA and UniProt snapshots were deliberately **not** re-fetched. `just fetch-gene` leaves
the source files alone without `--force` and in passing rewrites the review YAML, and refreshing
committed inputs is a separate concern from reviewing them; the live check is recorded in `reason`
instead.

### `GO:0042597` periplasmic space added

Two independent sequence signals agree — a SignalP signal peptide and a PROSITE prokaryotic
lipoprotein motif — which is the bar for adding a compartment the gene does not already carry. The
function requires it independently: a β-lactamase that stayed in the cytoplasm would never meet a drug
that enters from outside and acts on inner-membrane targets. Evidence is **ISS**, not IDA: no
localisation experiment has been done on this protein.

Deliberately **not** asserted: that the mature protein is membrane-anchored. One lipoprotein motif
match is not enough to place a protein on a membrane, so the question is recorded instead.

### `GO:0030655` considered and not used

A β-lactamase is unlike the phosphotransferases and acetyltransferases elsewhere in this project — it
genuinely *breaks the drug down* rather than decorating it, so `GO:0030655` beta-lactam antibiotic
catabolic process is a real candidate. It is not asserted, because the ring-opened product is a dead
end for the cell rather than something it goes on to consume, and that is a question about what GO
means by the term (which has 23,473 annotations) rather than a call to make silently in a gene review.

### On the spot-review warning

The project's spot review flagged `GO:0008800` over-reach to distant homologs that UniProt names
generically as "Penicillin-binding protein transpeptidase domain-containing protein". These three are
**not** that case: UniProt names them as OXA β-lactamases, and the curated NCBIfam class D model
matches. The warning is about generic PBP-named environmental homologs, and it does not apply here.

## Addendum: deep research

A working provider exists for this repo — `just deep-research-claude-code <organism> <GENE>` — which
was not used when this review was finalised. Not retrofitting it was a coordinating decision about
work already pushed, not a constraint from CLAUDE.md: CLAUDE.md says to "Generate missing research
only", and this gene's research *is* missing, so the rule points toward generating it rather than
against. That is why the backfill is a live follow-up and not a closed question. Recorded here so the
gap is visible rather than silent.
