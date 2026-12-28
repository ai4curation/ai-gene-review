---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-07T13:58:52.554405'
end_time: '2026-12-07T14:56:55.392701'
duration_seconds: 3482.84
template_file: templates/gene_hypothesis_deep_research.md
template_variables:
  organism: CANAL
  gene: CYB5
  gene_symbol: CYB5
  uniprot_accession: A0A1D8PQP7
  taxon_id: NCBITaxon:237561
  taxon_label: Candida albicans SC5314
  focus_type: free_text
  hypothesis_slug: kgap-cyb5-topology
  hypothesis_text: 'The subcellular localisation and membrane topology of Candida
    albicans Cyb5 have not been directly measured, and the question is how far a sequence
    and comparative analysis can take the assignment beyond transfer from orthologues.
    Already recorded and not to be re-derived: that this is a small tail-anchored
    fungal microsomal cytochrome b5, predicted to bind heme through the conserved
    cytochrome-b5 domain and to sit in the endoplasmic reticulum or microsomal membrane
    with its heme domain on the cytosolic face, that PTHR19359:SF150 membership and
    orthology to the S. cerevisiae protein support an ER or microsomal assignment
    but are transferred or inferred rather than direct data, and that disruption in
    this organism showed the gene is nonessential but needed for normal ergosterol
    biosynthesis and wild-type azole tolerance, consistent with an electron-carrier
    role for sterol oxygenases. Single analysis only. Treat the topology as a prediction
    problem with testable internal structure rather than a label to transfer. Identify
    the C-terminal hydrophobic segment, give its boundaries and its hydrophobicity,
    and say whether its length and composition fit a tail anchor that inserts without
    crossing the membrane rather than a conventional transmembrane helix; state the
    criteria used, since that distinction is what determines the final topology. Then
    apply the charge rules that orient such segments: report the net charge of the
    short C-terminal tail beyond the hydrophobic segment and of the flanking residues,
    and say which orientation those charges favour and how strongly, naming the positions
    and confirming each against the local UniProt record. State whether the heme-binding
    histidines of the cytochrome-b5 domain are present and where they sit relative
    to the anchor, since their position fixes which side of the membrane the functional
    domain occupies. Then ask what the organism-specific evidence can add. State whether
    any C. albicans proteomic or fractionation dataset detects this protein and in
    which fraction, naming the datasets, and say plainly if none resolves it, since
    a published ER-fraction detection would convert an inference into direct evidence
    and its absence should be reported as a retrieval result rather than as a biological
    negative. Consider also whether the functional genetics constrains the location:
    an electron carrier for sterol oxygenases must be in the same membrane as those
    enzymes, so state where the relevant sterol enzymes of this organism are localised
    and whether that forces the assignment. Finally give the topology the evidence
    supports and the strength it deserves, and distinguish clearly between what is
    predicted, what is transferred from the S. cerevisiae orthologue, and what is
    measured in this organism. If the assignment remains an inference, say so plainly;
    that is the expected answer and recording it precisely is the point. Note that
    this gap is shared verbatim with the Nakaseomyces glabratus orthologue reviewed
    in this corpus, so state explicitly whether your reasoning would transfer to that
    protein or whether its sequence differs in any way that matters.'
  term_context: No specific term context supplied.
  reference_context: No specific reference context supplied.
  source_file: genes/CANAL/CYB5/CYB5-ai-review.yaml
  source_selector: free-text
  source_context_yaml: "hypothesis: 'The subcellular localisation and membrane topology\
    \ of Candida albicans Cyb5 have not been\n  directly measured, and the question\
    \ is how far a sequence and comparative analysis can take the assignment\n  beyond\
    \ transfer from orthologues. Already recorded and not to be re-derived: that this\
    \ is a small tail-anchored\n  fungal microsomal cytochrome b5, predicted to bind\
    \ heme through the conserved cytochrome-b5 domain and\n  to sit in the endoplasmic\
    \ reticulum or microsomal membrane with its heme domain on the cytosolic face,\n\
    \  that PTHR19359:SF150 membership and orthology to the S. cerevisiae protein\
    \ support an ER or microsomal\n  assignment but are transferred or inferred rather\
    \ than direct data, and that disruption in this organism\n  showed the gene is\
    \ nonessential but needed for normal ergosterol biosynthesis and wild-type azole\
    \ tolerance,\n  consistent with an electron-carrier role for sterol oxygenases.\
    \ Single analysis only. Treat the topology\n  as a prediction problem with testable\
    \ internal structure rather than a label to transfer. Identify the\n  C-terminal\
    \ hydrophobic segment, give its boundaries and its hydrophobicity, and say whether\
    \ its length\n  and composition fit a tail anchor that inserts without crossing\
    \ the membrane rather than a conventional\n  transmembrane helix; state the criteria\
    \ used, since that distinction is what determines the final topology.\n  Then\
    \ apply the charge rules that orient such segments: report the net charge of the\
    \ short C-terminal\n  tail beyond the hydrophobic segment and of the flanking\
    \ residues, and say which orientation those charges\n  favour and how strongly,\
    \ naming the positions and confirming each against the local UniProt record.\n\
    \  State whether the heme-binding histidines of the cytochrome-b5 domain are present\
    \ and where they sit\n  relative to the anchor, since their position fixes which\
    \ side of the membrane the functional domain\n  occupies. Then ask what the organism-specific\
    \ evidence can add. State whether any C. albicans proteomic\n  or fractionation\
    \ dataset detects this protein and in which fraction, naming the datasets, and\
    \ say plainly\n  if none resolves it, since a published ER-fraction detection\
    \ would convert an inference into direct\n  evidence and its absence should be\
    \ reported as a retrieval result rather than as a biological negative.\n  Consider\
    \ also whether the functional genetics constrains the location: an electron carrier\
    \ for sterol\n  oxygenases must be in the same membrane as those enzymes, so state\
    \ where the relevant sterol enzymes\n  of this organism are localised and whether\
    \ that forces the assignment. Finally give the topology the\n  evidence supports\
    \ and the strength it deserves, and distinguish clearly between what is predicted,\
    \ what\n  is transferred from the S. cerevisiae orthologue, and what is measured\
    \ in this organism. If the assignment\n  remains an inference, say so plainly;\
    \ that is the expected answer and recording it precisely is the\n  point. Note\
    \ that this gap is shared verbatim with the Nakaseomyces glabratus orthologue\
    \ reviewed in\n  this corpus, so state explicitly whether your reasoning would\
    \ transfer to that protein or whether its\n  sequence differs in any way that\
    \ matters.'\nfocus_type: free_text\ncontext: []\nreference_id: []"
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
provider_job_id: aff0bd0b-dfe0-4b25-b3a7-c2a19843a170
provider_job_url: https://www.openscientist.io/job/aff0bd0b-dfe0-4b25-b3a7-c2a19843a170
run_metadata:
  job_id: aff0bd0b-dfe0-4b25-b3a7-c2a19843a170
citation_count: 13
reference_validation:
  total_references: 13
  verified: 13
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 13
  on_topic: 2
  validator_version: 0.3.1rc1
artifact_count: 40
artifact_sources:
  openscientist_artifacts_zip: 40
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
- filename: provenance_CYB5_GO_decision_table.csv
  path: openscientist_artifacts/provenance_CYB5_GO_decision_table.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist CYB5 GO decision table
- filename: provenance_CYB5_evidence_matrix.csv
  path: openscientist_artifacts/provenance_CYB5_evidence_matrix.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist CYB5 evidence matrix
- filename: provenance_CYB5_tail_anchor_panel_metrics.csv
  path: openscientist_artifacts/provenance_CYB5_tail_anchor_panel_metrics.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist CYB5 tail anchor panel metrics
- filename: provenance_canal_b5_domain_paralogs.csv
  path: openscientist_artifacts/provenance_canal_b5_domain_paralogs.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist canal b5 domain paralogs
- filename: provenance_canal_b5_paralog_topology.csv
  path: openscientist_artifacts/provenance_canal_b5_paralog_topology.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist canal b5 paralog topology
- filename: provenance_canal_sterol_enzyme_CC_annotations.csv
  path: openscientist_artifacts/provenance_canal_sterol_enzyme_CC_annotations.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist canal sterol enzyme CC annotations
- filename: provenance_canal_sterol_partner_CC_evidence_matrix.csv
  path: openscientist_artifacts/provenance_canal_sterol_partner_CC_evidence_matrix.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist canal sterol partner CC evidence matrix
- filename: provenance_cyb5_borgese_tail_charge_rule.csv
  path: openscientist_artifacts/provenance_cyb5_borgese_tail_charge_rule.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist cyb5 borgese tail charge rule
- filename: provenance_cyb5_query_anchor_features.csv
  path: openscientist_artifacts/provenance_cyb5_query_anchor_features.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist cyb5 query anchor features
- filename: provenance_fungal_b5_tail_charge_census.csv
  path: openscientist_artifacts/provenance_fungal_b5_tail_charge_census.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist fungal b5 tail charge census
- filename: provenance_panel_seqs.json
  path: openscientist_artifacts/provenance_panel_seqs.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist panel seqs
- filename: provenance_panel_tm.tsv
  path: openscientist_artifacts/provenance_panel_tm.tsv
  media_type: text/tab-separated-values
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist panel tm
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
- filename: provenance_proteomics_retrieval_audit.csv
  path: openscientist_artifacts/provenance_proteomics_retrieval_audit.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist proteomics retrieval audit
- filename: provenance_query_feats.json
  path: openscientist_artifacts/provenance_query_feats.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist query feats
- filename: provenance_sc_ta_candidates.csv
  path: openscientist_artifacts/provenance_sc_ta_candidates.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist sc ta candidates
