# Citations for Research Query

**Query:** # AIGR Gene Hypothesis Deep Research

You are evaluating one focused gene curation hypothesis for AI Gene Review.
This is not a general gene overview. Use the seed hypothesis and source context
below to search for evidence that supports, refutes, narrows, or competes with
the proposed curation decision.

## Target Gene

- **Organism code:** human
- **Taxon:** Homo sapiens (NCBITaxon:9606)
- **Gene directory:** GPR139
- **Gene symbol:** GPR139
- **UniProt accession:** Q6DWJ6

## Focus

- **Focus type:** free_text
- **Hypothesis slug:** chondrichthyan-pthr46272-pocket-conservation
- **Source file:** genes/human/GPR139/GPR139-ai-review.yaml
- **Source selector:** free-text

## Seed Hypothesis

The orthosteric ligand-binding pocket of human GPR139 (Q6DWJ6), including the arginine at position 6x51 that is unusual among class A GPCRs, is conserved in the chondrichthyan (shark, ray and chimaera) members of PANTHER family PTHR46272 / InterPro IPR052477.

## Term and Decision Context

- Human GPR139 is activated by the free aromatic L-amino acids L-tryptophan and L-phenylalanine at EC50 values of 30-300 micromolar, and cryo-EM structures of the agonist-bound receptor in complex with heterotrimeric G protein are available.
- PANTHER family PTHR46272, integrated as InterPro IPR052477, contains GPR139 and its paralogue GPR142. UniProt currently holds 69 chondrichthyan members of the family, all of them unreviewed TrEMBL entries from three proteomes (Callorhinchus milii, Scyliorhinus torazame, Chiloscyllium punctatum).
- Scope the analysis to this single question. Retrieve the chondrichthyan family members, align them to human GPR139, and report position-by-position conservation of the orthosteric pocket residues, contrasting it with the mammalian members. State whether the pocket is conserved, degenerate, or diversified, and what that implies about the ligands these receptors bind. Do not attempt a broader characterisation of the family.

## Reference Context

- PMID:34916631
- PMID:26349500

## Source Context YAML

```yaml
hypothesis: The orthosteric ligand-binding pocket of human GPR139 (Q6DWJ6), including the arginine at
  position 6x51 that is unusual among class A GPCRs, is conserved in the chondrichthyan (shark, ray and
  chimaera) members of PANTHER family PTHR46272 / InterPro IPR052477.
focus_type: free_text
context:
- Human GPR139 is activated by the free aromatic L-amino acids L-tryptophan and L-phenylalanine at EC50
  values of 30-300 micromolar, and cryo-EM structures of the agonist-bound receptor in complex with heterotrimeric
  G protein are available.
- PANTHER family PTHR46272, integrated as InterPro IPR052477, contains GPR139 and its paralogue GPR142.
  UniProt currently holds 69 chondrichthyan members of the family, all of them unreviewed TrEMBL entries
  from three proteomes (Callorhinchus milii, Scyliorhinus torazame, Chiloscyllium punctatum).
- Scope the analysis to this single question. Retrieve the chondrichthyan family members, align them to
  human GPR139, and report position-by-position conservation of the orthosteric pocket residues, contrasting
  it with the mammalian members. State whether the pocket is conserved, degenerate, or diversified, and
  what that implies about the ligands these receptors bind. Do not attempt a broader characterisation
  of the family.
reference_id:
- PMID:34916631
- PMID:26349500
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
**Generated:** 2026-12-24T08:08:09.838648

1. PMID:34916631
2. PMID:26349500
3. PMID:28442765
4. PMID:27322810
5. PMID:39441374
6. PMID:32531213
7. PMID:30949055
8. PMID:24826842
9. PMID:30774960
10. PMID:27916541
11. PMID:29599718
12. PMID:41365886
13. PMID:41590637
14. PMID:30971885
15. PMID:42173424