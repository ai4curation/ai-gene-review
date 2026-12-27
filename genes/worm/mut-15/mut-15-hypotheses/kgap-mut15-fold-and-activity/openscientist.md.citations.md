# Citations for Research Query

**Query:** # AIGR Gene Hypothesis Deep Research

You are evaluating one focused gene curation hypothesis for AI Gene Review.
This is not a general gene overview. Use the seed hypothesis and source context
below to search for evidence that supports, refutes, narrows, or competes with
the proposed curation decision.

## Target Gene

- **Organism code:** worm
- **Taxon:** Caenorhabditis elegans (NCBITaxon:6239)
- **Gene directory:** mut-15
- **Gene symbol:** mut-15
- **UniProt accession:** Q22061

## Focus

- **Focus type:** free_text
- **Hypothesis slug:** kgap-mut15-fold-and-activity
- **Source file:** genes/worm/mut-15/mut-15-ai-review.yaml
- **Source selector:** free-text

## Seed Hypothesis

The molecular activity of C. elegans MUT-15 is unknown, and the question is whether structure prediction and comparative analysis can identify any fold or binding surface in a protein that sequence-based domain searches call featureless. Already recorded and not to be re-derived: that MUT-15 (Q22061, also RDE-5, T01C3.8) is a germline mutator-complex protein with no recognizable domains; that it is recruited by the B-C region of the Q/N-rich scaffold MUT-16 to perinuclear Mutator foci and probably binds MUT-16 directly; that MUT-15 is in turn required to bring the NYN-domain proteins NYN-1 and NYN-2 and the endoribonuclease RDE-8 into Mutator foci and for RDE-8 to engage RNAi target mRNA efficiently; and that mut-15, like other mutator-class genes, is required for RNAi and for accumulation of RdRP-dependent secondary 22G siRNAs. What has not been shown is whether MUT-15 binds RDE-8, NYN-1 or NYN-2 directly as an adaptor, whether it binds RNA, or whether it has some other activity. Single analysis only. Do not answer this from the recruitment genetics, which establish requirement rather than activity, and do not treat "required for RDE-8 to engage mRNA" as evidence that MUT-15 binds either RDE-8 or the mRNA. Begin with what the sequence itself is: give the proportions of predicted disorder, low-complexity sequence and compositional bias with the method and thresholds used, state whether the protein is predominantly disordered or has ordered regions, and delimit any ordered segment by residue range, confirming the sequence against the local UniProt record. Then ask whether structure finds what sequence missed: take the predicted structure of the ordered regions and search it against structural databases rather than relying on sequence domain assignment, report the best structural matches with their scores and coverage, and say explicitly whether any match is strong enough to assign a fold or whether the result is that no fold can be assigned. A negative result here is informative and should be reported as one. If an ordered region does match a known fold, say whether the residues that fold uses for its characteristic activity are present in MUT-15. Then test the RNA-binding hypothesis on evidence rather than on plausibility: identify basic patches and their surface exposure in the model, compare the protein's overall charge and basic-residue clustering against proteins of this size that are measured RNA binders and against ones that are not, and state whether any published crosslinking, RNA interactome or RNA-immunoprecipitation dataset for C. elegans germline detects MUT-15, naming the datasets and endpoints queried with the date. Report an absence as a retrieval result, not a biological negative. Then test the adaptor hypothesis the same way: state whether any direct binary interaction data exist for MUT-15 with MUT-16, RDE-8, NYN-1 or NYN-2, distinguishing a two-hybrid or reconstituted binary assay from co-localisation and from a genetic recruitment requirement, and name what would distinguish an adaptor that binds the ribonucleases directly from one that acts only by maintaining foci. Then ask what conservation says: state how far outside Caenorhabditis MUT-15 orthologues can be detected and by what method, whether the Mutator complex itself is restricted to nematodes, and whether any orthologue in a more tractable organism is characterised. Give the species sampled rather than the generalisation. Finally state whether any molecular function can be assigned. If the honest answer is that no fold and no binding activity can be established and that the protein is best recorded as a mutator-complex subunit with an unassigned molecular function, say that plainly; that verdict is a real result and more useful than a plausible guess. Do not propose an RNA-binding or protein-binding GO term the analysis cannot support, do not infer an activity from the complex's activity, and do not treat recruitment dependency as a direct interaction.

