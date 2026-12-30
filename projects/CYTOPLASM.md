---
title: "Cytoplasm"
maturity: SCOPING
tags: [BIOLOGY_DOMAIN]
index_group: CROSS_CUTTING
description: Is GO:0005737 cytoplasm ever informative? In eukaryotes it is never a core location; in prokaryotes it keeps the normal rules.
---

# Cytoplasm

**Bottom line:** this page sets how reviews treat `GO:0005737` cytoplasm. In a
**eukaryote** the term includes every organelle, so it says little more than "not
nuclear, not extracellular". It is never a core location: never `ACCEPT`, and
never in `core_functions.locations` or `isoform_specific_terms`. A cytoplasm row is `TOO_GENERAL` when the
review asserts a more specific location that GO places under cytoplasm (cytosol,
an organelle, a granule) with a qualifier that entails the row's. It is `MODIFY`
when the row's own evidence resolves where the protein is, and
`KEEP_AS_NON_CORE` otherwise. In a **prokaryote** cytoplasm is the main
localisation contrast (with membrane, periplasm and the outside), so it is
informative and keeps the normal rules. A **virus** has no cytoplasm of its own:
GO restricts cytoplasm and every intracellular term to cellular organisms, so a
viral protein's location is the host-cell term, `GO:0030430` host cell
cytoplasm. `just validate` warns on the eukaryotic cases
(`check_type: cytoplasm_policy`) and the viral ones (`viral_host_terms`), and
`just cytoplasm-audit` and `just viral-host-audit` list every row the policy
would change. Existing eukaryotic rows change only when a review is revisited:
there is [no bulk migration](#no-bulk-migration), because the relabel is not a
deterministic rule. Proposed 2026-11-26; revised 2026-12-07 and 2026-12-22.

## The question

> Is it ever useful to project eg iba iss iea to cytoplasm? Cytoplasm has always
> seemed a useless term to me. For experimental we should at least know cytosol
> unless it's an experiment that is too broad for GO.

## What the term says

GO defines the two terms as:

- `GO:0005737` cytoplasm: "The contents of a cell excluding the plasma membrane
  and nucleus, but including other subcellular structures."
- `GO:0005829` cytosol: "The part of the cytoplasm that does not contain
  organelles but which does contain other particulate matter, such as protein
  complexes."

So in a eukaryote a mitochondrial-matrix or ER-lumen protein is, by definition,
in the cytoplasm. The term is true of almost every protein that is neither
nuclear, secreted nor confined to the plasma membrane. It is also what a naive
predictor outputs for a protein with no signal peptide or transmembrane segment
(the `LOCALIZATION_DEFAULT` error type in prediction reviews).

There is also a translation problem. When an author writes "cytoplasmic" they
usually mean diffuse and non-nuclear, which in practice is cytosol. A curator who
maps the word literally to `GO:0005737` records a weaker claim than the one the
paper made.

**What GO places under cytoplasm.** The `TOO_GENERAL` test uses GO's own is_a and
part_of closure. In the GO snapshot the validator uses, these are under cytoplasm:
cytosol, mitochondrion and its parts, the ER and its lumen, Golgi, lysosome,
cytoplasmic vesicle, cell cortex, perinuclear region of cytoplasm, cytoplasmic
stress granule, P-body and chloroplast. These are **not**: cytoskeleton,
microtubule, centrosome, ribosome, nucleoid, nucleus and cytoplasmic side of
plasma membrane. Microtubules and centrosomes also occur in or at the nucleus, so
a microtubule row does not make a cytoplasm row redundant. The integration test
`tests/test_cytoplasm_policy.py` pins the cases the check relies on.

## Where the rows come from

Most electronic cytoplasm rows restate a UniProt subcellular location of
"Cytoplasm" with no finer sub-location. Counts of IEA `GO:0005737` rows by
reference, across the corpus's cached `*-goa.tsv` files on 2026-11-25:

| Reference | Source | IEA rows |
|---|---|---:|
| `GO_REF:0000044` | UniProtKB subcellular location mapping | 1,615 |
| `GO_REF:0000120` | combined automated annotation (multiple IEA methods) | 1,022 |
| `GO_REF:0000117` | ARBA | 242 |
| `GO_REF:0000107` | Ensembl Compara orthology projection | 166 |
| `GO_REF:0000118` | TreeGrafter | 92 |
| `GO_REF:0000002` | InterPro2GO | 85 |

```bash
awk -F'\t' 'FNR>1 && $5=="GO:0005737" && $9=="IEA" {c[$10]++}
  END {for (r in c) print c[r] "\t" r}' genes/*/*/*-goa.tsv | sort -rn
```

An IBA row on cytoplasm says something only when the family has nuclear members,
so that the PAINT node marks a real split. Otherwise it passes the default down
the tree. An ISS, ISO or Ensembl Compara row copies an ortholog's cytoplasm row.
In every one of these cases the row's evidence stops at cytoplasm by
construction.

## Policy

### Eukaryotes

1. **Never `ACCEPT`, never a core location.** `ACCEPT` marks a term as
   representing the core function, and in a eukaryote cytoplasm never says where a
   core activity happens. This is an exception to "if the general term is as
   precise as the evidence allows, keep it (`ACCEPT` if core)". As with the
   protein-binding policy, the problem is lack of information, not a false claim.
   In `core_functions.locations`, name the compartment where the activity is shown
   to happen, or omit the location. One consequence is deliberate: a protein
   whose only location evidence is a nuclear/cytoplasmic fractionation ends up
   with no core location at all, where it used to record a weak one. The
   cytoplasm rows stay in the review as `KEEP_AS_NON_CORE`, so the claim is not
   lost. It is just not presented as where the function happens. The same goes
   for `functional_isoforms[].isoform_specific_terms`: an isoform-specific
   location usually says that one form is outside an organelle the others are in,
   and cytoplasm, which contains the organelle, cannot say that. MECR's cMECR
   variant lacks the mitochondrial targeting peptide; its term should be the
   compartment the evidence shows (its "uniform distribution in the cytoplasm"
   staining is cytosol by the table below).
2. **`TOO_GENERAL` when the review asserts something GO places under cytoplasm,
   with a qualifier that entails the row's.** Cytoplasm is the cytoplasmic
   counterpart of `GO:0016020` membrane, the example in the 2026-11-14 ruling:
   imprecise on its own ("which part of the cytoplasm?"). This holds whatever the
   row's evidence code. It judges the term, not the evidence. But the term is not
   the whole claim:
   - **Qualifiers.** `is_active_in` and `part_of` entail `located_in`, not the
     other way round, so `located_in` cytosol does not make an `is_active_in`
     cytoplasm row redundant. `colocalizes_with` is the weakest of the four (the
     schema: "Weaker than located_in or part_of"), so every other positive CC
     qualifier entails it and a `colocalizes_with` cytoplasm row *is* covered by a
     `located_in` cytosol row. A core-function location counts as `is_active_in`,
     because the schema defines it as where the gene product functions. These are
     the conventions of `action_consistency`. Because that table is shared, making
     `colocalizes_with` the weakest (2026-12-12) changed `action_consistency` for
     every term, not only cytoplasm. Measured on 2026-12-30 over the 480 reviews
     with a `colocalizes_with` row
     (`uv run python projects/CYTOPLASM/scripts/colocalizes_with_impact.py`), it
     added two warnings and removed none. Both are human/APP: its NOT
     `colocalizes_with` dendrite row now conflicts with its `located_in` dendritic
     spine and dendritic shaft rows, a real tension under the schema's ordering.
   - **Isoforms.** A row on one isoform is not made `TOO_GENERAL` by a row on
     another, but only when the rows carry `isoform:`. A distinction argued only in
     prose is invisible to the check: MECR's cytoplasm row belongs to cMECR and
     says so in its reason, with no `isoform:` field. Record the isoform.
3. **`MODIFY` only on the row's own evidence.** A propagated row (IBA, IEA, ISS,
   ISO, ISA, ISM, IGC, RCA) cannot support a deeper term, because its source is
   itself a cytoplasm annotation, keyword or mapping. Use `TOO_GENERAL` if a
   specific location is asserted elsewhere. Otherwise use `KEEP_AS_NON_CORE`, and
   add a `NEW` row for the specific location only on evidence of its own. For an
   experimental row, read what the assay could resolve (table below).
