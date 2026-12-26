# Citations for Research Query

**Query:** # AIGR Gene Hypothesis Deep Research

You are evaluating one focused gene curation hypothesis for AI Gene Review.
This is not a general gene overview. Use the seed hypothesis and source context
below to search for evidence that supports, refutes, narrows, or competes with
the proposed curation decision.

## Target Gene

- **Organism code:** ONCVO
- **Taxon:** Onchocerca volvulus (NCBITaxon:6282)
- **Gene directory:** O61359
- **Gene symbol:** tub
- **UniProt accession:** O61359

## Focus

- **Focus type:** free_text
- **Hypothesis slug:** kgap-oncvo-tub-isotype-reconciliation
- **Source file:** genes/ONCVO/O61359/O61359-ai-review.yaml
- **Source selector:** free-text

## Seed Hypothesis

Two Onchocerca volvulus beta-tubulin accessions, O61358 and O61359, each carry a knowledge gap asking whether that sequence is the benzimidazole target, and neither can be answered without first settling a prior question that both gap resolutions name: how these two cloned cDNAs relate to each other and to the current O. volvulus beta-tubulin gene models. That reconciliation is the question here, and the drug question is explicitly not. Already recorded and not to be re-derived: that O61358 is a full-length filarial beta-tubulin cDNA and O61359 a near-complete one, that both encode the benzimidazole-sensitive Phe at codon 200, that both are filed under the gene symbol tub, that both contain the conserved Tubulin/FtsZ GTPase and C-terminal two-layer-sandwich domains and are expected to heterodimerise with alpha-tubulin, and that no O. volvulus loss-of-function, allele-swap, biochemical or resistance-mapping experiment has tested either as a benzimidazole target. Single analysis only. Determine what these two sequences are with respect to each other. Align them over their shared length, report percentage identity and the exact positions and nature of every difference, and state which of three readings the evidence supports: two distinct paralogous isotypes, one isotype represented twice by independent cDNA clones, or allelic or strain variants of one locus. Say which, with the alignment statistics that discriminate them, and say so plainly if they cannot be distinguished. Note that O61359 is near-complete rather than full-length, so state whether the differences lie in the region both cover or only where one is truncated, since a difference in a region only one sequence spans cannot support a paralogy claim. Then place them against the current genome. Enumerate the beta-tubulin gene models annotated in the present O. volvulus assembly, giving their identifiers, and map each of the two accessions onto them by sequence identity, reporting the best and second-best match for each with percentages, so it is clear whether the two accessions map to one model or to two. If the two map to a single model, say explicitly that the two gaps are one gap and that the corpus carries two entries for one isotype. Then calibrate the paralogy question rather than asserting it: state how many beta-tubulin isotypes this species is understood to have and how divergent genuine beta-tubulin paralogues are in related nematodes where the gene family is well resolved, so that the observed difference between O61358 and O61359 can be read against a real background rather than against an impression. Confirm any residue you name against the local UniProt records. Finally state what this does and does not settle. It may settle how many isotypes are in play and therefore what the drug question is even asking; it cannot establish which isotype the drug engages, and you should not offer a verdict on that. If the analysis supports a record-level correction, that the corpus or UniProt holds two entries for one gene product, state the confidence that the evidence actually bears and name it as a candidate correction rather than a confirmed one unless the sequence comparison alone forecloses the alternative. Do not propose a GO annotation from this analysis, do not infer drug sensitivity from the presence of the Phe codon, and do not assert that the two accessions are distinct isotypes merely because they carry separate accession numbers.

## Term and Decision Context

No specific term context supplied.

## Reference Context

No specific reference context supplied.

## Source Context YAML

```yaml
hypothesis: 'Two Onchocerca volvulus beta-tubulin accessions, O61358 and O61359, each carry a knowledge
  gap asking whether that sequence is the benzimidazole target, and neither can be answered without first
  settling a prior question that both gap resolutions name: how these two cloned cDNAs relate to each
  other and to the current O. volvulus beta-tubulin gene models. That reconciliation is the question here,
  and the drug question is explicitly not. Already recorded and not to be re-derived: that O61358 is a
  full-length filarial beta-tubulin cDNA and O61359 a near-complete one, that both encode the benzimidazole-sensitive
  Phe at codon 200, that both are filed under the gene symbol tub, that both contain the conserved Tubulin/FtsZ
  GTPase and C-terminal two-layer-sandwich domains and are expected to heterodimerise with alpha-tubulin,
  and that no O. volvulus loss-of-function, allele-swap, biochemical or resistance-mapping experiment
  has tested either as a benzimidazole target. Single analysis only. Determine what these two sequences
  are with respect to each other. Align them over their shared length, report percentage identity and
  the exact positions and nature of every difference, and state which of three readings the evidence supports:
  two distinct paralogous isotypes, one isotype represented twice by independent cDNA clones, or allelic
  or strain variants of one locus. Say which, with the alignment statistics that discriminate them, and
  say so plainly if they cannot be distinguished. Note that O61359 is near-complete rather than full-length,
  so state whether the differences lie in the region both cover or only where one is truncated, since
  a difference in a region only one sequence spans cannot support a paralogy claim. Then place them against
  the current genome. Enumerate the beta-tubulin gene models annotated in the present O. volvulus assembly,
  giving their identifiers, and map each of the two accessions onto them by sequence identity, reporting
  the best and second-best match for each with percentages, so it is clear whether the two accessions
  map to one model or to two. If the two map to a single model, say explicitly that the two gaps are one
  gap and that the corpus carries two entries for one isotype. Then calibrate the paralogy question rather
  than asserting it: state how many beta-tubulin isotypes this species is understood to have and how divergent
  genuine beta-tubulin paralogues are in related nematodes where the gene family is well resolved, so
  that the observed difference between O61358 and O61359 can be read against a real background rather
  than against an impression. Confirm any residue you name against the local UniProt records. Finally
  state what this does and does not settle. It may settle how many isotypes are in play and therefore
  what the drug question is even asking; it cannot establish which isotype the drug engages, and you should
  not offer a verdict on that. If the analysis supports a record-level correction, that the corpus or
  UniProt holds two entries for one gene product, state the confidence that the evidence actually bears
  and name it as a candidate correction rather than a confirmed one unless the sequence comparison alone
  forecloses the alternative. Do not propose a GO annotation from this analysis, do not infer drug sensitivity
  from the presence of the Phe codon, and do not assert that the two accessions are distinct isotypes
  merely because they carry separate accession numbers.'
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
**Generated:** 2026-12-18T03:12:02.713098

1. PMID:9576511
2. PMID:22677339
3. PMID:23416426
4. PMID:16197589