## Term and Decision Context

No specific term context supplied.

## Reference Context

No specific reference context supplied.

## Source Context YAML

```yaml
hypothesis: 'The molecular activity of C. elegans MUT-15 is unknown, and the question is whether structure
  prediction and comparative analysis can identify any fold or binding surface in a protein that sequence-based
  domain searches call featureless. Already recorded and not to be re-derived: that MUT-15 (Q22061, also
  RDE-5, T01C3.8) is a germline mutator-complex protein with no recognizable domains; that it is recruited
  by the B-C region of the Q/N-rich scaffold MUT-16 to perinuclear Mutator foci and probably binds MUT-16
  directly; that MUT-15 is in turn required to bring the NYN-domain proteins NYN-1 and NYN-2 and the endoribonuclease
  RDE-8 into Mutator foci and for RDE-8 to engage RNAi target mRNA efficiently; and that mut-15, like
  other mutator-class genes, is required for RNAi and for accumulation of RdRP-dependent secondary 22G
  siRNAs. What has not been shown is whether MUT-15 binds RDE-8, NYN-1 or NYN-2 directly as an adaptor,
  whether it binds RNA, or whether it has some other activity. Single analysis only. Do not answer this
  from the recruitment genetics, which establish requirement rather than activity, and do not treat "required
  for RDE-8 to engage mRNA" as evidence that MUT-15 binds either RDE-8 or the mRNA. Begin with what the
  sequence itself is: give the proportions of predicted disorder, low-complexity sequence and compositional
  bias with the method and thresholds used, state whether the protein is predominantly disordered or has
  ordered regions, and delimit any ordered segment by residue range, confirming the sequence against the
  local UniProt record. Then ask whether structure finds what sequence missed: take the predicted structure
  of the ordered regions and search it against structural databases rather than relying on sequence domain
  assignment, report the best structural matches with their scores and coverage, and say explicitly whether
  any match is strong enough to assign a fold or whether the result is that no fold can be assigned. A
  negative result here is informative and should be reported as one. If an ordered region does match a
  known fold, say whether the residues that fold uses for its characteristic activity are present in MUT-15.
  Then test the RNA-binding hypothesis on evidence rather than on plausibility: identify basic patches
  and their surface exposure in the model, compare the protein''s overall charge and basic-residue clustering
  against proteins of this size that are measured RNA binders and against ones that are not, and state
  whether any published crosslinking, RNA interactome or RNA-immunoprecipitation dataset for C. elegans
  germline detects MUT-15, naming the datasets and endpoints queried with the date. Report an absence
  as a retrieval result, not a biological negative. Then test the adaptor hypothesis the same way: state
  whether any direct binary interaction data exist for MUT-15 with MUT-16, RDE-8, NYN-1 or NYN-2, distinguishing
  a two-hybrid or reconstituted binary assay from co-localisation and from a genetic recruitment requirement,
  and name what would distinguish an adaptor that binds the ribonucleases directly from one that acts
  only by maintaining foci. Then ask what conservation says: state how far outside Caenorhabditis MUT-15
  orthologues can be detected and by what method, whether the Mutator complex itself is restricted to
  nematodes, and whether any orthologue in a more tractable organism is characterised. Give the species
  sampled rather than the generalisation. Finally state whether any molecular function can be assigned.
  If the honest answer is that no fold and no binding activity can be established and that the protein
  is best recorded as a mutator-complex subunit with an unassigned molecular function, say that plainly;
  that verdict is a real result and more useful than a plausible guess. Do not propose an RNA-binding
  or protein-binding GO term the analysis cannot support, do not infer an activity from the complex''s
  activity, and do not treat recruitment dependency as a direct interaction.'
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
**Generated:** 2026-12-22T14:23:42.665971

1. PMID:23549480
2. PMID:19123269
3. PMID:14704431
4. PMID:22713602
5. PMID:41165327
6. PMID:40672296
7. PMID:21245313
8. PMID:31527589