4. **Otherwise `KEEP_AS_NON_CORE`.** This is the honest action when the evidence
   separates only nucleus from the rest. Consider whether the gene needs a `NEW`
   cytosol or organelle row on independent evidence.
5. **No `NEW` cytoplasm rows, and no `MODIFY` to cytoplasm.** Propose the
   specific location the evidence supports, or nothing. A `MODIFY` whose
   replacement is cytoplasm asserts cytoplasm just as a `NEW` row does. When a
   specific location is wrong, correct it laterally to the term that is right
   (a membrane, the organelle, cytosol), not up to cytoplasm. When it is right but
   peripheral, keep the original term as `KEEP_AS_NON_CORE`. When the row's own
   evidence does not establish the specific location at all, the row is
   `MARK_AS_OVER_ANNOTATED`, and the gene's cytoplasm rows carry the cytoplasm
   claim; use a lateral term only if the evidence supports one. Two reviews
   prompted this:
   - **Human MCL1**, whose cytosol rows were moved to cytoplasm because the protein
     is membrane-associated rather than soluble. The review already asserts the
     mitochondrion and its outer membrane, which is where that argument points.
   - **Human EPM2A**, whose ER-membrane row from PMID:11001928 was moved to
     cytoplasm because the paper shows laforin on polysomes in a microsomal
     fraction and, in the review's words, "membrane attachment is not established
     by the inspected experiments". That is an over-annotated ER-membrane row, not
     a cytoplasm row.
