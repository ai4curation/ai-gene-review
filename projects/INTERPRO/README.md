---
title: "InterPro mapping review — supporting material"
---

# InterPro mapping review — supporting material

Supporting material for the [InterPro Mapping Review project](../INTERPRO.md).

## Contents

- `extract_suspect_interpro_mappings.py` — reproducible extractor. Walks every
  `genes/*/*/*-ai-review.yaml`, finds the annotations sourced from InterPro2GO
  (`original_reference_id: GO_REF:0000002`), recovers the source InterPro entry id(s)
  from the matching `*-goa.tsv` (the `WITH/FROM` column), joins in the reviewer's
  action, and writes the two TSVs below.
- `suspect_interpro_mappings.tsv` — one row per reviewed InterPro2GO annotation
  (gene, InterPro id(s), GO term, action, suspect flag, proposed replacement, reason).
- `interpro_family_priorities.tsv` — one row per InterPro entry, aggregating how often
  it produced an accepted vs a suspect mapping across all reviewed genes. This is the
  ranked worklist for family-level deep research (entries that repeatedly produce
  suspect mappings first).
## Proposed interpro2go edits (SSSOM)

- `interpro2go.sssom.yaml` — canonical SSSOM mapping set: the per-(entry, GO term) verdicts
  expressed as proposed edits to InterPro2GO (one row per reviewed `(InterPro entry, GO term)`;
  `exactMatch` = sound, `broadMatch` = over-broad/demote, `exactMatch` + `predicate_modifier: Not`
  = remove, whether because the term is wrong for the entry or because it is a true ancestor of a
  more specific term the same entry already maps; the row's comment says which). Source of truth.
- `interpro2go.terms.yaml` — **generated** nested term-tuple form (do not edit by hand) for GO
  label validation.
- `sssom_to_terms.py` — regenerates the `.terms.yaml` from the `.sssom.yaml`.

```bash
just validate-interpro-mappings   # SSSOM structure + GO term/label validation
```

## Before proposing a removal

A removal row (`exactMatch` + `predicate_modifier: Not`) drops the term from every protein the
entry matches, including the members for which it is correct. Before adding one, run two checks
and record the result in the row's `comment` as a clause starting "Rule cover (...)". Convention
is to put it last, but the test is containment, not position.

This is the procedure for rows added from here on. It is not yet true of the whole set: as of
2026-11-27, 17 of the 25 removal rows carry the note and **8 do not**, across six entries —
`IPR017682` (`GO:0050660`, `GO:0051536`), `IPR017681` (`GO:0016151`, `GO:0050660`),
`IPR017679` (`GO:0016151`), `IPR005778` (`GO:0050897`), `IPR002844` and `IPR036080` (both
`GO:0008901`). Those eight are owed a backfill; until it is done, read the row rather than
assuming the note is there. This list is hand-maintained and is a list of *owed* work, so its
failure mode is naming a row that has since been backfilled. Re-derive it rather than trusting
it: a removal row has the note when its **parsed** `comment` value contains a `Rule cover (`
clause. Parse the YAML — do not grep the file. The comments are block scalars, so the phrase
wraps mid-clause on at least two rows (`IPR018194` and `IPR021006`), and a line-based search for
the literal string silently drops them. That undercount reads as a stale page rather than as a
broken check, which is the failure this file exists to prevent.

1. **Sole-source check.** List the reviewed annotations of the term whose only InterPro source is
   this entry. Those genes lose the annotation outright. Read their review actions: if reviewers
   accepted the term on most of them, the removal costs correct annotations and the note must say so.

   ```bash
   # genes whose only InterPro source for GO:0005524 is IPR000719
   awk -F'\t' '$4=="GO:0005524" && $3=="IPR000719" {print $1"/"$2, $6}' \
     projects/INTERPRO/suspect_interpro_mappings.tsv
   ```

2. **Rule-cover check.** Find what else still supplies the term to the members that should keep it:
   - **Another InterPro entry.** Grep the current interpro2go file for the term. Site-level and
     catalytic entries, such as the kinase ATP-binding site IPR017441, often already carry it.
   - **A UniRule.** Search the UniProt UniRule API for the term and for the family name. HAMAP,
     PIRSR, PIRNR and RU rules can require a site, exclude a domain with a negative condition, or
     limit the taxon. That is how the Cu/Zn SOD rule UR000000113 excludes the copper chaperone CCS.
     Check the EC-to-GO mapping too, because many rules assign an EC number rather than a GO term.

   ```bash
   curl -sS https://current.geneontology.org/ontology/external2go/interpro2go | grep 'GO:0005524'
   curl -sS 'https://rest.uniprot.org/unirule/search?query=GO:0005524&size=50&format=json'
   curl -sS https://current.geneontology.org/ontology/external2go/ec2go | grep '^EC:1.15.1.1 '
   ```

   The local cache in `rules/unirule/` is incomplete: it holds no PIRSR rules and lacks
   UR000000113, so query the live API.

Then choose the request that fits:

- **Wrong for every member:** remove; add the correct term to the entry if one exists.
- **Right for a subset that another entry or a rule already covers:** remove, and cite the covering
  source in the note.
- **Right for a subset that nothing covers:** remove only together with a request for the covering
  rule or mapping. Otherwise propose narrowing (`broadMatch`) rather than removal.

## Family deep research (generated process)

Family deep research is generated, not hand-written. It is wired the same way as gene
deep research:

- `templates/interpro_family_research.md` — the deep-research prompt template.
- `scripts/deep_research_interpro_family.py` — wrapper that loads the cached InterPro
  metadata as context and runs `deep-research-client`.
- `just deep-research-interpro-family <IPR> [provider]` — the recipe (in
  `project.justfile`); provider defaults to `falcon` (Edison). Output:
  `interpro/<db>/<ID>/<ID>-deep-research-<provider>.md`.

```bash
just deep-research-interpro-family IPR000719          # falcon (Edison) by default
```

## Regenerate

```bash
uv run python projects/INTERPRO/extract_suspect_interpro_mappings.py
```

An annotation is counted "suspect" when its review `action` is anything other than
`ACCEPT` (MODIFY, REMOVE, MARK_AS_OVER_ANNOTATED, KEEP_AS_NON_CORE, TOO_GENERAL,
UNDECIDED). `NEW` and `PENDING` are not verdicts on a mapping -- a `NEW` row carrying
`GO_REF:0000002` is a corpus defect, and `PENDING` is an unreviewed stub -- so they are
excluded from the corpus rather than counted as reviewed-and-endorsed; the script reports
how many it dropped.

The flag is derived from `ACCEPT` rather than from a list of suspect actions, because the
list form silently went stale: `TOO_GENERAL` was added to the schema after it was written
and so was recorded as an endorsement, which sank 187 entries to `n_suspect 0` in the
ranking this worklist exists to produce.

Run the script from a **full checkout**. The `cached` column tests for
`interpro/interpro/<IPR>/`, so a sparse worktree missing that path silently reports `no`
for every entry and the column stops telling you which deep research already exists.

Per-entry counts are **upper bounds, not attributions**. A third of the GOA rows carry a
multi-signature `WITH/FROM`, and the extractor credits the verdict to every InterPro id in
the list, because the row does not say which signature produced the term. So an entry's
`n_reviewed` counts the rows it *may* have produced, and a single-signature row is much
stronger evidence about an entry than a multi-signature one.

The TSVs are regenerated from the current state of the reviews, so re-run after new
reviews land.
