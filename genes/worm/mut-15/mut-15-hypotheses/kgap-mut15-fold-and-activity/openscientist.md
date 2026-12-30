---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-22T14:23:41.600575'
end_time: '2026-12-22T14:23:42.665971'
duration_seconds: 1.07
template_file: templates/gene_hypothesis_deep_research.md
template_variables:
  organism: worm
  gene: mut-15
  gene_symbol: mut-15
  uniprot_accession: Q22061
  taxon_id: NCBITaxon:6239
  taxon_label: Caenorhabditis elegans
  focus_type: free_text
  hypothesis_slug: kgap-mut15-fold-and-activity
  hypothesis_text: 'The molecular activity of C. elegans MUT-15 is unknown, and the
    question is whether structure prediction and comparative analysis can identify
    any fold or binding surface in a protein that sequence-based domain searches call
    featureless. Already recorded and not to be re-derived: that MUT-15 (Q22061, also
    RDE-5, T01C3.8) is a germline mutator-complex protein with no recognizable domains;
    that it is recruited by the B-C region of the Q/N-rich scaffold MUT-16 to perinuclear
    Mutator foci and probably binds MUT-16 directly; that MUT-15 is in turn required
    to bring the NYN-domain proteins NYN-1 and NYN-2 and the endoribonuclease RDE-8
    into Mutator foci and for RDE-8 to engage RNAi target mRNA efficiently; and that
    mut-15, like other mutator-class genes, is required for RNAi and for accumulation
    of RdRP-dependent secondary 22G siRNAs. What has not been shown is whether MUT-15
    binds RDE-8, NYN-1 or NYN-2 directly as an adaptor, whether it binds RNA, or whether
    it has some other activity. Single analysis only. Do not answer this from the
    recruitment genetics, which establish requirement rather than activity, and do
    not treat "required for RDE-8 to engage mRNA" as evidence that MUT-15 binds either
    RDE-8 or the mRNA. Begin with what the sequence itself is: give the proportions
    of predicted disorder, low-complexity sequence and compositional bias with the
    method and thresholds used, state whether the protein is predominantly disordered
    or has ordered regions, and delimit any ordered segment by residue range, confirming
    the sequence against the local UniProt record. Then ask whether structure finds
    what sequence missed: take the predicted structure of the ordered regions and
    search it against structural databases rather than relying on sequence domain
    assignment, report the best structural matches with their scores and coverage,
    and say explicitly whether any match is strong enough to assign a fold or whether
    the result is that no fold can be assigned. A negative result here is informative
    and should be reported as one. If an ordered region does match a known fold, say
    whether the residues that fold uses for its characteristic activity are present
    in MUT-15. Then test the RNA-binding hypothesis on evidence rather than on plausibility:
    identify basic patches and their surface exposure in the model, compare the protein''s
    overall charge and basic-residue clustering against proteins of this size that
    are measured RNA binders and against ones that are not, and state whether any
    published crosslinking, RNA interactome or RNA-immunoprecipitation dataset for
    C. elegans germline detects MUT-15, naming the datasets and endpoints queried
    with the date. Report an absence as a retrieval result, not a biological negative.
    Then test the adaptor hypothesis the same way: state whether any direct binary
    interaction data exist for MUT-15 with MUT-16, RDE-8, NYN-1 or NYN-2, distinguishing
    a two-hybrid or reconstituted binary assay from co-localisation and from a genetic
    recruitment requirement, and name what would distinguish an adaptor that binds
    the ribonucleases directly from one that acts only by maintaining foci. Then ask
    what conservation says: state how far outside Caenorhabditis MUT-15 orthologues
    can be detected and by what method, whether the Mutator complex itself is restricted
    to nematodes, and whether any orthologue in a more tractable organism is characterised.
    Give the species sampled rather than the generalisation. Finally state whether
    any molecular function can be assigned. If the honest answer is that no fold and
    no binding activity can be established and that the protein is best recorded as
    a mutator-complex subunit with an unassigned molecular function, say that plainly;
    that verdict is a real result and more useful than a plausible guess. Do not propose
    an RNA-binding or protein-binding GO term the analysis cannot support, do not
    infer an activity from the complex''s activity, and do not treat recruitment dependency
    as a direct interaction.'
  term_context: No specific term context supplied.
  reference_context: No specific reference context supplied.
  source_file: genes/worm/mut-15/mut-15-ai-review.yaml
  source_selector: free-text
  source_context_yaml: "hypothesis: 'The molecular activity of C. elegans MUT-15 is\
    \ unknown, and the question is whether structure\n  prediction and comparative\
    \ analysis can identify any fold or binding surface in a protein that sequence-based\n\
    \  domain searches call featureless. Already recorded and not to be re-derived:\
    \ that MUT-15 (Q22061, also\n  RDE-5, T01C3.8) is a germline mutator-complex protein\
    \ with no recognizable domains; that it is recruited\n  by the B-C region of the\
    \ Q/N-rich scaffold MUT-16 to perinuclear Mutator foci and probably binds MUT-16\n\
    \  directly; that MUT-15 is in turn required to bring the NYN-domain proteins\
    \ NYN-1 and NYN-2 and the endoribonuclease\n  RDE-8 into Mutator foci and for\
    \ RDE-8 to engage RNAi target mRNA efficiently; and that mut-15, like\n  other\
    \ mutator-class genes, is required for RNAi and for accumulation of RdRP-dependent\
    \ secondary 22G\n  siRNAs. What has not been shown is whether MUT-15 binds RDE-8,\
    \ NYN-1 or NYN-2 directly as an adaptor,\n  whether it binds RNA, or whether it\
    \ has some other activity. Single analysis only. Do not answer this\n  from the\
    \ recruitment genetics, which establish requirement rather than activity, and\
    \ do not treat \"required\n  for RDE-8 to engage mRNA\" as evidence that MUT-15\
    \ binds either RDE-8 or the mRNA. Begin with what the\n  sequence itself is: give\
    \ the proportions of predicted disorder, low-complexity sequence and compositional\n\
    \  bias with the method and thresholds used, state whether the protein is predominantly\
    \ disordered or has\n  ordered regions, and delimit any ordered segment by residue\
    \ range, confirming the sequence against the\n  local UniProt record. Then ask\
    \ whether structure finds what sequence missed: take the predicted structure\n\
    \  of the ordered regions and search it against structural databases rather than\
    \ relying on sequence domain\n  assignment, report the best structural matches\
    \ with their scores and coverage, and say explicitly whether\n  any match is strong\
    \ enough to assign a fold or whether the result is that no fold can be assigned.\
    \ A\n  negative result here is informative and should be reported as one. If an\
    \ ordered region does match a\n  known fold, say whether the residues that fold\
    \ uses for its characteristic activity are present in MUT-15.\n  Then test the\
    \ RNA-binding hypothesis on evidence rather than on plausibility: identify basic\
    \ patches\n  and their surface exposure in the model, compare the protein''s overall\
    \ charge and basic-residue clustering\n  against proteins of this size that are\
    \ measured RNA binders and against ones that are not, and state\n  whether any\
    \ published crosslinking, RNA interactome or RNA-immunoprecipitation dataset for\
    \ C. elegans\n  germline detects MUT-15, naming the datasets and endpoints queried\
    \ with the date. Report an absence\n  as a retrieval result, not a biological\
    \ negative. Then test the adaptor hypothesis the same way: state\n  whether any\
    \ direct binary interaction data exist for MUT-15 with MUT-16, RDE-8, NYN-1 or\
    \ NYN-2, distinguishing\n  a two-hybrid or reconstituted binary assay from co-localisation\
    \ and from a genetic recruitment requirement,\n  and name what would distinguish\
    \ an adaptor that binds the ribonucleases directly from one that acts\n  only\
    \ by maintaining foci. Then ask what conservation says: state how far outside\
    \ Caenorhabditis MUT-15\n  orthologues can be detected and by what method, whether\
    \ the Mutator complex itself is restricted to\n  nematodes, and whether any orthologue\
    \ in a more tractable organism is characterised. Give the species\n  sampled rather\
    \ than the generalisation. Finally state whether any molecular function can be\
    \ assigned.\n  If the honest answer is that no fold and no binding activity can\
    \ be established and that the protein\n  is best recorded as a mutator-complex\
    \ subunit with an unassigned molecular function, say that plainly;\n  that verdict\
    \ is a real result and more useful than a plausible guess. Do not propose an RNA-binding\n\
    \  or protein-binding GO term the analysis cannot support, do not infer an activity\
    \ from the complex''s\n  activity, and do not treat recruitment dependency as\
    \ a direct interaction.'\nfocus_type: free_text\ncontext: []\nreference_id: []"
provider_config:
  timeout: 3600
  max_retries: 3
  parameters:
    allowed_domains: []
    save_artifacts: true
    artifact_max_bytes: 5242880
    artifact_keep_runtime: false
    artifact_extra_extensions: []
    artifact_include_globs: []
    artifact_exclude_globs: []
    max_iterations: 5
    use_hypotheses: false
    investigation_mode: autonomous
    poll_interval: 30
    timeout: 3600
provider_instance_url: https://www.openscientist.io
provider_job_id: e63c2723-bea1-4936-ba72-9572da3996be
provider_job_url: https://www.openscientist.io/job/e63c2723-bea1-4936-ba72-9572da3996be
run_metadata:
  job_id: e63c2723-bea1-4936-ba72-9572da3996be
citation_count: 8
reference_validation:
  total_references: 10
  verified: 10
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 1
  quotes_valid: 0
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:41165327
  relevance_assessed: 10
  on_topic: 0
  needs_review: true
  validator_version: 0.9.1
artifact_count: 26
artifact_sources:
  openscientist_artifacts_zip: 26
