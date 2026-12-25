---
title: "Human Genes Re-Review: the most negative reviews"
species: [human]
autolink_exclude: [act]
---

# Re-review of the human reviews with the most negative verdicts

Back to the [project page](../HUMAN_GENES_RE_REVIEW.md).

The November 2026 sweep in [REMOVE_RE_REVIEW](REMOVE_RE_REVIEW.md) read every
`action: REMOVE` row in `genes/human` once. This page is its complement, and it
differs in two ways: it includes `MARK_AS_OVER_ANNOTATED`, which that sweep did
not cover, and it works **gene by gene, worst first**, rather than row by row
across the corpus. The second difference is what matters. A row-wise sweep
cannot see that one gene has forty negative rows resting on one sentence; read
one at a time, each of those rows looks like a considered judgement.

## How the genes are ranked

Counting negative verdicts naively is meaningless, because bare `GO:0005515`
protein binding dominates: of **69,011** negative rows in the 5,410 human
reviews, **53,430** are bare protein binding, which the
protein-binding policy
(`src/ai_gene_review/validation/protein_binding_policy.py`) removes as uninformative. Excluding those leaves **15,581** substantive negative
rows spread over 3,577 genes.

Two further signals pick out the genes worth reading first:

- **Rows under a shared reason.** For each gene, group its negative rows by
  reason text (ignoring the term id and the term name that many templates
  interpolate) and count the rows whose group spans three or more different GO
  terms. One reason covering three unrelated terms is not a judgement about any
  of them. **203 human genes** have at least one such group.
- **Rows with nothing behind them.** 463 substantive negative rows carry no
  `reason` at all, and 3,866 carry no `supported_by`.

The table is the state **after** the two audits below (both genes have dropped
off it; ZC3H12A went from 62 substantive negative rows to 18, TPR from 55 to
14). Regenerate it with the script recorded in the audit history records.

| gene | negative rows | of which REMOVE | rows under a shared reason | rows in review |
|---|---|---|---|---|
| NUP98 | 60 | 2 | 0 | 177 |
| IL1B | 54 | 4 | 13 | 184 |
| LRRK2 | 50 | 0 | 0 | 384 |
| KCNQ1 | 46 | 1 | 0 | 197 |
| LEP | 45 | 3 | 27 | 136 |
| CFL1 | 43 | 0 | 0 | 131 |
| ISL1 | 43 | 2 | 0 | 135 |
| MMP2 | 41 | 6 | 0 | 151 |
| EDN1 | 38 | 0 | 0 | 170 |
| MAPK1 | 38 | 0 | 11 | 326 |
| PLCB1 | 38 | 0 | 0 | 145 |
| PRKN | 38 | 2 | 11 | 427 |
| PRNP | 38 | 0 | 3 | 188 |
| BGLAP | 37 | 0 | 19 | 66 |
| CFLAR | 37 | 5 | 0 | 94 |
| LDLR | 37 | 0 | 0 | 181 |
| PTN | 37 | 0 | 33 | 93 |
| MDK | 36 | 0 | 29 | 144 |
| PSEN1 | 36 | 0 | 36 | 197 |
| SLC1A1 | 36 | 0 | 29 | 169 |
| FADD | 35 | 1 | 34 | 214 |
| MDM2 | 35 | 0 | 30 | 410 |
| PDGFB | 35 | 2 | 0 | 186 |
| PTPN1 | 35 | 3 | 0 | 209 |
| PYCARD | 35 | 1 | 0 | 232 |
| CALR | 34 | 0 | 9 | 165 |
| APOA1 | 33 | 11 | 8 | 205 |
| FOS | 33 | 0 | 28 | 242 |
| ALAD | 32 | 0 | 0 | 65 |
| TSPO | 32 | 3 | 3 | 81 |

## Method

For each gene, before touching a verdict:

1. **Read where the row's claim actually comes from.** For a propagated row
   (IEA, ISS, IBA) that is the donor annotation, not the donor protein: QuickGO
   for the `WITH/FROM` accession, filtered to non-IEA evidence, gives the
   evidence code and the paper behind every transferred term. For a Reactome TAS
   it is the resource's compartment or participant convention; for an IBA it is
   the PAINT node, read with `just phylo`.
2. **Fetch and read those papers** (`just fetch-pmid`), noting which are
   abstract-only. An abstract-only paper is a reason to use `UNDECIDED`, not a
   licence to remove an experimental row.
3. **Check the ontology claims** that the verdict depends on — whether the
   replacement term is really an ancestor or descendant, what the term's
   definition says — against a live service, not from memory.
