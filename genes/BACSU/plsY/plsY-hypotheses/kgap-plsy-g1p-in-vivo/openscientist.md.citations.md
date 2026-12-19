# Citations for Research Query

**Query:** # AIGR Gene Hypothesis Deep Research

You are evaluating one focused gene curation hypothesis for AI Gene Review.
This is not a general gene overview. Use the seed hypothesis and source context
below to search for evidence that supports, refutes, narrows, or competes with
the proposed curation decision.

## Target Gene

- **Organism code:** BACSU
- **Taxon:** Bacillus subtilis subsp. subtilis str. 168 (NCBITaxon:224308)
- **Gene directory:** plsY
- **Gene symbol:** plsY
- **UniProt accession:** Q45064

## Focus

- **Focus type:** free_text
- **Hypothesis slug:** kgap-plsy-g1p-in-vivo
- **Source file:** genes/BACSU/plsY/plsY-ai-review.yaml
- **Source selector:** free-text

## Seed Hypothesis

Does PlsY acylate sn-glycerol 1-phosphate in the living cell? Decide it on substrate availability alone, by comparing this enzyme's Michaelis constants with the measured cellular pools.

Already established; do not re-derive. Purified B. subtilis PlsY acylates glycerol 1-phosphate as well as glycerol 3-phosphate in detergent with only minor differences in product levels; in liposomes it still acylates glycerol 1-phosphate but clearly prefers glycerol 3-phosphate; B. subtilis phosphatidylglycerol contains both glycerol-phosphate enantiomers; the organism lacks PlsB, so PlsY is its only glycerol-phosphate acyltransferase; the donor is acyl-phosphate. A companion run on the glycerol-1-phosphate dehydrogenase EgsA measured the cellular glycerol-1-phosphate pool at about 6 micromolar, from a combined glycerol-phosphate pool of roughly 30 micromolar at a 4 to 1 ratio of the 3-phosphate to the 1-phosphate enantiomer.

The single task. State the Michaelis constants of PlsY for glycerol 3-phosphate and for glycerol 1-phosphate from the published assays, in detergent and in reconstituted membrane, quoting the values and saying plainly if either is unreported. Then compare each with the measured pool of the corresponding enantiomer and say what fraction of saturation each substrate reaches in the cell. If the 1-phosphate pool sits far below its Michaelis constant while the 3-phosphate pool approaches saturation, the heterochiral lipid fraction is supply-limited rather than specificity-limited, and an in vitro preference measured at saturating substrate is not the quantity that matters in vivo. Say so if the numbers support it and the opposite if they do not.

Stop there. Do not analyse the downstream enzyme, the committing step, or the lipid-ratio consistency. An unresolved verdict is acceptable and preferable to a strained one. Do not infer an in vivo reaction from an in vitro activity measured at saturating substrate, which is the specific error this gap is exposed to, and do not propose a GO annotation for the glycerol-1-phosphate reaction unless the analysis supports it happening in the cell.

## Term and Decision Context

No specific term context supplied.

## Reference Context

No specific reference context supplied.

## Source Context YAML

```yaml
hypothesis: |-
  Does PlsY acylate sn-glycerol 1-phosphate in the living cell? Decide it on substrate availability alone, by comparing this enzyme's Michaelis constants with the measured cellular pools.

  Already established; do not re-derive. Purified B. subtilis PlsY acylates glycerol 1-phosphate as well as glycerol 3-phosphate in detergent with only minor differences in product levels; in liposomes it still acylates glycerol 1-phosphate but clearly prefers glycerol 3-phosphate; B. subtilis phosphatidylglycerol contains both glycerol-phosphate enantiomers; the organism lacks PlsB, so PlsY is its only glycerol-phosphate acyltransferase; the donor is acyl-phosphate. A companion run on the glycerol-1-phosphate dehydrogenase EgsA measured the cellular glycerol-1-phosphate pool at about 6 micromolar, from a combined glycerol-phosphate pool of roughly 30 micromolar at a 4 to 1 ratio of the 3-phosphate to the 1-phosphate enantiomer.

  The single task. State the Michaelis constants of PlsY for glycerol 3-phosphate and for glycerol 1-phosphate from the published assays, in detergent and in reconstituted membrane, quoting the values and saying plainly if either is unreported. Then compare each with the measured pool of the corresponding enantiomer and say what fraction of saturation each substrate reaches in the cell. If the 1-phosphate pool sits far below its Michaelis constant while the 3-phosphate pool approaches saturation, the heterochiral lipid fraction is supply-limited rather than specificity-limited, and an in vitro preference measured at saturating substrate is not the quantity that matters in vivo. Say so if the numbers support it and the opposite if they do not.

  Stop there. Do not analyse the downstream enzyme, the committing step, or the lipid-ratio consistency. An unresolved verdict is acceptable and preferable to a strained one. Do not infer an in vivo reaction from an in vitro activity measured at saturating substrate, which is the specific error this gap is exposed to, and do not propose a GO annotation for the glycerol-1-phosphate reaction unless the analysis supports it happening in the cell.
focus_type: free_text
context: []
reference_id: []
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
**Generated:** 2026-12-08T05:47:15.592282

1. PMID:17308305
2. PMID:31403336
3. PMID:29167463
4. PMID:35767906
5. PMID:42286214
6. PMID:19561621
7. PMID:17557823
8. PMID:17645809
9. PMID:19282621
10. PMID:16949372
11. PMID:18558723
12. PMID:31919098
13. PMID:31796629