artifacts:
- filename: final_report.html
  path: openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_evidence_matrix.csv
  path: openscientist_artifacts/provenance_evidence_matrix.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist evidence matrix
- filename: provenance_go_decision_table.csv
  path: openscientist_artifacts/provenance_go_decision_table.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist go decision table
- filename: provenance_intact_interaction_audit.csv
  path: openscientist_artifacts/provenance_intact_interaction_audit.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist intact interaction audit
- filename: provenance_lotus_interface_conservation.csv
  path: openscientist_artifacts/provenance_lotus_interface_conservation.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist lotus interface conservation
- filename: provenance_mut15_exposed_hydrophobic_surface.csv
  path: openscientist_artifacts/provenance_mut15_exposed_hydrophobic_surface.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist mut15 exposed hydrophobic surface
- filename: provenance_mutator_subunit_conservation.csv
  path: openscientist_artifacts/provenance_mutator_subunit_conservation.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist mutator subunit conservation
- filename: provenance_plot_1.json
  path: openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_7.json
  path: openscientist_artifacts/provenance_plot_7.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_7.png
  path: openscientist_artifacts/provenance_plot_7.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_8.json
  path: openscientist_artifacts/provenance_plot_8.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
- filename: provenance_plot_8.png
  path: openscientist_artifacts/provenance_plot_8.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
- filename: provenance_quickgo_mutator_annotations.csv
  path: openscientist_artifacts/provenance_quickgo_mutator_annotations.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist quickgo mutator annotations
---

## Question

# AIGR Gene Hypothesis Deep Research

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


## Output

# MUT-15 (Q22061, C. elegans): fold, activity and curation leads

Hypothesis slug: `kgap-mut15-fold-and-activity`
Source: `genes/worm/mut-15/mut-15-ai-review.yaml`, free-text focus
Target: *Caenorhabditis elegans* mut-15 / rde-5 / T01C3.8, UniProt Q22061, NCBITaxon:6239
All database and web retrievals dated 2026-12-22.

## Summary

The seed hypothesis asks whether structure prediction can find a fold in a protein that
sequence searches call featureless, and anticipates that the honest answer may be "no fold,
no binding activity, molecular function unassigned". That expectation is wrong on the first
count and out of date on the second. MUT-15 is 72.8% ordered by AlphaFold pLDDT and is built
from two tandem RecA-like domains in the canonical SF2 helicase arrangement. Foldseek
TM-align gives TM = 0.666 to 0.685 for residues 48-285 against the RecA1 domains of eIF4A1,
Dbp5, DDX52, DDX41 and DDX5, and TM = 0.706 to 0.765 for residues 327-517 against the RecA2
domains of Vasa, DDX3X, DDX53, DDX41 and DDX6. CATH has already assigned both segments to
superfamily 3.40.50.300. The fold assignment is not marginal, and it is reproducible from
public data in a single afternoon.

The fold carries none of its chemistry. The minimal Walker A pattern `GK[ST]` does not occur
once in 541 residues, and DEAD, DExD/H, SAT, PTRELA and the motif VI arginine finger are all
absent, while the human DDX3X control scores every one of them. Structural alignment maps the
DDX3X DEAD motif onto MUT-15 **NNAE (225-228)** and AQTGSGKT onto IHSGPNHE (106-113). MUT-15 is
a pseudohelicase. The practical consequence for curation is that GO:0003724 RNA helicase
activity, GO:0004386 helicase activity and GO:0005524 ATP binding should be actively blocked,
since any pipeline keyed on the fold will propose them.

What MUT-15 does instead is bind protein. A 2026 reconstitution study (Busetto et al., bioRxiv
DOI `10.64898/2026.09.04.749402`) purified a five-subunit complex containing MUT-15 and mapped
direct interfaces: NYN-1 helix α1 (88-111) into a hydrophobic groove on MUT-15 RecA1, and
MUT-16 eLOTUS1 (116-235) onto MUT-15 RecA2 in the Oskar/Vasa manner, with MUT-15 binding
remodelling the autoinhibited RDE-8/NYN-1 nuclease and licensing RDE-8 cleavage. Two
independent analyses run here qualify that model without using its data. The 25 Oskar-contacting
residues of Vasa RecA2 all align onto MUT-15, yet 0 of 25 are identical and only 4 of 25 keep
residue class, significantly below MUT-15's own aligned background (Fisher one-sided
p = 0.0013), while human DDX4 retains the surface at 72% class and 56% identity. Homology
transfer from the Oskar-Vasa paradigm is therefore unavailable. The same site, however, is
where MUT-15 concentrates its exposed hydrophobic residues, including the largest hydrophobic
patch in the whole protein (hypergeometric p = 7.05e-03), which is the signature of a
co-evolved interface and supports the binding-mode claim from outside the preprint. The RNA
arm stays unresolved: surface basicity does not discriminate 6 measured RNA binders from 8
non-binders (all p ≥ 0.09, with the two near-significant trends running the wrong way), and no
CLIP, RIP or proteome-wide RNA-interactome dataset for *C. elegans* that could have detected
MUT-15 was retrieved. On the same date IntAct returned zero interaction records for Q22061 and
QuickGO returned one annotation in total, GO:1990633 mutator focus.

## Executive judgment

<i class="fa-solid fa-circle-xmark"></i> **Refuted on its central premise; the underlying question is now answered.**

1. <i class="fa-solid fa-circle-check"></i> **A fold can be assigned, confidently.** MUT-15 is
   72.8% ordered (AlphaFold pLDDT ≥ 70, smoothed) in four segments, 87-158, 168-308, 335-393
   and 403-524, built from two tandem RecA-like domains. TM = 0.67-0.69 for RecA1 and
   0.71-0.77 for RecA2 against DEAD-box helicase cores, all above the TM = 0.5 same-fold
   threshold, with the RecA2 values in the strong range. CATH already holds
   `af_Q22061_48_285_3.40.50.300` and `af_Q22061_327_517_3.40.50.300`.
2. <i class="fa-solid fa-circle-xmark"></i> **The fold carries none of its chemistry.** Every
   SF2 catalytic motif is gone. MUT-15 is a pseudohelicase, and the negative is as firm as the
   positive fold call.
3. <i class="fa-solid fa-circle-check"></i> **The adaptor hypothesis is no longer open.** A
   five-subunit reconstitution with interface-directed pull-downs gives direct binding evidence
   for MUT-15 with NYN-1 and with MUT-16, and places MUT-15 as the physical hub of the complex.
   The binding is allosterically productive: it licenses RDE-8 catalysis.
4. <i class="fa-solid fa-circle-question"></i> **RNA binding is unresolved and must not be
   annotated.** MUT-15 has the most basic surface in a 14-protein panel, but basicity has no
   class resolution in that panel, so the basic patch carries no information. The dataset that
   could detect MUT-15 on RNA has not been run in *C. elegans* at proteome scale.
5. <i class="fa-solid fa-scale-balanced"></i> **The Oskar-Vasa analogy does not travel, but the
   site is still a binding site.** All 25 Vasa interface positions align onto MUT-15 and none is
   retained (p = 0.0013), so no annotation can be transferred by homology. That same site holds
   the largest exposed hydrophobic patch in the protein (p = 7.1e-03). Same structural site,
   same chemical character, entirely different residues.
6. <i class="fa-solid fa-database"></i> **The curated record is empty, which is a retrieval
   result and not a verdict.** IntAct holds zero interaction records of any detection method for
   Q22061, while the same worm two-hybrid screens produced records for MUT-16, NYN-2,
   MUT-2/RDE-3 and MUT-7. QuickGO gives MUT-15 one annotation across all three aspects and no
   molecular function term. Every recommendation below is a change against an empty MF baseline.

<i class="fa-solid fa-triangle-exclamation"></i> **Caveat that matters most for curation:** the
decisive biochemistry is in a preprint with no PMID, no PDB deposition and no IMEx curation.
The structural, motif, interface-erosion and surface conclusions were reproduced here
independently from public data and do not depend on that preprint. The interface-erosion test
shows that homology transfer cannot be used as a substitute while the preprint is in review.

## Key findings

### MUT-15 is a tandem RecA-like fold protein, not a featureless one

Q22061 is 541 residues (UniProt TrEMBL, sequence version 2, CRC64 93744646B689E6EB), and the
AlphaFold model AF-Q22061-F1 v6 carries an identical sequence, so the model and the UniProt
record agree. pLDDT has mean 73.8 and median 80.2, with 15.2% of residues very high (≥ 90),
51.2% confident (70-90), 22.0% low (50-70) and 11.6% very low (< 50). Applying a 9-residue
smoothing window, a ≥ 30-residue minimum segment and closure of gaps ≤ 8 gives 394 of 541
residues (72.8%) ordered in four segments: 87-158, 168-308, 335-393 and 403-524. FoldIndex with
a 51-residue window (Prilusky 2005 formula) independently gives 35.1% disordered, concordant
with the pLDDT call. Shannon-entropy low complexity over a 12-residue window puts 42.1% of the
protein below 2.9 bits in eleven segments (1-12, 50-57, 126-139, 154-168, 170-177, 193-205,
315-324, 339-348, 352-371, 373-384, 526-541). Composition: Q+N is 8.1%, so MUT-15 is not
Q/N-rich in the way its partner MUT-16 is; K+R is 15.2%, D+E is 11.3%, and net charge is +21.

{{figure:plot_1.png|caption=Sequence-level description of MUT-15 (Q22061): amino-acid composition, Shannon-entropy low-complexity segments, FoldIndex disorder, and the pLDDT-based delimitation of four ordered segments covering 72.8% of the protein.}}