- filename: provenance_sc_ta_features.csv
  path: openscientist_artifacts/provenance_sc_ta_features.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist sc ta features
- filename: provenance_sc_tail_anchor_panel_64v7.csv
  path: openscientist_artifacts/provenance_sc_tail_anchor_panel_64v7.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist sc tail anchor panel 64v7
- filename: provenance_sc_tm.tsv
  path: openscientist_artifacts/provenance_sc_tm.tsv
  media_type: text/tab-separated-values
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist sc tm
- filename: provenance_ta_panel_metrics.csv
  path: openscientist_artifacts/provenance_ta_panel_metrics.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist ta panel metrics
- filename: provenance_ta_stats.csv
  path: openscientist_artifacts/provenance_ta_stats.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist ta stats
- filename: provenance_tail_charge_yeast_recalibration.csv
  path: openscientist_artifacts/provenance_tail_charge_yeast_recalibration.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist tail charge yeast recalibration
---

## Question

# AIGR Gene Hypothesis Deep Research

You are evaluating one focused gene curation hypothesis for AI Gene Review.
This is not a general gene overview. Use the seed hypothesis and source context
below to search for evidence that supports, refutes, narrows, or competes with
the proposed curation decision.

## Target Gene

- **Organism code:** CANAL
- **Taxon:** Candida albicans SC5314 (NCBITaxon:237561)
- **Gene directory:** CYB5
- **Gene symbol:** CYB5
- **UniProt accession:** A0A1D8PQP7

## Focus

- **Focus type:** free_text
- **Hypothesis slug:** kgap-cyb5-topology
- **Source file:** genes/CANAL/CYB5/CYB5-ai-review.yaml
- **Source selector:** free-text

## Seed Hypothesis

The subcellular localisation and membrane topology of Candida albicans Cyb5 have not been directly measured, and the question is how far a sequence and comparative analysis can take the assignment beyond transfer from orthologues. Already recorded and not to be re-derived: that this is a small tail-anchored fungal microsomal cytochrome b5, predicted to bind heme through the conserved cytochrome-b5 domain and to sit in the endoplasmic reticulum or microsomal membrane with its heme domain on the cytosolic face, that PTHR19359:SF150 membership and orthology to the S. cerevisiae protein support an ER or microsomal assignment but are transferred or inferred rather than direct data, and that disruption in this organism showed the gene is nonessential but needed for normal ergosterol biosynthesis and wild-type azole tolerance, consistent with an electron-carrier role for sterol oxygenases. Single analysis only. Treat the topology as a prediction problem with testable internal structure rather than a label to transfer. Identify the C-terminal hydrophobic segment, give its boundaries and its hydrophobicity, and say whether its length and composition fit a tail anchor that inserts without crossing the membrane rather than a conventional transmembrane helix; state the criteria used, since that distinction is what determines the final topology. Then apply the charge rules that orient such segments: report the net charge of the short C-terminal tail beyond the hydrophobic segment and of the flanking residues, and say which orientation those charges favour and how strongly, naming the positions and confirming each against the local UniProt record. State whether the heme-binding histidines of the cytochrome-b5 domain are present and where they sit relative to the anchor, since their position fixes which side of the membrane the functional domain occupies. Then ask what the organism-specific evidence can add. State whether any C. albicans proteomic or fractionation dataset detects this protein and in which fraction, naming the datasets, and say plainly if none resolves it, since a published ER-fraction detection would convert an inference into direct evidence and its absence should be reported as a retrieval result rather than as a biological negative. Consider also whether the functional genetics constrains the location: an electron carrier for sterol oxygenases must be in the same membrane as those enzymes, so state where the relevant sterol enzymes of this organism are localised and whether that forces the assignment. Finally give the topology the evidence supports and the strength it deserves, and distinguish clearly between what is predicted, what is transferred from the S. cerevisiae orthologue, and what is measured in this organism. If the assignment remains an inference, say so plainly; that is the expected answer and recording it precisely is the point. Note that this gap is shared verbatim with the Nakaseomyces glabratus orthologue reviewed in this corpus, so state explicitly whether your reasoning would transfer to that protein or whether its sequence differs in any way that matters.

## Term and Decision Context

No specific term context supplied.

## Reference Context

No specific reference context supplied.

## Source Context YAML

```yaml
hypothesis: 'The subcellular localisation and membrane topology of Candida albicans Cyb5 have not been
  directly measured, and the question is how far a sequence and comparative analysis can take the assignment
  beyond transfer from orthologues. Already recorded and not to be re-derived: that this is a small tail-anchored
  fungal microsomal cytochrome b5, predicted to bind heme through the conserved cytochrome-b5 domain and
  to sit in the endoplasmic reticulum or microsomal membrane with its heme domain on the cytosolic face,
  that PTHR19359:SF150 membership and orthology to the S. cerevisiae protein support an ER or microsomal
  assignment but are transferred or inferred rather than direct data, and that disruption in this organism
  showed the gene is nonessential but needed for normal ergosterol biosynthesis and wild-type azole tolerance,
  consistent with an electron-carrier role for sterol oxygenases. Single analysis only. Treat the topology
  as a prediction problem with testable internal structure rather than a label to transfer. Identify the
  C-terminal hydrophobic segment, give its boundaries and its hydrophobicity, and say whether its length
  and composition fit a tail anchor that inserts without crossing the membrane rather than a conventional
  transmembrane helix; state the criteria used, since that distinction is what determines the final topology.
  Then apply the charge rules that orient such segments: report the net charge of the short C-terminal
  tail beyond the hydrophobic segment and of the flanking residues, and say which orientation those charges
  favour and how strongly, naming the positions and confirming each against the local UniProt record.
  State whether the heme-binding histidines of the cytochrome-b5 domain are present and where they sit
  relative to the anchor, since their position fixes which side of the membrane the functional domain
  occupies. Then ask what the organism-specific evidence can add. State whether any C. albicans proteomic
  or fractionation dataset detects this protein and in which fraction, naming the datasets, and say plainly
  if none resolves it, since a published ER-fraction detection would convert an inference into direct
  evidence and its absence should be reported as a retrieval result rather than as a biological negative.
  Consider also whether the functional genetics constrains the location: an electron carrier for sterol
  oxygenases must be in the same membrane as those enzymes, so state where the relevant sterol enzymes
  of this organism are localised and whether that forces the assignment. Finally give the topology the
  evidence supports and the strength it deserves, and distinguish clearly between what is predicted, what
  is transferred from the S. cerevisiae orthologue, and what is measured in this organism. If the assignment
  remains an inference, say so plainly; that is the expected answer and recording it precisely is the
  point. Note that this gap is shared verbatim with the Nakaseomyces glabratus orthologue reviewed in
  this corpus, so state explicitly whether your reasoning would transfer to that protein or whether its
  sequence differs in any way that matters.'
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

# CANAL CYB5 (A0A1D8PQP7): tail-anchor topology and localisation

Hypothesis slug: `kgap-cyb5-topology`. Source: `genes/CANAL/CYB5/CYB5-ai-review.yaml`, free text.
Target: *Candida albicans* SC5314 (NCBITaxon:237561), UniProt A0A1D8PQP7, 126 aa, CRC64 61552DF3E0287BCA.

## Summary

**Verdict: <i class="fa-scale-balanced"></i> partially supported.** Sequence and structure analysis
does two different things to the two halves of this question. It independently establishes the
**topology**: the C-terminal segment is a tail anchor of the membrane-spanning type, and the heme
domain with its two axial histidines lies entirely on the N-terminal, cytosolic side of that
anchor. It does not establish the **compartment**. Every sequence rule tested that discriminates
endoplasmic reticulum from mitochondrial outer membrane either fails to separate the classes at
useful power, or places *C. albicans* Cyb5 at the decision boundary while misclassifying proteins
whose localisation is measured.

There is no measured localisation for this protein in *Candida albicans*. CGD records the cellular
component as **ND, no data** (ECO:0000307, GO_REF:0000015). The ER membrane assignment exists only
as **IBA** from GO_Central (seeded from PANTHER PTN001064421 and SGD:S000005055, the
*S. cerevisiae* orthologue) and **IEA** from a UniProtKB-SubCell keyword map. UniProt protein
existence is level 3, inferred from homology. Three named proteomics endpoints queried on
2026-12-07 return no mapped peptide for the accession, and no *C. albicans* ER or microsomal
fractionation proteome appears to have been published at all. The co-localisation argument from
functional genetics also fails to close: none of the ten proteins in the sterol electron-transfer
module has an experimental ER annotation in this organism, so the partners are placed in the ER by
the same kind of inference as Cyb5 itself.

The curation action the seed hypothesis anticipates is the correct one. Retain GO:0005789 at
inferred strength, state plainly what it is inferred from, and stop treating PANTHER subfamily
membership, *S. cerevisiae* orthology and sequence analysis as three independent supporting lines.
They are one inference checked three ways, and the third line does not in fact discriminate ER
from the mitochondrial outer membrane for this protein family. The *N. glabratus* orthologue
Q6FLF4 inherits the same topology reasoning but has a better-supported ER call, by closer orthology
(57.1% versus 39.5% identity to ScCyb5) and by an anchor that sits inside the ER class.

## What was computed in this run

All numbers below are computed here from the UniProt sequence and the AlphaFold model. Provenance:
`provenance/CYB5_tail_anchor_panel_metrics.csv`, `provenance/CYB5_evidence_matrix.csv`,
`provenance/CYB5_GO_decision_table.csv`, `provenance/af_cacyb5.pdb`,
`provenance/sc_tail_anchor_panel_64v7.csv`, `provenance/cyb5_query_anchor_features.csv`,
`provenance/cyb5_borgese_tail_charge_rule.csv`, `provenance/fungal_b5_tail_charge_census.csv`,
`provenance/tail_charge_yeast_recalibration.csv`, `provenance/canal_b5_domain_paralogs.csv`,
`provenance/canal_b5_paralog_topology.csv`, `provenance/proteomics_retrieval_audit.csv`,
`provenance/canal_sterol_enzyme_CC_annotations.csv`,
`provenance/canal_sterol_partner_CC_evidence_matrix.csv`, `provenance/plot_1.png` to `plot_8.png`.

```
  1 MSEETVTIYDYEEVSKHRTHDDLWVVLNGKVYNISSYIDEHPGGEEVILDVAGEDATEAF 60
 61 DDIGHSDEAHEILQKLYIGNLKGAKPVEAKHAQSYATEDSGINFPLIAVGVFLLAFGAYY 120