6. **Generality is not a reason to `REMOVE`.** A cytoplasm row on a
   mitochondrial-matrix protein is true by definition and is `TOO_GENERAL`.
   `REMOVE` or `MARK_AS_OVER_ANNOTATED` is for a claim that is wrong, such as a
   default prediction for a protein that is nuclear, secreted or in the plasma
   membrane.

| What the assay resolves | Example | Action on the cytoplasm row |
|---|---|---|
| The soluble cytoplasm | diffuse immunofluorescence or GFP throughout the cytoplasm (which the Human Protein Atlas scores as "Cytosol"); a high-speed supernatant; release by digitonin | `MODIFY` to `GO:0005829` cytosol |
| A named structure | co-localisation with an organelle, granule or cortex marker | `MODIFY` to that structure |
| Nucleus versus the rest | nuclear/cytoplasmic fractionation kits, whose "cytoplasmic fraction" carries membranes and organelles; "cytoplasmic and nuclear" staining at low resolution | `KEEP_AS_NON_CORE` |
| An unidentified structure | punctate or perinuclear staining with no marker | `KEEP_AS_NON_CORE`; do not refine to cytosol |
| A fraction of unknown purity | proteomics of a "cytoplasmic" fraction (HDA) | usually `KEEP_AS_NON_CORE` |

The table says what one row's own evidence supports. Rule 2 still comes first:
if the review asserts a location under cytoplasm, a `KEEP_AS_NON_CORE` row in the
table becomes `TOO_GENERAL`.

**Shuttling proteins.** For a protein that moves between nucleus and cytoplasm,
the information is the partition and its regulation, which a static location
term cannot carry. Do not use `GO:0042994` cytoplasmic sequestering of
transcription factor or `GO:0051220` cytoplasmic sequestering of protein: both are
obsolete, because GO judged that they describe a molecular function, not a
process. A process term such as `GO:0042308` negative regulation of protein import
into nucleus belongs to the protein that does the retaining, not to its cargo
(the participation test in `CLAUDE.md`).

### Prokaryotes

Bacteria and archaea have no organelles, so cytoplasm is close to cytosol, and the
localisation question is cytoplasm versus inner membrane, periplasm, outer
membrane or outside. A cytoplasm row there makes a real claim, including a
propagated one. Apply the normal rules, and treat cytoplasm like a root organelle
term (`projects/ORGANELLES.md`): informative, so never `TOO_GENERAL`. A `MODIFY`
to cytosol is allowed when the row's own evidence supports it, but adds little and
is not required.

