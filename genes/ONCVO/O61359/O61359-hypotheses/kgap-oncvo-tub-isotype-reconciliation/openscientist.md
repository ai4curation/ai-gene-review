---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-18T01:21:19.287443'
end_time: '2026-12-18T03:12:02.713098'
duration_seconds: 6643.43
template_file: templates/gene_hypothesis_deep_research.md
template_variables:
  organism: ONCVO
  gene: O61359
  gene_symbol: tub
  uniprot_accession: O61359
  taxon_id: NCBITaxon:6282
  taxon_label: Onchocerca volvulus
  focus_type: free_text
  hypothesis_slug: kgap-oncvo-tub-isotype-reconciliation
  hypothesis_text: 'Two Onchocerca volvulus beta-tubulin accessions, O61358 and O61359,
    each carry a knowledge gap asking whether that sequence is the benzimidazole target,
    and neither can be answered without first settling a prior question that both
    gap resolutions name: how these two cloned cDNAs relate to each other and to the
    current O. volvulus beta-tubulin gene models. That reconciliation is the question
    here, and the drug question is explicitly not. Already recorded and not to be
    re-derived: that O61358 is a full-length filarial beta-tubulin cDNA and O61359
    a near-complete one, that both encode the benzimidazole-sensitive Phe at codon
    200, that both are filed under the gene symbol tub, that both contain the conserved
    Tubulin/FtsZ GTPase and C-terminal two-layer-sandwich domains and are expected
    to heterodimerise with alpha-tubulin, and that no O. volvulus loss-of-function,
    allele-swap, biochemical or resistance-mapping experiment has tested either as
    a benzimidazole target. Single analysis only. Determine what these two sequences
    are with respect to each other. Align them over their shared length, report percentage
    identity and the exact positions and nature of every difference, and state which
    of three readings the evidence supports: two distinct paralogous isotypes, one
    isotype represented twice by independent cDNA clones, or allelic or strain variants
    of one locus. Say which, with the alignment statistics that discriminate them,
    and say so plainly if they cannot be distinguished. Note that O61359 is near-complete
    rather than full-length, so state whether the differences lie in the region both
    cover or only where one is truncated, since a difference in a region only one
    sequence spans cannot support a paralogy claim. Then place them against the current
    genome. Enumerate the beta-tubulin gene models annotated in the present O. volvulus
    assembly, giving their identifiers, and map each of the two accessions onto them
    by sequence identity, reporting the best and second-best match for each with percentages,
    so it is clear whether the two accessions map to one model or to two. If the two
    map to a single model, say explicitly that the two gaps are one gap and that the
    corpus carries two entries for one isotype. Then calibrate the paralogy question
    rather than asserting it: state how many beta-tubulin isotypes this species is
    understood to have and how divergent genuine beta-tubulin paralogues are in related
    nematodes where the gene family is well resolved, so that the observed difference
    between O61358 and O61359 can be read against a real background rather than against
    an impression. Confirm any residue you name against the local UniProt records.
    Finally state what this does and does not settle. It may settle how many isotypes
    are in play and therefore what the drug question is even asking; it cannot establish
    which isotype the drug engages, and you should not offer a verdict on that. If
    the analysis supports a record-level correction, that the corpus or UniProt holds
    two entries for one gene product, state the confidence that the evidence actually
    bears and name it as a candidate correction rather than a confirmed one unless
    the sequence comparison alone forecloses the alternative. Do not propose a GO
    annotation from this analysis, do not infer drug sensitivity from the presence
    of the Phe codon, and do not assert that the two accessions are distinct isotypes
    merely because they carry separate accession numbers.'
  term_context: No specific term context supplied.
  reference_context: No specific reference context supplied.
  source_file: genes/ONCVO/O61359/O61359-ai-review.yaml
  source_selector: free-text
  source_context_yaml: "hypothesis: 'Two Onchocerca volvulus beta-tubulin accessions,\
    \ O61358 and O61359, each carry a knowledge\n  gap asking whether that sequence\
    \ is the benzimidazole target, and neither can be answered without first\n  settling\
    \ a prior question that both gap resolutions name: how these two cloned cDNAs\
    \ relate to each\n  other and to the current O. volvulus beta-tubulin gene models.\
    \ That reconciliation is the question here,\n  and the drug question is explicitly\
    \ not. Already recorded and not to be re-derived: that O61358 is a\n  full-length\
    \ filarial beta-tubulin cDNA and O61359 a near-complete one, that both encode\
    \ the benzimidazole-sensitive\n  Phe at codon 200, that both are filed under the\
    \ gene symbol tub, that both contain the conserved Tubulin/FtsZ\n  GTPase and\
    \ C-terminal two-layer-sandwich domains and are expected to heterodimerise with\
    \ alpha-tubulin,\n  and that no O. volvulus loss-of-function, allele-swap, biochemical\
    \ or resistance-mapping experiment\n  has tested either as a benzimidazole target.\
    \ Single analysis only. Determine what these two sequences\n  are with respect\
    \ to each other. Align them over their shared length, report percentage identity\
    \ and\n  the exact positions and nature of every difference, and state which of\
    \ three readings the evidence supports:\n  two distinct paralogous isotypes, one\
    \ isotype represented twice by independent cDNA clones, or allelic\n  or strain\
    \ variants of one locus. Say which, with the alignment statistics that discriminate\
    \ them, and\n  say so plainly if they cannot be distinguished. Note that O61359\
    \ is near-complete rather than full-length,\n  so state whether the differences\
    \ lie in the region both cover or only where one is truncated, since\n  a difference\
    \ in a region only one sequence spans cannot support a paralogy claim. Then place\
    \ them against\n  the current genome. Enumerate the beta-tubulin gene models annotated\
    \ in the present O. volvulus assembly,\n  giving their identifiers, and map each\
    \ of the two accessions onto them by sequence identity, reporting\n  the best\
    \ and second-best match for each with percentages, so it is clear whether the\
    \ two accessions\n  map to one model or to two. If the two map to a single model,\
    \ say explicitly that the two gaps are one\n  gap and that the corpus carries\
    \ two entries for one isotype. Then calibrate the paralogy question rather\n \
    \ than asserting it: state how many beta-tubulin isotypes this species is understood\
    \ to have and how divergent\n  genuine beta-tubulin paralogues are in related\
    \ nematodes where the gene family is well resolved, so\n  that the observed difference\
    \ between O61358 and O61359 can be read against a real background rather\n  than\
    \ against an impression. Confirm any residue you name against the local UniProt\
    \ records. Finally\n  state what this does and does not settle. It may settle\
    \ how many isotypes are in play and therefore\n  what the drug question is even\
    \ asking; it cannot establish which isotype the drug engages, and you should\n\
    \  not offer a verdict on that. If the analysis supports a record-level correction,\
    \ that the corpus or\n  UniProt holds two entries for one gene product, state\
    \ the confidence that the evidence actually bears\n  and name it as a candidate\
    \ correction rather than a confirmed one unless the sequence comparison alone\n\
    \  forecloses the alternative. Do not propose a GO annotation from this analysis,\
    \ do not infer drug sensitivity\n  from the presence of the Phe codon, and do\
    \ not assert that the two accessions are distinct isotypes\n  merely because they\
    \ carry separate accession numbers.'\nfocus_type: free_text\ncontext: []\nreference_id:\
    \ []"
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
provider_job_id: eaf1c3b4-8ff3-42fc-98f9-8b46a05306c3
provider_job_url: https://www.openscientist.io/job/eaf1c3b4-8ff3-42fc-98f9-8b46a05306c3
run_metadata:
  job_id: eaf1c3b4-8ff3-42fc-98f9-8b46a05306c3
citation_count: 4
reference_validation:
  total_references: 4
  verified: 4
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 4
  on_topic: 1
  validator_version: 0.9.1
artifact_count: 30
artifact_sources:
  openscientist_artifacts_zip: 30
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
- filename: provenance_table_AF019886_coordinate_mapping.csv
  path: openscientist_artifacts/provenance_table_AF019886_coordinate_mapping.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist table AF019886 coordinate mapping
- filename: provenance_table_O61358_vs_O61359_differences.csv
  path: openscientist_artifacts/provenance_table_O61358_vs_O61359_differences.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist table O61358 vs O61359 differences
- filename: provenance_table_accession_to_gene_model_identity.csv
  path: openscientist_artifacts/provenance_table_accession_to_gene_model_identity.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist table accession to gene model identity
- filename: provenance_table_codon98_data_availability.csv
  path: openscientist_artifacts/provenance_table_codon98_data_availability.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist table codon98 data availability
- filename: provenance_table_ena_ovolvulus_analysis_records.csv
  path: openscientist_artifacts/provenance_table_ena_ovolvulus_analysis_records.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist table ena ovolvulus analysis records
- filename: provenance_table_ena_ovolvulus_sequencing_studies.csv
  path: openscientist_artifacts/provenance_table_ena_ovolvulus_sequencing_studies.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist table ena ovolvulus sequencing studies
- filename: provenance_table_ena_ovolvulus_tubulin_records.csv
  path: openscientist_artifacts/provenance_table_ena_ovolvulus_tubulin_records.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist table ena ovolvulus tubulin records
- filename: provenance_table_evidence_matrix.csv
  path: openscientist_artifacts/provenance_table_evidence_matrix.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist table evidence matrix
- filename: provenance_table_exon_intron_concordance.csv
  path: openscientist_artifacts/provenance_table_exon_intron_concordance.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist table exon intron concordance
- filename: provenance_table_gene_model_coordinates.csv
  path: openscientist_artifacts/provenance_table_gene_model_coordinates.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist table gene model coordinates