4. **Verify every quote verbatim** before writing it, with
   `ai_gene_review.validation.local_source_text.quote_matches` for `file:`
   sources and a whitespace-normalised substring test for publications.
5. **Record errors that live in the source record** as `source_defects`, graded
   by what the evidence can show: `CONFIRMED` only where unread text could not
   overturn the claim, `CHECK` plus `PROBABLE`/`SUSPECTED` otherwise.

Row blocks are rewritten in the YAML text, not dumped through a YAML library,
so untouched rows keep their formatting; the result is reloaded and compared
with the original data plus the intended change before anything is written.
Where a review shares `supported_by` items between rows through YAML anchors,
each alias is first written out as a copy, with the data checked identical.

## Audits completed

### ZC3H12A (Regnase-1) — 62 negative rows, 45 verdicts changed

Session record: `history/genes/human/ZC3H12A/`. 49 of the 62 rows shared
one reason ("`<term>` is an over-abstracted expression, localization or
perturbation outcome rather than direct work performed by ZC3H12A") and cited,
as their only support, a line in the gene's own notes file saying that manual
review "did not find" human evidence. Every one of those rows is a transfer from
mouse Regnase-1, and **each mouse donor row has its own experimental evidence
and its own paper** — none of which had been looked up. Reading them reversed 30
rows to `KEEP_AS_NON_CORE` and 6 to `ACCEPT`.

The substantive results went both ways. Against the gene: Regnase-1 does **not**
act in nonsense-mediated decay — the mouse TAS rests on a "similar to the decay
mechanisms of nonsense mRNAs" analogy in PMID:26000482, and PMID:31329944 from
the same laboratory tested classical NMD substrates after Regnase-1 knockdown
and found no effect. For the gene: the rough ER, rough ER membrane and
ribosome-binding rows are where the enzyme actually works, so they are accepted
and `GO:0030867` joins the core function's locations. Two rows that had been
removed became `MODIFY` instead, because both trace to one mouse IDA reporting
unqualified "RNase activity": the essence (a ribonuclease binding a 3'-UTR
element) is sound and only the term was wrong.

### TPR — 55 negative rows, 44 verdicts changed

Session record: `history/genes/human/TPR/`. This review's reasons were
mostly specific and evidence-backed, and the changes cluster in two places.

The 38 Reactome `GO:0005654` nucleoplasm rows were marked over-annotated on the
ground that an event compartment is not a localisation assay. Reactome does
assign a compartment to every participant of every event, so the rows are one
claim repeated per reaction — but repetition by convention is not falsity, and
the claim holds: endogenous TPR shows discrete foci throughout the nuclear
interior, and GFP-TPR a diffuse intranuclear pattern (PMID:11839768). Nucleoplasm
is also *not* an ancestor of nuclear pore, nuclear basket or nuclear periphery,
so `TOO_GENERAL` does not apply to it either. All 38 are now
`KEEP_AS_NON_CORE`.

The sharper finding is among the eight REMOVE verdicts on experimental rows.
Three were `NOT` annotations, removed on the argument that they contradict their
own paper. They do not. The cached full text of PMID:22253824 titles its Figure 2
"Depletion of Tpr has no significant effect on cellular protein transport and
mRNA export", and PMID:11952838 reports that Rev NES-substrate export was
unaffected in Tpr-less nuclei. The curators were recording tested negatives, and
TPR's positive role is confined to unspliced and intron-retaining transcripts,
which the review already accepts on a sibling branch. All three are restored.

## Two lessons for the next gene

- **"Manual review did not find evidence" is an absence of search, not an
  absence of evidence**, whenever the row is a transfer: the evidence is on the
  donor annotation, one QuickGO query away. A reason of that shape, repeated
  across terms, is the strongest single signal that a gene needs re-reading.
- **A `NOT` annotation is a result, not an over-reach.** It says a curator
  tested something and found nothing, usually because the function was widely
  assumed. Removing one because other papers report a role for some specific
  substrate mistakes the scope of both claims. Check the paper's own negative
  result first; when the general negative and a specific positive sit on one
  entry, that is normally good curation rather than a contradiction.

## Queue

Worth reading first, for reasons the table already shows: **PSEN1** (36 of 36
rows under one shared reason), **FADD** (34 of 35), **PTN** (33 of 37), **MDM2**
(30 of 35), **MDK** and **SLC1A1** (29), **FOS** (28), **LEP** (27). **APOA1**
is the other end of the distribution: 11 REMOVE verdicts on a gene whose
experimental literature is large, so each needs the donor-and-paper treatment
rather than a template check. **NUP98**, at the top of the table, shares TPR's
nucleoporin and Reactome-compartment pattern and should be read with the TPR
audit beside it.