### Viruses

Decided 2026-12-22: a viral protein is never annotated to `GO:0005737`
cytoplasm. GO itself says so. Cytoplasm, and its parent `GO:0005622`
intracellular anatomical structure, carry the axiom `RO:0002162` *in taxon*
`NCBITaxon:131567` cellular organisms, so every intracellular term (cytosol,
nucleus, each organelle and what is below them) is restricted to cells. A virus
is not a cellular organism. GO states where a viral protein is with the
host-cell terms under `GO:0018995` host cellular component:

| Cellular term | Host-cell term for a viral protein |
|---|---|
| `GO:0005737` cytoplasm | `GO:0030430` host cell cytoplasm |
| `GO:0005829` cytosol | `GO:0044164` host cell cytosol |
| `GO:0005634` nucleus | `GO:0042025` host cell nucleus |
| `GO:0005739` mitochondrion | `GO:0033650` host cell mitochondrion |

The rule covers every cellular-component term with that restriction, not only
cytoplasm, and it is deterministic: the lineage is the first `OC` line of the
UniProt record, and the restriction is GO's own axiom. It stops where the axiom
stops. `GO:0005886` plasma membrane, `GO:0016020` membrane and `GO:0005576`
extracellular region carry no such restriction in GO, so the check does not
flag them, although host-cell terms exist for them too (`GO:0020002` host cell
plasma membrane, `GO:0033644` host cell membrane, `GO:0043655` host
extracellular region). A GOA row on such a term is
`MODIFY` to the host-cell term (the same localization, stated the way GO states it
for a virus), or `REMOVE` or `MARK_AS_OVER_ANNOTATED` if the localization itself
is not supported. A `NEW` row, a `MODIFY` replacement, a core-function location or
an isoform-specific term uses the host-cell term directly. A phage's host is a
bacterium, and the same terms apply.

In practice GOA already follows this. Across the 305 viral reviews on
2026-12-22, no GOA row put a viral protein on a cells-only term, while 68 rows
used host cell cytoplasm, 60 host cell plasma membrane and 15 host cell nucleus.
The one violation was reviewer-written: 9CAUD/darB proposed a `NEW` cytoplasm
row and named cytoplasm as its core location, and both now read host cell
cytoplasm. `just validate` warns (`viral_host_terms`) so that a review cannot
reintroduce one. Because the check rests on GO's axioms, it verifies them when it
loads: if a GO snapshot stopped restricting cytoplasm, or stopped naming host
cell cytoplasm as its counterpart, validation fails instead of quietly passing
every viral row.

### Out of scope

- **`NOT` rows.** "Not in the cytoplasm" is a negative claim and carries
  information.
- **Entries whose lineage cannot be read** from the UniProt record beside the
  review.

## Worked example: ARATH/NPR1

`genes/ARATH/NPR1` has six cytoplasm rows (IBA, IEA from `GO_REF:0000120`, IDA
from PMID:26269953 and PMID:10662863, EXP from PMID:11148282 and PMID:12837250),
all `ACCEPT`ed, and no cytosol row. The IBA and IEA rows quote PMID:12615947:

> NPR1 modulates cross-talk between salicylate- and jasmonate-dependent defense
> pathways through a novel function in the cytosol.

So the review's own evidence names the cytosol, but the review records only the
weaker term, as core. Under this policy:

1. Add a `NEW` `GO:0005829` cytosol row on PMID:12615947, with that quote. The
   paper describes a function in the cytosol, so the row can be `is_active_in`.
   That matters: the IBA row is `is_active_in`, and the other five are
   `located_in`. A `located_in` cytosol row would not entail the IBA row. The IBA
   and IEA rows cannot be `MODIFY`, because their evidence stops at cytoplasm
   (rule 3).
2. With an `is_active_in` cytosol row in place, the IBA and IEA rows are
   `TOO_GENERAL` (rule 2). Without it they would be `KEEP_AS_NON_CORE` (rule 4).
