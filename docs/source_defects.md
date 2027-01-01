# Source defects: recording errors that live upstream

A review sometimes finds that the error is in the **source record**, not in
this repository's understanding. Examples:

- an annotation or GO-CAM activity attached to the wrong gene ("that gene,
  not this gene"), often through a shared symbol or a legacy alias;
- an annotation keyed to a reference that does not support it;
- an experimental evidence code on a review or meeting report, or a missing `NOT`;
- an isoform established in the literature that the reviewed UniProt entry does
  not list.

The review `action` says what this repository does with the claim (for
example `REMOVE` or `UNDECIDED`). `source_defects` says what the **source**
should fix, in a form from which a report to that resource can be generated.

## Where it goes

- Gene reviews: `existing_annotations[].review.source_defects`. The defective
  record is usually the GOA/MOD row described by the enclosing annotation, so
  `record` is usually left unset. When the defect is in a *different* record,
  set `record` to it: usually a propagated row's donor (see "Propagated rows"
  below), sometimes another record the row leans on, such as an InterPro entry
  (`InterPro:IPR025703`), a UniProt comment (`UniProtKB:P50870`) or a GO-CAM
  activity (`gomodel:.../...`).
- GO-CAM reviews: `activity_reviews[].source_defects`. Set `record` to the
  activity id.
- Functional isoforms: `functional_isoforms[].source_defects`, for a defect in
  the source's record of that isoform. Set `record` to the UniProt accession.
- Rule reviews: top-level `source_defects` in `rules/**/<ID>-review.yaml`, for a
  defect in an annotation record the review cites as a receipt (a curated GOA
  row whose reference looks mis-keyed). Set `record` to the row: subject, term,
  evidence code and reference. A defect of the rule itself is the review's
  verdict, not a source defect.
