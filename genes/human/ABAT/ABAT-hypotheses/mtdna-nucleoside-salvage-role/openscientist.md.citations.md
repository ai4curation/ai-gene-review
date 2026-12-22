# Citations for Research Query

**Query:** # AIGR Gene Hypothesis Deep Research

You are evaluating one focused gene curation hypothesis for AI Gene Review.
This is not a general gene overview. Use the seed hypothesis and source context
below to search for evidence that supports, refutes, narrows, or competes with
the proposed curation decision.

## Target Gene

- **Organism code:** human
- **Taxon:** Homo sapiens (NCBITaxon:9606)
- **Gene directory:** ABAT
- **Gene symbol:** ABAT
- **UniProt accession:** P80404

## Focus

- **Focus type:** free_text
- **Hypothesis slug:** mtdna-nucleoside-salvage-role
- **Source file:** genes/human/ABAT/ABAT-ai-review.yaml
- **Source selector:** free-text

## Seed Hypothesis

ABAT (4-aminobutyrate aminotransferase) has a direct enzymatic role in the mitochondrial nucleoside salvage pathway that converts deoxyribonucleoside diphosphates to triphosphates, such that loss of ABAT causes mitochondrial DNA depletion independently of its GABA transaminase activity

## Term and Decision Context

- Test this single question: is there independent evidence (other laboratories, patient tissue mtDNA copy number, knockout or inhibitor data, protein-protein interaction and co-essentiality data) for or against a nucleotide-metabolic or mtDNA-maintenance role of ABAT, and is a PLP-dependent class-III aminotransferase fold mechanistically capable of nucleoside diphosphate phosphorylation?

## Reference Context

- PMID:25738457

## Source Context YAML

```yaml
hypothesis: ABAT (4-aminobutyrate aminotransferase) has a direct enzymatic role in the mitochondrial nucleoside
  salvage pathway that converts deoxyribonucleoside diphosphates to triphosphates, such that loss of ABAT
  causes mitochondrial DNA depletion independently of its GABA transaminase activity
focus_type: free_text
context:
- 'Test this single question: is there independent evidence (other laboratories, patient tissue mtDNA
  copy number, knockout or inhibitor data, protein-protein interaction and co-essentiality data) for or
  against a nucleotide-metabolic or mtDNA-maintenance role of ABAT, and is a PLP-dependent class-III aminotransferase
  fold mechanistically capable of nucleoside diphosphate phosphorylation?'
reference_id:
- PMID:25738457
```

## Research Objective

Build a focused report that helps a curator decide whether this hypothesis
should affect the gene review. Address the focus type directly:

1. For an existing GO annotation decision, evaluate whether the current action
   is justified, too strong, too weak, or should change.
2. For a proposed replacement or new GO term, evaluate whether the term is
   biologically supported, too broad, too narrow, or missing key qualifiers.
3. For a computational prediction, evaluate whether the prediction is correct,
   less precise than existing knowledge, uncertain, or likely wrong because of
   paralog overannotation, frequency bias, pathway context, or in vitro-only
   activity.
4. For a core-function hypothesis, evaluate whether the proposed activity,
   process, and location represent the gene product's primary function rather
   than a downstream effect, pleiotropic phenotype, or context-specific role.
5. For a function-assignment hypothesis, evaluate whether the gene product
   directly has the stated GO term/function. Treat the prior review action, if
   any, as intentionally blinded unless it appears in the supplied context.

Use primary literature whenever possible. Prefer PMID citations and include DOI
citations when no PMID is available. Treat reviews and database records as
orientation unless they contain directly relevant synthesized evidence that is
clearly labeled as review-level or database-level support.

Evaluate the hypothesis from the supplied seed context, primary literature, and
publicly accessible bioinformatics resources. Local `*-bioinformatics` analyses,
when they already exist in the repository, are intentionally withheld from this
prompt so the report can be compared against them after the run. Use public
sequence, domain, structure, orthology, localization, interaction, or dataset
checks when they are useful for the specific hypothesis. If a resource or tool
cannot be accessed programmatically, say so plainly; never fabricate a result.
Report computational results conservatively and distinguish direct results from
inference.

## Required Output

### Executive Judgment

Give a concise verdict: supported, partially supported, unresolved, weakly
supported, over-annotated, or refuted. Explain the reasoning and the most
important caveats.

### Evidence Matrix

Create a table with one row per important evidence item:

- Citation (PMID preferred)
- Evidence type (direct assay, mutant phenotype, localization, interaction,
  structural/evolutionary, computational, review/database)
- Supports / refutes / qualifies / competing
- Claim tested
- Key finding
- Organism, tissue, cell type, or assay context
- Confidence and limitations

### GO Curation Implications

State the likely curation action as a lead requiring curator verification. If
GO terms are involved, explain whether the evidence supports an MF, BP, or CC
term, and whether the term should be retained, removed, generalized, made more
specific, or treated as non-core. Avoid using "protein binding" as a final
recommendation unless no more informative term is supported.

### Mechanistic Scope

Describe the immediate molecular or cellular function being tested. Separate
direct gene-product activity from downstream phenotypes, pathway consequences,
developmental outcomes, disease manifestations, or effects inferred only from
loss of function.

### Conflicts and Alternatives

Identify evidence that conflicts with the seed hypothesis or suggests an
alternative interpretation, including paralog confusion, organism-specific
differences, isoform-specific findings, experimental artifacts, or database
carry-over.

### Knowledge Gaps

List explicit uncertainties that matter for curation. For each gap, state what
was checked, why the gap matters, and what evidence or experiment would resolve
it.

### Discriminating Tests

Recommend concrete assays, perturbations, datasets, or comparative analyses that
would most efficiently distinguish this hypothesis from alternatives.

### Curation Leads

Provide candidate updates for the review, clearly labeled as leads requiring
curator verification. Include candidate references with exact snippets to verify,
candidate replacement or new GO terms, possible action changes, suggested
questions, and suggested experiments.

If the provider supports artifacts, save provenance for any analysis you run — the
executed code together with its output (computed values, plot, or table), not just
a summary figure — alongside artifact-friendly tables such as an evidence matrix,
GO decision table, or comparison table. Genuine computed provenance is more
valuable than a hand-drawn summary, and you must not synthesize a figure that
implies an analysis you did not actually run. These artifacts are important
provenance for hypothesis-level review.

**Provider:** openscientist
**Generated:** 2026-11-28T20:43:35.407231

1. PMID:25738457
2. PMID:27903293
3. PMID:35216295
4. PMID:10407778
5. PMID:15528998
6. PMID:15650327
7. PMID:19194884
8. PMID:23392925
9. PMID:27607415
10. PMID:18392745
11. PMID:21295139
12. PMID:28769029
13. PMID:24154984
14. PMID:28215579
15. PMID:27906631
16. PMID:43028239
17. PMID:23385875
18. PMID:18504129
19. PMID:41573381
20. PMID:29480352
21. PMID:29478219
22. PMID:27376954