3. Each IDA and EXP row is `MODIFY` to cytosol only if its own paper shows the
   cytosol. Otherwise it is `TOO_GENERAL` as well.

NPR1 moves between nucleus and cytoplasm, and so do several of the other genes in
the hard residue the audit finds (EMENI/veA, EMENI/velB, CANAL/HOG1).

## Corpus census (2026-12-07)

`just cytoplasm-audit` over 13,345 reviews. Non-`NOT` `GO:0005737` rows by
lineage and action:

| Action | Eukaryota | Bacteria | Archaea | Viruses |
|---|---:|---:|---:|---:|
| `ACCEPT` | 4,627 | 511 | 20 | 0 |
| `KEEP_AS_NON_CORE` | 1,571 | 82 | 1 | 0 |
| `MODIFY` | 886 | 321 | 0 | 0 |
| `TOO_GENERAL` | 799 | 39 | 0 | 0 |
| `MARK_AS_OVER_ANNOTATED` | 199 | 8 | 0 | 0 |
| `UNDECIDED` | 47 | 10 | 0 | 0 |
| `REMOVE` | 28 | 7 | 0 | 0 |
| `NEW` | 18 | 49 | 13 | 1 |

No review with a cytoplasm row has an unreadable lineage: the audit's `unknown`
column is zero throughout. Eukaryotic `TOO_GENERAL` rows rose from 235 on
2026-11-26, as reviews were added or revisited.

What the policy says about these rows, one review at a time:

| Category | Findings | Warned by `just validate` | What the policy says |
|---|---:|:-:|---|
| `EUK_ACCEPT` | 4,627 | yes | `TOO_GENERAL` where entailed: 3,717 (3,162 of them through cytosol or a part of it); rule 3 or 4 for the other 910 |
| `EUK_CORE_LOCATION` | 975 | yes | name the compartment, in 753 reviews |
| `EUK_MODIFY_PROPAGATED` | 596 | no | `TOO_GENERAL` for the 583 entailed; `KEEP_AS_NON_CORE` plus a `NEW` row for 13 |
| `PROK_TOO_GENERAL` | 39 | no | back to `ACCEPT` or `KEEP_AS_NON_CORE` |
| `EUK_TOO_GENERAL_WEAKER` | 26 | yes | `KEEP_AS_NON_CORE`, or `MODIFY` on the row's own evidence (see [no bulk migration](#no-bulk-migration)) |
| `EUK_NEW` | 18 | yes | the specific location, or drop |
| `EUK_MODIFY_TO_CYTOPLASM` | 6 | yes | rule 5: MCL1 ×4 (lateral, to what the review already asserts), EPM2A ×2 |
| `EUK_TOO_GENERAL_UNENTAILED` | 3 | no | `action_consistency` already warns: nothing more specific is asserted |
| `EUK_ISOFORM_TERM` | 1 | yes | MECR's cMECR: the compartment its evidence shows |

The six `MODIFY`-to-cytoplasm rows are not in the first table, because their own
term is cytosol or an ER-membrane term, not cytoplasm. The six bacterial
`MODIFY`s to cytoplasm (from membrane or flagellar terms) are lateral corrections
the prokaryote rules allow.

The warned categories fall in 2,003 review files. Of the 910 `EUK_ACCEPT` rows
that nothing more specific entails, 297 are IBA, 276 IEA, 172 IDA, 50 EXP and 39
HDA. In a 2026-11-26 sample of twelve experimental ones, four were proteins known
to shuttle between nucleus and cytoplasm. Their assays have not been checked row
by row.

## No bulk migration

A relabel is safe as a bulk edit only if it follows strictly from what each
review already asserts and leaves nothing to judgement. Measured on 2026-12-07
over the eukaryotic `ACCEPT` rows and the `MODIFY` rows on propagated evidence
(`uv run python projects/CYTOPLASM/scripts/sweep_determinism.py`):