- filename: provenance_table_go_decision.csv
  path: openscientist_artifacts/provenance_table_go_decision.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist table go decision
- filename: provenance_table_method_robustness_gene_model_assignment.csv
  path: openscientist_artifacts/provenance_table_method_robustness_gene_model_assignment.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist table method robustness gene model assignment
- filename: provenance_table_ovoc_vs_celegans_identity.csv
  path: openscientist_artifacts/provenance_table_ovoc_vs_celegans_identity.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist table ovoc vs celegans identity
- filename: provenance_table_paralogue_divergence_calibration.csv
  path: openscientist_artifacts/provenance_table_paralogue_divergence_calibration.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist table paralogue divergence calibration
- filename: provenance_table_residue98_conservation.csv
  path: openscientist_artifacts/provenance_table_residue98_conservation.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist table residue98 conservation
- filename: provenance_table_tubulin_class_assignment.csv
  path: openscientist_artifacts/provenance_table_tubulin_class_assignment.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist table tubulin class assignment
- filename: provenance_table_uniprot_ovolvulus_tubulin_entries.csv
  path: openscientist_artifacts/provenance_table_uniprot_ovolvulus_tubulin_entries.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist table uniprot ovolvulus tubulin entries
---

## Question

# AIGR Gene Hypothesis Deep Research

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


## Output

# O61358 and O61359 reconciliation: one O. volvulus beta-tubulin isotype, recorded twice

**Hypothesis slug:** `kgap-oncvo-tub-isotype-reconciliation`
**Target:** *Onchocerca volvulus* (NCBITaxon:6282), gene symbol `tub`, UniProt O61359, with O61358 as the paired accession
**Source file:** `genes/ONCVO/O61359/O61359-ai-review.yaml`
**Focus type:** free_text
**Iterations completed:** 5 of 5. Findings recorded: 12. Papers reviewed: 4.

---

## Summary

The two accessions are one isotype, recorded twice. O61358 and O61359 are both exactly 448 amino acids long, differ at a single residue, and align with no gaps: 447 of 448 identities, **99.7768% protein identity**. At the nucleotide level the coding sequences differ at 2 of 1346 bp (**99.8514%**), and one of those two differences is synonymous. Both accessions map to a single gene model in the current assembly, **OVOC10239** (WBGene00247048, UniProt A0A8R1TIY4, OVOC_OM4:5,350,121-5,353,758, forward strand, 9 coding exons), at 100.00% and 99.78% respectively, with the second-best model 10.79 to 11.16 points behind at 88.6-89.2%. **The two knowledge gaps are one gap, and the corpus carries two entries for one isotype.**

The seed's premise needed correcting before the question could be answered properly. O61359 is not a near-complete cDNA. Its source record, ENA AF019886, is `mol_type="genomic DNA"`, 3639 bp, `partial cds`, with a nine-exon CDS join. O61358 comes from AF019885, `mol_type="mRNA"`, `complete cds`. Both were submitted by R.D. Klein on 18-AUG-1997 and both cite [PMID: 9576511](https://pubmed.ncbi.nlm.nih.gov/9576511/), whose abstract states: "We cloned the genomic locus for the O. volvulus beta-tubulin cDNA and compared its organization to the reported genomic loci for beta-tubulin in B. pahangi and O. gibsoni." The pair is a cDNA and its own genomic locus. The "Fragment" flag on O61359 comes from the `<1` and `>3639` partial-CDS boundaries of the genomic clone, not from a truncated protein: the conceptual translation runs M1 to E448, the same span as O61358. Both proteins therefore cover the same region end to end, and the single difference lies inside the region both span, so the truncation caveat the seed raised does not apply.

Of the three readings the seed offered, the evidence supports the second (one isotype represented twice), and the sequence comparison alone forecloses the first (two paralogous isotypes). Against a measured paralogue background, the closest genuine beta-tubulin paralogue pair in *C. elegans* is `tbb-1`/`tbb-2` at 97.33%, and that pair still differs at 12 residues; the closest *O. volvulus* paralogue pair reaches 88.84%. A one-residue difference is an order of magnitude smaller than the smallest genuine paralogue distance measured in either species. The third reading, allelic variation of one locus, is not excluded, and it applies to the single Gly98Ser difference rather than to the identity of the two records. Whether Ser98 is a rare field allele or an error in the 1997 genomic clone remains untested, and a curator should record it that way.

**Verdict: <i class="fa-solid fa-circle-check"></i> supported, with the seed's factual premise about O61359 corrected.** This settles how many isotypes are in play and therefore what the drug question is even asking. It does not address which isotype benzimidazoles engage, and no such verdict is offered here.

---

## Executive judgment

<i class="fa-solid fa-circle-check"></i> **Supported.** The reconciliation the seed asked for resolves cleanly, and it resolves in the direction of consolidation.

| Question asked | Answer | Discriminating statistic |
|---|---|---|
| Percentage identity over shared length | 99.7768% protein, 99.8514% CDS | 447/448 identities, 0 gaps; 2/1346 nt |
| Exact differences | 1 residue: position 98, Gly (O61358) to Ser (O61359) | nt24 A>G (codon 8, synonymous); nt292 G>A (codon 98, G98S) |
| Inside shared region or truncated region? | Inside the shared region | Both proteins are 448 aa, aligned end to end, 0 gaps |
| Which of three readings? | One isotype represented twice | Closest genuine paralogue pair is 2.45 points more divergent |
| Map onto gene models | Both to OVOC10239 | 100.00% and 99.78%; runner-up at 88.6-89.2% |
| Two gaps or one? | **One gap** | Single best-matching model, single WBGene locus |

Three things strengthen the verdict beyond the alignment itself.

The nine-exon architecture of the AF019886 clone matches the OVOC10239 gene model to the nucleotide: 8 of 9 exon lengths identical, 6 of 8 intron lengths identical. That confirms the locus assignment by a route independent of protein identity.

The single protein-level difference carries no paralogy signal either. Position 98 is Gly in 22 of 23 beta-tubulins examined, the only Ser being O61359 itself. The invariant set spans the *O. volvulus* reference model, six *C. elegans* genes including `tbb-6` at 56.35% identity, *Brugia malayi*, *Wuchereria bancrofti*, *Haemonchus contortus*, *Ascaris suum*, human, pig and *Drosophila*. A substitution at a site invariant across nematodes, insects and mammals is a private difference in one clone, and it carries no diagnostic value as an isotype marker.

The conclusion survives removal of the tool that produced it. OVOC10239 is the best hit in 14 of 14 query-method combinations across six alignment-free measures plus Needleman-Wunsch, with a best-to-second margin of 10.79 to 56.42 points. The 99.7768% identity needs no aligner at all: both sequences are exactly 448 aa, so a direct position-wise comparison is valid and gives the same number.

**Main caveats.** The merge is a **candidate correction, not a confirmed one at the record level**, and the distinction matters. The biology is settled: one gene, one isotype, one locus. The record action is a separate question, because AF019885 and AF019886 carry two distinct INSDC `protein_id` values (AAC13548.1 and AAC13549.1), and TrEMBL policy is one entry per INSDC protein_id. That policy legitimately supports two UniProt entries for one gene product, so automatic merging is blocked by a rule rather than by the evidence. What the corpus should do is within the corpus's own control; what UniProt should do needs a curator decision against UniProt policy.

The gene-model enumeration was done through UniProtKB rather than a direct WormBase ParaSite gene query, because the ParaSite REST endpoint timed out from this environment on every attempt. Coordinates came from the EBI Proteins API instead. A beta-tubulin gene model with no UniProt protein entry would have been missed. Two independent UniProt query routes, proteome cross-references and a protein-name search, both return 8 models, which is as far as that check can go.

The alignments are my own Needleman-Wunsch implementation, not BLAST or EMBOSS, because Biopython was unavailable in the executor. That objection has been tested rather than waved away. The identity of 99.7768% needs no aligner at all, as noted. The gene-model assignment was repeated under six alignment-free measures spanning a different algorithmic family, and OVOC10239 is the best hit in 14 of 14 query-method combinations. What does move with the method is which model comes second: Needleman-Wunsch returns OVOC1834 (88.84%, 88.62%), the alignment-free measures return OVOC4135 (89.21%, 88.99%). Both sit in the same 88.6-89.2% band, and neither threatens a winner that leads by at least 10.79 points.