Foldseek 3Di+AA search of the full-length model against PDB100, CATH50, AFDB-SwissProt and
AFDB50 returns SF2 DEAD-box helicase cores at the top of every list: 4d25 (*Bombyx mori* Vasa
E339Q with RNA and AMPPNP, E = 5.6e-15), 7liu (human DDX3X with an ATP analogue, E = 2.7e-14),
6uv3 (DDX17, E = 3.4e-14), then 5e7m, 5e7i and 2i4i (DDX3X catalytic core), 2db3 (*Drosophila*
Vasa), 4lk2 (yeast Prp5) and 6y53/6y5q (human 17S U2 snRNP). TM-align mode on the isolated
domains gives the scores in the table below.

| Query segment | Target | TM-score |
|---|---|---|
| RecA1, 48-285 | yeast eIF4A N-terminal domain, 1qva_A | 0.685 |
| RecA1, 48-285 | human Dbp5, 3fhc | 0.685 |
| RecA1, 48-285 | DDX52, 3dkp | 0.677 |
| RecA1, 48-285 | DDX41 DEAD domain, 5gvr | 0.672 |
| RecA1, 48-285 | DDX5, 3fe2 | 0.669 |
| RecA1, 48-285 | planarian DjVLGB RecA-N, 1wrb | 0.666 |
| RecA2, 327-517 | *Drosophila* Vasa RecA-C in the Oskar LOTUS complex, 5nt7_D | 0.765 |
| RecA2, 327-517 | DDX3X helicase domain, 2jgn | 0.756 |
| RecA2, 327-517 | DDX53, 8kca | 0.738 |
| RecA2, 327-517 | DDX41, 2p6n | 0.733 |
| RecA2, 327-517 | DDX6 RecA-C in the CNOT1 complex, 4crw | 0.706 |

The contrast with sequence-based searching is complete. The InterPro REST endpoint
`entry/all/protein/uniprot/Q22061` returns HTTP 204 No Content, which is the result and not an
error: zero InterPro, Pfam, SMART, PROSITE, Gene3D or PANTHER matches. UniProt lists no sequence
features and no domain cross-references. So "no recognizable domains" is a true statement about
sequence methods and a false statement about the protein.

### Every SF2 catalytic motif is absent

A direct regular-expression scan of all 541 residues, with human DDX3X (O00571) as positive
control, finds nothing. The Walker A / motif I pattern `[AG]xxxxGK[ST]` is absent, and so is the
minimal relaxed form `GK[ST]`, which occurs zero times anywhere in the protein; DDX3X has
AQTGSGKT at 224. Motif II (DEAD) is absent, as is the relaxed DExD/H pattern; DDX3X has DEAD at
347. Motif III (SAT) is absent; DDX3X has SAT at 382. Motif Ia (PTRELA) is absent. Motif VI
(`[HQ]R.GR.GR`) is absent; DDX3X has HRIGRTGR at 527.

Mapping the same positions through the Foldseek structural alignment to DDX3X (7liu chain B,
which aligns MUT-15 45-516 to DDX3X 35-440 over 506 columns) shows what sits at each catalytic
position instead.

| Motif | DDX3X | MUT-15 equivalent |
|---|---|---|
| Q motif | PVQ | TLQ (85-87) |
| I, Walker A | AQTGSGKT | IHSGPNHE (106-113) |
| Ia | PTREL | TDGKR (142-146) |
| Ib | TPGR | SFKK (194-197) |
| II, Walker B | DEAD | **NNAE (225-228)** |
| III | SAT | SVA (263-265) |
| VI | HRIGRTGR | METELQNL (465-472) |

Not one catalytic position is conserved. There is no P-loop to bind ATP, no Walker B
carboxylates to coordinate Mg2+, no SAT motif to couple hydrolysis to unwinding and no arginine
finger. The identical NNAE observation is reported independently by Busetto et al. 2026, who
reached the pseudohelicase conclusion by the same route.

{{figure:plot_3.png|caption=Consolidated structural provenance for MUT-15: ordered-segment architecture, Foldseek TM-scores against DEAD-box RecA1 and RecA2 domains, the catalytic motif degeneracy table with the DDX3X control, the RNA-binding surface-charge proxy test, and the conservation range.}}

### Surface basicity does not discriminate RNA binders, so the basic patch is uninformative

Shrake-Rupley solvent accessibility was implemented from scratch (92-point Fibonacci sphere,
1.4 Å probe, VDW radii C 1.70, N 1.55, O 1.52, S 1.80) and relative SASA computed against the
Tien et al. 2013 Gly-X-Gly maxima, because Biopython is unavailable in the executor. Residues
count as exposed at RSA > 0.25 with pLDDT ≥ 70. The basic patch is the largest connected
component of exposed Arg/Lys with CA-CA linkage under 12 Å.

MUT-15 is the most basic protein in the panel on every measure: exposed K+R 32.1% of exposed
ordered residues, exposed D+E 19.8%, surface net charge +16, largest basic patch 23 residues,
whole-protein net charge +21. That looks like an RNA binder until the proxy is calibrated.

| Measure | RNA binders (n=6) | Non-binders (n=8) | U | p | rank-biserial r |
|---|---|---|---|---|---|
| Exposed K+R, % | 21.43 | 22.64 | 20 | 0.605 | -0.19 |
| Surface net charge | -3.00 | +5.00 | 10 | 0.092 | -0.56 |
| Largest basic patch | 8.00 | 11.75 | 10 | 0.091 | -0.56 |
| Whole-protein net charge | 0.00 | -2.25 | 28 | 0.650 | +0.17 |

The RNA binders are DDX3X, eIF4A1, hnRNPA1, hnRNPA2B1, hnRNPH1 and ELAVL1/HuR; the non-binders
are GAPDH, ENO1, TPI1, PGK1, LDHA, LDHB, PKM and BiP/HSPA5. No measure separates the groups at
p < 0.05, and the two near-significant trends run in the wrong direction, with the non-RNA
controls more basic than the RNA binders. DDX3X, a bona fide RNA helicase, has the most acidic
surface in the panel at net -21. MUT-15 is an outlier against both groups alike (basic patch
z = +7.5 versus RNA binders, z = +2.8 versus non-binders), so its extreme position carries no
class information.

{{figure:plot_2.png|caption=Surface basicity fails to separate six measured RNA binders from eight non-binders on four independent measures (all p ≥ 0.09, two near-significant trends running the wrong way). MUT-15 is the most basic protein in the panel but sits outside both groups, so its basic patch carries no class information.}}

### The Vasa eLOTUS-binding surface is eroded in MUT-15

The reference interface is PDB 5NT7: *Drosophila melanogaster* Vasa RecA2 (chains B and D,
residues 465-623) bound to the Oskar LOTUS domain (chains A and C). Vasa residues with any heavy
atom within 4.5 Å of the LOTUS chain number 25, an identical set in both copies: 474, 475, 478,
500, 503, 504, 506, 507, 508, 510, 511, 512, 513, 516, 517, 518, 520, 521, 522, 523, 524, 527,
528, 531, 540. Each query model was submitted to Foldseek in TM-align mode, the 5nt7 chain-D hit
taken, and its alignment strings walked to build an exact residue-to-residue map; the Foldseek
target sequence was verified identical to the observed sequence of 5NT7 chain B (153 residues)
before mapping, so the index-to-author-numbering correspondence is exact rather than assumed.

Fold similarity is matched across the three queries, which makes the comparison controlled:
TM = 0.578 (DDX4), 0.583 (DDX3X), 0.582 (MUT-15), and all 25 interface positions align in all
three.

| Protein | Interface same class | Interface identical | Background class | Background identity | Fisher one-sided p(less) |
|---|---|---|---|---|---|
| Human DDX4/VASA (Q9NQI0) | 72% | 56% | 74% (n=128) | 59% | 0.496 |
| Human DDX3X (O00571) | 48% | 44% | 73% (n=127) | 52% | 0.0138 |
| **MUT-15 (Q22061)** | **16%** | **0% (0/25)** | 50% (n=128) | 19% | **0.0013**, OR 0.19 |

The substitutions, Vasa to MUT-15, are K474S, Y475T, R478L, R500E, D503I, F504R, A506M, S507M,
F508Y, S510R, E511L, K512M, E513R, T516I, T517H, S518K, H520T, G521T, D522C, R523D, L524S,
Q527D, R528V, A531R and M540L. Only A506M, F508Y, G521T and M540L keep residue class. Vasa
contributes 7 hydrophobic residues to this interface and MUT-15 has 11 hydrophobic residues at
the same positions, so the surface was rebuilt and not polar-ised.