| Rows | ACCEPT | MODIFY, propagated |
|---|---:|---:|
| Covered by a term under cytoplasm, qualifier ignored | 3,872 | 586 |
| Entailed, qualifier included | 3,717 | 583 |
| Covered only with a weaker qualifier | 155 | 3 |
| Entailed only through a core-function location | 224 | 66 |
| Entailed only through an organelle or structure, not cytosol | 555 | 152 |
| "Isoform" mentioned in prose, no `isoform:` field (an upper bound) | 68 | 21 |
| Narrowest strict subset | 2,558 | |

Each row of the table is a place where a mechanical relabel would go wrong or
rest on something other than the row's own claim:

- **Qualifiers.** "Located in cytosol" does not make "active in cytoplasm"
  redundant. The policy's first release ignored qualifiers and told authors to
  use `TOO_GENERAL` anyway. By 2026-12-07, 26 `is_active_in` or `part_of`
  rows had been relabelled `TOO_GENERAL` beside a `located_in` location, in 24
  files, 23 of them edited after the policy merged. The
  `EUK_TOO_GENERAL_WEAKER` warning now flags them for their next revisit.
- **Core-function locations** entail by definition (`is_active_in`), but they
  are the review's own summary. A relabel resting only on one inherits any error
  in it.
- **Organelle-only coverage** is logically sound, since the mitochondrion is part
  of the cytoplasm. But these are the rows where a curator's "cytoplasm" most
  likely meant a second, cytosolic pool, and a relabel drops that hint without
  adding the cytosol row that would record it.
- **Isoforms argued in prose** are invisible to any rule. The count is an upper
  bound: it is every row whose summary or reason contains the word "isoform",
  and not every such mention argues a distinction.
- **Prose.** Even the narrowest strict subset (`ACCEPT` rows with a `located_in`
  qualifier and no isoform in field or prose, entailed by an annotation row on
  cytosol or a part of it) changes only the action. The summary and reason are the
  reviewer's own words, often arguing for the old action, and no rule rewrites
  them.

So existing rows change only when someone revisits the review, with the warning
as the prompt. That is how the 2026-11-14 ruling is handled too.

## Enforcement

`src/ai_gene_review/validation/cytoplasm_policy.py`:

- **`just validate`** warns (`cytoplasm_policy`) on eukaryotic `ACCEPT` and `NEW`
  cytoplasm rows, on a `MODIFY` whose replacement is cytoplasm, on cytoplasm in
  `core_functions.locations` or `isoform_specific_terms`, and on a `TOO_GENERAL`
  cytoplasm row covered only with a weaker qualifier. The lineage is the first
  `OC` line of the UniProt record beside the review. With the ontology loaded,
  the warning names any asserted location that makes the row `TOO_GENERAL`, or
  that is asserted only with a weaker qualifier. Entailment follows
  `action_consistency`: qualifiers must entail, and rows on different isoforms do
  not entail each other.
- **`just cytoplasm-audit`** writes every finding to
  `reports/cytoplasm-policy.tsv` (git-ignored), with the row's qualifier, the
  entailing terms and the weaker-qualifier terms, and prints the tallies above.

Severity is WARNING, as for the protein-binding policy. The policy applies to new
and revisited reviews. Reviews merged before it are not retroactively defective.

## Open questions

- **Warn on `EUK_MODIFY_PROPAGATED`?** It follows from the 2026-11-14 ruling, but it
  is audit-only for now.
- **Qualifiers in `action_consistency`.** Its check for a `TOO_GENERAL` row with
  nothing more specific asserted compares terms only, for every term, not just
  cytoplasm. Should it require a qualifier that entails, as this check does?
- **Upstream.** Should UniProt's plain "Cytoplasm" sub-location be raised where its
  own evidence names the cytosol, as in the NPR1 example?
- **Viral terms GO does not restrict.** Plasma membrane, membrane and
  extracellular region carry no taxon restriction, so `viral_host_terms` does not
  flag a viral protein on them, though host-cell terms exist. Should a review
  prefer those too? That would be a convention of ours, not GO's axiom.
- **Other near-root terms.** The same reasoning may apply to `GO:0005622`
  intracellular anatomical structure and, in part, to cell periphery
  (`projects/CELL_PERIPHERY_DEFINITIONS.md`).