The mapping of the published SNP coordinate 1545 onto AF019886 is my own. The abstract of [PMID: 22677339](https://pubmed.ncbi.nlm.nih.gov/22677339/) does not name its coordinate reference, and no deposited sequence exists to cross-check it against, so full-text verification is required before that identification is relied on.

No experimental evidence of any kind was added by this analysis.

---

## Key findings

### F001: O61359 is the genomic locus of the O61358 cDNA, not a second cDNA clone

The record evidence is decisive and was retrieved programmatically from ENA. AF019885 (UniProt O61358, protein_id AAC13548.1) reads `ID AF019885; SV 1; linear; mRNA; STD; INV; 1420 BP`, with description "Onchocerca volvulus beta-tubulin (tub) mRNA, complete cds", `/mol_type="mRNA"`, CDS 37..1383. AF019886 (UniProt O61359, protein_id AAC13549.1) reads `ID AF019886; SV 2; linear; genomic DNA; STD; INV; 3639 BP`, description "Onchocerca volvulus beta-tubulin (tub) gene, partial cds", `/mol_type="genomic DNA"`, CDS `join(<1..57,753..861,1430..1656,1765..1893,2112..2274,2348..2538,2672..2767,3036..3222,3453..>3639)`, nine exons.

Both were submitted by R.D. Klein on 18-AUG-1997 from the same laboratory, and both cite [PMID: 9576511](https://pubmed.ncbi.nlm.nih.gov/9576511/). The paper's abstract states it directly: "We cloned the genomic locus for the O. volvulus beta-tubulin cDNA."

This corrects the seed at the record level. Any reading that treats the two accessions as two independent cDNAs, and therefore as candidate paralogues, rests on a mis-reading of the source record. UniProt stores 448 aa for both. The "Fragment" flag on O61359 derives from the partial-CDS boundaries of the genomic clone, and the conceptual translation runs M1 to E448, so there is no truncated region in which a difference could hide. The seed's instruction to check whether the differences lie only where one sequence is truncated is therefore answered: there is no such region.

### F002: One amino acid, two nucleotides

<i class="fa-solid fa-dna"></i> Needleman-Wunsch global alignment of the two UniProt sequences (match +1, mismatch -1, linear gap -4) gives alignment length 448, identities 447, gaps 0, protein identity **99.7768%**. The single difference is at position 98: Gly in O61358, Ser in O61359. Both sequences are 448 aa and align end to end, so the difference lies inside the region both span.

Nucleotide comparison of the AF019885 CDS (37..1383, 1347 nt) against the spliced AF019886 exon set (9 exons, 1346 nt) gives 2 differences over 1346 aligned bp, identity **99.8514%**:

| CDS position | Change | Codon | Codon change | Consequence | Type |
|---|---|---|---|---|---|
| 24 | A to G | 8 | CAA to CAG | synonymous (Gln) | transition |
| 292 | G to A | 98 | GGC to AGC | Gly98Ser | transition |

Benzimidazole-associated residues were confirmed directly in both local UniProt sequences: **Phe167, Glu198, Phe200 in O61358 and in O61359**. These are reported here as verification of residue identity, as the seed required. No inference about drug sensitivity is drawn from them.

A single non-synonymous change plus a single synonymous change across the whole coding sequence is the signature of allelic or clone-level variation within one locus. Paralogous duplicates accumulate synonymous substitutions towards saturation long before they reach a one-amino-acid protein difference, so 1 synonymous difference in 1346 bp excludes paralogy. The G98S change sits in the Tubulin/FtsZ GTPase domain (UniProt domain 47..244), in the loop after helix H3, away from positions 167, 198 and 200.

### F003: Both accessions map to one gene model, OVOC10239

<i class="fa-solid fa-chart-column"></i> The current *O. volvulus* annotation in UniProtKB contains **8 beta-tubulin gene models**. Mapping both accessions onto all eight by global alignment:

| Rank | Gene model | UniProt | Length | O61358 identity | O61359 identity |
|---|---|---|---|---|---|
| 1 | **OVOC10239.1** | A0A8R1TIY4 | 448 aa | **100.00%** | **99.78%** |
| 2 | OVOC1834.1 | A0A8R1TPS0 | 445 aa | 88.84% | 88.62% |
| 3 | OVOC11556.1/.2 | A0A2K6VJ45 | 452 aa | 87.6% | 87.4% |
| 4 | OVOC1835.1 | A0A8R1TPS6 | 444 aa | 87.3% | 87.1% |
| 5 | OVOC4135.1 | A0A8R1TTK7 | 454 aa | 80.8% | 80.6% |
| 6 | OVOC4235.1 | A0A8R1TU28 | 442 aa | 56.3% | 56.1% |
| 7 | OVOC4132.1/.2 | A0A2K6W0J7 | 451 aa | 49.7% | 49.7% |
| 8 | OVOC4236.1 | A0A8R1TTR7 | 458 aa | 49.5% | 49.3% |

O61358 matches OVOC10239 at 448/448 identities with 0 gaps. O61359 matches at 447/448 with 0 gaps. The gene model carries **Gly98**, matching O61358 exactly, which makes Ser98 the minor variant.

**Both accessions map to one model, so the two knowledge gaps are one gap, and the corpus holds two entries for one isotype.**

{{figure:plot_1.png|caption=Identity of O61358 and O61359 to each of the eight O. volvulus beta-tubulin gene models, residues at the benzimidazole-associated positions 167, 198 and 200, and the paralogue divergence background against which the 99.78% pairwise identity is read. Both accessions peak on OVOC10239 with the runner-up more than 10 points behind.}}

### F004: The observed identity lies above the maximum genuine paralogue identity in nematodes

The seed asked for calibration rather than assertion, so the paralogue background was measured. All-against-all global alignment of the six *C. elegans* beta-tubulin paralogues (`ben-1` Q18817 444 aa, `tbb-1` O17921 449 aa, `tbb-2` P52275 450 aa, `tbb-4` P41937 444 aa, `tbb-6` G5EF01 426 aa, `mec-7` P12456 441 aa) gives 15 pairs spanning **55.28% to 97.33%, median 89.53%**. The closest genuine pair, `tbb-1`/`tbb-2` at 97.33%, still differs at 12 residues. Within *O. volvulus*, OVOC10239 against the other 7 models spans **49.25% to 88.84%, median 80.84%**.

| Comparison | Identity | Distance from O61358/O61359 |
|---|---|---|
| O61358 vs O61359 | 99.78% | reference |
| Closest *C. elegans* paralogue pair (`tbb-1`/`tbb-2`) | 97.33% | 2.45 points more divergent, 12 residue differences |
| Closest *O. volvulus* paralogue pair | 88.84% | 10.94 points more divergent |
| Median *C. elegans* paralogue pair | 89.53% | 10.25 points more divergent |

Nematode beta-tubulin families are small and well separated: 6 genes in *C. elegans*, 4 in *Haemonchus contortus* ([PMID: 23416426](https://pubmed.ncbi.nlm.nih.gov/23416426/): "Further to the previously identified Hco-tbb-iso-1 and Hco-tbb-iso-2 genes, we have characterized two additional family members designated Hco-tbb-iso-3 and Hco-tbb-iso-4."), and 8 gene models in the current *O. volvulus* annotation. The 1997 authors themselves used sequence divergence to separate filarial beta-tubulin families ([PMID: 9576511](https://pubmed.ncbi.nlm.nih.gov/9576511/): "The comparison reinforces the conclusion that the published O. gibsoni gene is in a different family, possibly the beta2 family previously described in B. pahangi."). <i class="fa-solid fa-circle-xmark"></i> **The paralogy reading is excluded by the sequence comparison alone.**

### F005: The 1997 genomic clone and the OVOC10239 model share a nine-exon architecture

<i class="fa-solid fa-dna"></i> EBI Proteins API coordinates place OVOC10239.1 (WBGene00247048) on chromosome OVOC_OM4 at 5,350,121-5,353,758, forward strand, CDS genomic span 3638 bp, 9 coding exons.

| Feature | AF019886 clone (3639 bp) | OVOC10239 model | Agreement |
|---|---|---|---|
| Coding exons | 9 | 9 | identical |
| Exon lengths (nt) | 57, 109, 227, 129, 163, 191, 96, 187, **187** | 57, 109, 227, 129, 163, 191, 96, 187, **185** | 8 of 9 identical |
| Intron lengths (nt) | **695**, 568, **108**, 218, 73, 133, 268, 230 | **694**, 568, **110**, 218, 73, 133, 268, 230 | 6 of 8 identical |
| CDS span | 3639 bp | 3638 bp | 1 bp apart |

The exon-9 difference of 2 nt is explained by the clone's `>3639` partial-CDS flag while the model stops at codon 448. Nine coding exons at matching lengths with eight matching intron lengths is not something two paralogous loci would show. The 1 nt and 2 nt intron differences are the kind of small indel polymorphism or sequencing difference expected between a 1997 clone and a modern reference assembly, and they parallel the two coding differences already found.

{{figure:plot_2.png|caption=Coding exon and intron architecture of the AF019886 genomic clone compared with the OVOC10239 gene model in the current assembly. Eight of nine exon lengths and six of eight intron lengths are identical to the base, confirming the locus assignment independently of protein identity.}}

### F006: The eight beta-tubulin gene models are eight distinct loci, all genuine beta-tubulins

A concern raised during the mapping work was that some of the eight models might be split or duplicated annotations of the same locus, which would undercut the enumeration. Genomic coordinates refute it. Eight distinct WBGene identifiers sit at eight non-overlapping positions.

| Gene model | WBGene | Chromosome | Coordinates | Strand |
|---|---|---|---|---|
| OVOC4132 | WBGene00240941 | OVOC_OM2 | 2,517,863-2,520,734 | reverse |
| OVOC4135 | WBGene00240944 | OVOC_OM2 | 2,526,345-2,529,334 | forward |
| OVOC4235 | WBGene00241044 | OVOC_OM2 | 3,156,664-3,159,462 | reverse |
| OVOC4236 | WBGene00241045 | OVOC_OM2 | 3,161,137-3,163,979 | forward |
| **OVOC10239** | **WBGene00247048** | **OVOC_OM4** | **5,350,121-5,353,758** | **forward** |
| OVOC11556 | WBGene00248365 | OVOC_OM4 | 15,407,579-15,410,184 | reverse |
| OVOC1834 | WBGene00238643 | OVOC_OM4 | 13,351,275-13,355,637 | (11 coding exons) |
| OVOC1835 | WBGene00238644 | OVOC_OM4 | 13,357,670-13,363,399 | (12 coding exons) |

The same-scaffold pairs sit 4,473 to 8,482 bp apart on opposite strands, and OVOC1834/OVOC1835 are 6,033 bp apart with different exon counts. Class assignment by global alignment confirms all eight are beta-tubulins: 48.2-95.7% against *C. elegans* beta-tubulins versus 26.4-42.5% against alpha-tubulin (`tba-1` P34690, OVOC4792) and 19.4-29.2% against gamma-tubulin (`tbg-1` Q93573, OVOC2156). Even the most divergent members, OVOC4132 and OVOC4236 at roughly 48%, are beta-tubulins, which is the same situation as *C. elegans* `tbb-6` at 55-58%.

**This species has 8 annotated beta-tubulin gene models**, a larger family than the 6 of *C. elegans* or the 4 of *H. contortus*. That is the number the seed asked for when it asked how many isotypes this species is understood to have.

### F007: OVOC10239 sits in the ben-1/tbb-1/tbb-2 clade without a one-to-one C. elegans orthologue

<i class="fa-solid fa-scale-balanced"></i> All-against-all alignment of the 8 *O. volvulus* models against the 6 *C. elegans* beta-tubulins gives OVOC10239 the following profile: `ben-1` 93.08%, `tbb-1` 91.76%, `tbb-2` 91.33%, `tbb-4` 89.29%, `mec-7` 87.05%, `tbb-6` 56.35%. OVOC10239 and `ben-1` are reciprocal best hits, but the margin over `tbb-1` is only **1.32 points** and over `tbb-2` only 1.75 points.

For contrast, the other two reciprocal best hits in the same comparison are clean: OVOC1834 to `tbb-4` at 95.73% with a 5.17-point margin, and OVOC1835 to `mec-7` at 91.89% with a 2.03-point margin. OVOC11556 also falls in the `ben-1`/`tbb-1`/`tbb-2` clade (88.27%, 86.06%, 85.84%) without being any gene's best hit. No OVOC model is the reciprocal best hit of `tbb-6`.

This is the same pattern reported for *H. contortus* ([PMID: 23416426](https://pubmed.ncbi.nlm.nih.gov/23416426/)): "We show that Hco-tbb-iso-1 is not a one-to-one orthologue with Cel-ben-1, the only β-tubulin gene in C. elegans that is a benzimidazole drug target. Instead, both Hco-tbb-iso-1 and Hco-tbb-iso-2 have a complex evolutionary relationship with three C. elegans β-tubulin genes: Cel-ben-1, Cel-tbb-1 and Cel-tbb-2."

A curation note should place OVOC10239 in the clade and stop there. Naming it the `ben-1` orthologue would import a drug-target inference that a 1.32-point margin does not carry.

### F008: Ser98 is private to the genomic clone at a site invariant in 22 beta-tubulins

<i class="fa-solid fa-circle-check"></i> The last support for a paralogy reading would have been that G98S is a diagnostic isotype marker. It is not. A 23-sequence beta-tubulin panel was aligned against O61358 (Needleman-Wunsch, match +2, mismatch -1, gap -6; sequences aligning below 45% identity were excluded as uninterpretable at single-residue resolution, with the exclusion printed). The residue aligning to position 98 is **Gly in 22 of 23 sequences (95.7%)**. The single exception is O61359 itself. Among the 22 sequences independent of O61359, **Gly98 is invariant (22/22)**.

The panel spans: *O. volvulus* OVOC10239 / A0A8R1TIY4 (100.00% to O61358); *C. elegans* `ben-1` 93.08%, `tbb-1` 91.76%, `tbb-2` 91.33%, `tbb-4` 89.29%, `mec-7` 87.05%, `tbb-6` 56.35%; *Brugia malayi* P18241 98.44% and A0A0N4TRB5 87.05%; *Wuchereria bancrofti* A0A3P7EHA7 75.22% and A0A3P7FS64 86.83%; *Haemonchus contortus* C5J0J0 and C5J0J6 both 91.96%; *Ascaris suum* A0A9J2PJ22 87.28% and A0A0M3IIB9 86.78%; human TUBB P07437 89.29%, TUBB2A Q13885 89.06%, TUBB6 Q9BUF5 85.04%; pig TUBB P02554 89.73%; *Drosophila* betaTub56D P61857 88.17% and betaTub85D P02557 72.65%. All carry Gly98.

Per-position agreement with O61358 across residues 90-106 runs 78.3-100%; position 98 scores 95.7%, with O61359 supplying the only mismatch. At the nucleotide level the change is GGC to AGC, a G-to-A transition at the first codon position, which is the commonest single-base sequencing and deamination error class. The second CDS difference (codon 8 CAA to CAG) is also a transition and is synonymous.

Two readings of Ser98 remain open: a rare field allele at a conserved site, or an error in the 1997 genomic clone. The transition type and the invariance of the site favour the artefact reading. Neither reading supports treating the two accessions as separate isotypes.

{{figure:plot_3.png|caption=Conservation at beta-tubulin residue 98 across 23 nematode, insect and mammalian beta-tubulins, with the two O61358/O61359 CDS differences and the published O. volvulus field SNP mapped onto AF019886 genomic coordinates. Gly98 is invariant in all 22 sequences independent of O61359.}}

### F009: AF019886 is the coordinate reference for published field SNP genotyping

Mapping the SNP coordinate reported by Nana-Djeunga et al. ([PMID: 22677339](https://pubmed.ncbi.nlm.nih.gov/22677339/)) onto the AF019886 record places position 1545 in exon 3 of the 9-exon, 3639 bp clone, at spliced CDS position 282, codon 94, third codon position, CAA to CAG, a synonymous A-to-G transition encoding Gln in both states. A synonymous third-position A/G change is the expected form for a neutral population marker, which fits the paper's use of it as a frequency marker: "The SNP at position 1545 (A/G) showed a significant increase in frequency of the less common nucleotide in the female worms following treatment."

The two differences between O61358 and O61359 map to the same record: CDS position 24 equals AF019886 position 24 (codon 8, synonymous), and CDS position 292 equals AF019886 position **1555** (codon 98, G98S). **The codon-98 site and the published SNP at 1545 are 10 bp apart in the same exon**, so both fall inside any single PCR amplicon tiling exon 3.

Bourguinat et al. ([PMID: 16197589](https://pubmed.ncbi.nlm.nih.gov/16197589/)) genotype allele a and allele b of the same gene in Cameroon and report: "We observed a deficit of heterozygous female worms leading to Hardy Weinberg disequilibrium." That establishes the locus is polymorphic in field populations, which keeps the allelic reading of codon 98 open rather than closed.

<i class="fa-solid fa-triangle-exclamation"></i> The coordinate assignment is my mapping of a published number onto the record, not a statement taken from the paper's full text. The abstract does not name its coordinate reference. Verification against the full text or the paper's primer table is required before the identification is treated as settled.

Two consequences follow for the corpus. AF019886 is a live coordinate reference in the *O. volvulus* ivermectin-resistance literature, so the entry should keep its ENA cross-reference even after the two gaps are merged; collapsing the records without preserving that link would break the connection between the corpus and the field genotyping data. And exon 3 has been amplified and sequenced in field worms across these studies, so reads covering position 1545 also cover position 1555.

### F010: No third public sequence exists to judge the disputed residue

<i class="fa-solid fa-database"></i> An exhaustive ENA and UniProt census tested whether the codon-98 question can be settled from deposited sequence. It cannot.

| Query | Result |
|---|---|
| ENA `sequence`, `tax_eq(6282)` | 16,281 records; 8 mention tubulin; **exactly 2 are beta-tubulin: AF019885 and AF019886** |
| ENA `coding` | 0 records |
| ENA `noncoding` | 0 records |
| ENA `analysis` | 7 records, all REFERENCE_ALIGNMENT RNA-seq BAMs from PRJEB2965; **no VCF, so no public variant call set** |
| UniProtKB `(taxonomy_id:6282) AND (protein_name:tubulin)` | 36 entries, of which **exactly 10 named "Tubulin beta chain"** |

The 10 "Tubulin beta chain" entries decompose as the 8 proteome gene models (A0A8R1TPS6, A0A8R1TIY4, A0A8R1TTR7, A0A8R1TU28, A0A2K6VJ45, A0A2K6W0J7, A0A8R1TPS0, A0A8R1TTK7, all from CMVM02 assembly contigs) plus O61358 (EMBL AF019885, AAC13548.1) and O61359 (EMBL AF019886, AAC13549.1). **This name-based enumeration independently reproduces the gene-model count of 8 and fixes the duplication at exactly 2 legacy entries.** Three of the 8 models share a source contig in pairs, matching the same-scaffold pairs already resolved as distinct non-overlapping loci by coordinates.

The field genotyping studies deposited nothing: neither [PMID: 22677339](https://pubmed.ncbi.nlm.nih.gov/22677339/) nor [PMID: 16197589](https://pubmed.ncbi.nlm.nih.gov/16197589/) has amplicons in ENA. That cuts two ways. The codon-98 question cannot be closed from deposited sequence, because the only two beta-tubulin deposits for this species are the two sequences whose difference is in question, so there is no third observation. And the AF019886 coordinate mapping of position 1545 cannot be cross-checked against any deposit, which raises rather than lowers the need for full-text verification.

### F011: 1,084 individually sequenced worms make the codon-98 test a pileup query

<i class="fa-solid fa-dna"></i> ENA `read_run`, `tax_eq(6282)`: 1,477 runs from 1,373 distinct samples, 5,337.6 Gbp. By strategy: WGS 607 runs, WGA 579, AMPLICON 156, Targeted-Capture 96, RNA-Seq 28, OTHER 7, miRNA-Seq 4. The WGS plus WGA subset is **1,186 runs from 1,084 distinct samples totalling 5,026 Gbp**.

| Study | Title | Samples | Gbp |
|---|---|---|---|
| PRJNA1189144 | Genetic Structuring and Estimation of Reproductive Adults in *O. volvulus* | 315 | 3,396.5 |
| PRJNA981587 | Whole genome sequencing of *Onchocerca volvulus* | 480 | 323.1 |
| PRJNA289926 | Variation in *Onchocerca volvulus* | 70 | 579.3 |
| PRJEB63468 | (unnamed) | 77 | 192.8 |
| PRJEB2083 | The genome sequence of the filarial nematode *Onchocerca volvulus* | 9 | 78.1 |

The 252 amplicon and targeted-capture runs do not help: the 156 AMPLICON runs are all PRJNA560089, which targets the mitochondrial genome, and the 96 Targeted-Capture runs are PRJNA973712 population genomics with no stated beta-tubulin target.

The target interval is **OVOC_OM4:5,350,121-5,353,758**, within which exon 3 carries both the codon-98 site (AF019886 position 1555) and the published SNP position 1545. The discriminating test is a read pileup at one position across 1,084 already-public worm genomes. It needs no new parasite material, no new sequencing and no field collection. <i class="fa-solid fa-triangle-exclamation"></i> I could not run it here: ENA read downloads at this scale and a short-read aligner are both outside this environment, and no precomputed variant catalogue exists to query instead.

{{figure:plot_4.png|caption=Public O. volvulus sequencing resources tested against the codon-98 allele question: ENA nucleotide records, UniProt entries, variant call sets and resequenced individuals. Exactly 2 of 16,281 nucleotide records are beta-tubulin and both are under review, but 1,084 individually sequenced worms exist.}}

### F012: The conclusion does not depend on the alignment method

<i class="fa-solid fa-circle-check"></i> Two sensitivity checks were run on the result the whole report rests on.

The pairwise identity was recomputed with no alignment step. O61358 and O61359 are both exactly 448 aa, so a direct position-wise comparison is valid. It gives 1 mismatch, at position 98, 0 gaps, identity 447/448 = **99.7768%**. The same direct read confirms Phe167, Glu198 and Phe200 in both. This number carries no dependence on the hand-written Needleman-Wunsch, its scoring scheme, or any substitution matrix.

The mapping of each accession onto the 8 gene models was repeated under 6 alignment-free measures (3-, 4-, 5- and 6-mer Jaccard similarity, best ungapped identity over relative offsets from -40 to +40, and 4-mer containment) and compared with the Needleman-Wunsch result.

| Quantity | Result |
|---|---|
| OVOC10239 is best hit | **14 of 14** query-method combinations |
| Distinct best hits observed | 1 (OVOC10239 only) |
| O61358 best score | 100.00% under every measure |
| O61359 best score | 97.33-99.78% depending on measure |
| Best-to-second margin | 10.79 to 56.42 percentage points |
| Runner-up identity | **method-dependent**: OVOC1834 under NW (88.84%, 88.62%), OVOC4135 under alignment-free (89.21%, 88.99%) |

Seven methods spanning two algorithmic families all place both accessions on OVOC10239 with a double-digit margin. The one method-dependent quantity is which model comes second, and that does not bear on the conclusion, because second place sits at least 10.79 points behind.

{{figure:plot_5.png|caption=Method sensitivity of the gene-model assignment. Left, scores for each accession against each gene model under Needleman-Wunsch and six alignment-free measures. Right, best-to-second margins, which range from 10.79 to 56.42 points. OVOC10239 is the best hit in all 14 query-method combinations.}}

---

## Mechanistic model and interpretation

The chain from the 1997 deposit to the present-day duplication is short and fully traceable.

```dot
digraph reconciliation {
  rankdir=TB;
  "1997 Klein et al.\nPMID 9576511" -> "AF019885\nmRNA, complete cds\n1420 bp";
  "1997 Klein et al.\nPMID 9576511" -> "AF019886\ngenomic DNA, partial cds\n3639 bp, 9 exons";
  "AF019885\nmRNA, complete cds\n1420 bp" -> "protein_id\nAAC13548.1" -> "UniProt O61358\n448 aa, Gly98";
  "AF019886\ngenomic DNA, partial cds\n3639 bp, 9 exons" -> "protein_id\nAAC13549.1" -> "UniProt O61359\n448 aa, Ser98\nFragment flag";
  "UniProt O61358\n448 aa, Gly98" -> "One locus\nOVOC10239\nWBGene00247048";
  "UniProt O61359\n448 aa, Ser98\nFragment flag" -> "One locus\nOVOC10239\nWBGene00247048";
  "One locus\nOVOC10239\nWBGene00247048" -> "Two corpus gaps\nare one gap";
  "UniProt O61359\n448 aa, Ser98\nFragment flag" -> "Ser98: field allele\nor clone error" [style=dashed];
  "Ser98: field allele\nor clone error" -> "Unresolved\npileup needed" [style=dashed];
}
```

The record-level mechanism of the duplication is the INSDC-to-TrEMBL mapping rule. One cloning project produced two deposits of one gene, a cDNA and its own genomic locus. INSDC assigned each a separate `protein_id`, because they are separate sequence records. TrEMBL creates one entry per INSDC `protein_id`, so two entries appeared for one gene product. The single-residue difference between them is independent of that mechanism: it is one nucleotide transition at a site that is invariant across 22 beta-tubulins, and it was carried along into the second entry.

Reading the three candidate interpretations against the measured background:

| Reading | Prediction if true | Observed | Verdict |
|---|---|---|---|
| Two distinct paralogous isotypes | Tens to hundreds of residue differences; near-saturated synonymous divergence; two gene models | 1 residue difference; 1 synonymous site in 1346 bp; one gene model | <i class="fa-solid fa-circle-xmark"></i> refuted |
| One isotype represented twice | Near-identity; both map to one model; shared exon-intron architecture | 99.78%; both to OVOC10239; 8/9 exons and 6/8 introns identical | <i class="fa-solid fa-circle-check"></i> supported |
| Allelic or strain variants of one locus | Applies to the single G98S difference, not to record identity | Locus is polymorphic in the field (PMID 16197589); no third sequence to judge Ser98 | <i class="fa-solid fa-circle-question"></i> open for codon 98 only |

The second and third readings are compatible at different levels. The records are one isotype, which settles the paralogy question. Within that, the single residue difference is either a rare allele or a clone error, and that sub-question is separate and open.

The reconciliation changes what the drug question is asking. Before it, the corpus posed two questions about two putative sequences. After it, there is one question about one isotype, OVOC10239, and that isotype sits in the clade containing the only validated *C. elegans* benzimidazole target without being its one-to-one orthologue.

---

## Evidence matrix

| Citation | Evidence type | Stance | Claim tested | Key finding | Context | Confidence and limitations |
|---|---|---|---|---|---|---|
| [PMID: 9576511](https://pubmed.ncbi.nlm.nih.gov/9576511/) | Primary, cloning | Supports | Are the two accessions two cDNAs? | "We cloned the genomic locus for the O. volvulus beta-tubulin cDNA" | *O. volvulus*, 1997 cloning study | High. Author statement of what was cloned. Corrects the seed premise directly. |
| ENA AF019885 | Database record | Supports | Record type of O61358 source | `mol_type="mRNA"`, complete cds, 1420 bp, CDS 37..1383 | INSDC record | High. Retrieved programmatically. |
| ENA AF019886 | Database record | Supports | Record type of O61359 source | `mol_type="genomic DNA"`, partial cds, 3639 bp, 9-exon CDS join | INSDC record | High. Retrieved programmatically. Explains the Fragment flag. |
| This analysis | Computational, alignment | Supports | Pairwise identity and differences | 447/448, 0 gaps, 99.7768%; single G98S at position 98 | UniProt O61358, O61359 | High. Reproduced with no aligner (both exactly 448 aa). |
| This analysis | Computational, CDS alignment | Supports | Nucleotide-level divergence | 2/1346 bp, 99.8514%; nt24 synonymous, nt292 G98S; both transitions | AF019885 CDS vs spliced AF019886 | High. 1 synonymous site excludes paralogy. |
| This analysis | Computational, local UniProt | Qualifies | Residue verification | Phe167, Glu198, Phe200 confirmed in both records | Local UniProt sequences | High. Verification only; no drug inference drawn. |
| This analysis | Computational, mapping | Supports | Do the accessions map to one model or two? | Both to OVOC10239 at 100.00% and 99.78%; runner-up 88.6-89.2% | 8 *O. volvulus* gene models | High. Margin of at least 10.79 points. |
| This analysis | Structural/evolutionary | Supports | Locus assignment independent of protein identity | 9 exons in both; 8/9 exon and 6/8 intron lengths identical | AF019886 vs OVOC10239, EBI Proteins API | High. Independent confirmation route. |
| This analysis | Computational, calibration | Supports | How divergent are genuine paralogues? | *C. elegans* 15 pairs 55.28-97.33%, median 89.53%; closest pair differs at 12 residues | *C. elegans* 6 beta-tubulins | High. Observed pair sits 2.45 points above the closest genuine pair. |
| [PMID: 23416426](https://pubmed.ncbi.nlm.nih.gov/23416426/) | Primary, gene family | Supports | Family size in parasitic nematodes | 4 beta-tubulin isotype genes characterised in *H. contortus* | *H. contortus* | High. Calibration background for family size. |
| [PMID: 23416426](https://pubmed.ncbi.nlm.nih.gov/23416426/) | Primary, phylogeny | Qualifies | Is OVOC10239 the `ben-1` orthologue? | Hco-tbb-iso-1 is "not a one-to-one orthologue with Cel-ben-1" | *H. contortus* vs *C. elegans* | High. Same pattern as the 1.32-point OVOC10239 margin. |
| This analysis | Computational, RBH | Qualifies | Orthology of OVOC10239 | `ben-1` reciprocal best hit at 93.08% but only 1.32 points over `tbb-1` | 8 OVOC vs 6 *C. elegans* models | Medium. Supports clade assignment only, not an orthology call. |
| This analysis | Computational, coordinates | Supports | Are the 8 models 8 real loci? | 8 distinct WBGenes, non-overlapping, all beta-tubulin by class assignment | EBI Proteins API | High. Refutes the split-model concern. |
| This analysis | Computational, 23-seq panel | Supports | Is G98S a paralogy marker? | Gly98 in 22/23; invariant in all 22 sequences independent of O61359 | Nematode, insect, mammal beta-tubulins | High. Low-identity sequences excluded with the filter printed. |
| [PMID: 22677339](https://pubmed.ncbi.nlm.nih.gov/22677339/) | Primary, field genotyping | Qualifies | Is the locus genotyped in the field? | "The SNP at position 1545 (A/G) showed a significant increase in frequency of the less common nucleotide in the female worms following treatment" | *O. volvulus*, Cameroon field worms | Medium for the coordinate mapping. The abstract does not name its reference sequence; my mapping needs full-text verification. |
| [PMID: 16197589](https://pubmed.ncbi.nlm.nih.gov/16197589/) | Primary, population genetics | Qualifies | Is the locus polymorphic? | "We observed a deficit of heterozygous female worms leading to Hardy Weinberg disequilibrium" | *O. volvulus*, Cameroon, ivermectin-naive | High. Keeps the allelic reading of codon 98 open. |
| ENA portal census | Database | Qualifies | Can codon 98 be settled from deposits? | 2 of 16,281 records are beta-tubulin, and they are the two under review; 0 VCFs | *O. volvulus*, all ENA | High. Exhaustive query, not a sample. |
| UniProtKB census | Database | Supports | Size of the duplication | 10 "Tubulin beta chain" entries = 8 gene models + O61358 + O61359 | UniProtKB | High. Independent route to the same count of 8. |
| ENA read_run census | Database | Qualifies | Could codon 98 be settled at all? | 1,186 WGS/WGA runs from 1,084 worms, 5,026 Gbp | *O. volvulus*, 5 large studies | High for the counts. The pileup itself was not run here. |
| Method-sensitivity check (this analysis) | Computational | Supports | Does the result depend on the aligner? | OVOC10239 best in 14/14 combinations; margins 10.79-56.42 points | 6 alignment-free measures plus NW | High. Removes the aligner rather than varying its parameters. |

---

## GO curation implications

<i class="fa-solid fa-triangle-exclamation"></i> **No GO annotation is proposed, changed, or removed on the basis of this analysis.** The seed prohibits it, and the analysis does not support it: a sequence reconciliation establishes record identity, not molecular function evidence.

What the analysis does affect is the scope of the existing review, and these are leads requiring curator verification.

| Item | Current state | Lead | Evidence basis | Confidence |
|---|---|---|---|---|
| Knowledge gap on O61359 | Separate gap: is this the benzimidazole target? | Merge with the O61358 gap; they are one question about OVOC10239 | Both map to one model, 100.00% / 99.78%, runner-up at 88.6-89.2% | High |
| Knowledge gap on O61358 | Separate gap | Same merge | As above | High |
| O61359 description | "near-complete cDNA" | Correct to: conceptual translation of the genomic locus AF019886, 9-exon partial cds | ENA record `mol_type="genomic DNA"`; PMID 9576511 abstract | High |
| Corpus duplication | Two entries under `tub` | One gene product, OVOC10239 (WBGene00247048) | Exon architecture plus identity plus census | High for the biology |
| UniProt merge | Two TrEMBL entries | **Candidate correction only.** Two INSDC protein_ids legitimately support two entries under current policy | Record-level, not sequence-level | Medium; needs a curator decision against UniProt policy |
| Orthology note | None recorded | Place OVOC10239 in the `ben-1`/`tbb-1`/`tbb-2` clade; do not name it the `ben-1` orthologue | 1.32-point RBH margin; PMID 23416426 precedent | High for the caution |
| Residue 98 | Undocumented | Record as untested. Do not write "allelic variant" | No third public sequence exists | High |
| ENA cross-reference | Present on O61359 | Keep AF019886 even after merging | It is the coordinate reference for field SNP genotyping | Medium, pending full-text check |

If a GO-relevant statement is wanted at all, the one the evidence supports is a negative: no *O. volvulus* loss-of-function, allele-swap, biochemical or resistance-mapping experiment has tested either accession as a benzimidazole target, and nothing in this analysis changes that. The verification of Phe200 is a residue check and carries no functional conclusion here.

---

## Mechanistic scope

The immediate question tested is record identity, not molecular activity. The direct result is that two UniProt accessions describe one gene product encoded at one genomic locus. Everything downstream of that is separate and was not tested.

| Layer | Status in this analysis |
|---|---|
| Record identity: do O61358 and O61359 describe one gene product? | **Tested directly.** Yes, by sequence, by exon architecture, and by gene-model mapping. |
| Locus identity: which gene model? | **Tested directly.** OVOC10239 / WBGene00247048. |
| Family structure: how many isotypes does the species have? | **Tested directly.** 8 annotated beta-tubulin gene models, 8 distinct loci. |
| Clade placement relative to *C. elegans* | **Tested, with a caveat.** `ben-1`/`tbb-1`/`tbb-2` clade; the 1.32-point margin does not support a one-to-one orthology call. |
| Residue 98 allele status | **Not resolvable from available data.** No third observation exists. |
| Heterodimerisation with alpha-tubulin | Not tested here. Taken as already recorded in the seed. |
| Benzimidazole binding by this isotype | **Not tested and not inferred.** Out of scope by instruction and by evidence. |
| Drug sensitivity of the parasite | Not tested. No inference drawn from Phe200. |

Answering whether OVOC10239 is engaged by benzimidazoles still requires an experiment that has not been done. The value of the reconciliation for that future work is that it names a single target sequence to test instead of two.

---

## Conflicts and alternatives

**The seed's premise about O61359 conflicts with the record.** The seed states O61359 is "a near-complete cDNA". ENA AF019886 is genomic DNA with a 9-exon CDS. This matters because the seed built a caveat on it: that differences lying only in a region one sequence does not span cannot support a paralogy claim. That caveat is void, because both proteins are 448 aa and align end to end with 0 gaps. The single difference lies inside the shared region, and it still does not support paralogy, for independent reasons.

**Why G98S cannot be read as a paralogy marker.** A reader could argue that one amino acid difference at a conserved site is exactly what distinguishes isotypes. The 23-sequence panel refutes it directly: Gly98 is invariant across all 22 sequences other than O61359, spanning six *C. elegans* genes from 93.08% down to 56.35% identity, four filarial sequences, two *H. contortus*, two *Ascaris*, three human, one pig and two *Drosophila*. A site that distinguishes isotypes would vary between isotypes. This one does not vary anywhere except in a single 1997 genomic clone.

**Database carry-over is the mechanism of the duplication, and it is also the obstacle to fixing it.** TrEMBL creates one entry per INSDC `protein_id`. AAC13548.1 and AAC13549.1 are two valid protein_ids from two valid sequence records, so two entries are the policy-correct outcome even though one gene is involved. A curator should treat the corpus action (merge the two gaps, record one isotype) and the UniProt action (merge two entries) as separate decisions with different evidence requirements.

**The codon-98 question is answerable from data that already exists, and that cuts against closing it prematurely.** Exon 3 of AF019886 carries both the codon-98 site (position 1555) and the published SNP at position 1545, 10 bp apart, so any amplicon tiling exon 3 covers both. If Ser98 were a field allele at appreciable frequency it should have appeared in the genotyping studies. Those studies deposited no sequence, so the inference cannot be made from the public record.

The ENA census makes the limitation exact. Of 16,281 *O. volvulus* nucleotide records, exactly 2 are beta-tubulin, and they are the two under review. The `coding` and `noncoding` result classes are empty. The 7 `analysis` records are RNA-seq alignments, not variant calls. There is no third observation of this locus in the public sequence record and no variant catalogue to query. A curator should write "untested" and not "allelic variant".

The same absence affects the SNP coordinate mapping. Because the genotyping studies deposited nothing, my placement of position 1545 at exon 3 codon 94 cannot be cross-checked against any deposit. That raises the need for full-text verification rather than lowering it.

**What does exist is 1,084 sequenced worms.** 1,186 WGS and WGA runs totalling 5,026 Gbp cover this species, led by PRJNA1189144 (315 samples, 3,396.5 Gbp) and PRJNA981587 (480 samples). The codon-98 question is a pileup at one position in an interval that is already known, OVOC_OM4:5,350,121-5,353,758.

**OVOC10239 is in the `ben-1` clade, and the margin is too small to say more.** The reciprocal best hit with `ben-1` at 93.08% leads `tbb-1` by 1.32 points and `tbb-2` by 1.75. By comparison, OVOC1834 to `tbb-4` leads by 5.17 points and OVOC1835 to `mec-7` by 2.03. [PMID: 23416426](https://pubmed.ncbi.nlm.nih.gov/23416426/) reports the same resistance to one-to-one assignment in *H. contortus*. A corpus note that named OVOC10239 "the *O. volvulus* `ben-1` orthologue" would smuggle in a drug-target inference the orthology data does not carry.

---

## Limitations and knowledge gaps

### <i class="fa-solid fa-circle-question"></i> Gap 1: Is Ser98 a field allele or a clone error?

**What was checked.** Position 98 across 23 beta-tubulins (Gly in 22, invariant in all 22 independent of O61359). The nucleotide change is a G-to-A transition at codon position 1, the commonest sequencing and deamination error class. The current reference gene model carries Gly98. An exhaustive ENA census found no third beta-tubulin sequence for this species and no variant call set.

**Why it matters.** It determines whether a curator writes "allelic variant at residue 98" or "single-clone difference, untested". The first implies population-level variation that has not been demonstrated; the second is what the evidence supports.

**What would resolve it.** A read pileup at OVOC_OM4:5,350,121-5,353,758, codon 98, across the 1,084 public worm genomes. The question is bounded on both sides: it cannot be answered from deposited sequence, and it can be answered from deposited reads.

### <i class="fa-solid fa-triangle-exclamation"></i> Gap 2: Does the SNP coordinate mapping hold against the paper's full text?

**What was checked.** Position 1545 from [PMID: 22677339](https://pubmed.ncbi.nlm.nih.gov/22677339/) maps onto AF019886 exon 3, spliced CDS position 282, codon 94, third position, synonymous. The abstract does not name its coordinate reference, and full-text retrieval was not available in this environment.

**Why it matters.** The claim that AF019886 is a live coordinate reference in the ivermectin-resistance literature rests on it, and that claim drives the recommendation to keep the ENA cross-reference after merging.

**What would resolve it.** Reading the paper's methods and primer table. One curator action, a few minutes.

### <i class="fa-solid fa-triangle-exclamation"></i> Gap 3: WormBase ParaSite could not be queried

ParaSite REST timed out on every attempt across multiple iterations. Gene model coordinates, exon structures and identifiers came from the EBI Proteins API instead, which cross-references the same WBParaSite and EnsemblMetazoa gene models. The two routes agree on the count of 8, and the UniProtKB name-based census reproduced that count by a third route. The gene-model enumeration does not depend on a single source, but a beta-tubulin gene model with no UniProt protein entry would have been missed, and a curator with ParaSite access should confirm the OVOC10239 coordinates directly.

### <i class="fa-solid fa-triangle-exclamation"></i> Gap 4: No BLAST or EMBOSS

Biopython was unavailable in the executor, so all alignments are a hand-written Needleman-Wunsch. This was tested rather than assumed away (F012): the pairwise identity was reproduced with no aligner, and the gene-model assignment held under six alignment-free measures in 14 of 14 combinations. A curator rerunning with BLASTP should expect the same winner and may see a different runner-up between OVOC1834 and OVOC4135.

### <i class="fa-solid fa-circle-question"></i> Gap 5: The 1 nt and 2 nt intron length differences

Intron 1 differs by 1 nt and intron 3 by 2 nt between the AF019886 clone and the OVOC10239 model. These are small indel polymorphisms or sequencing differences. They were not independently verified and would be resolved by the same pileup that settles codon 98.

### <i class="fa-solid fa-triangle-exclamation"></i> Gap 6: What this does not settle

The analysis does not establish which isotype benzimidazoles engage, and no verdict on that is offered. It does not test heterodimerisation, microtubule assembly, or any molecular function. It does not propose, modify or remove a GO term. The verification of Phe167, Glu198 and Phe200 in both records is a residue check, and no drug-sensitivity inference follows from it.

---

## Proposed follow-up experiments and actions

### <i class="fa-solid fa-dna"></i> Test 1: Read pileup at codon 98 (highest value, no new material)

Align reads from the 1,186 public WGS and WGA runs (PRJNA1189144, 315 samples; PRJNA981587, 480; PRJNA289926, 70; PRJEB63468, 77; PRJEB2083, 9) to the reference assembly and extract the pileup at OVOC_OM4:5,350,121-5,353,758, specifically codon 98 (AF019886 position 1555). Report the allele frequency of the GGC/AGC state across 1,084 worms.

If Ser98 appears at any appreciable frequency, it is a field allele and the curator writes "allelic variant". If it appears in zero or near-zero worms, it is a clone-level error and the curator writes "single-clone difference". The same pileup resolves the intron-length differences of Gap 5. This was not run here because read downloads at the 5,026 Gbp scale and a short-read aligner are outside the environment.

### <i class="fa-solid fa-book-open"></i> Test 2: Full-text verification of the SNP coordinate (lowest cost)

Read the methods and primer table of [PMID: 22677339](https://pubmed.ncbi.nlm.nih.gov/22677339/) to confirm that position 1545 is numbered against AF019886. This confirms or voids the claim that AF019886 is the coordinate reference for field genotyping, which drives the recommendation to preserve the ENA cross-reference.

### <i class="fa-solid fa-magnifying-glass"></i> Test 3: BLASTP and EMBOSS rerun (partially done)

The mapping was already tested under seven methods spanning two algorithmic families, with OVOC10239 winning 14 of 14. A curator with BLASTP and EMBOSS Needle available can close the remaining method question in minutes. The expected result is the same winner with a double-digit margin; the runner-up may differ between OVOC1834 and OVOC4135.

### <i class="fa-solid fa-magnifying-glass"></i> Test 4: Direct WormBase ParaSite gene query

Query ParaSite for all beta-tubulin gene models in the current *O. volvulus* assembly from a network that can reach the endpoint. This would close Gap 3 by catching any model that has no UniProt protein entry and would therefore be invisible to both UniProt query routes used here.

### <i class="fa-solid fa-flask"></i> Test 5: What would settle the drug question (out of scope here, listed for completeness)

Nothing in this report addresses benzimidazole engagement. Doing so requires an experiment on *O. volvulus* beta-tubulin that has not been performed: heterologous expression of the OVOC10239 product with a benzimidazole binding assay, or an allele-swap in a tractable nematode replacing `ben-1` with OVOC10239 and measuring benzimidazole sensitivity.

---

## Curation leads

All items below are **leads requiring curator verification**, not confirmed corrections.

**Lead 1: Merge the two knowledge gaps.** The gaps on O61358 and O61359 ask the same question about the same gene product. Both map to OVOC10239 at 100.00% and 99.78%, with the runner-up at 88.6-89.2%. Confidence: high.

**Lead 2: Correct the O61359 description.** Replace "near-complete cDNA" with a statement that O61359 is the conceptual translation of AF019886, the cloned genomic locus (genomic DNA, 9-exon partial cds, 3639 bp), of the same gene whose mRNA is AF019885 / O61358. Verify against the ENA record and the [PMID: 9576511](https://pubmed.ncbi.nlm.nih.gov/9576511/) abstract snippet: "We cloned the genomic locus for the O. volvulus beta-tubulin cDNA and compared its organization to the reported genomic loci for beta-tubulin in B. pahangi and O. gibsoni." Confidence: high.

**Lead 3: Record the duplication as exactly two entries.** UniProtKB holds 10 entries named "Tubulin beta chain" for taxon 6282: the 8 proteome gene models plus these two legacy entries. The corpus duplication is complete at two. Confidence: high.

**Lead 4: Name the UniProt merge a candidate correction.** The biology supports one entry. UniProt policy creates one TrEMBL entry per INSDC `protein_id`, and AAC13548.1 and AAC13549.1 are two valid protein_ids, so the merge needs a curator decision against policy rather than against evidence. Confidence: medium for the record action, high for the underlying biology.

**Lead 5: Keep the AF019886 ENA cross-reference when merging.** AF019886 appears to be the coordinate reference for published *O. volvulus* beta-tubulin SNP genotyping. Dropping the link would break the connection between the corpus and the field data. Verify with Test 2 first. Confidence: medium, pending full-text check.

**Lead 6: Bounded phrasing for a residue-98 note.** Acceptable wording: "O61359 carries Ser at residue 98 where O61358, the current gene model OVOC10239, and 21 other beta-tubulins across nematodes, insects and mammals carry Gly. Whether this is a rare field allele or an error in the 1997 genomic clone is untested; no third public sequence of this locus exists." Do not write "allelic variant". Confidence: high for the wording constraint.

**Lead 7: Clade note for OVOC10239.** Acceptable wording: "OVOC10239 falls in the beta-tubulin clade containing *C. elegans* `ben-1`, `tbb-1` and `tbb-2` (93.08%, 91.76%, 91.33%). The 1.32-point margin over `tbb-1` does not support a one-to-one `ben-1` orthology call, consistent with the pattern reported for *H. contortus* in [PMID: 23416426](https://pubmed.ncbi.nlm.nih.gov/23416426/)." Confidence: high.

**Lead 8: No GO action.** Do not add, remove, generalise or specialise a GO term on the basis of this analysis. Confidence: high, by instruction and by evidence.

### Candidate references with snippets to verify

| PMID | Snippet | What it supports |
|---|---|---|
| [9576511](https://pubmed.ncbi.nlm.nih.gov/9576511/) | "We cloned the genomic locus for the O. volvulus beta-tubulin cDNA and compared its organization to the reported genomic loci for beta-tubulin in B. pahangi and O. gibsoni." | The two accessions are a cDNA and its own genomic locus |
| [9576511](https://pubmed.ncbi.nlm.nih.gov/9576511/) | "The comparison reinforces the conclusion that the published O. gibsoni gene is in a different family, possibly the beta2 family previously described in B. pahangi." | The authors separated filarial beta-tubulin families by divergence |
| [23416426](https://pubmed.ncbi.nlm.nih.gov/23416426/) | "Further to the previously identified Hco-tbb-iso-1 and Hco-tbb-iso-2 genes, we have characterized two additional family members designated Hco-tbb-iso-3 and Hco-tbb-iso-4." | Family-size calibration: 4 isotypes in *H. contortus* |
| [23416426](https://pubmed.ncbi.nlm.nih.gov/23416426/) | "We show that Hco-tbb-iso-1 is not a one-to-one orthologue with Cel-ben-1, the only β-tubulin gene in C. elegans that is a benzimidazole drug target. Instead, both Hco-tbb-iso-1 and Hco-tbb-iso-2 have a complex evolutionary relationship with three C. elegans β-tubulin genes: Cel-ben-1, Cel-tbb-1 and Cel-tbb-2." | Caution against naming OVOC10239 the `ben-1` orthologue |
| [22677339](https://pubmed.ncbi.nlm.nih.gov/22677339/) | "The SNP at position 1545 (A/G) showed a significant increase in frequency of the less common nucleotide in the female worms following treatment" | The published coordinate being mapped onto AF019886 |
| [22677339](https://pubmed.ncbi.nlm.nih.gov/22677339/) | "Four single nucleotide polymorphisms (SNPs) occurring in the β-tubulin gene of these parasites were investigated" | The study genotypes this gene by numeric coordinate |
| [16197589](https://pubmed.ncbi.nlm.nih.gov/16197589/) | "We observed a deficit of heterozygous female worms leading to Hardy Weinberg disequilibrium" | The locus is polymorphic in field populations, keeping the allelic reading of codon 98 open |

### Suggested questions for the curator

Should the corpus hold one entry or two for a cDNA and its own genomic clone when UniProt policy keeps them separate? Does the review want the clade note for OVOC10239 recorded, given that it stops short of an orthology call? Is a residue-98 note wanted at all, or is "untested" better left implicit?

---

## Evidence base

Four papers were reviewed. Each is used for a specific claim, and none is used beyond its abstract.

*Cloning and characterization of cDNAs encoding beta-tubulin from Dirofilaria immitis and Onchocerca volvulus* ([PMID: 9576511](https://pubmed.ncbi.nlm.nih.gov/9576511/)) is the source publication for both accessions. Its abstract states that the authors cloned the genomic locus of the *O. volvulus* beta-tubulin cDNA, which is the single most informative piece of evidence in this report: it establishes the relationship between AF019885 and AF019886 by author statement rather than by inference. The same abstract shows the authors used sequence divergence to separate filarial beta-tubulin families, placing the *O. gibsoni* gene in a different family from their *O. volvulus* pair.

*Characterization and comparative analysis of the complete Haemonchus contortus β-tubulin gene family and implications for benzimidazole resistance in strongylid nematodes* ([PMID: 23416426](https://pubmed.ncbi.nlm.nih.gov/23416426/)) supplies two things. The family-size calibration, 4 isotype genes in a parasitic nematode, supports the use of small well-separated families as the background against which a 99.78% pair is read. And the finding that Hco-tbb-iso-1 is not a one-to-one orthologue of Cel-`ben-1`, having instead a complex relationship with three *C. elegans* genes, is the precedent for stopping at clade assignment for OVOC10239 rather than making an orthology call on a 1.32-point margin.

*Single nucleotide polymorphisms in β-tubulin selected in Onchocerca volvulus following repeated ivermectin treatment: possible indication of resistance selection* ([PMID: 22677339](https://pubmed.ncbi.nlm.nih.gov/22677339/)) genotypes four SNPs in the *O. volvulus* beta-tubulin gene and reports a frequency shift at position 1545 (A/G) in female worms after treatment. This paper is used only for its published coordinate and its demonstration that the gene is genotyped in field worms. The placement of 1545 on AF019886 is my mapping, not the paper's statement, and the abstract does not name its reference sequence.

*Genetic polymorphism of the beta-tubulin gene of Onchocerca volvulus in ivermectin naïve patients from Cameroon, and its relationship with fertility of the worms* ([PMID: 16197589](https://pubmed.ncbi.nlm.nih.gov/16197589/)) reports a deficit of heterozygous female worms producing Hardy-Weinberg disequilibrium. It is used for one claim: the locus is polymorphic in field populations, which keeps the allelic reading of codon 98 open rather than closing it in favour of the artefact reading.

A PubMed search for *O. volvulus* beta-tubulin polymorphism with an allele and strain focus returned no additional papers beyond these. Reviews and database records were treated as orientation, with the exception of ENA and UniProtKB records, which are used as primary record-level evidence about what the accessions are, which is exactly the question at issue.

---

## Provenance artefacts

All analyses are saved in `provenance/` with executed code and output.

| Artefact | Content |
|---|---|
| `plot_1.png` + `.json` | Gene-model identity mapping, benzimidazole residues, paralogue background |
| `plot_2.png` + `.json` | Exon and intron architecture comparison |
| `plot_3.png` + `.json` | Residue-98 conservation across 23 sequences, SNP coordinate mapping |
| `plot_4.png` + `.json` | Public sequence resource census |
| `plot_5.png` + `.json` | Method sensitivity of the gene-model assignment |
| `iter1_transcript.json`, `iter2_transcript.json` | Executed code with output |
| `table_O61358_vs_O61359_differences.csv` | The 2 CDS differences with codon consequences |
| `table_accession_to_gene_model_identity.csv` | Both accessions against all 8 models |
| `table_paralogue_divergence_calibration.csv` | 15 *C. elegans* pairs plus *O. volvulus* pairs |
| `table_gene_model_coordinates.csv` | 8 WBGene loci with coordinates and strands |
| `table_exon_intron_concordance.csv` | 9 exons and 8 introns, clone vs model |
| `table_ovoc_vs_celegans_identity.csv` | 8 × 6 orthology matrix |
| `table_tubulin_class_assignment.csv` | Beta vs alpha vs gamma for all 8 models |
| `table_residue98_conservation.csv` | 23-sequence panel at position 98 |
| `table_AF019886_coordinate_mapping.csv` | Positions 24, 1545, 1555 mapped to exons and codons |
| `table_ena_ovolvulus_tubulin_records.csv` | The 8 tubulin-mentioning records of 16,281 |
| `table_ena_ovolvulus_sequencing_studies.csv` | Read-run census by study |
| `table_ena_ovolvulus_analysis_records.csv` | The 7 analysis records |
| `table_uniprot_ovolvulus_tubulin_entries.csv` | The 36 entries and the 10 beta-tubulins |
| `table_codon98_data_availability.csv` | What can and cannot answer the codon-98 question |
| `table_method_robustness_gene_model_assignment.csv` | 14 query-method combinations |
| `table_evidence_matrix.csv` | 17-row evidence matrix |
| `table_go_decision.csv` | 6-row GO decision table |

Every figure in this report is the output of code that ran. Nothing is drawn to illustrate an analysis that was not performed.

**Analyses attempted and not completed, stated plainly:** WormBase ParaSite REST timed out on every call across all five iterations, so gene-model coordinates came from the EBI Proteins API. The read pileup at codon 98 was not run, because ENA read downloads at the 5,026 Gbp scale and a short-read aligner are outside this environment. Full-text retrieval of [PMID: 22677339](https://pubmed.ncbi.nlm.nih.gov/22677339/) was not available, so the SNP coordinate mapping rests on the abstract plus my own arithmetic on the AF019886 record. BLAST and EMBOSS were unavailable; the alignment work used a hand-written Needleman-Wunsch whose influence on the conclusions was measured rather than assumed.


## Artifacts

- [OpenScientist final report](openscientist_artifacts/final_report.html)
- [OpenScientist final report](openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](openscientist_artifacts/provenance.json)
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
- [OpenScientist table AF019886 coordinate mapping](openscientist_artifacts/provenance_table_AF019886_coordinate_mapping.csv)
- [OpenScientist table O61358 vs O61359 differences](openscientist_artifacts/provenance_table_O61358_vs_O61359_differences.csv)
- [OpenScientist table accession to gene model identity](openscientist_artifacts/provenance_table_accession_to_gene_model_identity.csv)
- [OpenScientist table codon98 data availability](openscientist_artifacts/provenance_table_codon98_data_availability.csv)
- [OpenScientist table ena ovolvulus analysis records](openscientist_artifacts/provenance_table_ena_ovolvulus_analysis_records.csv)
- [OpenScientist table ena ovolvulus sequencing studies](openscientist_artifacts/provenance_table_ena_ovolvulus_sequencing_studies.csv)
- [OpenScientist table ena ovolvulus tubulin records](openscientist_artifacts/provenance_table_ena_ovolvulus_tubulin_records.csv)
- [OpenScientist table evidence matrix](openscientist_artifacts/provenance_table_evidence_matrix.csv)
- [OpenScientist table exon intron concordance](openscientist_artifacts/provenance_table_exon_intron_concordance.csv)
- [OpenScientist table gene model coordinates](openscientist_artifacts/provenance_table_gene_model_coordinates.csv)
- [OpenScientist table go decision](openscientist_artifacts/provenance_table_go_decision.csv)
- [OpenScientist table method robustness gene model assignment](openscientist_artifacts/provenance_table_method_robustness_gene_model_assignment.csv)
- [OpenScientist table ovoc vs celegans identity](openscientist_artifacts/provenance_table_ovoc_vs_celegans_identity.csv)
- [OpenScientist table paralogue divergence calibration](openscientist_artifacts/provenance_table_paralogue_divergence_calibration.csv)
- [OpenScientist table residue98 conservation](openscientist_artifacts/provenance_table_residue98_conservation.csv)
- [OpenScientist table tubulin class assignment](openscientist_artifacts/provenance_table_tubulin_class_assignment.csv)
- [OpenScientist table uniprot ovolvulus tubulin entries](openscientist_artifacts/provenance_table_uniprot_ovolvulus_tubulin_entries.csv)

## Reference Validation

Checked with `linkml-reference-validator` 0.9.1.

| Outcome | Count |
| --- | --- |
| References checked | 4 |
| Resolved | 4 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 4 |
| On topic | 1 |
| Off topic | 0 |

All extracted references resolved successfully.