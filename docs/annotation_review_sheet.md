# Annotation review sheets

GO asks contributing groups to re-examine annotations through **annotation
review tickets** on the go-annotation tracker (label `annotation review`,
titles like "Review annotations to GO:0006287 ..."). A ticket usually links a
Google Sheet copied from the template *"Review Annotations template Ticket -
Review annotations to GOID"*: one row per existing annotation, a suggested
action from the requester, and two columns for the group's answer.

`export-annotation-review-sheet` turns the actions in our gene reviews into
rows of that sheet, so a batch of proposals can be pasted into a copy of the
template and sent to the groups that made the annotations. It never writes to
Google Sheets: it writes TSV and CSV files to paste or import.

```bash
# Every REMOVE / MODIFY / MARK_AS_OVER_ANNOTATED row for a project's genes,
# with one extra file per assigned_by group
just export-annotation-review-sheet --project projects/FOO.md \
    -o reports/FOO-annotation-review --split-by-group

# Two genes, experimental rows only, also listing NEW proposals
just export-annotation-review-sheet human/CCM2 genes/human/AANAT \
    --exclude-evidence IEA --exclude-evidence IBA \
    --action REMOVE --action MODIFY --action MARK_AS_OVER_ANNOTATED --action NEW

# Annotations to a term and its descendants, for one group
just export-annotation-review-sheet human --term GO:0006287 --descendants --assigned-by MGI
```

## Selecting reviews and rows

| Option | Effect |
|---|---|
| positional paths | Review YAMLs, gene folders, organism folders or globs; `human/CCM2` is read relative to `genes/` |
| `--project projects/FOO.md` | The page's frontmatter `genes`, looked up under every listed `species` (any organism when none is listed); an entry in the `CODE/symbol` form, such as `worm/dpy-31`, is looked up under that species only; genes without a review yet are reported and skipped |
| `--list-file FILE` | One path, glob or `organism/GENE` per line; `#` starts a comment |
| `--action` (repeatable) | Review actions to include. Default: `REMOVE`, `MODIFY`, `MARK_AS_OVER_ANNOTATED` (the ones that ask a group to change GOA). Add `TOO_GENERAL`, `UNDECIDED`, `KEEP_AS_NON_CORE`, `ACCEPT` or `NEW` as needed |
| `--assigned-by` (repeatable) | Only rows whose GOA `ASSIGNED BY` is one of these groups (case-insensitive). Rows with no matching GOA row, and NEW rows, are dropped because they have no group |
| `--term` (repeatable), `--descendants` | Only annotations to these GO terms; with `--descendants`, also their is_a/part_of descendants (oaklib `sqlite:obo:go`) |
| `--exclude-term` (repeatable) | Drop annotations to these exact terms |
| `--include-protein-binding` | Keep bare `GO:0005515` protein binding rows. They are left out by default: their REMOVEs follow the blanket protein-binding policy rather than gene-specific reasoning, and they are about two thirds of the human rows. A `--term` filter replaces this default: protein binding rows are kept when the term (or, with `--descendants`, one of its ancestors) is named |
| `--evidence`, `--exclude-evidence` (repeatable) | Keep or drop GO evidence codes |
| `--taxon` (repeatable) | Only reviews whose `taxon.id` is one of these `NCBITaxon:` ids |
| `--format` | `tsv`, `csv` (default both) |
| `--split-by-group` | Also write `PREFIX-<assigned_by>.tsv/.csv`, since tickets go to groups |

Outputs are UTF-8 with LF line endings: `PREFIX.tsv`/`PREFIX.csv` (existing annotations) and, when NEW rows
were requested and found, `PREFIX-new.tsv`/`PREFIX-new.csv`. NEW proposals are
not existing GOA rows, so the group has nothing to fix; they are kept apart
with `Add.` as the suggested action, for the requester to raise separately.

## Columns

The first 17 columns are the template's, in its order, with the value
conventions used in filled-in ticket sheets:

| Column | Value | Source |
|---|---|---|
| Suggested action (by annotation review requester) | `Remove.`, `Replace by GO:nnnnnnn label.`, `Possible over-annotation; please consider whether a narrower term is right, or removal.`, `Please check.`, `OK.`, ... followed by the review `summary` | review action |
| COMMENT (FIXED /OK) - by Contributor | empty, for the group | |
| Git handle of respondent | empty, for the group | |
| assigned_by | e.g. `UniProt`, `MGI` | GOA TSV |
| bioentity | CURIE, e.g. `UniProtKB:Q9BSQ5` | GOA TSV, else review `id` |
| bioentity_label | gene symbol | review |
| reference | `PMID:` / `GO_REF:` | review `original_reference_id` |
| qualifier | `enables`, `involved_in`, `NOT\|enables`, ... | GOA TSV, else review |
| annotation_class, annotation_class_label | GO id and label | review `term` |
| evidence_type | GO evidence code (`IDA`, `IBA`, ...) | review |
| evidence_with | WITH/FROM, pipe-separated | GOA TSV, else review `supporting_entities` |
| bioentity_isoform | isoform CURIE, or the bioentity when the row is not isoform-specific (as GO's exports do) | GOA TSV / review `isoform` |
| panther_family | `PANTHER:PTHRnnnnn` (family level) | `GENE-uniprot.txt` `DR PANTHER` |
| date | `YYYYMMDD` | GOA TSV |
| annotation_extension_class | GAF column-16 style, e.g. `occurs_in(CL:0000540)` | review `extensions` |
| taxon | `NCBITaxon:9606` | review `taxon.id` |

Extra columns follow, for the reviewer's rationale; delete them before sharing
if the ticket should carry only the template:

`aigr_action`, `aigr_proposed_replacement_terms`, `aigr_proposed_replacement_labels`,
`aigr_summary`, `aigr_reason`, `aigr_supporting_references` (`supported_by` and
`additional_reference_ids`), `aigr_source_defects` (`TYPE->CHANGE (CONFIDENCE)`),
`aigr_goa_match`, `aigr_review_file`, `aigr_review_url`.

## Example

`projects/CARGO_RECEPTOR_LIGAND_ACTIVITY_OBSOLETION/CARGO_RECEPTOR_LIGAND_ACTIVITY_OBSOLETION-annotation-review.tsv`
(and `.csv`) is the output for that project's genes, made with

```bash
just export-annotation-review-sheet \
    --project projects/CARGO_RECEPTOR_LIGAND_ACTIVITY_OBSOLETION.md \
    -o projects/CARGO_RECEPTOR_LIGAND_ACTIVITY_OBSOLETION/CARGO_RECEPTOR_LIGAND_ACTIVITY_OBSOLETION-annotation-review
```

It is a snapshot: re-run the command when those reviews change.

## Joining to GOA

Review YAML does not record `assigned_by` or the annotation date, so each
review entry is joined to the gene's local `GENE-goa.tsv` (no network lookup)
on term, evidence code, reference, negation, isoform and qualifier. The review
stub merges GOA rows that differ only in WITH/FROM, so **one review entry can
give several sheet rows**, one per GOA row (and therefore per group): an
annotation review asks each group about its own row. When the entry lists
`supporting_entities`, rows whose WITH/FROM falls within that list are preferred.

When no GOA row matches (the GOA file was refreshed after the review, or the
row was retired), the row is still written with `assigned_by` and `date` empty
and `aigr_goa_match` set to `no matching row in GENE-goa.tsv`. Re-run
`just fetch-gene` for the gene to refresh its GOA file before sending a sheet.

Annotation extensions are not in the GOA TSV, so `annotation_extension_class`
comes only from the review's `extensions`.

## Sending a ticket

1. Copy the template sheet and import `PREFIX.csv` (File > Import > Replace
   current sheet), or paste the TSV.
2. Check each row; the suggested actions are AI proposals, and the ticket's
   respondents will act on them.
3. When writing the ticket, do not paste review prose that names upstream
   issues or people; see the upstream-tracker rules in `CLAUDE.md`.