121 YKTNFA 126
```

## Key findings

### <i class="fa-circle-check"></i> F1. The C-terminal segment is an 18-residue anchor long enough to span the bilayer once, with no capacity for a hairpin

Criterion used, stated because the boundary call drives everything downstream: the longest
contiguous run, within the C-terminal 45 residues, of residues drawn from
{A C F G I L M V W Y S T P}, containing no charged (D E K R) and no strongly polar (N Q H) residue.
This is scale-free and handles interfacial aromatics correctly, which threshold extension on a
Kyte-Doolittle plot does not, because it truncates Trp/Tyr-rich helix ends.

| Quantity | Value |
|---|---|
| Anchor (this analysis) | **104-121, `FPLIAVGVFLLAFGAYYY`, 18 residues** |
| Anchor (UniProt RuleBase RU362121) | 102-121, `INFPLIAVGVFLLAFGAYYY`, 20 residues |
| Mean Kyte-Doolittle | 1.77 |
| % I/L/V/F/M | 50.0 |
| % F/W/Y | 33.3 |
| % G/A/S/P | 33.3 |
| Charged residues C-terminal of position 100 | **K122 only** |

Four criteria place this in the membrane-spanning tail-anchor class. **Position**: one hydrophobic
segment, within 25 residues of the C-terminus, with the whole functional domain N-terminal to it.
**Length against a hairpin**: an 18-20 residue α-helix spans 27-30 Å at 1.5 Å per residue, matching
the roughly 30 Å ER hydrophobic core, while a returning hairpin needs about 2 × 19 residues plus a
turn, near 40 apolar residues. The sequence contains 18, so a hairpin that re-emerges on the
cytosolic face is not geometrically available. **Structure**: AlphaFold AF-A0A1D8PQP7-F1 models
107-126 as one continuous α-helix, with d(i,i+4) between 6.0 and 6.2 Å throughout. The only
backbone bend is 62° at **P105, at the N-terminal edge of the anchor**, where it acts as a helix
N-cap; G111 and G118 give bends of 3° and 5°, so no mid-anchor turn is modelled. This matters
because the hairpin hypothesis for rabbit and rat cytochrome b5 rested on a proline in the *middle*
of the anchor (Pro-115), and even there the P115A mutant inserted normally and was fully active
([PMID: 1618763](https://pubmed.ncbi.nlm.nih.gov/1618763/)). In *C. albicans* Cyb5 the proline sits
at the second anchor position, so the structural premise for a hairpin is absent. **Insertion
mode**: cytochrome b5 attains transmembrane topology in protein-free liposomes with the same
kinetics as in ER microsomes, and cholesterol loading reversibly blocks it
([PMID: 15973434](https://pubmed.ncbi.nlm.nih.gov/15973434/)), which is the unassisted
post-translational route expected of a tail anchor.

<i class="fa-triangle-exclamation"></i> Confidence note: pLDDT is 94.3 over the cytochrome b5 domain
(6-82), 47.9 over the linker (83-103) and **62.7 over the anchor** (104-121). The anchor helix is a
low-confidence model region, as expected for a membrane segment predicted in isolation, so the
AlphaFold result corroborates rather than decides.

{{figure:plot_1.png|caption=Four-panel provenance figure for A0A1D8PQP7: Kyte-Doolittle hydropathy with the computed anchor boundaries at 104-121, the position of the anchor against a first ER versus mitochondrial tail-anchor discriminator, AlphaFold per-residue confidence and helicity across the domain, linker and anchor, and the regional charge distribution that leaves the cytosolic region at net -16.}}

### <i class="fa-scale-balanced"></i> F2. The charge rules orient the protein only weakly, and the local form of the positive-inside rule points the wrong way

| Region | Residues | Net charge (K+R minus D+E) |
|---|---|---|
| Heme domain | 1-82 | **-13** |
| Linker | 83-103 | -3 |
| Whole cytosolic region | 1-103 | **-16** (7 K/R, 23 D/E) |
| Anchor | 104-121 | 0 |
| C-terminal tail `KTNFA` | 122-126 | **+1** (K122, the only charge) |
| 15 residues before the anchor `AKHAQSYATEDSGIN` | 89-103 | -1 |

Every position was confirmed against the UniProt record for A0A1D8PQP7: TRANSMEM 102-121, DOMAIN
6-82 cytochrome b5 heme-binding, BINDING 41 and BINDING 65 axial binding residues.

The local flank comparison, Δ(N-flank 15 minus C-tail) = -2, favours the tail being **cytosolic**,
which is the wrong answer. Only the long-range asymmetry, -16 against +1, favours the cytosolic heme
domain, and that is the weak form of the rule. The orientation is fixed mechanistically instead: a
tail-anchored protein folds its N-terminal domain in the cytosol before the anchor engages the
bilayer. The topology conclusion survives; the charge argument for it does not. Any review text
citing "positive-inside" as support for the cytosolic-heme orientation overreaches.

### <i class="fa-circle-xmark"></i> F3. Generic composition rules cannot resolve ER versus mitochondrial outer membrane for this family

Beilharz and colleagues ([PMID: 12514182](https://pubmed.ncbi.nlm.nih.gov/12514182/)) report that ER
tail anchors are uniformly hydrophobic with unremarkable flanks while mitochondrial outer-membrane
(MOM) anchors are relatively hydrophilic with basic flanks. Panel built here from 1498 reviewed
*S. cerevisiae* UniProt entries carrying a TRANSMEM feature, filtered to exactly one TM segment
ending within 30 residues of the C-terminus and starting at residue ≥ 20, then classified by
subcellular-location text: ER/secretory n = 64, MOM n = 7 (TOM5, TOM6, TOM7, FIS1, GEM1, MIM2,
MCO6). Anchors called with the same scale-free rule.

| Feature | ER/secretory median (n=64) | MOM median (n=7) | U | p | rank-biserial | CaCyb5 | CgCyb5 |
|---|---|---|---|---|---|---|---|
| anchor % G/A/S/P | 20.00 | 40.00 | 49.0 | **0.00075** | +0.78 | **33.3** (88th pct of ER) | 23.5 |
| anchor % I/L/V/F/M | 66.67 | 50.00 | 398.5 | **0.00078** | -0.78 | **50.0** (8th pct of ER) | 58.8 |
| anchor GRAVY | 2.45 | 1.97 | 373.5 | **0.0041** | -0.67 | **1.77** | 2.45 |
| anchor Eisenberg | 0.853 | 0.739 | 343.0 | **0.022** | -0.57 | 0.78 (23rd pct) | 0.81 |
| C-terminal tail net charge | +1 | +3 | 145.0 | 0.122 | +0.35 | +1 | 0 |
| anchor length | 18 | 15 | 296.5 | 0.162 | -0.32 | 18 | 17 |
| anchor % F/W/Y | 15.79 | 15.00 | 179.0 | 0.390 | +0.20 | 33.3 | 23.5 |
| tail length | 7 | 10 | 176.5 | 0.364 | +0.21 | 5 | 1 |
| cytosolic-domain net charge | -4.00 | 0.00 | 195.0 | 0.582 | +0.13 | -16 | -13 |

This reverses what a small 5-versus-5 panel suggested in iteration 1. The feature that looked
ER-like for CaCyb5, flank charge +1 against a MOM median of +3, is the feature that does **not**
separate the classes (p = 0.122). The three features that do separate all place CaCyb5 on or past
the mitochondrial side. A logistic regression on these features with balanced classes reaches
leave-one-out AUC 0.879 but scores CaCyb5 at P(MOM) = **0.500**, exactly the decision boundary,
against 0.099 for CgCyb5 and 0.071 for ScCyb5.

<i class="fa-triangle-exclamation"></i> The classifier is not trustworthy at the single-protein level
for this family. It assigns P(MOM) = 0.679 to human CYB5A, whose ER localisation is measured, and it
calls 13 of 64 (20%) true ER/secretory anchors mitochondrial while recovering only 4 of 7 true MOM
anchors. Cytochrome b5 anchors are short, Gly/Ala/Pro-rich and aromatic-rich, which is exactly the
ER-atypical profile composition rules penalise. The defensible conclusion is that generic
composition-based targeting rules cannot resolve ER versus MOM for this protein family, so they
cannot be used to upgrade the assignment in either direction.

{{figure:plot_2.png|caption=C. albicans Cyb5 plotted against the 64 ER or secretory versus 7 mitochondrial outer-membrane yeast tail anchors on the features that separate the two classes. The anchor sits at the 8th percentile of ER anchors for percent I/L/V/F/M and the 88th for percent G/A/S/P.}}

{{figure:plot_3.png|caption=Second view of the same 64 versus 7 benchmark, showing the feature-by-feature position of C. albicans Cyb5, N. glabratus Cyb5 and S. cerevisiae Cyb5 within the ER distribution.}}

### <i class="fa-circle-xmark"></i> F4. The family-specific Borgese charge rule is real in mammals and inverts in fungi

Borgese and colleagues ([PMID: 11514630](https://pubmed.ncbi.nlm.nih.gov/11514630/)) used mammalian
cytochrome b5, which exists as both an ER and a MOM isoform, to show that the few polar residues
C-terminal to the anchor decide the destination. Scoring that tail by **net charge** classifies 5 of
5 b5 proteins of established localisation correctly. Scoring it by mere **presence of a basic
residue**, which is the common paraphrase, gets only 3 of 5, because both mammalian ER isoforms
carry Arg immediately after the anchor inside an otherwise acidic tail.

| Protein | Localisation | Anchor | Tail beyond anchor | Tail net charge | Rule call |
|---|---|---|---|---|---|
| Human CYB5A P00167 | ER, measured | 113-127 (15 aa) | `RLYMAED` | -1 | ER <i class="fa-circle-check"></i> |
| Rat Cyb5 P00173 | ER, measured | 113-127 (15 aa) | `RLYMAED` | -1 | ER <i class="fa-circle-check"></i> |
| *S. cerevisiae* Cyb5 P40312 | ER, measured | 98-118 (21 aa) | `NE` | -1 | ER <i class="fa-circle-check"></i> |
| Human CYB5B O43169 | MOM, measured | 121-140 (20 aa) | `RYYTSESKSS` | +1 | MOM <i class="fa-circle-check"></i> |
| Rat Cyb5b P04166 | MOM, measured | 117-136 (20 aa) | `RHFWADSKSS` | +1 | MOM <i class="fa-circle-check"></i> |
| ***C. albicans* Cyb5 A0A1D8PQP7** | **unmeasured** | **104-121 (18 aa)** | **`KTNFA`** | **+1** | MOM under the mammalian threshold, which does not transfer |
| *N. glabratus* Cyb5 Q6FLF4 | unmeasured | 104-120 (17 aa) | `N` | 0 | promiscuous, same caveat |

Lys122 is the only charged residue C-terminal to position 100 in the *C. albicans* protein, and
*S. cerevisiae* Cyb5 has Glu at the equivalent position. At face value this is the single sequence
difference that bears most directly on the annotation under review, and it runs against the
transferred assignment. It does not survive two checks.

**First, recalibrating the threshold inside *S. cerevisiae*** using the 64-versus-7 panel:

| Class | n | median tail net charge | mean | fraction net positive |
|---|---|---|---|---|
| ER / secretory | 64 | **+1** | +1.22 | 64% |
| mitochondrial outer membrane | 7 | +3 | +2.29 | 86% |

Both classes are net positive in yeast, and they do not separate (Fisher exact on tail charge ≤ +1
versus > +1: OR = 2.55, p = 0.410). Laplace-smoothed empirical likelihood ratios from this panel:

| Tail net charge | Protein | LR (ER / MOM) | Reading |
|---|---|---|---|
| +1 | **CaCyb5** | **1.67** | favours ER by 1.7x |
| 0 | CgCyb5 | 4.25 | favours ER by 4.2x |
| -1 | ScCyb5 | 0.50 | favours the mitochondrial class by 2.0x |
| +3 | (MOM median) | 1.12 | uninformative |

The yeast calibration inverts the mammalian one. Applied across kingdoms, the mammalian threshold
would call *S. cerevisiae* Cyb5 mitochondrial, and its ER localisation is measured (GO:0005789 IDA,
[PMID: 12514182](https://pubmed.ncbi.nlm.nih.gov/12514182/)). That is a direct demonstration that
the sign does not transfer.

**Second, a census of the family itself.** UniProt query `(xref:pfam-PF00173) AND
(taxonomy_id:4891) AND (length:[100 TO 200])` returned 179 entries; 86 retain the canonical HPGG
heme-binding motif; 55 from 54 species have a genuine C-terminal tail anchor and were scored
identically.

| Tail net charge | -2 | -1 | 0 | +1 | +2 |
|---|---|---|---|---|---|
| orthologues | 1 | 15 | 19 | **17** | 3 |
| percent | 1.8 | 27.3 | 34.5 | **30.9** | 5.5 |

29.1% negative, 34.5% neutral, 36.4% positive. If a net-positive tail were a mitochondrial signal in
fungal cytochrome b5, over a third of the family would be mitochondrial, which nothing supports.
Net-positive tails appear in *Lachancea* (4 species), *Zygosaccharomyces* (2), *Hanseniaspora* (3),
*Eremothecium*, *Saccharomycodes* and *Waltiozyma*. Lys122 in *C. albicans* Cyb5 is an ordinary
family feature holding the second most common value, and *S. cerevisiae* Cyb5 at -1 is in the 29%
minority.

{{figure:plot_4.png|caption=The Borgese 2001 C-terminal charge rule applied to the fungal cytochrome b5 orthologues, showing where the C. albicans KTNFA tail and the N. glabratus single-Asn tail fall relative to the mammalian ER and mitochondrial isoforms.}}

{{figure:plot_5.png|caption=Calibration of the Borgese net-charge rule on five cytochrome b5 proteins of established localisation (5 of 5 correct by net charge, 3 of 5 by presence of a basic residue), with the three fungal orthologues placed on the same axis.}}

{{figure:plot_6.png|caption=Recalibration of the tail-charge threshold inside S. cerevisiae. The ER class median is +1 and the mitochondrial class median +3, the classes do not separate (Fisher p = 0.410), and the likelihood ratio for the C. albicans value of +1 favours ER by 1.7x while the measured-ER S. cerevisiae value of -1 would be misclassified.}}

### <i class="fa-circle-check"></i> F5. Both heme-binding histidines are present and both sit N-terminal to the anchor

His41 (in `IDEHPGG`) and His65 (in `DDIGHSDEAH`) are both present, inside the complete cytochrome b5
domain at 6-82. The nearest is 39 residues from the anchor start. Because the anchor is a tail
anchor, the heme domain is the cytosolically folded portion, so this position fixes the heme on the
cytosolic face, the side where the sterol oxygenase partners expose their catalytic centres. Only
the 5 residues `KTNFA` would be translocated.

### <i class="fa-circle-check"></i> F6. CYB5 is the only tail-anchored b5-domain protein in this genome, which clears intra-genome paralog confusion

UniProt query `(xref:pfam-PF00173) AND (taxonomy_id:237561)` returns 12 cytochrome b5-domain
proteins in *C. albicans* SC5314. Each was scored with the anchor rule used throughout.

| Accession | Gene | Length | UniProt TMs | HPGG motif | Anchor length | Residues after anchor | Tail-anchored |
|---|---|---|---|---|---|---|---|
| **A0A1D8PQP7** | **CYB5** | **126** | **1** | **yes** | **18** | **5** | **YES** |
| A0A1D8PHE5 | ECS2 | 129 | 0 | no | 6 | 3 | no |
| Q59TA9 | - | 147 | 0 | yes | 6 | 3 | no |
| Q5A6R5 | DAP1 | 155 | 0 | no | 5 | 10 | no |
| A0A1D8PD35 | - | 183 | 1 | no | 7 | 22 | no |
| A0A1D8PIF4 | - | 236 | 0 | no | 18 | 8 | no |
| Q5A668 | SCS7 | 378 | 4 | yes | 10 | 16 | no |
| Q5A747 | OLE1 | 486 | 4 | yes | 5 | 40 | no |
| A0A1D8PHT9 | OLE2 | 526 | 3 | yes | 4 | 41 | no |
| Q5AKX8 | CYB2 | 560 | 0 | yes | 5 | 7 | no |
| Q5AEK8 | SLD1 | 584 | 5 | yes | 11 | 32 | no |
| Q5AKX2 | OSM2 | 648 | 0 | yes | 5 | 27 | no |

**One of twelve** is a standalone tail-anchored b5. The other eleven are soluble (ECS2, DAP1, CYB2,
OSM2, Q59TA9, A0A1D8PIF4) or polytopic fusion enzymes in which the b5 domain is a cofactor module
bolted onto a larger catalytic protein (OLE1, OLE2, SLD1, SCS7). The only other small protein
carrying a TRANSMEM feature, A0A1D8PD35, has a 7-residue apolar run with 22 residues following it
and no HPGG motif, so it is not a tail anchor.

This strengthens the assignment the review depends on. The PTHR19359:SF150 call and the
*S. cerevisiae* orthology cannot be an artefact of confusing Cyb5 with another b5-domain protein of
the same genome, because no other protein in the genome has this architecture. The paralog risk is
real but it points elsewhere. **CYB2** is L-lactate dehydrogenase (cytochrome b2), a b5-domain
protein of the mitochondrial intermembrane space, so a b5-domain signal in a *C. albicans*
mitochondrial fraction has a well-known alternative source and a curator should require
peptide-level identification before reading any such signal as evidence that Cyb5 is mitochondrial.
**DAP1** is the soluble b5-like modulator of Erg11, a separate protein from Cyb5.

{{figure:plot_7.png|caption=Architecture of all 12 cytochrome b5-domain proteins encoded by C. albicans SC5314, with the named proteomics retrieval audit. CYB5 (A0A1D8PQP7) is the only protein combining the HPGG heme motif with a C-terminal tail anchor.}}

### <i class="fa-circle-question"></i> F7. Organism-specific evidence: a retrieval result, not a biological negative

- CGD assigns **GO:0005575 cellular_component ND** (ECO:0000307, GO_REF:0000015). That is a curator
  statement that no *C. albicans* localisation experiment has been curated.
- The only two *C. albicans* experimental annotations are **GO:0009055 electron transfer activity
  IMP** and **GO:0006696 ergosterol biosynthetic process IMP**, both from
  [PMID: 15328107](https://pubmed.ncbi.nlm.nih.gov/15328107/). Neither is positional.
- Three named endpoints were queried for A0A1D8PQP7 on 2026-12-07, with retries, and all three
  return **HTTP 404, no record**: EBI Proteins API `/proteomics/A0A1D8PQP7`, EBI Proteins API
  `/proteomics-ptm/A0A1D8PQP7`, and PRIDE Archive peptide evidences. Full audit in
  `provenance/proteomics_retrieval_audit.csv`.
- A PubMed search for a *C. albicans* microsomal or ER membrane proteome returned **no papers**. So
  far as this run could determine, no such dataset has been published, which is a stronger statement
  than "Cyb5 was not found in one".
- The protein is a hard MS target independent of abundance: 126 residues, with the C-terminal third
  a hydrophobic anchor that yields few tryptic peptides of usable length. A 404 here is weak evidence
  about the protein and strong evidence about the state of the databases.
- A **PaxDb** cross-reference exists (`237561-A0A1D8PQP7`), implying detection in an integrated
  whole-cell abundance dataset. PaxDb holds whole-cell integrated abundance, not fractionated
  compartments, so it cannot resolve the membrane. The pages are JavaScript-rendered and the
  per-dataset values could not be retrieved programmatically in this run; this is a retrieval
  limitation, not absence of data.
- Named *C. albicans* membrane-fractionation proteomics that do exist, the plasma membrane proteome
  ([PMID: 19824013](https://pubmed.ncbi.nlm.nih.gov/19824013/)) and the detergent-resistant membrane
  proteome ([PMID: 16534748](https://pubmed.ncbi.nlm.nih.gov/16534748/)), produced Erg11 annotations
  in CGD but no Cyb5 annotation. **No *C. albicans* ER-fraction proteomics dataset was retrieved.**
- By contrast the *S. cerevisiae* orthologue P40312 carries **GO:0005789 IDA from
  [PMID: 12514182](https://pubmed.ncbi.nlm.nih.gov/12514182/)** and GO:0005783 HDA from
  [PMID: 26928762](https://pubmed.ncbi.nlm.nih.gov/26928762/). That is the measured evidence the
  *C. albicans* call is transferred from.

### <i class="fa-circle-xmark"></i> F8. Functional genetics does not force the compartment, because no partner enzyme is experimentally placed in the ER either

The argument runs: an electron carrier for sterol oxygenases has to share a bilayer with them, the
sterol enzymes are in the ER membrane, so Cyb5 is there too. The physical premise is sound. The
factual premise was tested by pulling every cellular-component annotation for the ten proteins of
the module from QuickGO on 2026-12-07.

| Protein | Accession | Experimental CC annotations | Inferred ER terms |
|---|---|---|---|
| **CYB5** | A0A1D8PQP7 | **none**; GO:0005575 **ND** | GO:0005789 IBA, IEA |
| MCR1 | Q59M70 | **none**; GO:0005575 **ND** | none |
| NCP1 | A0A1D8PLR7 | **none**; GO:0005575 **ND** | GO:0005789 IEA |
| ERG25 | O59933 | none | GO:0005789 IBA + IEA; GO:0005783 ISS (PMID:10543744) |
| ERG11 | P10613 | GO:0005886 IDA (PMID:19824013); GO:0016020 IDA (PMID:10393548, PMID:16534748) | GO:0005789 IEA |
| ERG3 | Q59VG6 | GO:0005886 IDA (PMID:19824013) | GO:0005789 IBA + IEA; GO:0005788 IEA |
| ERG5 | G1UB11 | GO:0005886 IDA (PMID:19824013) | GO:0005789 IEA; GO:0005783 ISS (PMID:10390230) |
| ERG6 | O74198 | GO:0005886 IDA (PMID:19824013) | GO:0005783 IBA + IEA |
| CBR1 | Q59P03 | GO:0005886 IDA (PMID:19824013) | none |
| DAP1 | Q5A6R5 | GO:0062040 IDA (PMID:35728770) | GO:0005783 IBA + IEA |

42 cellular-component annotations in total, 8 of them experimental, spread over 6 of the 10
proteins. **Zero are to an ER term.** The co-localisation argument therefore cannot be closed in
*C. albicans*: the partners are placed in the ER by the same kind of inference as Cyb5 itself,
seeded from the same *S. cerevisiae* source, so the whole module shares one point of failure.

Two readings a curator should not take from this. The plasma-membrane IDAs are not evidence that the
sterol enzymes sit at the plasma membrane: they all come from one plasma-membrane enrichment study,
where the compartment reported is fixed by the fraction chosen. And the absence of ER IDAs is a
statement about what has been curated in this organism, not about where the enzymes are. The point
is narrow: nothing measured in *C. albicans* independently anchors the module to the ER, so the Cyb5
ER call gains no strength from its partners.

Three proteins of the module (CYB5, MCR1, NCP1) carry a formal ND annotation on GO:0005575
(ECO:0000307, GO_REF:0000015). For CYB5 that ND coexists with the IBA GO:0005789. The two are
consistent, the ND speaking to this organism and the IBA to the family, and the ND should be
retained as the accurate organism-level statement.

{{figure:plot_8.png|caption=Cellular-component evidence for C. albicans Cyb5 and the nine sterol-pathway proteins it would have to share a membrane with. Six of ten carry an experimental annotation, none of them to an ER term, and every ER placement in the module is ISS, IBA or IEA.}}

### <i class="fa-circle-check"></i> F9. The reasoning transfers to the *N. glabratus* orthologue, whose ER call is the better supported of the two

The orthologue is **Q6FLF4 / CAGL0L03828g**, 121 aa. Identities computed here (Needleman-Wunsch,
BLOSUM62, gap -11/-1): Q6FLF4 versus ScCyb5 P40312 = **57.1%** over 119 aligned columns; Q6FLF4
versus CaCyb5 = 39.2% over 120; CaCyb5 versus ScCyb5 = 39.5% over 119.

The topology reasoning transfers in full. Q6FLF4 has a single C-terminal uncharged apolar run
(104-120, `LVIVLGLLALAVAYYTL`, 17 residues), a complete cytochrome b5 domain entirely N-terminal to
it, an acidic cytosolic region, and no capacity for a returning hairpin. Three differences are worth
recording rather than glossing.

1. The Q6FLF4 anchor is **more hydrophobic and far less aromatic** (GRAVY 2.45 and 11.8% F/W/Y,
   versus 1.77 and 33.3% in *C. albicans*), placing it nearer the centre of the ER tail-anchor
   cluster. On the 64-versus-7 benchmark it scores P(MOM) = **0.099** against **0.500** for
   *C. albicans*. The ER call is substantially stronger for the *N. glabratus* protein.
2. Its C-terminal tail beyond the anchor is **a single residue, Asn121, net charge 0**, against
   `KTNFA` (+1, Lys122) in *C. albicans*. The three orthologues occupy three different points on the
   mammalian charge rule (ScCyb5 -1, CgCyb5 0, CaCyb5 +1), but that rule does not transfer to fungi,
   and under yeast calibration all three values sit within the ER class (LR for ER of 0.50, 4.25 and
   1.67 respectively). The charge difference is a sequence fact to record, not a reason to localise
   the two proteins differently.
3. There is essentially nothing to translocate in Q6FLF4, which removes the local positive-inside
   tension that Lys122 creates in *C. albicans*.

A curator reviewing both genes in the same corpus should not copy a single localisation
justification across them. Two annotation differences also matter: Q6FLF4 carries **no TRANSMEM
feature** in UniProt (compare TRANSMEM 102-121 in A0A1D8PQP7), and it has no gene symbol assigned.

## Mechanistic model

Direct gene-product activity: Cyb5 binds one b-type heme through His41 and His65 and transfers
single electrons from an NADH- or NADPH-dependent flavoprotein reductase to acceptor oxygenases.
That is GO:0009055 and GO:0020037, and it is the immediate molecular function.

The topology question is about where that redox centre sits. The anchor holds the protein in a
membrane; the heme domain, folded in the cytosol before insertion, stays on the cytosolic face; the
acceptors (sterol C5 desaturase Erg3, sterol 14α-demethylase Erg11, C-4 methyl oxidase Erg25)
present their catalytic sites to the same face. Nothing about this requires the anchor to reach the
lumen for function; only 5 residues would be translocated. The membrane the three acceptors sit in
is itself assigned by ISS, IBA and IEA in *C. albicans*, so the geometry within the module is
constrained and the compartment it occupies is not.

Downstream and inferred-from-loss-of-function, kept separate: the low ergosterol, the accumulation
of sterol intermediates, the azole and terbinafine hypersensitivity, and the altered membrane
behaviour in the *cyb5* null ([PMID: 15328107](https://pubmed.ncbi.nlm.nih.gov/15328107/)) are
consequences of losing the electron supply. The azole-sensitivity phenotype in particular should not
be curated as a function.

```dot
digraph model {
  rankdir=LR;
  "Sequence 104-121\n18 aa apolar run" -> "Tail anchor\nspanning helix";
  "AlphaFold\nno mid-anchor turn" -> "Tail anchor\nspanning helix";
  "Hairpin needs\n~40 apolar aa" -> "Tail anchor\nspanning helix";
  "Tail anchor\nspanning helix" -> "Heme domain 6-82\ncytosolic face";
  "His41 / His65\nN-terminal to anchor" -> "Heme domain 6-82\ncytosolic face";
  "Heme domain 6-82\ncytosolic face" -> "Electron transfer\nGO:0009055";
  "Electron transfer\nGO:0009055" -> "Erg3 / Erg11 / Erg25\nsterol oxygenases";
  "Erg3 / Erg11 / Erg25\nsterol oxygenases" -> "Ergosterol\nGO:0006696";
  "Ergosterol\nGO:0006696" -> "Azole tolerance\n(downstream)";
  "ScCyb5 ER IDA\nPMID:12514182" -> "GO:0005789 IBA\n(inferred compartment)" [style=dashed];
  "PANTHER\nPTHR19359:SF150" -> "GO:0005789 IBA\n(inferred compartment)" [style=dashed];
  "Partners ER\nby ISS/IBA/IEA only" -> "GO:0005789 IBA\n(inferred compartment)" [style=dashed];
  "GO:0005789 IBA\n(inferred compartment)" -> "Tail anchor\nspanning helix" [style=dashed];
  "Sequence rules\nER vs MOM" -> "GO:0005789 IBA\n(inferred compartment)" [style=dashed,label="no signal"];
}
```

## Evidence matrix

| Citation | Evidence type | Stance | Claim tested | Key finding | Context | Confidence and limitations |
|---|---|---|---|---|---|---|
| [PMID: 15328107](https://pubmed.ncbi.nlm.nih.gov/15328107/) | mutant phenotype | qualifies | CaCyb5 is an electron carrier for sterol oxygenases | *cyb5* null viable; low ergosterol and sterol intermediates matching *S. cerevisiae cyb5*; increased azole and terbinafine sensitivity | *C. albicans*, sequential allele disruption | High for function and process. Contains **no localisation data**. |
| [PMID: 12514182](https://pubmed.ncbi.nlm.nih.gov/12514182/) | localization + structural/evolutionary | supports | ER tail anchors are uniformly hydrophobic; MOM tail anchors relatively hydrophilic; ScCyb5 is ER | 55 yeast TA proteins classified; 6 in the mitochondrial outer membrane with hydrophilic TMDs; Cyb5 ER membrane (IDA) | *S. cerevisiae* | High in *S. cerevisiae*. Transfer to *C. albicans* is inference (39.5% identity). |
| [PMID: 1618763](https://pubmed.ncbi.nlm.nih.gov/1618763/) | direct assay / mutant | supports | The cyt b5 C-terminal segment spans the bilayer rather than forming a hairpin | Rat b5 Pro115Ala inserts normally with wild-type activity; "a hairpin structure does not appear to be essential"; the distal 19 aa are required for ER binding | rat b5 expressed in *S. cerevisiae*, microsomes | High, but a mammalian protein in a heterologous host. |
| [PMID: 15973434](https://pubmed.ncbi.nlm.nih.gov/15973434/) | direct assay | supports | b5 attains transmembrane topology unassisted; lipid composition selects the compartment | Insertion into protein-free liposomes matches ER microsomes; cholesterol loading reversibly blocks transmembrane insertion | in vitro, model TA protein cytochrome b5 | High for mechanism. Mammalian and in vitro; fungal ergosterol is not cholesterol. |
| [PMID: 11514630](https://pubmed.ncbi.nlm.nih.gov/11514630/) | direct assay / mutagenesis | **qualifies** | Tail charge can be used to place CaCyb5 | Mammalian b5 exists as both an ER and a MOM isoform; replacing the 7 C-terminal residues of the ER isoform with one or two Arg redirects it to MOM; a single C-terminal Thr gives promiscuous localisation; ER and MOM compete for the same polypeptide | rat/human b5 in cultured cells, with in vitro glycosylation controls | High for the rule in mammals, where it classifies 5/5 b5 proteins of known localisation. **Does not transfer to fungi**: the yeast ER-class median tail charge is +1 and the mammalian threshold would misclassify measured-ER ScCyb5. Keeps dual localisation possible; gives no evidence for it here. |
| [PMID: 15473366](https://pubmed.ncbi.nlm.nih.gov/15473366/) | expression | qualifies | CYB5 is one of the ergosterol-pathway electron-donor coenzymes in *C. albicans* | CYB5 and NCP1 transcript levels were not markedly different from wild type across *erg2*, *erg3*, *erg6*, *erg11*, *erg24* | *C. albicans* Northern analysis | Supports pathway membership; no localisation; no transcriptional coupling. |
| UniProt A0A1D8PQP7 (RuleBase RU362121, ARBA) | review/database | supports | ER/microsome membrane, single-pass, cytoplasmic side; TRANSMEM 102-121; His41/His65 ligands | All annotations ECO:0000256 (automatic); protein existence level 3 | database record | Low as evidence. This is the assertion under test. |
| QuickGO / CGD GO_REF:0000015 | review/database | qualifies | Curated *C. albicans* localisation exists | **GO:0005575 cellular_component ND**; ER membrane only IBA + IEA | *C. albicans* GO set | High as a retrieval result. |
| EBI Proteins API proteomics, proteomics-ptm, PRIDE Archive | computational/retrieval | qualifies | MS peptide evidence exists for A0A1D8PQP7 | All three endpoints HTTP 404, no record; PubMed returns no *C. albicans* ER or microsomal proteome paper; PaxDb cross-reference exists but is whole-cell and not machine-readable | retrieved 2026-12-07, `provenance/proteomics_retrieval_audit.csv` | Retrieval result, not a biological negative. A 126-aa protein with a hydrophobic C-terminal third is a hard MS target. |
| This analysis, 12-protein b5-domain census of *C. albicans* SC5314 | computational | supports | The PTHR19359:SF150 and orthology assignments could be paralog artefacts | 1 of 12 b5-domain proteins is a standalone tail-anchored b5 (A0A1D8PQP7); the rest are soluble or polytopic fusion enzymes. CYB2 (mitochondrial intermembrane space) and DAP1 remain decoys for future mitochondrial signals | UniProt PF00173, taxid 237561 | Moderate-high. Domain assignment is Pfam-based; architecture classification computed here. `provenance/canal_b5_paralog_topology.csv` |
| [PMID: 19824013](https://pubmed.ncbi.nlm.nih.gov/19824013/) | localization (proteomics) | competing | Sterol enzymes of *C. albicans* are ER-localised, forcing Cyb5 to the ER | *C. albicans* plasma membrane proteome gives Erg3, Erg5, Erg6, Erg11 and Cbr1 direct GO:0005886 plasma membrane annotations; no Cyb5 annotation derived | *C. albicans* PM fractionation | Moderate. PM fractions carry ER contamination; the compartment reported is set by the fraction sampled. It blocks the co-localisation shortcut. |
| [PMID: 16534748](https://pubmed.ncbi.nlm.nih.gov/16534748/) | localization (proteomics) | competing | same | *C. albicans* detergent-resistant membrane proteome gives Erg11 GO:0016020 membrane IDA; no Cyb5 annotation | *C. albicans* DRM fractionation | Moderate; same caveat. |
| This analysis, QuickGO CC audit of the 10-protein sterol module | computational/retrieval | **qualifies** | Co-localisation with the sterol enzymes forces the Cyb5 ER call | 42 CC annotations across Cyb5, Mcr1, Cbr1, Ncp1, Erg11, Erg3, Erg25, Erg5, Erg6, Dap1; 8 experimental across 6 proteins; **0 of 10 proteins has an experimental ER annotation**. Every ER placement is ISS/IBA/IEA. Cyb5, Mcr1 and Ncp1 each carry GO:0005575 ND | *C. albicans* SC5314, retrieved 2026-12-07 | High as a retrieval result. The 5 plasma-membrane IDAs come from one enrichment study. `provenance/canal_sterol_enzyme_CC_annotations.csv` |
| This analysis, 55-orthologue fungal b5 census + yeast recalibration | computational | **qualifies** | Lys122 is a species-specific redirection signal | Tail net charge across 55 Saccharomycetes b5 orthologues (54 species) is 29% negative, 35% neutral, 36% positive; CaCyb5's +1 is the second most common value and ScCyb5's -1 is in the minority. In the 64 vs 7 yeast panel the ER median is +1 and MOM +3 (Fisher p = 0.410); LR(ER/MOM) = 1.67 for +1, 0.50 for -1 | UniProt PF00173, HPGG-containing, 100-200 aa | Moderate. Family localisations are themselves unmeasured, so the census tests conservation of the feature, not its consequence. `provenance/fungal_b5_tail_charge_census.csv` |
| This analysis, 64 vs 7 yeast tail-anchor benchmark | computational | **qualifies** | Generic targeting rules can upgrade the ER call | Anchor %GASP (p = 0.00075), %ILVFM (p = 0.00078) and GRAVY (p = 0.0041) separate ER from MOM; C-terminal flank charge does not (p = 0.122). CaCyb5 scores P(MOM) = 0.500; the classifier also calls measured-ER human CYB5A at 0.679 and mislabels 13/64 ER anchors | *S. cerevisiae* UniProt, reviewed, single-TM, C-terminal | Moderate. n = 7 in the MOM class. Shows the rules cannot resolve this family, which is itself the result. `provenance/sc_tail_anchor_panel_64v7.csv` |
| This analysis (sequence + AF-A0A1D8PQP7-F1) | computational | supports (topology only) | Anchor 104-121 is a single membrane-spanning helix with the heme domain cytosolic | 18-aa uncharged apolar run, KD 1.77; AF helix 107-126 continuous, no mid-anchor turn; hairpin needs ~40 apolar residues and only 18 are present; cytosolic region net -16 | computed here; CSV and figures in `provenance/` | Prediction only. Anchor pLDDT 62.7. Supports topology; does **not** support the compartment call. |

## GO curation implications

All items are **leads requiring curator verification**.

| GO ID | Aspect | Term | Current state | Lead |
|---|---|---|---|---|
| GO:0005789 | CC | endoplasmic reticulum membrane | IBA (GO_REF:0000033) + IEA (GO_REF:0000044) | **Retain, at inferred strength.** Do not upgrade. The review text should say explicitly that this is transferred from SGD:S000005055 via PANTHER PTN001064421, and that CGD records CC as ND. The co-localisation argument cannot upgrade it: none of the ten proteins in the sterol module has an experimental ER annotation in this organism. |
| GO:0005575 | CC | cellular_component (root), ND | ND (ECO:0000307, GO_REF:0000015) | **Retain.** It coexists with the IBA GO:0005789 without contradiction: the ND is the organism-level statement and the IBA the family-level one. Mcr1 and Ncp1 carry the same ND. |
| GO:0031227 | CC | intrinsic component of endoplasmic reticulum membrane | absent | **Optional addition** at the same inferred strength; it states the single-pass anchor explicitly, which is the part the sequence analysis does independently support. |
| GO:0005783 | CC | endoplasmic reticulum | absent | Do not add as the primary CC term; less informative than GO:0005789 and equally unmeasured here. |
| GO:0005741 / GO:0005739 | CC | mitochondrial outer membrane / mitochondrion | absent | **Do not add.** There is no evidence for it. Do not treat it as positively excluded either: the 64 vs 7 composition benchmark scores the anchor at P(MOM) = 0.50, and Borgese showed ER and mitochondrial outer membrane compete for the same tail-anchored polypeptide ([PMID: 11514630](https://pubmed.ncbi.nlm.nih.gov/11514630/)). The charge argument that initially appeared to favour it does not survive yeast calibration (LR = 1.67 for ER). Record it as an untested alternative with no supporting evidence. |
| GO:0009055 | MF | electron transfer activity | IMP, PMID:15328107 (CGD) | **Retain as core.** The only *C. albicans* experimental MF annotation. |
| GO:0020037 | MF | heme binding | IBA + IEA | **Retain.** His41 and His65 axial ligands confirmed present; cytochrome b5 domain 6-82 complete and modelled at pLDDT 94.3. |
| GO:0006696 | BP | ergosterol biosynthetic process | IMP, PMID:15328107 (CGD) | **Retain as core.** Direct mutant phenotype in this organism. |

The curation action the seed hypothesis anticipates is the correct one: record the topology as a
prediction with an explicit statement that it is inferred, name what it is inferred from, and do not
let the three supporting lines (PANTHER subfamily, orthology, sequence analysis) be read as three
independent pieces of evidence.

## Conflicts and alternatives

1. **The local charge rule points the wrong way.** Δ(N-flank 15 minus C-tail) = -2. Any review text
   citing "positive-inside" as support for the cytosolic-heme orientation is overreaching. The real
   basis is the tail-anchor biogenesis route.
2. **Dual ER and mitochondrial outer-membrane localisation is a competing alternative, and the
   sequence argument for it does not hold up.** Cytochrome b5 is the protein Borgese used to
   establish how tail anchors choose between the two compartments, and in mammals the choice is made
   by the net charge of the few residues after the anchor. *C. albicans* Cyb5 has Lys122 in a
   `KTNFA` tail, net +1, the sign carried by both measured mitochondrial isoforms. Tested further,
   the rule's sign is specific to the mammalian two-isoform system: in *S. cerevisiae* the ER-class
   median tail charge is +1 and the mitochondrial median +3, the classes do not separate (Fisher
   p = 0.410), and the yeast-calibrated likelihood ratio for the *C. albicans* value favours **ER**
   by 1.7x. Across 55 Saccharomycetes b5 orthologues the tail charge is 29% negative, 35% neutral,
   36% positive. Borgese's own result that the two destinations **compete** keeps dual localisation
   on the table as an untested possibility, but no sequence feature examined here raises it above
   background for this protein.
3. **Generic composition rules do not rescue the ER call either.** On the 64 vs 7 benchmark the
   anchor sits at the 8th percentile of ER anchors for %I/L/V/F/M and the 88th for %G/A/S/P,
   P(MOM) = 0.50. The same classifier scores measured-ER human CYB5A at 0.679, so the correct reading
   is that the b5 anchor is outside the range where these rules discriminate.
4. **The partners are no better placed than Cyb5 is.** Of the ten proteins in the sterol
   electron-transfer module, none has an experimental ER annotation in *C. albicans*. Erg11 is
   annotated to the plasma membrane with IDA and to detergent-resistant membranes, with ER terms only
   IEA, and Erg3, Erg5, Erg6 and Cbr1 carry the same plasma-membrane IDA from the same study. Most
   likely those are fractionation artefacts, since plasma-membrane and DRM preparations carry ER and
   ER-derived ordered domains, but a curator cannot assume it.
5. **Paralog and family confusion, tested and largely cleared.** PANTHER PTHR19359 contains
   mitochondrial b5-domain proteins and b5-reductases, so the concern is reasonable. The genome
   census answers it: of the 12 b5-domain proteins in *C. albicans* SC5314, A0A1D8PQP7 is the only
   standalone tail-anchored one. What remains is a decoy for future data: **Q5AKX8 CYB2**, L-lactate
   dehydrogenase (cytochrome b2), is a b5-domain protein of the mitochondrial intermembrane space,
   and **Q5A6R5 DAP1** is a separate soluble b5-like Erg11 modulator.
6. **Transfer distance.** CaCyb5 is only 39.5% identical to ScCyb5 (BLOSUM62, gap -11/-1, 119 aligned
   columns). The IBA chain runs across that distance. It is reasonable, and it is not close homology.
7. **The anchor is unusually aromatic** (33.3% F/W/Y against an ER-class median near 13%), driven by
   the `AYYY` run at 118-121. Aromatic belts are an interfacial signature. This does not change the
   conclusion, since the apolar run is still long enough to span, but it is the one compositional
   feature a sceptic could use to argue for shallower, interfacial binding.

## Limitations and knowledge gaps

| Gap | What was checked | Why it matters | What would resolve it |
|---|---|---|---|
| No *C. albicans* localisation measurement | QuickGO (CC = ND from CGD), UniProt (PE level 3), EBI Proteins `/proteomics` and `/proteomics-ptm` and PRIDE Archive (all HTTP 404), PubMed (no *C. albicans* ER or microsomal proteome paper found), PaxDb (cross-ref present, whole-cell only, pages not machine-readable) | Determines whether GO:0005789 can ever move above IBA/IEA for this gene | A GFP or epitope-tagged Cyb5 strain imaged against an ER marker, or an ER-enriched *C. albicans* fraction with MS detection |
| Anchor boundary is predicted, not measured | UniProt RuleBase 102-121 against 104-121 computed here; AF pLDDT 62.7 | A 2-residue difference changes the modelled span from 30 Å to 27 Å, the difference between comfortable and marginal spanning | Cysteine-scanning accessibility or protease protection on tagged Cyb5 in *C. albicans* microsomes |
| Whether the 5-residue tail is actually translocated | Nothing measured; K122 argues mildly against | Distinguishes a true single-pass topology from a deeply inserted but non-translocating anchor | A C-terminal N-glycosylation-site reporter fused after residue 126; glycosylation means lumenal exposure |
| Whether any *C. albicans* sterol-pathway enzyme is genuinely ER | QuickGO audit of 10 module proteins: 42 CC annotations, 8 experimental, 0 to an ER term; the 5 plasma-membrane IDAs all from PMID:19824013; Erg11 GO:0016020 IDA from PMID:10393548 and PMID:16534748 | Decides whether the co-localisation argument can ever support the Cyb5 call in this organism | Co-imaging of tagged Erg11, Erg3 and Erg25 with an ER marker and a PM marker in *C. albicans* |
| PaxDb per-dataset values | Direct API probes returned 404; pages are JS-rendered | Would state plainly which whole-cell datasets detect Cyb5 and at what abundance | Download the PaxDb *C. albicans* integrated dataset flat file and look up the identifier |
| ~~Whether the Borgese charge rule holds in fungi~~ **resolved in this run: it does not** | Recalibrated on the 64 vs 7 yeast panel (ER median +1, MOM +3, Fisher p = 0.410) and censused across 55 Saccharomycetes b5 orthologues (29% negative, 35% neutral, 36% positive) | Removes the one sequence argument that appeared to contradict the ER call, and removes it as a reason to add a mitochondrial term | Settled for curation purposes. A fungal tail-swap experiment would still test the rule directly |
| Whether any fungal cytochrome b5 is actually mitochondrial | Not checked; the 55-orthologue census scores sequence features only, and none of those proteins has a measured localisation | If no fungal b5 is mitochondrial, the alternative can be downgraded further; if some are, tail charge may still carry signal the yeast panel is too small to detect | Localisation of b5 in one net-positive-tail species, for example *Lachancea* or *Zygosaccharomyces* |

Further limitations of the analysis itself. All structural statements are predictions: the AlphaFold
anchor is modelled at pLDDT 62.7. The ER-versus-MOM benchmark rests on only 7 mitochondrial
outer-membrane tail anchors, which is every one annotated as such in reviewed *S. cerevisiae*
UniProt, so the comparison cannot be made larger within that organism and the effect sizes carry
wide uncertainty. The Borgese charge rule was calibrated here on 5 cytochrome b5 proteins and was
established experimentally only in a mammalian scaffold. The classification of the 64 ER/secretory
anchors came from UniProt subcellular-location text, which mixes experimental and inferred
assignments. The sterol-module audit reports GO annotation coverage on 2026-12-07, so an experiment
that exists but has not been curated into GO would not appear in it. The supplementary protein lists
of PMID:19824013 and PMID:16534748 were not opened, so the statement that Cyb5 is absent from them
rests on the absence of derived CGD annotations, and a curator should check those tables directly
before recording the absence.

## Discriminating tests

1. <i class="fa-flask"></i> **Protease protection on *C. albicans* microsomes** with an antibody or
   tag against the N-terminal heme domain. If the heme domain is cytosolic, it is digested by trypsin
   in intact microsomes. This single experiment settles orientation and would convert IBA to IDA.
2. <i class="fa-flask"></i> **C-terminal glycosylation reporter.** Append a minimal N-X-S/T acceptor
   after Ala126. Core glycosylation shows the 5-residue tail reaches the ER lumen, which distinguishes
   a spanning anchor from a non-translocating insertion. This is the cleanest test of the one
   ambiguity the charge analysis leaves.
3. <i class="fa-dna"></i> **Anchor swap.** Replace 102-126 with the *S. cerevisiae* Fis1 tail anchor
   (GRAVY 2.25, flank +4) and with the ScCyb5 anchor, and score ergosterol profiles and azole MIC. If
   the mitochondrial anchor fails to rescue the *cyb5* sterol phenotype while the ER anchor does, the
   ER requirement is demonstrated functionally rather than predicted.
4. <i class="fa-microscope"></i> **Co-imaging** of Cyb5-GFP with an ER marker (Sec63 or Kar2) and a
   mitochondrial marker in *C. albicans*, under the native promoter. Directly fills the gap CGD
   marked ND.
5. <i class="fa-dna"></i> **Reciprocal tail swap between *S. cerevisiae* and *C. albicans* Cyb5.**
   Replace `KTNFA` with `NE` and the reverse, and image each against ER and mitochondrial markers in
   its own host. This is the direct test of whether tail charge carries targeting information in a
   fungus. It is now a lower priority than tests 1-4: two benchmarks run here (the 64 vs 7 yeast
   panel, Fisher p = 0.410, and the 55-orthologue family census, 36% net positive) both indicate the
   feature does not discriminate in this clade, so the expected result is no relocalisation.
   Lower-priority still, because the genome-wide benchmark that iteration 1 proposed has already been
   run: it returned p = 0.00075 to 0.0041 on anchor composition, p = 0.122 on flank charge, and an
   uninformative P(MOM) = 0.50 for CaCyb5 on a classifier that misplaces human CYB5A. Larger sequence
   panels will not settle this question; only measurement in the organism will.

## Curation leads

Leads requiring curator verification.

**Candidate references and exact snippets to verify:**

- [PMID: 12514182](https://pubmed.ncbi.nlm.nih.gov/12514182/), Beilharz et al. 2003, *J Biol Chem*.
  Verify: "A total of six tail-anchored proteins are present in the mitochondrial outer membrane and
  have relatively hydrophilic transmembrane segments that serve as targeting signals. The rest, by
  far the majority, localize via a bipartite system of signals: uniformly hydrophobic tail anchors
  are first inserted into the endoplasmic reticulum". Use as the explicit source of the ER
  tail-anchor rule and as the origin of the *S. cerevisiae* Cyb5 IDA that the *C. albicans* call
  transfers from.
- [PMID: 11514630](https://pubmed.ncbi.nlm.nih.gov/11514630/), Borgese et al. 2001, *J Cell Biol*.
  Verify: "we used mammalian cytochrome b(5), a TA protein existing in two, MOM or ER localized,
  versions. Substitution of the seven C-terminal residues of the ER isoform or of green fluorescent
  protein reporter constructs with one or two arginines resulted in MOM-targeted proteins, whereas a
  single C-terminal threonine caused promiscuous localization." and "Moreover, ER and MOM compete for
  the same polypeptide, explaining the dual localization of some TA proteins." Use as the reason to
  record mitochondrial outer membrane as an untested alternative, and as the reason the compartment
  cannot be called from sequence. Do **not** use the tail charge of A0A1D8PQP7 (`KTNFA`, net +1) as
  evidence for a mitochondrial assignment: the sign convention is specific to the mammalian
  two-isoform system and inverts in yeast, where the ER-class median tail charge is +1 and the
  mammalian threshold would misclassify measured-ER *S. cerevisiae* Cyb5.
- [PMID: 1618763](https://pubmed.ncbi.nlm.nih.gov/1618763/), Vergères and Waskell 1992, *J Biol Chem*.
  Verify: "Since a hairpin structure does not appear to be essential, it is likely that the membrane
  binding domain of cytochrome b5 spans the membrane." Use to justify calling the segment
  membrane-spanning rather than interfacial.
- [PMID: 15973434](https://pubmed.ncbi.nlm.nih.gov/15973434/), Brambillasca et al. 2005, *EMBO J*.
  Verify: "the kinetics of transmembrane insertion into protein-free phospholipid vesicles was the
  same as for native ER microsomes." Use for the unassisted post-translational insertion mechanism.
- [PMID: 15328107](https://pubmed.ncbi.nlm.nih.gov/15328107/), Rogers et al. 2004, *AAC*. Verify:
  "The C. albicans CYB5 gene is concluded to be nonessential." and "The C. albicans cyb5 strains
  produced a sterol profile containing low ergosterol levels and sterol intermediates similar to that
  reported for the S. cerevisiae cyb5." Already in the review; keep as the sole *C. albicans*
  experimental source.
- [PMID: 15473366](https://pubmed.ncbi.nlm.nih.gov/15473366/). Verify the statement that CYB5 and
  NCP1 transcript levels were not markedly different from wild type across the *erg* mutants. Use for
  pathway membership only; it carries no localisation and shows no transcriptional coupling. The
  exact wording of this snippet failed automated validation during the run, so a curator should read
  it in the abstract before quoting it.
- [PMID: 19824013](https://pubmed.ncbi.nlm.nih.gov/19824013/), Cabezón et al. 2009, *Proteomics*,
  *Analysis of Candida albicans plasma membrane proteome*. Flag as a **competing** reference: it is
  the source of the direct plasma-membrane annotations for *C. albicans* Erg3, Erg5, Erg6, Erg11 and
  Cbr1 and so blocks the co-localisation argument. Attach the sampling caveat whenever it is cited.

**Candidate GO actions:** retain GO:0005789 at IBA/IEA strength; retain the GO:0005575 ND; consider
adding GO:0031227 at the same inferred strength; do not add GO:0005741 or GO:0005739 and do not
record them as excluded; retain GO:0009055, GO:0020037 and GO:0006696 as core.

**Suggested questions for the review:** Does the review text distinguish the three supporting lines
(PTHR19359:SF150, orthology to ScCyb5, sequence analysis) as one inference checked three ways rather
than three independent evidences? Does it record the CGD CC = ND explicitly? Does it avoid citing the
positive-inside rule as support, given that the local flank comparison points the other way? Does it
avoid citing co-localisation with the sterol enzymes as support, given that none of those enzymes has
an experimental ER annotation in *C. albicans* either? Does it state that the *N. glabratus*
orthologue has the better-supported ER call rather than copying one justification across both genes?

**Suggested experiments:** protease protection and the C-terminal glycosylation reporter, the two
cheapest experiments that would move GO:0005789 from IBA to IDA.


## Artifacts

- [OpenScientist final report](openscientist_artifacts/final_report.html)
- [OpenScientist final report](openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](openscientist_artifacts/provenance.json)
- [OpenScientist CYB5 GO decision table](openscientist_artifacts/provenance_CYB5_GO_decision_table.csv)
- [OpenScientist CYB5 evidence matrix](openscientist_artifacts/provenance_CYB5_evidence_matrix.csv)
- [OpenScientist CYB5 tail anchor panel metrics](openscientist_artifacts/provenance_CYB5_tail_anchor_panel_metrics.csv)
- [OpenScientist canal b5 domain paralogs](openscientist_artifacts/provenance_canal_b5_domain_paralogs.csv)
- [OpenScientist canal b5 paralog topology](openscientist_artifacts/provenance_canal_b5_paralog_topology.csv)
- [OpenScientist canal sterol enzyme CC annotations](openscientist_artifacts/provenance_canal_sterol_enzyme_CC_annotations.csv)
- [OpenScientist canal sterol partner CC evidence matrix](openscientist_artifacts/provenance_canal_sterol_partner_CC_evidence_matrix.csv)
- [OpenScientist cyb5 borgese tail charge rule](openscientist_artifacts/provenance_cyb5_borgese_tail_charge_rule.csv)
- [OpenScientist cyb5 query anchor features](openscientist_artifacts/provenance_cyb5_query_anchor_features.csv)
- [OpenScientist fungal b5 tail charge census](openscientist_artifacts/provenance_fungal_b5_tail_charge_census.csv)
- [OpenScientist panel seqs](openscientist_artifacts/provenance_panel_seqs.json)
- [OpenScientist panel tm](openscientist_artifacts/provenance_panel_tm.tsv)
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
- [OpenScientist proteomics retrieval audit](openscientist_artifacts/provenance_proteomics_retrieval_audit.csv)
- [OpenScientist query feats](openscientist_artifacts/provenance_query_feats.json)
- [OpenScientist sc ta candidates](openscientist_artifacts/provenance_sc_ta_candidates.csv)
- [OpenScientist sc ta features](openscientist_artifacts/provenance_sc_ta_features.csv)
- [OpenScientist sc tail anchor panel 64v7](openscientist_artifacts/provenance_sc_tail_anchor_panel_64v7.csv)
- [OpenScientist sc tm](openscientist_artifacts/provenance_sc_tm.tsv)
- [OpenScientist ta panel metrics](openscientist_artifacts/provenance_ta_panel_metrics.csv)
- [OpenScientist ta stats](openscientist_artifacts/provenance_ta_stats.csv)
- [OpenScientist tail charge yeast recalibration](openscientist_artifacts/provenance_tail_charge_yeast_recalibration.csv)

## Reference Validation

Checked with `linkml-reference-validator` 0.3.1rc1.

| Outcome | Count |
| --- | --- |
| References checked | 13 |
| Resolved | 13 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 13 |
| On topic | 2 |
| Off topic | 0 |

All extracted references resolved successfully.