{{figure:plot_4.png|caption=The 25 Oskar-contacting residues of Drosophila Vasa RecA2 (PDB 5NT7) mapped onto MUT-15 through the TM-align alignment. All 25 positions align, none is identical, and only 4 keep residue class, significantly below MUT-15's own aligned background (Fisher one-sided p = 0.0013).}}

{{figure:plot_5.png|caption=Calibration controls for the interface test at matched fold similarity (TM 0.578-0.583). Human DDX4/VASA retains the Oskar-contacting surface exactly as well as the rest of its fold (72% class, 56% identity, p = 0.496); DDX3X is partly eroded (p = 0.0138); MUT-15 is fully eroded.}}

### The exposed hydrophobic surface concentrates at that same RecA2 site

Running the same SASA machinery with the hydrophobic set AVLIMFWYC and a 10 Å patch linkage
gives four results. MUT-15 has 359 ordered residues, 131 exposed and 21 exposed hydrophobic
(16.0% of the exposed surface), with a largest connected patch of 4 residues (384, 388, 389,
392). Controls computed identically: DDX3X 23 exposed hydrophobic (14.5%), patch 5; eIF4A1 23
(16.9%), patch 6; DDX4 31 (19.5%), patch 6. MUT-15 is at or below the controls on every measure,
so there is no unusually large exposed hydrophobic surface anywhere on it.

The distribution is skewed. Of the 21 exposed hydrophobic residues, 13 are in RecA2 (327-517), 5
in RecA1 (48-285) and 3 in linkers or termini, against an almost equal split of exposed residues
overall (RecA2 60, RecA1 59). Fisher exact gives OR = 2.99, p = 0.071, a trend. The 5 RecA1
residues (Y91, F114, L155, M209, L251) are scattered and form no patch.

Five of the 21 (I384, M388, Y389, L392, C411) fall within the 25 MUT-15 positions that align to
the Oskar-contacting residues of Vasa. Hypergeometric enrichment against the 359 ordered
residues gives p = 7.05e-03, and the single largest hydrophobic patch in the whole protein lies
entirely inside this set.

Per-residue conservation computed from Foldseek pairwise alignments to the five *Caenorhabditis*
orthologues in AFDB50 shows no selective constraint on the exposed surface: buried core 0.446
(n=228), all exposed 0.212 (n=131), exposed hydrophobic 0.212 (n=21), other exposed 0.212
(n=110); Mann-Whitney one-sided greater U = 1118, p = 0.602, rank-biserial r = -0.03. The
eLOTUS-equivalent positions average 0.332, between the exposed and buried means.

<i class="fa-solid fa-triangle-exclamation"></i> Power limits, stated plainly: a groove that
binds a single amphipathic helix needs only a handful of residues, and every protein tested here
tops out at a patch of 4 to 6, so this metric cannot resolve a helix-binding groove and does not
refute one. The conservation test uses five orthologues at 20-37% identity and exposed residues
are poorly conserved throughout, so its power to detect a constrained surface is low.

{{figure:plot_7.png|caption=MUT-15's exposed hydrophobic residues against DDX3X, eIF4A1 and DDX4 controls: no unusual total surface, a skew toward RecA2 (13 of 21 versus 5 on RecA1), significant overlap with the eLOTUS-equivalent positions (hypergeometric p = 7.05e-03), and no selective conservation across five Caenorhabditis orthologues (p = 0.602).}}

### The Mutator complex is a nematode-specific assembly of partly ancient enzymes

Each subunit's AlphaFold DB v6 model was searched against AFDB50 in 3Di+AA mode with a 1000-hit
ceiling, hits ranked by sequence identity over the structural alignment, and the top 200 per
subunit classified by NCBI lineage retrieved in batch from the UniProt taxonomy endpoint.
Species were counted at ≥ 25% identity.

| Subunit | Accession | Total hits | Caenorhabditis | Other Nematoda | Outside Nematoda | Best non-nematode hit |
|---|---|---|---|---|---|---|
| MUT-15 | Q22061 | 1000 | 3 | 0 | 0 | *Phaeodactylum tricornutum* 17.0% |
| MUT-16 | O62011 | 4 | 3 | 0 | 0 | Bathyarchaeota archaeon 13.1% (E=4.7, n.s.) |
| NYN-1 | O18125 | 35 | 9 | 1 | 0 | Actinomycetes bacterium 13.7% |
| NYN-2 | Q9NA28 | 143 | 9 | 2 | 0 | *Artemia franciscana* 19.1% |
| MUT-14 | Q17978 | 1000 | 1 | 0 | 4 | *Klebsiella pneumoniae* 28.7% |
| RDE-8 | Q23342 | 1000 | 10 | 5 | 1 | Acidobacteriota bacterium 25.0% |
| MUT-7 | P34607 | 1000 | 11 | 14 | 10 | *Symbiodinium necroappetens* 28.7% |
| MUT-2/RDE-3 | O44768 | 1000 | 11 | 30 | 31 | *Culex quinquefasciatus* 28.9% |

The gradient is monotonic with catalytic content. MUT-2/RDE-3, a PAP-associated
nucleotidyltransferase, reaches 31 non-nematode species spanning insects, molluscs, cnidarians,
arachnids and plants. MUT-7, an RNase D-like exonuclease, reaches 10 including dinoflagellates
and a plant. RDE-8 and the NYN proteins are nematode-confined at this threshold, though their
Zc3h12a/Regnase-like NYN domain is recognisable in bacteria. MUT-15 and MUT-16 reach no species
outside *Caenorhabditis* at all. MUT-16 returned only 4 structural hits in the entire AFDB50
database, which fits its Q/N-rich composition leaving almost no foldable surface to search on.
MUT-15 returned the full 1000-hit ceiling, but those hits are generic DEAD-box helicases rather
than orthologues, which is why its identity tier collapses to 3 species.

For MUT-15 alone, the tiers are: ≥ 30% identity, *C. remanei* A0A6A5G750 (35.5% over 535 aligned
residues, E = 2.1e-46) and A0A261A1K1 (36.6% over 437), *C. tropicalis* A0A1I7U896 (33.3% over
534); 20-30%, *C. nigoni* A0A2G5TMS3 (25.0% over 351) and *C. angaria* A0A9P1N551 (20.2% over
537). UniProt gene-name search for "mut-15" returns only *C. elegans* Q22061 and E1B6U1,
*C. briggsae* A8XDK3 and *C. remanei* E3NCK2. Of the 978 hits below 15% identity, only 29 (3%)
are nematode, and 271 of the top 300 descriptions contain "helicase".

<i class="fa-solid fa-triangle-exclamation"></i> Method caveat: Foldseek identity is computed
over a structural alignment and AFDB50 is clustered at 50% identity, so these are relative reach
measures and not a substitute for a curated orthology group. The 25% threshold is a convention.
`data.orthodb.org` returned HTTP 200 for group 5871268at2759 with a payload the parser could not
resolve, and the EBI HMMER phmmer REST endpoint returned HTTP 405, so neither was usable.

{{figure:plot_6.png|caption=Taxonomic reach of all eight Mutator/CPUG subunits by Foldseek AFDB50 search with NCBI lineage classification. The scaffolds MUT-15 and MUT-16 reach no species outside Caenorhabditis, while the catalytic subunits MUT-2/RDE-3 and MUT-7 reach dozens of non-nematode species.}}

### The curated record for MUT-15 is empty

IntAct via the EBI PSICQUIC MITAB endpoint returns 0 records for Q22061. Record counts for the
rest of the complex: MUT-16 3, NYN-2 2, MUT-7 2, MUT-2/RDE-3 1, RDE-8 0, NYN-1 0, MUT-14 0. All
8 records are yeast two-hybrid, MI:0018 (two hybrid) three times for MUT-16 from
[PMID: 23549480](https://pubmed.ncbi.nlm.nih.gov/23549480/) and doi 10.1016/j.cell.2012.11.042,
MI:0398 (pooling approach) and MI:0397 (array) for NYN-2 and MUT-7 from
[PMID: 19123269](https://pubmed.ncbi.nlm.nih.gov/19123269/), and MI:0398 for MUT-2/RDE-3 from
[PMID: 14704431](https://pubmed.ncbi.nlm.nih.gov/14704431/). Interaction type is MI:0915
physical association throughout, and none of the 8 pairs two Mutator subunits with each other.

QuickGO annotation search over the same eight accessions returned 65 annotation records. MUT-15
has exactly one annotation across all three aspects: GO:1990633 mutator focus, cellular
component, IDA, [PMID: 22713602](https://pubmed.ncbi.nlm.nih.gov/22713602/), assigned by WB. It
has zero molecular function terms. Distinct MF terms per subunit: MUT-7 6, MUT-14 6, RDE-8 2,
MUT-16 1, MUT-2/RDE-3 1, MUT-15 0, NYN-1 0, NYN-2 0. The only IPI-coded annotations anywhere in
the complex are two GO:0005515 protein binding terms on MUT-7, both pointing to MUT-8/RDE-2.

STRING v12's physical subnetwork for T01C3.8 has a single physical edge, mut-15 to mut-16, score
0.88 with experimental subscore 0.880; nyn-1 (0.823), nyn-2 (0.819), rde-8 (0.816), mut-2
(0.899) and mut-14 (0.919) all have experimental subscore 0.000 and rest on text mining. The
WormBase REST interactions widget returned HTTP 403 and could not be used.

RCSB Search API v2 returns 0 PDB entries for MUT-15, MUT-16, MUT-14, MUT-2/RDE-3, NYN-1, NYN-2
and RDE-8. MUT-7 has one: **8Q66**, *Crystal Structure of the C. elegans MUT-7 MUT-8 CTD complex*,
X-ray, released 2024. The RDE-8/NYN-1 structure and the CPUG+ reconstitution from the 2026
preprint have no released deposition, so their claims cannot be inspected at coordinate level.

<i class="fa-solid fa-magnifying-glass"></i> This is an absence in the record and not a
demonstrated absence of binding. MITAB carries only positives, so whether MUT-15 was a bait or
prey clone in those screens and scored negative, or was never tested, cannot be read from the
records.

{{figure:plot_8.png|caption=Curated evidence coverage across the eight Mutator subunits on 2026-12-22: IntAct record counts, distinct GO molecular function terms, and experimentally coded GO annotations. MUT-15 has zero IntAct records and zero MF terms despite being the subunit the 2026 reconstitution places at the centre of the complex.}}

## Evidence matrix

| Citation | Evidence type | Stance | Claim tested | Key finding | Context | Confidence and limits |
|---|---|---|---|---|---|---|
| Busetto V, Brehm M, Sgromo A, Mager M, Pshanichnaya L, Becker E, Ketting RF, Ameres S, Falk S. bioRxiv 2026, DOI 10.64898/2026.09.04.749402, Europe PMC PPR1315028 | Direct assay: reconstitution, crystallography, XL-MS, pull-down | Supports and supersedes the seed | What MUT-15 is and what it binds | "We identify MUT-15 as a catalytically inactive DEAD-box-like pseudohelicase." RDE-8, NYN-1, MUT-15 and MUT-2 co-expressed with MUT-16(91-374) in insect cells gave a homogeneous five-subunit complex (CPUG+); XL-MS "positioned MUT-15 as the central interaction hub". NYN-1 α1 (88-111) binds directly in a hydrophobic groove on MUT-15 RecA1; BL1 (128-143) and BL2 (271-278) pack on a complementary RecA1 surface. Pull-downs: ΔNYN-1(1-84) still binds MUT-15(52-541)/MUT-16(91-374), ΔNYN-1(1-114) abolishes it. MUT-16 eLOTUS1 (116-235) binds MUT-15 RecA2, "closely resembling the interaction between the eLOTUS domain of Oskar and the RecA2 domain of the DEAD-box ATPase Vasa". MUT-2 contacts RecA2 and the N-terminus. MUT-15 "remodels the nuclease module, licensing RDE-8 activity upon complex assembly" | Recombinant *C. elegans* proteins, insect cells and *E. coli*, in vitro | High for the biochemistry. Preprint, no PMID; no PDB accession retrieved; peer review pending |
| [PMID: 41165327](https://pubmed.ncbi.nlm.nih.gov/41165327/) (mBio 2025); preprint [PMID: 40672296](https://pubmed.ncbi.nlm.nih.gov/40672296/). Lowe, Shukla, Kennedy | Interaction plus mutant phenotype | Supports | Does MUT-15 bridge the cleaving and pUGylating enzymes in vivo | "MUT-15 is critical for viral pUGylation because it interacts with RDE-3 and the NYN domain-containing endonuclease RDE-8, thus bridging the enzymes that cleave and pUGylate viral RNA" | *C. elegans*, Orsay virus infection | Medium-high. The assay format behind "interacts" was not verified beyond the abstract in this run |
| [PMID: 22713602](https://pubmed.ncbi.nlm.nih.gov/22713602/), Phillips et al. 2012 | Localization | Qualifies | Where MUT-15 is | Source of the only GO annotation on Q22061: GO:1990633 mutator focus, IDA (ECO:0000314), assigned by WB | *C. elegans* germline, perinuclear | High |
| [PMID: 21245313](https://pubmed.ncbi.nlm.nih.gov/21245313/), Zhang et al. 2011 | Mutant phenotype, small RNA sequencing | Supports BP only | Is mut-15 required for small RNA pathways | mut-15 tested among mutator-class genes across 22G and 26G siRNA pathways; "less critical roles for mut-8, mut-14, and mut-15" in the ERGO-1 class 26G pathway | *C. elegans* | High for BP; says nothing about molecular activity |
| This analysis: Foldseek 3Di+AA and TM-align vs PDB100, CATH50, AFDB-SwissProt, AFDB50 | Computational, structural | Refutes the seed premise | Can a fold be assigned | Tandem RecA1-RecA2. RecA1 48-285: TM 0.685 (eIF4A1 1qva_A), 0.685 (Dbp5 3fhc), 0.677 (DDX52 3dkp), 0.672 (DDX41 5gvr). RecA2 327-517: TM 0.765 (Vasa RecA2 in 5nt7_D), 0.756 (DDX3X 2jgn), 0.733 (DDX41 2p6n), 0.706 (DDX6-CNOT1 4crw). PDB100 E-values 5.6e-15 to 1.6e-12. CATH50 already holds af_Q22061_48_285_3.40.50.300 and af_Q22061_327_517_3.40.50.300 | AlphaFold AF-Q22061-F1 v6; model sequence identical to UniProt (541 aa, CRC64 93744646B689E6EB) | High. Independently reproduced by Busetto et al., who also used Foldseek |
| This analysis: motif scan with DDX3X (O00571) control | Computational, sequence and structure | Refutes helicase and ATPase activity | Are the catalytic residues present | `GK[ST]` absent from all 541 residues; DEAD, DExD/H, SAT, PTRELA and `[HQ]RxGRxGR` all absent, while DDX3X scores AQTGSGKT(224), DEAD(347), SAT(382), HRIGRTGR(527). Structural alignment maps DDX3X DEAD onto MUT-15 **NNAE (225-228)**, AQTGSGKT onto IHSGPNHE (106-113), PTREL onto TDGKR (142-146), TPGR onto SFKK (194-197), SAT onto SVA (263-265), HRIGRTGR onto METELQNL (465-472) | In silico | High. The NNAE substitution is reported independently by Busetto et al. |
| This analysis: InterPro REST `entry/all/protein/uniprot/Q22061` | Database | Qualifies | Is MUT-15 featureless to sequence methods | HTTP 204 No Content: zero InterPro, Pfam, SMART, PROSITE, Gene3D, PANTHER matches. UniProt lists no sequence features and no domain cross-references | Database query | High |
| This analysis: Shrake-Rupley surface charge, 6 RNA binders vs 8 non-binders | Computational | Fails to support RNA binding | Does basic-patch analysis argue for RNA binding | MUT-15 surface net charge +16, exposed K+R 32.1%, largest 12 Å-linked basic patch 23 residues, all panel maxima. The proxy has no class resolution: exposed K+R p=0.605, surface net charge p=0.092 (r=-0.56), basic patch p=0.091 (r=-0.56), whole-protein net charge p=0.650. Non-RNA controls are if anything more basic; DDX3X has the most acidic surface (-21) | AlphaFold models of all 15 proteins | High for the negative. Panel n=14; AlphaFold monomer surfaces |
| This analysis: IntAct REST, IntAct PSICQUIC MITAB across all 8 subunits, QuickGO annotation search, STRING v12, WormBase REST | Database retrieval | Qualifies: the adaptor hypothesis has no database-level support | Do binary interaction records exist for MUT-15 with MUT-16, RDE-8, NYN-1 or NYN-2 | IntAct `findInteractions/Q22061` totalElements = 0; PSICQUIC MITAB 0 lines. Rest of the complex: MUT-16 3, NYN-2 2, MUT-7 2, MUT-2/RDE-3 1, RDE-8 0, NYN-1 0, MUT-14 0. **All 8 are yeast two-hybrid** (MI:0018, MI:0397, MI:0398), type MI:0915, from PMID:19123269, PMID:14704431, PMID:23549480 and doi 10.1016/j.cell.2012.11.042; none pairs two Mutator subunits. QuickGO: MUT-15 carries **one annotation across all three aspects**, GO:1990633 CC IDA PMID:22713602, zero MF terms. MF terms per subunit: MUT-7 6, MUT-14 6, RDE-8 2, MUT-16 1, MUT-2/RDE-3 1, MUT-15 0, NYN-1 0, NYN-2 0. The only IPI annotations are two GO:0005515 on MUT-7. STRING physical network: one edge, mut-15-mut-16, experimental subscore 0.880; all others 0.000. WormBase REST HTTP 403 | Curated interaction and annotation databases, 2026-12-22 | High as a retrieval result, and an absence in the record rather than a demonstrated absence of binding. MITAB carries only positives |
| This analysis: Foldseek TM-align of AlphaFold models onto PDB 5NT7 | Computational, structural | Qualifies | Can the Oskar-Vasa eLOTUS analogy support a MUT-15 annotation by homology | Fold similarity held constant (TM 0.578 DDX4, 0.583 DDX3X, 0.582 MUT-15; all 25 Vasa interface positions aligned in all three). DDX4 retains the surface at 72% class and 56% identity against its background of 74%/59% (p(less)=0.496). DDX3X is partly eroded, 48%/44% vs 73%/52%, p=0.014. MUT-15 is fully eroded, 16% class and **0/25 identical**, background 50%/19%, p=0.0013, OR=0.19 | AlphaFold v6 models vs the 5NT7 crystal structure; 4.5 Å heavy-atom contacts, identical interface in both copies | High for the measurement. Does not refute the preprint's AlphaFold3 + XL-MS claim, since a co-evolving pair can rebuild an interface while keeping the binding mode. It removes homology transfer as an independent line of support |
| This analysis: Shrake-Rupley SASA plus 5 *Caenorhabditis* orthologue alignments | Computational, structural | Qualifies: supports the RecA2 arm, fails to corroborate the RecA1 arm | Does MUT-15 carry a hydrophobic protein-binding groove, and where | 21 exposed hydrophobic residues (16.0% of exposed surface), largest patch 4. Controls: DDX3X 23 (14.5%) patch 5; eIF4A1 23 (16.9%) patch 6; DDX4 31 (19.5%) patch 6. Skewed to RecA2: 13 of 21 vs 5 in RecA1 against an equal exposed split (60 vs 59), Fisher OR=2.99, p=0.071. Five (I384, M388, Y389, L392, C411) fall in the 25 eLOTUS-equivalent positions, hypergeometric p=7.05e-03, and the largest patch lies entirely inside that set. Conservation: buried 0.446, all exposed 0.212, exposed hydrophobic 0.212, Mann-Whitney p=0.602 | AlphaFold v6 monomer models; RSA>0.25, pLDDT≥70, CA-CA<10 Å | High for the measurements. **Low power** for the specific claim: a groove binding one amphipathic helix needs few residues and all four proteins max out at 4-6, so the RecA1 result is a failure to corroborate, not a refutation |
| This analysis: QuickGO ontology service | Database | Qualifies | Is a more informative MF term available than GO:0008047 | GO:0008047 has 59 non-obsolete descendants, including GO:0170053 nuclease activator activity and its child **GO:0170054 ribonuclease activator activity**. No endoribonuclease-specific activator term exists, only the inhibitor GO:0060698 and the regulation terms GO:0060699 and GO:0060702. GO:0030674 has 99 descendants including the protein-RNA adaptor children GO:0140517 and GO:0160134, which require RNA binding MUT-15 has not been shown to have | Ontology query, 2026-12-22 | High. Ontology content only |
| This analysis: Foldseek AFDB50 sweep across all eight subunits with NCBI lineage classification | Computational, evolutionary | Qualifies | Is the Mutator complex restricted to nematodes | Species at ≥25% identity (Caenorhabditis / other Nematoda / outside): MUT-15 3/0/0, MUT-16 3/0/0, NYN-1 9/1/0, NYN-2 9/2/0, MUT-14 1/0/4, RDE-8 10/5/1, MUT-7 11/14/10, MUT-2/RDE-3 11/30/31. The gradient tracks catalytic content. MUT-16 returned only 4 structural hits in all of AFDB50 | AlphaFold v6 models vs AFDB50, 1000-hit ceiling, top 200 lineage-classified | High for relative reach. Foldseek identity is over a structural alignment and AFDB50 is 50%-clustered, so not a substitute for a curated orthology group |
| This analysis: RCSB Search API v2 | Database retrieval | Qualifies | Can the preprint's structural claims be inspected at coordinate level | 0 PDB entries for MUT-15, MUT-16, MUT-14, MUT-2/RDE-3, NYN-1, NYN-2 and RDE-8. One for MUT-7: **8Q66**, "Crystal Structure of the C. elegans MUT-7 MUT-8 CTD complex", X-ray, released 2024 | Structure database query, 2026-12-22 | High. 8Q66 is a useful precedent: one direct binary interface in this complex is already solved and deposited |
| [PMID: 31527589](https://pubmed.ncbi.nlm.nih.gov/31527589/), Theil, Imami, Rajewsky 2019 | Direct assay (method/dataset) | Qualifies | Does a *C. elegans* germline RNA-interactome dataset exist that could detect MUT-15 | vIPR is "an RNA-protein crosslink, RNA pulldown, and shotgun proteomics approach to identify proteins bound to selected mRNAs in C. elegans", applied to gld-1 and lin-41. It is transcript-targeted, not proteome-wide, and neither transcript is an RNAi or transposon target. No proteome-wide *C. elegans* RNA interactome capture study was retrieved | *C. elegans*, germline transcripts | High as a retrieval result. Establishes that the experiment capable of detecting MUT-15 on RNA has not been done, rather than done and negative |
| This analysis: Foldseek AFDB50 identity tiers; UniProt gene-name search | Structural and evolutionary | Qualifies | How far do orthologues reach | All 5 AFDB50 hits at ≥20% identity are *Caenorhabditis*: *C. remanei* (35.5% over 535 aa, E=2.1e-46; 36.6% over 437 aa), *C. tropicalis* (33.3% over 534 aa), *C. nigoni* (25.0%), *C. angaria* (20.2%). UniProt genes named mut-15: *C. elegans* Q22061/E1B6U1, *C. briggsae* A8XDK3, *C. remanei* E3NCK2. Of 978 hits below 15% identity only 29 (3%) are nematode, and 271 of the top 300 descriptions say "helicase" | AlphaFold DB UniProt50, 1000 hits | High |

## GO curation implications

All items are leads requiring curator verification.

| GO term | Aspect | Current status | Recommended action | Rationale |
|---|---|---|---|---|
| (baseline) | all | One annotation in total: GO:1990633 mutator focus, CC, IDA, PMID:22713602. Zero MF, zero BP (QuickGO, 2026-12-22) | **Correct as it stands**; every row below is a change against this baseline | A protein with no established activity should carry no MF term. The fold assignment made here does not change that, because a catalytically degenerate RecA fold is evidence against helicase and ATPase terms and is not evidence for any other activity |
| GO:1990633 mutator focus | CC | Present, IDA, PMID:22713602, by WB | **Retain** | Direct localization. Reinforced by MUT-15 being the physical hub of the complex that occupies those foci |
| GO:0030674 protein-macromolecule adaptor activity | MF | Absent | **Add as lead** (IPI, or IDA from the reconstitution) once the source is peer reviewed | MUT-15 binds NYN-1 through RecA1 and MUT-16 eLOTUS1 through RecA2, bridging the nuclease module to MUT-2 and the Mutator scaffold. More informative than bare GO:0005515 protein binding, which should not be the endpoint |
| **GO:0170054 ribonuclease activator activity** | MF | Absent. Confirmed live and non-obsolete in QuickGO, child of GO:0170053 under GO:0008047 | **Add as lead, in place of the generic GO:0008047** | MUT-15 binding remodels the autoinhibited RDE-8/NYN-1 heterodimer and licenses RDE-8 cleavage in vitro. This is an activity of MUT-15 itself, distinct from the complex's nuclease activity. RDE-8 is a ribonuclease, and no endoribonuclease-specific activator child exists, so GO:0170054 is the floor of the available ontology |
| ISS/ISA transfer from the Oskar-Vasa eLOTUS paradigm | MF | Not annotated | **Explicitly do not use** | 0/25 Oskar-contacting Vasa residues are retained in MUT-15 and only 4/25 keep residue class, below the aligned background (p=0.0013), while DDX4 retains the surface at 72%/56%. The binding mode may still be conserved, and the sequence basis for homology transfer is absent |
| GO:0003724 RNA helicase activity, GO:0004386 helicase activity | MF | Absent | **Do not add, and flag to block future transfer** | The fold is DEAD-box but motifs Q, I, Ia, Ib, II, III and VI are all absent. Once the pseudohelicase identification enters the literature, IEA/ISS pipelines keyed on the fold are the obvious over-annotation risk |
| GO:0005524 ATP binding | MF | Absent | **Do not add, and flag to block** | No P-loop. `GK[ST]` occurs nowhere in 541 residues |
| GO:0003723 RNA binding | MF | Absent | **Do not add** | Unresolved, not refuted. No CLIP/RIP/RNA-interactome dataset retrieved; the basic-surface proxy has no discriminating power |
| GO:0035194 regulatory ncRNA-mediated post-transcriptional gene silencing | BP | Absent from the UniProt record | **Add as lead** (IMP) | mut-15 is required for RNAi and for RdRP-dependent secondary 22G siRNA accumulation |
| GO:0032991 protein-containing complex, or a CPUG/Mutator-complex child | CC | Absent | **Consider** | MUT-15 is a stoichiometric subunit of the reconstituted five-subunit CPUG+ complex |

The free-text review section should be rewritten. "No recognizable domains" is true only of
sequence-based assignment and should be stated that way, followed by the structural result.

## Mechanistic scope

```dot
digraph mut15 {
  rankdir=LR;
  "MUT-16 scaffold\n(Q/N-rich, eLOTUS1 116-235)" -> "MUT-15 RecA2\n(327-517)" [label="direct bind"];
  "NYN-1 helix a1\n(88-111) + BL1/BL2" -> "MUT-15 RecA1\n(48-285)" [label="direct bind"];
  "MUT-2/RDE-3" -> "MUT-15 RecA2\n+ N-terminus" [label="AF3 + XL-MS", style=dashed];
  "MUT-15 RecA1\n(48-285)" -> "RDE-8/NYN-1 module\nremodelled" [label="licenses catalysis"];
  "RDE-8/NYN-1 module\nremodelled" -> "target mRNA cleaved";
  "target mRNA cleaved" -> "RDE-3 pUG tail";
  "RDE-3 pUG tail" -> "RdRP recruitment" -> "secondary 22G siRNA";
  "MUT-16 scaffold\n(Q/N-rich, eLOTUS1 116-235)" -> "perinuclear Mutator foci" [label="phase separation"];
  "MUT-15 RecA2\n(327-517)" -> "perinuclear Mutator foci" [style=dashed];
  "RNA binding by MUT-15" -> "target mRNA cleaved" [style=dashed, label="untested"];
}
```

**Direct activity of MUT-15.** Protein binding to NYN-1 (hydrophobic RecA1 groove, pull-down
mapped) and to MUT-16 eLOTUS1 (RecA2, AlphaFold3 plus crosslinks, corroborated here by the
hydrophobic-surface concentration at that site). Allosteric activation: binding remodels the
autoinhibited RDE-8/NYN-1 heterodimer and licenses RDE-8 cleavage, which is an activity of
MUT-15 and not of the complex taken as a whole.

**Not direct activity of MUT-15.** ATP binding, ATP hydrolysis, RNA unwinding, endoribonuclease
cleavage, pUGylation and siRNA synthesis are all absent or belong to other subunits. RNA binding
is untested. The requirement of mut-15 for RNAi and for 22G siRNA accumulation is a loss-of-function
consequence of a missing scaffold and must not be converted into an MF term.

**Localization.** Perinuclear Mutator foci, IDA. MUT-15 is recruited there by the B-C region of
MUT-16 and is in turn required to bring NYN-1, NYN-2 and RDE-8 into those foci. Recruitment
dependency establishes requirement and not direct binding, which is why the reconstitution
evidence matters separately.

**Evolutionary setting.** A *Caenorhabditis*-restricted scaffold built on an ancient fold,
bolted onto enzyme families (PAP-associated nucleotidyltransferase, RNase D-like exonuclease,
NYN/Regnase ribonuclease) that are distributed across eukaryotes and bacteria.

## Conflicts and alternatives

- **Preprint dependence.** The strongest molecular evidence has no PMID. Nothing in IntAct, no
  PDB deposition, and only one physical STRING edge has ingested it. A curator may reasonably
  hold the MF leads until peer review. The structural, motif, interface and surface conclusions
  here are independent of it.
- **The eLOTUS analogy reads stronger than its sequence evidence, and the surface analysis
  explains why.** The preprint's phrase "closely resembling" describes an architectural match
  that holds at the level of which face of RecA2 is used, with no residue-level conservation
  behind it. Two readings were compatible: a co-evolved interface that kept its binding mode
  while replacing every residue, or a surface repurposed for something else. The hydrophobic
  surface analysis favours the first, since an abandoned surface has no reason to stay
  hydrophobic and exposed, and the largest hydrophobic patch in the protein sits inside the
  eLOTUS-equivalent set (p = 7.05e-03). Homology transfer is still invalid, and the
  binding-mode claim gains support from outside the preprint.
- **The RecA1 groove is not corroborated.** The preprint places NYN-1 helix α1 in a hydrophobic
  groove on RecA1, but RecA1 carries only 5 scattered exposed hydrophobic residues and no patch,
  while RecA2 carries 13. If the strongest hydrophobic protein-binding surface on MUT-15 is on
  RecA2, the RecA1 groove is shallow, partly polar, or formed only on binding. The pull-down
  evidence that NYN-1 1-114 is required for complex formation is unaffected. What is absent is
  independent structural corroboration of where on MUT-15 that helix lands.
- **Nomenclature collision.** MUT-2 and RDE-3 are the same protein (O44768), so the 2025 mBio
  statement that MUT-15 "interacts with RDE-3" and the preprint's MUT-2 contacts describe the
  same partner. A UniProt gene-name query for "rde-8" mis-resolves to SID1_CAEEL (Q9GZC8,
  776 aa); the correct accession is Q23342 (339 aa), retrieved with
  `gene_exact:rde-8 AND organism_id:6239`. All results here use Q23342.
- **Fold-driven over-annotation is the live risk.** Any pipeline that sees "tandem RecA-like,
  CATH 3.40.50.300, best structural matches DDX3X and Vasa" will propose helicase and ATP
  binding. The motif scan is the guard against that and should be recorded in the review as an
  explicit negative.
- **Isoform.** WormBase lists T01C3.8a (Q22061, 541 aa) and a second UniProt entry E1B6U1
  (472 aa). All analyses here use the 541-aa form, which is the one AlphaFold models and the one
  the preprint's constructs correspond to.
- **AlphaFold monomer caveat.** The surface charge and hydrophobic surface analyses used monomer
  models. MUT-15's partners are absent, so surfaces that are buried in the assembled complex are
  scored as exposed here.
- **The basic patch could still be real.** The negative is about the inferential value of
  basicity, not about the existence of the patch. A 23-residue basic patch is a legitimate
  target for an experiment, and it is not evidence on its own.

## Knowledge gaps

1. <i class="fa-solid fa-circle-question"></i> **Does MUT-15 contact RNA?** Checked: Europe PMC
   searches for MUT-15 returned no CLIP, iCLIP, eCLIP, RIP-seq or RNA-interactome-capture study
   naming it; the 2026 reconstitution paper assays RNA for RDE-8, NYN-1 and MUT-2 and reports no
   RNA measurement for MUT-15; InterPro returns zero entries. A PubMed sweep for a *C. elegans*
   RNA interactome found only vIPR (PMID: 31527589), which is transcript-targeted at gld-1 and
   lin-41 and could not have detected MUT-15. **The gap is that the experiment has not been
   done, not that it was done and came back negative.** It matters because GO:0003723 is the
   tempting annotation. Resolved by EMSA or fluorescence anisotropy of purified MUT-15 against
   the CPUG substrate RNAs, and by UV-crosslinking of the reconstituted complex to map which
   subunit contacts which nucleotides.
2. **Is MUT-15 binding to MUT-2/RDE-3 direct?** Checked: the preprint reports AlphaFold3
   prediction plus crosslinks to RecA2 and the N-terminus, weaker than the pull-down evidence
   for NYN-1. It matters for whether an adaptor term covers both arms of the bridge. Resolved by
   a binary pull-down or ITC between purified MUT-15 and MUT-2.
3. **Does MUT-15 bind NYN-2?** Checked: NYN-2 appears in no interface description retrieved, and
   STRING's nyn-2 edge is text-mining only. The seed names NYN-2 explicitly, so the gap is live.
4. **Assay format behind the 2025 mBio "interacts".** Checked: abstract only; two targeted
   PubMed searches for the full record returned no additional text. It matters because a co-IP
   from worm lysate and a reconstituted pull-down carry different GO evidence codes.
5. **Structure accessions.** Checked: RCSB returns 0 entries for MUT-15, MUT-16, MUT-14,
   MUT-2/RDE-3, NYN-1, NYN-2 and RDE-8. The preprint's RDE-8/NYN-1 structure is not publicly
   deposited. The only solved interface in the whole complex is 8Q66 (MUT-7/MUT-8 CTD, 2024). A
   curator wanting coordinate-level confirmation before assigning an MF cannot get it today.
   Resolved by deposition at publication.
6. **Is there a characterised orthologue in a tractable organism?** Checked: the eight-subunit
   Foldseek sweep. The answer is no. MUT-15 and MUT-16 have no counterpart outside
   *Caenorhabditis* at ≥ 25% identity, so no function can be transferred from yeast, fly, mouse
   or human, and no confirmatory work in another system will appear. The *C. elegans* experiments
   are the only ones that will exist for this protein.
7. **OrthoDB species count.** Checked: `data.orthodb.org` returned HTTP 200 for group
   5871268at2759 with a payload the parser could not resolve; the EBI HMMER phmmer REST endpoint
   returned HTTP 405. The orthology conclusion rests on AFDB50 identity tiers and UniProt gene
   names, not on a curated orthology group.
8. **Was MUT-15 ever tested for binary interaction and found negative?** Checked: IntAct PSICQUIC
   returns 0 MITAB records for Q22061, while the same worm two-hybrid screens (PMID: 19123269,
   PMID: 14704431, PMID: 23549480) produced records for MUT-16, NYN-2, MUT-2/RDE-3 and MUT-7.
   MITAB carries only positives, so the record cannot distinguish "not in the clone set" from
   "tested and scored negative". The two readings point opposite ways: the second would be a
   conflict with the preprint's direct-binding model, the first would be nothing at all.
   Resolved by checking the ORFeome clone lists and the supplementary bait/prey tables of those
   three screens for T01C3.8.
9. **The RecA1 groove has no support outside the preprint.** Checked: the exposed hydrophobic
   surface of MUT-15 concentrates on RecA2 (13 of 21 residues) and the five RecA1 residues (Y91,
   F114, L155, M209, L251) are scattered and form no patch. The measurement cannot refute the
   claim, because a groove binding one amphipathic helix needs only 4-6 residues and every
   control protein tops out in that range, so this is a failure to corroborate. It matters
   because the NYN-1 arm is what would carry a GO:0170054 annotation, and that arm rests on one
   unreviewed source. Resolved by the preprint's coordinate deposition, or by an independent
   pull-down of NYN-1 α1 (88-111) against MUT-15 RecA1 point mutants.

## Discriminating tests

1. <i class="fa-solid fa-flask"></i> **Direct RNA binding of MUT-15 alone.** Fluorescence
   anisotropy or EMSA with purified MUT-15(52-541) against the 16-nt RNA already used for RDE-8
   cleavage assays, plus a charge-reversal mutant of the 23-residue basic patch. Separates
   "basic protein near RNA" from "RNA binder" in one experiment.
2. <i class="fa-solid fa-dna"></i> **Charge-reversal versus interface mutants in vivo.** If
   basic-patch mutants keep Mutator foci and secondary siRNA production while the RecA1
   hydrophobic-groove mutants lose both, the scaffolding function is sufficient and RNA binding
   is dispensable.
3. <i class="fa-solid fa-vial"></i> **Separation-of-function test for the activator role.** A
   MUT-15 variant that still binds NYN-1 and MUT-16 but fails to remodel the nuclease module
   would distinguish an adaptor that only maintains foci from one that licenses catalysis. This
   is the exact discrimination the seed asks for, and the remodelling data say the answer is the
   latter.
4. **ATP controls.** ITC or a thermal shift of MUT-15 against ATP, ADP and AMPPNP, expected
   negative, to close out the ATP-binding annotation formally rather than by motif absence.
5. <i class="fa-solid fa-database"></i> **A binary assay that the databases would record.** The
   cheapest way to move MUT-15 from zero IntAct records to a citable binary interaction is a
   directed two-hybrid or a reconstituted pull-down of purified MUT-15 against purified
   MUT-16(116-235), NYN-1(1-120) and RDE-8, each tested alone. The distinction the seed asks for
   is exactly this: a two-hybrid or reconstituted binary assay supports an adaptor annotation,
   while co-IP from worm lysate and co-localisation in foci do not, since both are satisfied by
   an indirect subunit of the same particle.
6. **Does the degenerate fold predate Caenorhabditis?** Run the same Foldseek and motif pipeline
   on predicted proteomes of *Pristionchus pacificus*, *Strongyloides ratti*, *Brugia malayi* and
   *Trichinella spiralis* to ask whether a motif-dead RecA1-RecA2 protein with an intact
   eLOTUS-binding surface exists outside *Caenorhabditis*. That would date the pseudogenization
   of the helicase and test whether the Mutator complex is nematode-wide.

## Curation leads

**Reference to add, with snippets to verify**

- Busetto V, Brehm M, Sgromo A, Mager M, Pshanichnaya L, Becker E, Ketting RF, Ameres S, Falk S.
  *A pseudohelicase-centered complex couples assembly-dependent RNA cleavage to poly(UG)ylation.*
  bioRxiv 2026, DOI `10.64898/2026.09.04.749402`, Europe PMC `PPR1315028`, first published
  2026-09-08. Verify these exact strings:
  - "We identify MUT-15, the CPUG scaffold linking this nuclease module to MUT-2, as a pseudohelicase."
  - "Structure-based searches with Foldseek revealed that MUT-15 adopts the tandem RecA1–RecA2 architecture characteristic of ATP-dependent DEAD-box helicases."
  - "the Q motif of MUT-15, which in active helicases recognizes the adenine base of ATP, is absent, and its other ATP-binding and hydrolysis motifs are degenerate, including the canonical DEAD motif, which is replaced by NNAE"
  - "NYN-1 α1 (residues 88-111) binding directly in a hydrophobic groove on the RecA1-like domain"
  - "additional removal of NYN-1 α1 (residues 1-114) abolished complex formation, demonstrating that this helix is required for binding of the nuclease module to the pseudohelicase scaffold"
  - "eLOTUS1 (residues 116-235) binds the RecA2-like domain of MUT-15"
  - "MUT-15 retains the RecA2 surface that active DEAD-box helicases use to bind eLOTUS domains, and engages MUT-16 through this conserved interface"
- [PMID: 41165327](https://pubmed.ncbi.nlm.nih.gov/41165327/), Lowe, Shukla, Kennedy, mBio 2025.
  Verify:
  - "MUT-15 is critical for viral pUGylation because it interacts with RDE-3 and the NYN domain-containing endonuclease RDE-8, thus bridging the enzymes that cleave and pUGylate viral RNA"

**Action changes**

- Replace "no recognizable domains" with "no sequence-detectable domain (InterPro returns zero
  entries), but structure-based search assigns two tandem RecA-like domains, residues ~48-285
  and ~327-517, CATH 3.40.50.300, matching DEAD-box helicase cores at TM 0.67-0.77."
- Add an explicit negative statement that ATP binding, ATPase and helicase activity are excluded
  by loss of motifs Q, I, Ia, Ib, II, III and VI, as a guard against fold-driven over-annotation.
- Change the molecular function from "unassigned" to a protein-macromolecule adaptor / scaffold
  lead (GO:0030674), with **GO:0170054 ribonuclease activator activity** noted separately. Use
  GO:0170054 rather than the generic GO:0008047.
- Add a note that ISS/ISA transfer from Vasa or other DEAD-box proteins is not valid for MUT-15,
  with the interface erosion figures as the reason.
- Keep RNA binding out. Record it as untested rather than absent.
- State the baseline explicitly in the review: as of 2026-12-22 Q22061 carries one GO annotation
  in total (GO:1990633, CC, IDA, PMID:22713602) and no MF term, and IntAct holds no interaction
  record for it. Both MF leads are therefore additions to an empty MF record and should carry the
  preprint as their source until it is peer reviewed.

**Questions for the curator**

- Does AI Gene Review accept a bioRxiv preprint as the reference for a new MF annotation, or must
  the lead wait for the peer-reviewed version?
- Should GO:0170054 ribonuclease activator activity and GO:0030674 protein-macromolecule adaptor
  activity both be added, or is the adaptor term alone the safer single entry?
- Is a note recording an exclusion (helicase and ATP binding explicitly ruled out) supported by
  the review schema, or does the exclusion have to live in free text?

**Suggested experiments**

The five discriminating tests above, in priority order: direct RNA binding of MUT-15 alone, then
the binary assay that databases would record, then the separation-of-function activator test.

## Limitations

- The decisive interaction biochemistry comes from one preprint with no PMID, no PDB deposition
  and no IMEx curation. Everything in this report that rests on it is marked as such.
- All structure analyses use AlphaFold monomer models. Surfaces buried in the assembled complex
  are scored as exposed, and no model of MUT-15 bound to MUT-16 or NYN-1 was computed here.
- The RNA-binder reference panel has 14 proteins. A larger, size-matched panel might recover some
  discriminating power from surface basicity, though the two near-significant trends run against
  the hypothesis rather than toward it.
- Foldseek identity is computed over a structural alignment and AFDB50 is clustered at 50%
  identity, so the conservation tiers are relative reach measures. OrthoDB and EBI HMMER could
  not be used (unparseable payload and HTTP 405), so no curated orthology group backs the
  *Caenorhabditis*-restricted conclusion.
- WormBase REST returned 403, so WormBase-curated interactions are absent from this report.
- The hydrophobic-surface test has low power for a groove that binds a single amphipathic helix,
  which is why the RecA1 result is reported as a failure to corroborate.

## Provenance artifacts

Under `provenance/`:

- `evidence_matrix.csv` (16 rows), `go_decision_table.csv` (10 rows, first row records the
  current GO baseline for Q22061), `lotus_interface_conservation.csv`,
  `mutator_subunit_conservation.csv`, `mut15_exposed_hydrophobic_surface.csv` (21 exposed
  hydrophobic residues with RSA, pLDDT, domain assignment and eLOTUS-equivalence flag),
  `intact_interaction_audit.csv` (every IntAct MITAB record for the 8 subunits with its MI
  detection-method code), `quickgo_mutator_annotations.csv` (all 65 GO annotations retrieved for
  the 8 subunits with evidence codes and references)
- `plot_1.png` order/disorder and low-complexity profile of MUT-15
- `plot_2.png` RNA-binder versus non-binder surface charge comparison
- `plot_3.png` consolidated figure: domain architecture, TM-scores, motif degeneracy table,
  RNA-binding proxy test, conservation tiers
- `plot_4.png` residue-by-residue map of the Oskar-contacting surface of Vasa RecA2 onto MUT-15
- `plot_5.png` interface conservation of DDX4, DDX3X and MUT-15 against the aligned background
- `plot_6.png` taxonomic reach and search depth of all eight Mutator/CPUG subunits
- `plot_7.png` exposed hydrophobic surface of MUT-15 against DDX3X, eIF4A1 and DDX4
- `plot_8.png` curated interaction and GO-annotation coverage across the eight Mutator subunits

Foldseek job tickets (search.foldseek.com, 2026-12-22):
`Y_vYYj8pd2EVLeBQHtZBJ2ySiNkhJTmFLGPwdw` (MUT-15 full-length, 3Di+AA),
`mVZLMIDo1menyOpVY9t9sXFRnqpVPsY5fjpYfQ` (MUT-15 full-length, TM-align),
`TQ2hBs9xq9HfzFQK42B3LtRJefFIgoVkJN6v6g` (RecA1 48-285),
`wJPLlNgqNqdXro0kt9WMC6BXYMeU7NW4V4w3kQ` and
`OenHKGh2FkHxsQLW4GzBant4G2cwR3IyeqnIXg` (RecA2 327-517; TM 0.765 to 5nt7_D over 183 positions),
`WmJJLrxlA8wiJi_q7w0io8eERdadik7Psz2Y5w` (MUT-15 full-length, interface mapping),
`mW4I83QN8oDDgqGvhwBR0eLeSaZ0EbzKAgO9Zg` (DDX4/VASA control),
`eKNPKq1lvhL9k2IdDcEuwQ2RAMUOF7zuLnkZ2g` (DDX3X control).

Interface mapping is exact rather than approximate: the Foldseek target sequence for the 5NT7
chain-D hit was verified identical to the observed sequence of chain B (153 residues) before the
alignment strings were walked, so the index-to-author-numbering correspondence is checked and not
assumed.

Endpoints queried, all on 2026-12-22: AlphaFold DB `api/prediction`, UniProt REST
(`uniprotkb/search`, `taxonomy/search`, `taxonomy/{id}`), InterPro REST, Foldseek webserver API,
Europe PMC search and `fullTextXML`, IntAct REST and PSICQUIC MITAB, STRING v12, QuickGO
`annotation/search` and `ontology/go/terms`, OrthoDB REST (unparseable), RCSB Search API v2 and
`data.rcsb.org`, NCBI PubMed. WormBase REST returned 403 and EBI HMMER phmmer returned 405;
neither was used.


## Artifacts

- [OpenScientist final report](openscientist_artifacts/final_report.html)
- [OpenScientist final report](openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](openscientist_artifacts/provenance.json)
- [OpenScientist evidence matrix](openscientist_artifacts/provenance_evidence_matrix.csv)
- [OpenScientist go decision table](openscientist_artifacts/provenance_go_decision_table.csv)
- [OpenScientist intact interaction audit](openscientist_artifacts/provenance_intact_interaction_audit.csv)
- [OpenScientist lotus interface conservation](openscientist_artifacts/provenance_lotus_interface_conservation.csv)
- [OpenScientist mut15 exposed hydrophobic surface](openscientist_artifacts/provenance_mut15_exposed_hydrophobic_surface.csv)
- [OpenScientist mutator subunit conservation](openscientist_artifacts/provenance_mutator_subunit_conservation.csv)
- [OpenScientist plot 1](openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](openscientist_artifacts/provenance_plot_6.png)
- [OpenScientist plot 7](openscientist_artifacts/provenance_plot_7.json)
![OpenScientist plot 7](openscientist_artifacts/provenance_plot_7.png)
- [OpenScientist plot 8](openscientist_artifacts/provenance_plot_8.json)
![OpenScientist plot 8](openscientist_artifacts/provenance_plot_8.png)
- [OpenScientist quickgo mutator annotations](openscientist_artifacts/provenance_quickgo_mutator_annotations.csv)

## Reference Validation

Checked with `linkml-reference-validator` 0.9.1.

| Outcome | Count |
| --- | --- |
| References checked | 10 |
| Resolved | 10 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 0 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 10 |
| On topic | 0 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:41165327` *(abstract only)*: "MUT-15 retains the RecA2 surface that active DEAD-box helicases use to bind eLOTUS domains, and engages MUT-16 through this conserved interface"
  - closest text in source: "We present evidence that MUT-15 is critical for viral pUGylation because it interacts with RDE-3 and the NYN domain-containing endonuclease RDE-8, thus bridging the enzymes that cleave and pUGylate viral RNA, ensuring efficient antiviral immunity"