- Cited source text: `references[].reference_review.source_defects`, for an
  error in a source's own curated text: a MOD gene description (cited as its
  `-deep-research-<mod>.md` file) or a UniProt FUNCTION or other comment (cited
  as the `-uniprot.txt` file). Set `record` to the source record (`WB:WBGene...`,
  `UniProtKB:...`) and `slot` to the field (`MOD_provided_gene_description`,
  `CC:FUNCTION`). Use `WRONG_STATEMENT` for a claim the literature contradicts,
  `OUTDATED_STATEMENT` for one that has been superseded ("novel protein", "no
  obvious function in RNAi assays"), and `MISSING_STATEMENT` for content the
  source has lost or omits. For the first two, `asserted_value` is the
  offending sentence copied verbatim from the cited file, run-together words
  included, and `requested_change` is `CHECK`, with the explanation saying what
  the text should say. Validation warns when the value is not found in the file
  (`statement_defect_not_in_source`). For `MISSING_STATEMENT`, as for
  `MISSING_ISOFORM`, nothing wrong is asserted: `asserted_value` repeats
  `record` and `requested_change` is `ADD`. An error in an Alliance *automated* description
  usually comes from the GO annotations it is generated from. Record it on
  those annotation rows, not on the text, unless the text itself is the fault
  (for example, function sentences lost between releases, which is
  `resource: ALLIANCE`).

## Fields

| Field | Required | Meaning |
|---|---|---|
| `defect_type` | yes | `WRONG_GENE_PRODUCT`, `WRONG_REFERENCE`, `WRONG_TERM`, `WRONG_EVIDENCE_CODE`, `MISSING_NEGATION`, `WRONG_WITH_FROM`, `WRONG_QUALIFIER`, `WRONG_CAUSAL_RELATION`, `WRONG_STATEMENT`, `OUTDATED_STATEMENT`, `MISSING_STATEMENT`, `MISSING_ISOFORM`, `DUPLICATE_ASSERTION`, `OTHER` |
| `resource` | yes | Who must fix it. For a GOA row this is the `assigned_by` group (`TAIR`, `MGI`, ...), not GOA. A GO-CAM model is `GO_CAM`. Pipelines and non-MOD resources have their own values too - see [Choosing a resource](#choosing-a-resource). |
| `record` | no | Id of the defective record when it is not the enclosing annotation. When it is set, `requested_change` describes what should happen to **that** record, not to the enclosing row. |
| `slot` | no | The field holding `asserted_value`, in the source's own terms: `enabled_by` or `has_input` for a GO-CAM activity; `DB_Object_ID`, `DB:Reference`, `With/From`, `Evidence_Code` or `Qualifier` for a GAF row. |
| `requested_change` | no | `REPOINT` (replace with `corrected_value`), `DELETE_VALUE` (drop the value, keep the record), `DELETE_ROW`, `ADD` (add `corrected_value`, which the record lacks), or `CHECK` (the right change depends on information we could not see; the explanation gives the alternatives, and `corrected_value` may name a candidate direction — see below). |
| `asserted_value` | yes | What the source says now, as a CURIE (`AGI_LocusCode:AT2G45160`, `PMID:32213638`). For `requested_change: ADD` nothing wrong is asserted, so this names the record that lacks the value (the same CURIE as `record`, e.g. `UniProtKB:Q96PV0` for a missing isoform); group `ADD` rows separately when analysing asserted values. |
| `corrected_value` / `corrected_label` | no | What it should say, when known. Leave unset when the value is wrong but the right one is unknown. |
| `cause` | no | `SYMBOL_COLLISION`, `LEGACY_ALIAS`, `IDENTIFIER_TRANSPOSITION`, `SEQUENCE_MISMAPPING`, `CONTAMINANT`, `OVER_PROPAGATION`, `SCOPE_OVER_REACH`, `LABEL_WITHOUT_DEFINITION`, `SPECULATION_AS_ASSERTION`, `PRACTICE_CHANGE`, `ORTHOLOG_TRANSFER_AS_EXPERIMENTAL`, `CONTEXT_NOT_ASSAYED`, `BACKGROUND_CLAIM_CURATED`, `OVERINTERPRETED_RESULT`, `OTHER`, `UNKNOWN`. The first five are gene-identity confusions; the next seven are pipeline, process and evidence mechanisms; the next two are misreadings of a sound paper - see [Choosing a cause](#choosing-a-cause). |
| `confidence` | yes | `CONFIRMED` (file as a correction), `PROBABLE` (file as a query), `SUSPECTED` |
| `explanation` | yes | Self-contained text a curator at the resource can act on. |
| `supported_by` | no | Verbatim quotes, checked like any other `supporting_text`. |
| `report_status` / `report_url` | no | `NOT_REPORTED` (default), `REPORTED`, `ACKNOWLEDGED`, `FIXED`, `DECLINED`, plus a link once filed. |

## Example: "that gene, not this gene"

```yaml
source_defects:
- defect_type: WRONG_GENE_PRODUCT
  resource: GO_CAM
  record: gomodel:67e5e74400000148/67e5e74400000172
  slot: enabled_by
  requested_change: REPOINT
  asserted_value: AGI_LocusCode:AT2G45160      # SCL27, alias HAM1 (HAIRY MERISTEM 1)
  corrected_value: AGI_LocusCode:AT5G64610     # HAM1, MYST acetyltransferase
  corrected_label: HAM1, MYST histone acetyltransferase 1 (UniProtKB:Q9FLF7)
  cause: SYMBOL_COLLISION
  confidence: CONFIRMED
  explanation: >-
    The H4K5 acetyltransferase activity is enabled_by SCL27, a GRAS protein
    that shares the HAM1 alias; the cited papers study MYST HAM1 (AT5G64610).
```

## Example: an isoform missing from UniProt

The literature describes four SynGAP C-terminal isoforms, and only alpha1 carries
the PDZ ligand that binds PSD-95. None of the four isoforms in the reviewed
entry Q96PV0 has that C-terminus, although RefSeq and two unreviewed UniProtKB
entries do. The functional isoform maps to those sequences (`REFSEQ_PROTEIN`,
`UNIPROTKB_UNREVIEWED`), and its defect asks UniProt to add the isoform:

```yaml
functional_isoforms:
- id: SYNGAP1_ALPHA1
  maps_to:
  - type: REFSEQ_PROTEIN
    ids: [NP_001123538.1]
  source_defects:
  - defect_type: MISSING_ISOFORM
    resource: UNIPROT
    record: UniProtKB:Q96PV0
    requested_change: ADD
    asserted_value: UniProtKB:Q96PV0
    corrected_value: RefSeq:NP_001123538.1
    confidence: CONFIRMED
    explanation: >-
      None of the entry's four isoforms ends in the alpha1 C-terminus (-QTRV).
```

A functional isoform with no `UNIPROT_ISOFORM` mapping is one that the reviewed
entry does not contain. When a paper only *numbers* residues on a non-displayed
isoform, nothing in UniProt is wrong: record that with `residue_mappings` on
the finding instead (see `CLAUDE.md`, Isoform and Negation Tracking).

## Propagated rows: file against the record that holds the defect

A row under review is often a transfer — ISO, IEA from Ensembl Compara, ISS, IBA —
and the error is then in the record it was transferred *from*, not in the row in
front of you. Fixing the donor removes every row transferred from it, so that is
where the report should go:

- Set `resource` to the group that **holds the defective record** and `record` to
  that record (the donor gene, e.g. `MGI:MGI:87983` or `RGD:2248`), not to the group
  that ran the transfer. `requested_change` then describes what should happen to the
  donor's row; the enclosing row follows from it, and the explanation should say so.
- When the donor is sound and only the transfer is wrong, the defect belongs to the
  transferring group, with `record` unset.
- When the transfer has no current donor — the donor annotation is already gone —
  it is an orphan: file `DELETE_ROW` against the transferring group, again with
  `record` unset, since the enclosing row identifies itself.

Human `ALPL` and rat `Alpl` both file `GO:0140928` against `MGI:MGI:87983` this way.
About a third of the gene-review defects in the corpus set `record` (1949 of 5901 at
the time of writing), so this is the established minority case rather than an
exception.

**Open:** when the propagating group and the group that would fix it differ — a
TreeGrafter row (`GO_REF:0000118`) whose remedy is a PAINT edit at a PAINT node —
"the holder of the defective record" picks out two different groups. Name both nodes
in the `explanation` so the reader lands in the right place whichever report carries
it, and prefer `CHECK`, which commits to no specific edit. This is not settled.

## `CHECK` may name a candidate correction

`CHECK` means the right change depends on something the reviewer could not see, but it
may still carry `corrected_value`: read as "if the check confirms the problem, this is
the direction". 920 of the 3233 `CHECK` defects in gene reviews do this. Use it when
you have a specific replacement in mind and `REPOINT` would overstate your confidence.

**State the candidate in `explanation` as well.** `_describe_change` in
`export_source_defects.py` renders a `CHECK` row as "check <asserted> (alternatives in
the explanation)" and does not interpolate `corrected_value`, so a candidate recorded
only in that field reaches the TSV but never the Markdown report sent to the resource.
Until the exporter is taught to append it, the `explanation` is the only place the
reader will see it.

## Generating reports

```bash
just export-source-defects
```

This writes `reports/source-defects.tsv`, with one row per defect, and
`reports/source-defects/<RESOURCE>.md`, with one report per resource listing
the defects that are not yet `FIXED` or `DECLINED`. These outputs are
generated and git-ignored: do not commit them. Each one aggregates every
review in the repository, so a committed copy would conflict between any two
PRs that touch a defect. The `source_defects` blocks in the reviews are the
record. Generate the reports when you need them. Filing a report is a
manual step. When it is done, set `report_status: REPORTED` and
`report_url`, and set `FIXED` once a re-fetch shows the correction.

## Choosing a resource

`resource` names who must fix the defect, which for a GOA row is normally the
`assigned_by` group.

**Not every defect is in a GOA row.** Two values name resources that assign no
GOA rows at all, and both were added because defects against them had nowhere
to go:

- **`AFFINAGE`** is an Affinage gene record - the LLM synthesis served at
  `affinage.wi.mit.edu` and cached here as `GENE-deep-research-affinage.md`.
  `CLAUDE.md` directs you to record errors in a provider's text as source
  defects, and these are those: a wrong grounding, an omitted complex, a
  malformed citation. Put the record's URL in `record:` and the field within it
  in `slot:` (`molecular_activity`, `localization`, `citations`), which is
  better evidence of the responsible resource than any prose.
- **`PROSITE`** is a pattern or its ProRule placing a name, EC number or
  feature on every match of a motif too broad to support it (`PS00161` /
  `PRU10119` assigning "Isocitrate lyase" and EC 4.1.3.1 to a superfamily
  catalytic cysteine). The fix is the rule's scope - not `UNIPROT`, which only
  applies the rule, and not `INTERPRO`, whose InterPro2GO mappings are a
  different mechanism.

**A shared institution is not a shared curation group.** `ARUK_UCL`,
`HGNC_UCL` and `PARKINSONSUK_UCL` are three values, because a report has to
reach the team that made the row. `ARUK_UCL` covers ARUK-UCL and BHF-UCL
together, as its description says.

Three further groups of values are easy to confuse:

- **Pipelines, not annotations.** A term that is wrong on an InterPro signature
  or a PANTHER node is wrong for every protein that inherits it, so the fix is
  upstream of any gene. Use `INTERPRO` for the InterPro2GO mappings behind
  `GO_REF:0000002` and for signature descriptions, and `PANTHER` for a family or
  ancestral-node GO association propagated by TreeGrafter (`GO_REF:0000118`).
  An `INTERPRO` defect's `record:` is the signature, written `InterPro:IPR006108`
  and joined with `|` for several, as GOA writes WITH/FROM:
  `InterPro:IPR006108|InterPro:IPR006176`. Without `record:` the report falls
  back to the GAF-row tuple, heading an InterPro defect with a row InterPro
  never wrote.

  **Which signatures belong in it:** of the ones the faulted term's GOA row cites
  in WITH/FROM, exactly those that carry that GO term in the committed
  `rules/arba/_interpro2go.txt`. That set is the defective record, and asking the
  mapping file is better than reading the explanation, because it guards both
  directions at once:

  - It *drops* a signature the explanation names only to ask for its exclusion
    from the mapping (IPR026578 for the L-carnitine dehydrogenases, IPR006277 for
    the sarcosine oxidase alpha subunits). Those are not mapped to the faulted
    term, so they fall out on their own.
  - It *adds* the sibling signatures that carry the same mapping and that the
    prose happened not to mention. This is the direction that is easy to miss:
    `ECOLI/garK` asks for GO:0008887 to be repointed, and IPR018193 and IPR036129
    carry that mapping too, so repointing the one signature the explanation named
    would have left the row standing.

  **When that set comes out empty**, no cited signature carries the faulted term,
  so the row is not that mapping's output: it is GOC-derived or the term was
  refined downstream. Record the signature the explanation names - the one whose
  mapping produced the *upstream* row - and say in `explanation` which row that
  is. `RHOCA/fruA` and `AZOBR/fruA1` are the worked case: their GO:1902600 rows
  come from GO_REF:0000108, and IPR006327 is cited by the GO:0005351 row the
  inference rests on. Never leave `record:` empty on that account, which is the
  problem this rule exists to prevent.

  Two limits on the check. The mapping file is a **committed snapshot**
  (`!version date` at its head), so a signature added upstream since will not
  appear in it. And the mapped set tells you which signatures are *candidates*,
  not that all of them are faulted: where a cited signature covers a shared
  structural domain rather than the activity, requesting a change to its mapping
  over-reaches. Use the set to find the candidates and judge each one - six
  records in the corpus name fewer signatures than their row maps, and
  `9EURY/mcrA`, whose seven include sub-domain entries such as IPR009024
  (ferredoxin-like fold), is exactly the case where widening mechanically would
  be wrong.

  Where the narrow ask is deliberate - `rat/Kcnj16` disputes `enables` only for
  the Kir5 signature, not for the generic Kir one that shares the mapping - say so
  in `explanation`, since the record otherwise looks like the same omission.
- **`INTERPRO` is not `GOA_EBI`.** Ask what the fix changes. The *content* of a
  mapping - its GO term, its qualifier, the signatures it covers - or the
  signature's own description is `INTERPRO`, and stays `INTERPRO` however the
  row reached the gene: a defect that says "check the IPRnnnnnn mapping" is an
  InterPro defect even when the row carrying it is IEA from GOA, and it should
  name the mapping in `record:`. `GOA_EBI` is GOA's own curation: the row, not
  the mapping. `worm/dpm-1` is the clean case, and its structured fields say so
  more plainly than its prose - `defect_type: WRONG_GENE_PRODUCT`,
  `slot: DB_Object_ID`, `requested_change: REPOINT`, `UniProtKB:U4PF58` ->
  `UniProtKB:Q9TYJ7`. The mapping is not wrong; GOA applied it to a 51-residue
  fragment, and only GOA can repoint the row. (Its explanation also suggests a
  minimum-coverage requirement before InterPro2GO transfer, which is a change
  to the pipeline - also GOA's, and also not the mapping's content.) This split
  is easy to reopen. It was closed corpus-wide in #6027, and reopened twice
  while that PR waited to merge, in reviews that had carried no defects at all.
  The worked examples this paragraph used to carry - the IPR016270 PGS1 mapping
  in `ECOLI/pssA` and `PSEPK/pssA`, and IPR006327 across `XANCP/fruA`,
  `RHOCA/fruA` and `AZOBR/fruA1` - were pinned to commit `485113c854`, where
  they were filed `GOA_EBI` and named no mapping in `record:`. All of them are
  now filed `INTERPRO` and carry one, so the examples are gone rather than
  rewritten: a passage that describes the corpus goes stale the moment the
  corpus moves, and these had. The rule they illustrated stands on its own:
  check the filing whenever a defect's fix is a mapping, whatever the row's
  `assigned_by` says.
- **`PANTHER` is not `GO_CENTRAL`.** `GO_CENTRAL` is PAINT's own IBD/IBA
  curation. A term can sit on a PANTHER node without PAINT ever asserting it,
  and the two are fixed in different places; a gene can carry rows from both.
- **`SYNGO` is not `GO_CENTRAL`.** A row SynGO curated from a paper is
  `SYNGO`. SynGO annotations were also used as seeds in GO Phylogenetic
  Annotation (PMID:31171447), so an IBA that PAINT propagated from a SynGO seed
  is `GO_CENTRAL`, even when the seed it rests on is the defect. File the seed
  as `SYNGO` and the propagated rows as `GO_CENTRAL`, and say in each
  explanation that the other exists.
- **`GOC` is for the ontology, not an annotation.** When the defect is in a term
  itself - its label, definition, or placement in the graph - the annotations
  using it may all be reasonable. That is a `GOC` defect.

`OTHER` remains correct for a resource with no value, and the explanation must
then name it. It is *not* the right choice for a resource that does have a
value: a defect filed as `OTHER` when `CACAO` or `ECOLIWIKI` would have fit is
invisible to that resource's report, which is the whole point of the field.

## Choosing a cause

`cause` is optional and records the mechanism, not the defect. The first five
values are all gene-identity confusions - the wrong gene got the annotation.
The pipeline and process mechanisms are different in kind: the annotation is on
the intended gene and something else went wrong.

- `OVER_PROPAGATION` - the evidence is real somewhere but was spread past the
  clade, family or node where it holds. Fix the seed or the node, not the
  inherited rows.
- `SCOPE_OVER_REACH` - a mapping correct for some members was applied outside
  that scope, most often across a taxon boundary. This includes a reaction- or
  complex-level mapping (Rhea, EC, InterPro2GO, UniRule, ARBA, TreeGrafter)
  applied with `enables` to a subunit that only contributes to the activity:
  that `WRONG_QUALIFIER` defect is `SCOPE_OVER_REACH`, not `PRACTICE_CHANGE`,
  because it comes from one mapping's scope rather than from a dated cohort.
- `LABEL_WITHOUT_DEFINITION` - the term's label was read and its definition was
  not, including near-miss labels in unrelated parts of the graph.
- `SPECULATION_AS_ASSERTION` - a hedge in the source ("may function as") became
  an assertion.
- `PRACTICE_CHANGE` - a curation programme's convention changed, so a dated
  cohort shares a defect that is not a per-row judgement. Give the date range
  and row count; these are fixable in bulk.
- `ORTHOLOG_TRANSFER_AS_EXPERIMENTAL` - an experiment in another species was
  recorded on this gene with an experimental code (IDA, IMP) rather than ISO.
  The experiment may be sound; the evidence code misstates how it reaches the
  gene. Pair it with `defect_type: WRONG_EVIDENCE_CODE`. The fix has two
  parts, and the defect should name both: the evidence code becomes ISO, and
  `With/From` names the gene that was actually assayed (the rodent ortholog,
  for SynGO). Changing the code alone leaves an ISO with no source. When it is
  a resource's documented convention (SynGO maps rodent annotations to the
  human ortholog by design, PMID:31171447), raise it once for the cohort, as
  for `PRACTICE_CHANGE`: give the date range and the row count, not one defect
  per row.
- `CONTEXT_NOT_ASSAYED` - the work shows the activity but not the context the
  term asserts, most often a precomposed "X involved in Y" term annotated from
  a protein expressed in heterologous cells. Pair it with
  `defect_type: WRONG_TERM` and put the plain activity term in
  `corrected_value`. As of 2026-11 we found no explicit GO rule on evidence
  from heterologous systems; the point here is narrower: when the context is
  part of the term, evidence that cannot reach the context does not support
  the term. In a gene review the same row is a MODIFY that decomposes the
  precomposed term, recorded in `review.decomposed_into` (see
  [INVOLVED_IN_PRECOMPOSITION](../projects/INVOLVED_IN_PRECOMPOSITION.md)).
  Before dropping the context, check whether another paper does assay it: if
  one does, the claim is true but mis-sourced, and the fix is to re-source the
  row rather than generalise it.

Two causes describe a sound paper that was **misread**. The paper is
`VERIFIED` in `reference_review`; what is wrong is how the row used it.

- `BACKGROUND_CLAIM_CURATED` - the row rests on a sentence the paper writes
  about earlier work, usually in its abstract or introduction with a citation,
  and the paper reports no experiment on this gene for this term. Pair it with
  `defect_type: WRONG_REFERENCE`, `slot: DB:Reference`, and set
  `corrected_value` to the primary paper the sentence cites when it can be
  identified (`requested_change: REPOINT`; `DELETE_ROW` when the cited work
  does not support the term either).
- `OVERINTERPRETED_RESULT` - the paper does test the gene, but the row claims
  more than the result shows: a `NOT` drawn from a weak single-knockdown
  phenotype that a redundant paralog or homeolog masks, or a process term
  drawn from a marker change alone. Unlike `SPECULATION_AS_ASSERTION`, the
  source itself does not hedge.

For both, put the sentence the row appears to rest on in `supported_by`, with
its `reference_section_type` (`ABSTRACT`, `INTRODUCTION`, `RESULTS`, ...): the
section is what separates a background claim from a result. Worked example:
the `NOT|involved_in` GO:0014029 row in
`genes/XENLA/hes4-a/hes4-a-ai-review.yaml` (`WRONG_QUALIFIER`,
`OVERINTERPRETED_RESULT`); the four `BACKGROUND_CLAIM_CURATED` cases from the
same obsoletion are tabulated in
`projects/NEURAL_CREST_FORMATION_OBSOLETION/remapping.tsv` (column
`source_defect_cause`).

Use `OTHER` when the mechanism is identifiable but unlisted, and `UNKNOWN` when
it is not identifiable at all. Prefer naming a mechanism where one fits: a
typed cause is what makes a pattern countable across resources.

This complements `reference_review` (see [Reference Curation](reference_curation.md)),
which judges the *reference* itself. When a correct paper is attached badly
(the wrong gene, a wrong WITH/FROM, a missing NOT), the reference is
`VERIFIED` and the defect belongs here.
