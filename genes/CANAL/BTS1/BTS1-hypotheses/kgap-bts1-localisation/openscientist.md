---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-08T03:07:05.263105'
end_time: '2026-12-08T05:35:54.438856'
duration_seconds: 8929.18
template_file: templates/gene_hypothesis_deep_research.md
template_variables:
  organism: CANAL
  gene: BTS1
  gene_symbol: BTS1
  uniprot_accession: A0A1D8PNS6
  taxon_id: NCBITaxon:237561
  taxon_label: Candida albicans SC5314
  focus_type: free_text
  hypothesis_slug: kgap-bts1-localisation
  hypothesis_text: 'The subcellular location of Candida albicans Bts1 has not been
    established, and the question is how far sequence and comparative analysis can
    take the assignment beyond transfer from orthologues, and whether it can take
    it anywhere at all. Already recorded and not to be re-derived: that this is the
    conserved geranylgeranyl diphosphate synthase of the fungal/animal FPP/GGPP synthase
    family, in the PTHR12001 SF44 GGPP synthase clade, expected to form the C20 allylic
    isoprenoid geranylgeranyl diphosphate as a branch-point donor for protein geranylgeranylation
    and other isoprenoid end products; that a PubMed search on 2026-11-23 found no
    direct C. albicans BTS1 localization paper; and that PAINT does not propagate
    a cellular-component term on the SF44 GGPP synthase node. Single analysis only.
    Enumerate the targeting signals this sequence does and does not carry, and give
    positions and scores rather than impressions: a C-terminal PTS1 peroxisomal tripeptide
    and its PTS1 consensus match, a cleavable mitochondrial presequence, a signal
    peptide, and any transmembrane segment, confirming each residue you name against
    the local UniProt record. Trans-prenyltransferases are soluble alpha-helical-bundle
    enzymes, so the expected answer is that none of these is present, and the critical
    point is what follows from that: the absence of a targeting signal is not evidence
    of a cytosolic location, it is the absence of evidence, and defaulting to cytosol
    on that basis is a recognised prediction error. Say so explicitly if that is where
    the analysis lands. Then ask what the comparative evidence can add, and be precise
    about its structure rather than counting it as several lines. State what has actually
    been measured for the Saccharomyces cerevisiae orthologue Bts1 and by what method,
    including any reported peroxisomal or lipid-droplet association as distinct from
    a diffuse cytosolic signal, and then ask the discriminating question: does the
    C. albicans protein retain or lack the specific sequence feature that the S. cerevisiae
    localisation depends on? If the S. cerevisiae location rests on a feature C. albicans
    lacks, the transfer fails and should be reported as failing; if it rests on no
    identified feature, then orthology, family membership and sequence analysis are
    one inference checked three ways and not three independent supporting lines. Then
    ask what organism-specific evidence exists: state whether any C. albicans proteomic,
    fractionation or organellar dataset detects this protein and in which fraction,
    naming the datasets and endpoints queried with the date, and report an absence
    as a retrieval result rather than as a biological negative. Consider whether the
    enzymology constrains the location: a branch-point prenyl donor consumed by protein
    geranylgeranyltransferases and by downstream isoprenoid enzymes must be made in
    a compartment those consumers can draw from, so state where those consumers are
    experimentally placed in this organism specifically, and say plainly if they are
    themselves placed only by inference, in which case the argument cannot close.
    Finally state whether a cellular-component assignment can be made at all. If the
    honest answer is that no compartment can be assigned and the existing ND cellular_component
    statement is the correct record, say that plainly; that is a real result and more
    useful than a default. Do not propose a GO cellular-component term the analysis
    cannot support, do not treat absence of a targeting signal as positive evidence
    for the cytosol, and do not let orthology transfer be restated as independent
    sequence support.'
  term_context: No specific term context supplied.
  reference_context: No specific reference context supplied.
  source_file: genes/CANAL/BTS1/BTS1-ai-review.yaml
  source_selector: free-text
  source_context_yaml: "hypothesis: |-\n  The subcellular location of Candida albicans\
    \ Bts1 has not been established, and the question is how far sequence and comparative\
    \ analysis can take the assignment beyond transfer from orthologues, and whether\
    \ it can take it anywhere at all. Already recorded and not to be re-derived: that\
    \ this is the conserved geranylgeranyl diphosphate synthase of the fungal/animal\
    \ FPP/GGPP synthase family, in the PTHR12001 SF44 GGPP synthase clade, expected\
    \ to form the C20 allylic isoprenoid geranylgeranyl diphosphate as a branch-point\
    \ donor for protein geranylgeranylation and other isoprenoid end products; that\
    \ a PubMed search on 2026-11-23 found no direct C. albicans BTS1 localization\
    \ paper; and that PAINT does not propagate a cellular-component term on the SF44\
    \ GGPP synthase node. Single analysis only. Enumerate the targeting signals this\
    \ sequence does and does not carry, and give positions and scores rather than\
    \ impressions: a C-terminal PTS1 peroxisomal tripeptide and its PTS1 consensus\
    \ match, a cleavable mitochondrial presequence, a signal peptide, and any transmembrane\
    \ segment, confirming each residue you name against the local UniProt record.\
    \ Trans-prenyltransferases are soluble alpha-helical-bundle enzymes, so the expected\
    \ answer is that none of these is present, and the critical point is what follows\
    \ from that: the absence of a targeting signal is not evidence of a cytosolic\
    \ location, it is the absence of evidence, and defaulting to cytosol on that basis\
    \ is a recognised prediction error. Say so explicitly if that is where the analysis\
    \ lands. Then ask what the comparative evidence can add, and be precise about\
    \ its structure rather than counting it as several lines. State what has actually\
    \ been measured for the Saccharomyces cerevisiae orthologue Bts1 and by what method,\
    \ including any reported peroxisomal or lipid-droplet association as distinct\
    \ from a diffuse cytosolic signal, and then ask the discriminating question: does\
    \ the C. albicans protein retain or lack the specific sequence feature that the\
    \ S. cerevisiae localisation depends on? If the S. cerevisiae location rests on\
    \ a feature C. albicans lacks, the transfer fails and should be reported as failing;\
    \ if it rests on no identified feature, then orthology, family membership and\
    \ sequence analysis are one inference checked three ways and not three independent\
    \ supporting lines. Then ask what organism-specific evidence exists: state whether\
    \ any C. albicans proteomic, fractionation or organellar dataset detects this\
    \ protein and in which fraction, naming the datasets and endpoints queried with\
    \ the date, and report an absence as a retrieval result rather than as a biological\
    \ negative. Consider whether the enzymology constrains the location: a branch-point\
    \ prenyl donor consumed by protein geranylgeranyltransferases and by downstream\
    \ isoprenoid enzymes must be made in a compartment those consumers can draw from,\
    \ so state where those consumers are experimentally placed in this organism specifically,\
    \ and say plainly if they are themselves placed only by inference, in which case\
    \ the argument cannot close. Finally state whether a cellular-component assignment\
    \ can be made at all. If the honest answer is that no compartment can be assigned\
    \ and the existing ND cellular_component statement is the correct record, say\
    \ that plainly; that is a real result and more useful than a default. Do not propose\
    \ a GO cellular-component term the analysis cannot support, do not treat absence\
    \ of a targeting signal as positive evidence for the cytosol, and do not let orthology\
    \ transfer be restated as independent sequence support.\nfocus_type: free_text\n\
    context: []\nreference_id: []"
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
provider_job_id: bd50772f-c78a-4340-b6e0-6db434715f7f
provider_job_url: https://www.openscientist.io/job/bd50772f-c78a-4340-b6e0-6db434715f7f
run_metadata:
  job_id: bd50772f-c78a-4340-b6e0-6db434715f7f
citation_count: 25
reference_validation:
  total_references: 27
  verified: 27
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 27
  on_topic: 0
  validator_version: 0.9.1
artifact_count: 31
artifact_sources:
  openscientist_artifacts_zip: 31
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
- filename: provenance_scer_mito_exp_accessions.csv
  path: openscientist_artifacts/provenance_scer_mito_exp_accessions.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist scer mito exp accessions
- filename: provenance_scer_proteome_seqs.csv
  path: openscientist_artifacts/provenance_scer_proteome_seqs.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist scer proteome seqs
- filename: provenance_table10_regional_conservation.csv
  path: openscientist_artifacts/provenance_table10_regional_conservation.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist table10 regional conservation
- filename: provenance_table1_targeting_signal_scorecard.csv
  path: openscientist_artifacts/provenance_table1_targeting_signal_scorecard.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist table1 targeting signal scorecard
- filename: provenance_table2_cc_evidence_inventory.csv
  path: openscientist_artifacts/provenance_table2_cc_evidence_inventory.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist table2 cc evidence inventory
- filename: provenance_table3_go_decision.csv
  path: openscientist_artifacts/provenance_table3_go_decision.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist table3 go decision
- filename: provenance_table4_mito_dataset_crosscheck.csv
  path: openscientist_artifacts/provenance_table4_mito_dataset_crosscheck.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist table4 mito dataset crosscheck
- filename: provenance_table5_family_cc_annotations.csv
  path: openscientist_artifacts/provenance_table5_family_cc_annotations.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist table5 family cc annotations
- filename: provenance_table6_family_summary.csv
  path: openscientist_artifacts/provenance_table6_family_summary.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist table6 family summary
- filename: provenance_table7_compartment_membership.csv
  path: openscientist_artifacts/provenance_table7_compartment_membership.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist table7 compartment membership
- filename: provenance_table8_fungal_cterm_pts1.csv
  path: openscientist_artifacts/provenance_table8_fungal_cterm_pts1.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist table8 fungal cterm pts1
- filename: provenance_table9_mts_calibration.csv
  path: openscientist_artifacts/provenance_table9_mts_calibration.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist table9 mts calibration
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
- **Gene directory:** BTS1
- **Gene symbol:** BTS1
- **UniProt accession:** A0A1D8PNS6

## Focus

- **Focus type:** free_text
- **Hypothesis slug:** kgap-bts1-localisation
- **Source file:** genes/CANAL/BTS1/BTS1-ai-review.yaml
- **Source selector:** free-text

## Seed Hypothesis

The subcellular location of Candida albicans Bts1 has not been established, and the question is how far sequence and comparative analysis can take the assignment beyond transfer from orthologues, and whether it can take it anywhere at all. Already recorded and not to be re-derived: that this is the conserved geranylgeranyl diphosphate synthase of the fungal/animal FPP/GGPP synthase family, in the PTHR12001 SF44 GGPP synthase clade, expected to form the C20 allylic isoprenoid geranylgeranyl diphosphate as a branch-point donor for protein geranylgeranylation and other isoprenoid end products; that a PubMed search on 2026-11-23 found no direct C. albicans BTS1 localization paper; and that PAINT does not propagate a cellular-component term on the SF44 GGPP synthase node. Single analysis only. Enumerate the targeting signals this sequence does and does not carry, and give positions and scores rather than impressions: a C-terminal PTS1 peroxisomal tripeptide and its PTS1 consensus match, a cleavable mitochondrial presequence, a signal peptide, and any transmembrane segment, confirming each residue you name against the local UniProt record. Trans-prenyltransferases are soluble alpha-helical-bundle enzymes, so the expected answer is that none of these is present, and the critical point is what follows from that: the absence of a targeting signal is not evidence of a cytosolic location, it is the absence of evidence, and defaulting to cytosol on that basis is a recognised prediction error. Say so explicitly if that is where the analysis lands. Then ask what the comparative evidence can add, and be precise about its structure rather than counting it as several lines. State what has actually been measured for the Saccharomyces cerevisiae orthologue Bts1 and by what method, including any reported peroxisomal or lipid-droplet association as distinct from a diffuse cytosolic signal, and then ask the discriminating question: does the C. albicans protein retain or lack the specific sequence feature that the S. cerevisiae localisation depends on? If the S. cerevisiae location rests on a feature C. albicans lacks, the transfer fails and should be reported as failing; if it rests on no identified feature, then orthology, family membership and sequence analysis are one inference checked three ways and not three independent supporting lines. Then ask what organism-specific evidence exists: state whether any C. albicans proteomic, fractionation or organellar dataset detects this protein and in which fraction, naming the datasets and endpoints queried with the date, and report an absence as a retrieval result rather than as a biological negative. Consider whether the enzymology constrains the location: a branch-point prenyl donor consumed by protein geranylgeranyltransferases and by downstream isoprenoid enzymes must be made in a compartment those consumers can draw from, so state where those consumers are experimentally placed in this organism specifically, and say plainly if they are themselves placed only by inference, in which case the argument cannot close. Finally state whether a cellular-component assignment can be made at all. If the honest answer is that no compartment can be assigned and the existing ND cellular_component statement is the correct record, say that plainly; that is a real result and more useful than a default. Do not propose a GO cellular-component term the analysis cannot support, do not treat absence of a targeting signal as positive evidence for the cytosol, and do not let orthology transfer be restated as independent sequence support.

## Term and Decision Context

No specific term context supplied.

## Reference Context

No specific reference context supplied.

## Source Context YAML

```yaml
hypothesis: |-
  The subcellular location of Candida albicans Bts1 has not been established, and the question is how far sequence and comparative analysis can take the assignment beyond transfer from orthologues, and whether it can take it anywhere at all. Already recorded and not to be re-derived: that this is the conserved geranylgeranyl diphosphate synthase of the fungal/animal FPP/GGPP synthase family, in the PTHR12001 SF44 GGPP synthase clade, expected to form the C20 allylic isoprenoid geranylgeranyl diphosphate as a branch-point donor for protein geranylgeranylation and other isoprenoid end products; that a PubMed search on 2026-11-23 found no direct C. albicans BTS1 localization paper; and that PAINT does not propagate a cellular-component term on the SF44 GGPP synthase node. Single analysis only. Enumerate the targeting signals this sequence does and does not carry, and give positions and scores rather than impressions: a C-terminal PTS1 peroxisomal tripeptide and its PTS1 consensus match, a cleavable mitochondrial presequence, a signal peptide, and any transmembrane segment, confirming each residue you name against the local UniProt record. Trans-prenyltransferases are soluble alpha-helical-bundle enzymes, so the expected answer is that none of these is present, and the critical point is what follows from that: the absence of a targeting signal is not evidence of a cytosolic location, it is the absence of evidence, and defaulting to cytosol on that basis is a recognised prediction error. Say so explicitly if that is where the analysis lands. Then ask what the comparative evidence can add, and be precise about its structure rather than counting it as several lines. State what has actually been measured for the Saccharomyces cerevisiae orthologue Bts1 and by what method, including any reported peroxisomal or lipid-droplet association as distinct from a diffuse cytosolic signal, and then ask the discriminating question: does the C. albicans protein retain or lack the specific sequence feature that the S. cerevisiae localisation depends on? If the S. cerevisiae location rests on a feature C. albicans lacks, the transfer fails and should be reported as failing; if it rests on no identified feature, then orthology, family membership and sequence analysis are one inference checked three ways and not three independent supporting lines. Then ask what organism-specific evidence exists: state whether any C. albicans proteomic, fractionation or organellar dataset detects this protein and in which fraction, naming the datasets and endpoints queried with the date, and report an absence as a retrieval result rather than as a biological negative. Consider whether the enzymology constrains the location: a branch-point prenyl donor consumed by protein geranylgeranyltransferases and by downstream isoprenoid enzymes must be made in a compartment those consumers can draw from, so state where those consumers are experimentally placed in this organism specifically, and say plainly if they are themselves placed only by inference, in which case the argument cannot close. Finally state whether a cellular-component assignment can be made at all. If the honest answer is that no compartment can be assigned and the existing ND cellular_component statement is the correct record, say that plainly; that is a real result and more useful than a default. Do not propose a GO cellular-component term the analysis cannot support, do not treat absence of a targeting signal as positive evidence for the cytosol, and do not let orthology transfer be restated as independent sequence support.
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

# Can a cellular component be assigned to Candida albicans Bts1? A sequence and comparative analysis

**Gene:** BTS1, Candida albicans SC5314 (NCBITaxon:237561), UniProt A0A1D8PNS6, 332 aa
**Hypothesis slug:** kgap-bts1-localisation, focus type `free_text`, source `genes/CANAL/BTS1/BTS1-ai-review.yaml`
**Analysis dates:** all retrievals and computations run 2026-12-08
**Provenance:** eight figures and ten CSV tables under `provenance/`, each produced by executed code whose output is reported below. No figure in this report summarises an analysis that was not run.

## Summary

No GO cellular-component term can be assigned to *C. albicans* Bts1 from sequence or comparative evidence, and the existing ND statement on GO:0005575 (GO_REF:0000015, CGD, `is_active_in`) is the correct record to retain. The seed hypothesis is **supported**, including its prediction that the targeting-signal enumeration would come back empty and its warning about what must not be concluded from that.

The enumeration itself is clean. The C-terminal tripeptide of A0A1D8PNS6 is Cys330-Asp331-Leu332, which scores 2 of 3 against the strict PTS1 consensus (S/A/C)-(K/R/H)-(L/M) and fails at position -2, the residue the Pex5 TPR cavity reads. Residues 1-50 carry a net charge of -3 with Asp4 and Glu14 inside the first fifteen positions and a maximum Eisenberg amphipathic moment of 0.370, so there is no cleavable mitochondrial presequence. The best signal-peptide h-region candidate is residues 3-9 (LDINKLI) at mean Kyte-Doolittle 0.81 against the ~1.6 a real h-region needs. Kyte-Doolittle hydropathy over 19-residue windows peaks at 1.268 (residues 60-78) and no window reaches the 1.6 transmembrane threshold; GRAVY is -0.238. The protein is a soluble all-alpha isoprenoid-synthase bundle, as its family requires.

Two results then change what a curator should do with that. First, the absence of a presequence was calibrated against ground truth and turns out to be close to uninformative: on 1081 experimentally mitochondrial and 4985 other *S. cerevisiae* proteins, the three presequence criteria run at 22.6% sensitivity and 4.4% false-positive rate, giving a negative likelihood ratio of 0.81 and moving a 17.8% prior to a 14.9% posterior. Second, the orthology leg does not point where the seed's framing might suggest. The only experiment-based cellular-component annotation on *S. cerevisiae* Bts1 (Q12051) is GO:0005739 mitochondrion, HDA, from the genome-wide GFP screen [PMID: 14562095](https://pubmed.ncbi.nlm.nih.gov/14562095/). Its cytosol term is RCA and its cytoplasm term is IEA. So a naive transfer would import mitochondrion, and that call sits in the 19 of 187 (10.2%) mitochondrion annotations from that screen that no second reference corroborates, is absent from all four dedicated mitochondrial datasets SGD curates, and is the only mitochondrion annotation anywhere in the identity-verified GGPP synthase family.

The discriminating question the seed poses, whether the *C. albicans* protein retains or lacks the feature the *S. cerevisiae* location depends on, has no answer, because no such feature has been identified in either protein. A global alignment makes the point quantitatively: the two windows that could hold a targeting determinant are the least conserved parts of the protein (25.0% identity over residues 1-50, 23.8% over residues 312-332) against 46.3% across the catalytic core. Orthology, PTHR12001:SF44 family membership and the sequence analysis are therefore one inference checked three ways, and what they jointly support is that Bts1 is a soluble enzyme of conserved catalytic architecture, which is not a compartment.

## Executive judgment

<i class="fa-solid fa-circle-check"></i> **Verdict: supported.** The existing ND cellular_component record should be retained. The reasoning has seven parts. Two of them turned out differently from what the seed anticipated: the orthologue's measured location is mitochondrion and not cytosol, and the sequence leg the seed asked for proves to be nearly uninformative once its power is measured.

1. **Every enumerable targeting signal is absent, with positions and scores given below.** This is what a trans-prenyltransferase should look like. It is absence of evidence about compartment, not evidence for the cytosol, and the likelihood ratio in point 5 says how weak that absence is.

2. **One signal result is positive rather than empty.** Asp331 at position -2 is acidic and incompatible with the Pex5 cavity, so GO:0005777 peroxisome is actively excluded for this protein, not merely unsupported.

3. **The orthologue's only measured cellular component is mitochondrion, not cytosol.** Q12051 carries GO:0005739 HDA from PMID:14562095, GO:0005829 cytosol from RCA (GO_REF:0000123), GO:0005737 cytoplasm from IEA (GO_REF:0000044), and a UniProt SUBCELLULAR LOCATION comment of "Cytoplasm" at ECO:0000250 (by similarity). Every cytosolic statement about the orthologue is computational.

4. **The retain-or-lack test cannot be run.** No sequence determinant behind the *S. cerevisiae* call has been identified, and the alignment shows the candidate windows diverging freely (presequence window 25.0%, PTS1 window 23.8%, catalytic core 46.3%). There is no feature to retain or lose.

5. **The mitochondrion call is quantitatively weak.** It is sole-support in its own screen (19 of 187), absent from four dedicated mitochondrial datasets that do recover the cytosolic glycolytic enzymes Pgk1 and Tdh3, and the family outlier: no other GGPP synthase in any species carries a mitochondrion annotation at any evidence code.

6. **Peroxisome and lipid droplet are closed in the curated record.** Bts1 is absent from the 123-protein peroxisome proteome that contains Pex5 and from the 72-protein lipid droplet proteome that contains Erg1, Erg6 and Erg7.

7. **The enzymological argument cannot close.** The *C. albicans* GGPP consumers Ram1, Ram2, Bet2 and Bet4 carry IBA only, and Cdc43's single IDA is to GO:0005953, a complex term that names no compartment.

<i class="fa-solid fa-triangle-exclamation"></i> **Most important caveat.** Cytosol is the only location measured repeatedly across the GGPP synthase family: human GGPS1 (IDA), mouse Ggps1 (IDA), *A. thaliana* GGPS1 (IDA) and *S. pombe* Spo9 (HDA). That is positive measurement and a different kind of argument from "no targeting signal found". It still cannot be transferred at experimental grade, because within PTHR12001:SF44 there is no fungal cytosol measurement, and the nearest fungal one (Spo9) sits in PTHR11525:SF0, the FPP synthase family, so it is a functional analogue. Cytosol is the strongest open lead and remains ISS or IBA grade.

**One change in emphasis from the first pass.** The family-level cytosol measurements are stronger evidence than the targeting-signal enumeration, which the calibration shows to be close to uninformative. A curator who wants to act should act on the family measurements with an appropriate inferential evidence code, not on the absence of signals.

### What this run adds beyond the seed

Five computed numbers a curator can act on, each with its code and output in `provenance/`:

| Computed result | Value | What it settles |
|---|---|---|
| Sensitivity of the presequence criteria on 1081 experimentally mitochondrial *S. cerevisiae* proteins | 22.6% at 4.4% FPR, likelihood ratio 0.81 | The targeting-signal enumeration is nearly uninformative. It argues neither for cytosol nor against mitochondrion |
| Corroboration rate of GO:0005739 calls from PMID:14562095 | 168/187 corroborated, 19/187 not, ScBts1 among the 19 | The orthologue's only measured location is in the uncorroborated tenth of that screen |
| Fungal GGPP synthases carrying a PTS1 | 0 of 42, with 38 distinct C-terminal tripeptides | The 2/3 near-miss is what an unconstrained terminus produces. Peroxisome is excluded clade-wide |
| ScBts1 in the curated lipid droplet and peroxisome proteomes | absent from both (72 and 123 proteins), while Erg1, Erg6, Erg7 and Pex5 are present | The two alternatives the seed raised are closed in the curated record |
| Regional identity, CaBts1 against ScBts1 | core 46.3%, presequence window 25.0%, PTS1 window 23.8% | No candidate targeting determinant exists to retain or lose, so the retain-or-lack test cannot be run |

## Key findings

### Finding 1: no PTS1, no presequence, no signal peptide, no transmembrane segment

All values computed on the UniProt A0A1D8PNS6 sequence (332 aa, sequence version 1, CRC64 8E1E9ED5231D4DF6). UniProt annotates zero sequence features on this entry, so every residue named here was confirmed against the retrieved sequence itself.

The **PTS1** test is the one that carries directional information. The C-terminal tripeptide is residues 330-332, Cys330-Asp331-Leu332. Against the strict consensus (S/A/C)-(K/R/H)-(L/M) it scores 2 of 3: Cys matches at -3, Leu matches at -1, and Asp at -2 is a mismatch. Against the relaxed [SAPTCGNH]-[KRHNQSL]-[LMIVF] it also scores 2 of 3 and fails at the same position. Position -2 is the discriminating residue because the Pex5 TPR cavity contacts a basic side chain there, so an acidic residue is the strongest available anti-PTS1 call. The orthologue Q12051 fails identically, with Ser333-Glu334-Leu335 (2 of 3, acidic at -2). There is no CaaX box either: the residue at -4 is Leu329, not Cys.

The **mitochondrial presequence** test is negative on all three criteria. Residues 1-50 of CaBts1 (MQLDINKLIQPTEAYVPESSDPIVQPYTYISETPSNNQNVRTRFLHAFND) carry a net charge of -3. The first acidic residue in the protein is Asp4, with Glu14 also inside the first fifteen. The maximum Eisenberg amphipathic hydrophobic moment over 18-residue windows is 0.370 (residues 4-21), below the ~0.45 typical of matrix-targeting helices. ScBts1 is equally negative (net +1, Glu2, maximum moment 0.443).

The **signal peptide** test fails on hydrophobicity. The best candidate h-region within residues 1-30 is 3-9 (LDINKLI) at mean Kyte-Doolittle 0.81, far below the ~1.6 required, and the n-region charge over residues 1-5 is -1. The **transmembrane** scan over the whole protein peaks at Kyte-Doolittle 1.268 for the 19-residue window 60-78 (LLARISEIISVFHNSSLLI); zero windows reach 1.6; GRAVY is -0.238 and the charged (D, E, K, R) fraction is 0.253. ScBts1 peaks at 1.216 (residues 56-74) with zero TM windows.

The fold is consistent with all of this. The orthologue crystal structure PDB 2DH4 (1.98 A, chains A and B covering residues 1-335) is 17 helices over 229 of 335 residues (68%) with only two beta strands over 6 residues (2%), the soluble all-alpha isoprenoid-synthase bundle. CaBts1 is 41.6% identical to it over 315 aligned columns, so the same fold applies.

{{figure:plot_1.png|caption=Targeting-signal enumeration for C. albicans Bts1 (A0A1D8PNS6) and S. cerevisiae Bts1 (Q12051). Kyte-Doolittle hydropathy over 19-residue windows never reaches the 1.6 transmembrane threshold in either protein, peaking at 1.268 (residues 60-78) in CaBts1.}}

{{figure:plot_2.png|caption=Targeting-signal scorecard. Every enumerable signal is absent in both orthologues. The PTS1 row is the only one carrying positive information, because the acidic residue at position -2 excludes Pex5 import rather than merely failing to support it.}}

<i class="fa-solid fa-triangle-exclamation"></i> What follows from the all-negative result is the opposite of what a default would do with it. Assigning GO:0005829 cytosol on this basis is a recognised prediction error: cytosolic residence is a positive claim about where a protein is, while this analysis establishes only where it is not actively routed.

### Finding 2: the orthologue's only measured location is mitochondrion

Retrieved from SGD (locus S000005990) and EBI QuickGO on 2026-12-08. ScBts1 (Q12051, YPL069C) carries exactly four cellular-component annotations:

| GO term | Name | Evidence | Reference | Assigned by | Qualifier |
|---|---|---|---|---|---|
| GO:0005739 | mitochondrion | HDA | PMID:14562095 | SGD | located_in and is_active_in |
| GO:0005829 | cytosol | RCA | GO_REF:0000123 | SGD | is_active_in |
| GO:0005737 | cytoplasm | IEA | GO_REF:0000044 | UniProt | located_in |

The UniProt SUBCELLULAR LOCATION comment on Q12051 reads "Cytoplasm" at ECO:0000250, by similarity, with no supporting experiment. PMID:14562095 is the genome-wide C-terminal GFP fusion imaging screen, which classified proteins representing 75% of the yeast proteome into 22 subcellular categories. Two method caveats apply: the tag is C-terminal, the position that would occlude any C-terminal targeting determinant, and the call has not been replicated by an independent method in the records retrieved. The founding BTS1 paper [PMID: 7665600](https://pubmed.ncbi.nlm.nih.gov/7665600/) establishes enzyme identity and a geranylgeranylation-deficiency phenotype but reports no localization experiment.

This inverts the usual shape of the orthology argument. A curator transferring the *S. cerevisiae* location would import mitochondrion, not cytosol, and would be importing one unreplicated high-throughput image call that no sequence feature in either protein supports.

### Finding 3: the mitochondrion call is a sole-support outlier in its own screen

QuickGO retrieval, 2026-12-08. 187 distinct gene products carry GO:0005739 with reference PMID:14562095. 168 of 187 (89.8%) also carry GO:0005739 from at least one other reference. 19 of 187 (10.2%) have that screen as sole support, and ScBts1 is one of them: its complete reference list across all GO aspects is GO_REF:0000002, GO_REF:0000033, GO_REF:0000041, GO_REF:0000044, GO_REF:0000120, GO_REF:0000123, PMID:14562095, PMID:23493556 and PMID:7665600. Of the 19 sole-support proteins, 8 (42.1%) also carry a cytosol or cytoplasm annotation, the pattern expected when an image is scored into a bin a second method does not reproduce.

The cross-check against the four dedicated mitochondrial datasets SGD curates is the sharper test:

| Protein | Kumar 2002 (PMID:11914276) | Sickmann 2003 (PMID:14576278) | Reinders 2006 (PMID:16823961) | Morgenstern 2015 (PMID:24769239) | Datasets |
|---|---|---|---|---|---|
| Cit1 | yes | yes | yes | yes | 4 of 4 |
| Atp2 | | yes | | yes | 2 of 4 |
| Aco1 | | yes | | yes | 2 of 4 |
| Pgk1 (cytosolic glycolytic) | | yes | | yes | 2 of 4 |
| Tdh3 (cytosolic glycolytic) | | | | yes | 1 of 4 |
| **Bts1** | | | | | **0 of 4** |

The datasets are permissive enough to report abundant cytosolic proteins, and they never report Bts1. The isoprenoid pathway neighbours Erg20 (the FPP synthase directly upstream), Idi1 and Hmg1 carry no mitochondrion annotation at all.

{{figure:plot_3.png|caption=Calibration of the single experimental localization call in the orthology chain. Left: 19 of 187 GO:0005739 annotations from PMID:14562095 have that screen as sole support, and ScBts1 is one of them. Right: ScBts1 is absent from all four dedicated mitochondrial datasets SGD curates, which do recover the cytosolic glycolytic enzymes Pgk1 and Tdh3.}}

<i class="fa-solid fa-triangle-exclamation"></i> One limit on the dataset cross-check: absence of an SGD annotation from a dataset is not identical to absence from that dataset's raw supplementary table, because SGD curates selectively. This is a retrieval result about the curated record.

### Finding 4: cytosol is measured in four species, mitochondrion in one, and SF44 has no fungal cytosol measurement

QuickGO and UniProt retrieval, 2026-12-08, with every accession confirmed against its returned protein name, gene name, organism and length before use.

| Protein | Accession | Length | PANTHER | Experimental CC | Evidence and reference |
|---|---|---|---|---|---|
| Human GGPS1 | O95749 | 300 aa | PTHR12001:SF44 | cytosol; cytoplasm, Z line, perinuclear region | IDA (GO_REF:0000052, HPA); IMP (PMID:32403198) |
| Mouse Ggps1 | Q9WTN0 | 300 aa | PTHR12001:SF44 | cytosol | IDA (PMID:10101267) |
| *A. thaliana* GGPS1 | P34802 | | outside SF44 | cytosol; plastid | IDA (PMID:27707890); IDA and HDA (PMID:10759500, 18431481, 23729351) |
| *S. pombe* Spo9 | O59703 | 351 aa | PTHR11525:SF0 | cytosol; nucleus | HDA (PMID:16823372) |
| *S. cerevisiae* Bts1 | Q12051 | 335 aa | PTHR12001:SF44 | mitochondrion | HDA (PMID:14562095) |
| *C. albicans* Bts1 | A0A1D8PNS6 | 332 aa | PTHR12001:SF44 | none | ND (GO_REF:0000015, CGD) |

No GGPP synthase in any of these species other than *S. cerevisiae* carries a mitochondrion annotation at any evidence code. Spo9 sits in PTHR11525:SF0, the FPP synthase family that also contains *S. cerevisiae* Erg20 (P08524), so its cytosol IBA was propagated at a different node and it is a functional analogue of a heteromeric enzyme, not the orthologue. A negative control on accession handling is worth recording: O74405, a plausible-looking guess for the *S. pombe* enzyme, is set11, a ribosomal lysine N-methyltransferase carrying cytosol and nucleolus annotations, and was discarded on verification before it could enter the family map.

{{figure:plot_4.png|caption=First-pass cross-species cellular-component map for GGPP synthases, superseded by the corrected version once PANTHER family membership was checked for each accession.}}

{{figure:plot_5.png|caption=Corrected cross-species cellular-component evidence map with PANTHER family stated for each protein. Cytosol is measured in two mammals inside PTHR12001:SF44 and in a plant and a fission yeast outside it. Mitochondrion appears once, in S. cerevisiae, making it the family outlier.}}

### Finding 5: peroxisome and lipid droplet are closed, and no fungal GGPP synthase has a PTS1

QuickGO membership test, 2026-12-08, *S. cerevisiae* S288c taxon 559292, `goUsage=exact`:

| GO term | Name | Gene products | With experimental evidence | Bts1 present | Positive controls present |
|---|---|---|---|---|---|
| GO:0005811 | lipid droplet | 72 | 69 | no | Erg1 (IDA, PMID:9450962, 24868093), Erg6 (IDA, PMID:10515935, 24868093), Erg7 |
| GO:0005777 | peroxisome | 123 | 112 | no | Pex5 (P35056) |
| GO:0005739 | mitochondrion | 1228 | 1111 | yes, via PMID:14562095 alone | |
| GO:0005829 | cytosol | 1532 | 585 | yes, RCA only, one of the 947 non-experimental members | |

Erg6 shows what a genuine multi-compartment isoprenoid enzyme looks like in this record: mitochondrion from four references (PMID:14576278, 16823961, 24769239 HDA and PMID:6363386 EXP), outer membrane GO:0005741 from PMID:16407407, plus ER and lipid droplet. Bts1 has one reference for one compartment.

The clade-wide PTS1 survey closes the peroxisome question beyond a single sequence. Of 42 reviewed fungal GGPP synthases retrieved from UniProt (taxonomy 4751, protein name "geranylgeranyl pyrophosphate synthase", spanning Ascomycota, Basidiomycota and Mucoromycota, plus the two focus proteins added explicitly), **0 match the strict PTS1 at all three positions**. The score distribution is 0 of 3 in 21 sequences, 1 of 3 in 15, 2 of 3 in 6 and 3 of 3 in none. The 42 sequences carry 38 distinct C-terminal tripeptides, so the terminus is close to unconstrained within the clade. At position -2, 30 of 42 have a neutral residue, 9 a basic one and 3 an acidic one. Both Bts1 proteins are among the six 2-of-3 near-misses and both fail at -2 with an acidic residue. The only other 2-of-3 sequence with a basic -2 is *Zymoseptoria tritici* F9WWF1, ending Val-Lys-Leu, which fails at -3.

{{figure:plot_6.png|caption=Left: compartment membership of Bts1 against isoprenoid pathway controls. Bts1 is absent from the curated lipid droplet and peroxisome proteomes that contain Erg1, Erg6, Erg7 and Pex5. Right: PTS1 consensus match across 42 reviewed fungal GGPP synthases. None matches at all three positions, and 38 distinct C-terminal tripeptides show a terminus under no targeting constraint.}}

<i class="fa-solid fa-triangle-exclamation"></i> Caveat on set composition: the UniProt query returns reviewed entries named as GGPP synthases across Fungi, which mixes the housekeeping PTHR12001:SF44 clade with GGPP synthases encoded in secondary-metabolite gene clusters, for example the *Fusarium fujikuroi* gibberellin and *Penicillium paxilli* paxilline enzymes. It is a protein-name-defined set, not a strict orthology set.

### Finding 6: the absence of a presequence carries a likelihood ratio of 0.81

This is the most self-critical result in the run, because it measures the power of this report's own method instead of asserting it.

Ground truth: 1111 gene products with GO:0005739 at an experimental evidence code (EXP, IDA, IPI, IMP, IGI, IEP, HDA, HMP, HGI, HEP), retrieved from QuickGO with `goUsage=exact` and `taxonId=559292`. Sequences: the 6067 reviewed entries of proteome UP000002311, of which 6066 were scorable, giving 1081 mitochondrial and 4985 other proteins. The criteria are exactly those applied to Bts1: net charge over residues 1-50 at least +3, zero Asp or Glu in residues 1-15, and a maximum Eisenberg amphipathic moment of at least 0.45 over 18-residue windows within residues 1-60.

| Quantity | Value |
|---|---|
| Sensitivity (244 of 1081) | 22.6% |
| False-positive rate (217 of 4985) | 4.4% |
| Sensitivity on the 836 proteins with 2 or more references | 24.3% |
| Likelihood ratio of a negative call | **0.81** (0.79 on the high-confidence set) |
| Prior (1081 of 6066) | 17.8% |
| Posterior after a negative call | 14.9% |

Individual criteria separate the classes weakly: net charge at least +3 is met by 56.1% of mitochondrial against 28.5% of other proteins; no acidic residue in positions 1-15 by 52.2% against 26.9%; amphipathic moment at least 0.45 by 40.0% against 30.1%. ScBts1 scores net +1, four acidic residues in positions 1-15 and a maximum moment of 0.443, so it fails all three, as do 77.4% of proteins that are experimentally mitochondrial.

{{figure:plot_7.png|caption=How much information the absence of a mitochondrial presequence carries. Against 1081 experimentally mitochondrial and 4985 other S. cerevisiae proteins the criteria reach 22.6% sensitivity at 4.4% FPR, so a negative call has likelihood ratio 0.81 and moves the probability of a mitochondrial location from 17.8% to 14.9%.}}

The reason the test is weak is biological: most proteins in mitochondria arrive by routes that do not use a cleavable presequence, including the carrier family, beta-barrel assembly, outer-membrane tail anchoring and the MIA40 intermembrane-space pathway. Two caveats on the calibration. The experimental GO:0005739 set contains high-throughput calls that are themselves imperfect, which would depress apparent sensitivity, though restricting to proteins with two or more references changes the answer by under 2 points. The heuristic reimplements the features TargetP and MitoFates use and is not those tools, so a trained predictor would score higher; what limits this test is the fraction of the mitochondrial proteome that has a presequence at all.

### Finding 7: the windows that could hold a determinant are the least conserved parts of the protein

Needleman-Wunsch global alignment, BLOSUM62, affine gaps at -11 open and -1 extend, hand-implemented because the executor blocks Biopython. Both sequences re-fetched and identity-confirmed from UniProt on 2026-12-08: A0A1D8PNS6, gene BTS1, *C. albicans* SC5314, 332 aa, N-terminus MQLDINKLIQPTEAYVPESS, C-terminus LKIVERLCDL; Q12051, gene BTS1, *S. cerevisiae* S288c, 335 aa, N-terminus MEAKIDELINNDPVWSSQNE, C-terminus LYIIDHLSEL.

Alignment: 352 columns, 315 aligned pairs, 131 identities, 41.6% identity, score 502.

| Region (C. albicans numbering) | What it would carry | Identities / aligned | Identity |
|---|---|---|---|
| 1-50 | cleavable presequence | 12 / 48 | **25.0%** |
| 51-311 | catalytic core | 114 / 246 | **46.3%** |
| 312-332 | PTS1 tripeptide and upstream accessibility region | 5 / 21 | **23.8%** |

Both terminal windows sit at roughly half the identity of the core. The C-terminal tripeptides differ entirely (Cys-Asp-Leu against Ser-Glu-Leu) and the N-terminal 20 residues share only the initiator methionine at equivalent positions, with acidic residues in different places (Asp4 and Glu14 in *C. albicans*, Glu2 and Asp6 in *S. cerevisiae*).

{{figure:plot_8.png|caption=Regional sequence conservation between the two Bts1 orthologues. Selection holds the catalytic core at 46.3% identity while the presequence window (25.0%) and the PTS1 window (23.8%) diverge freely, so no candidate targeting determinant exists for the C. albicans protein to retain or lose.}}

<i class="fa-solid fa-circle-xmark"></i> This closes the discriminating question as a negative. The *S. cerevisiae* mitochondrion call cannot be tested for transfer by asking whether *C. albicans* keeps the responsible feature, because no candidate feature exists in either protein and the regions that would carry one are the least constrained in the alignment.

### Finding 8: no organism-specific detection, reported as a retrieval result

Endpoints queried 2026-12-08. EBI QuickGO annotation search for `geneProductId=A0A1D8PNS6` restricted to aspect `cellular_component` returns exactly one annotation: GO:0005575 cellular_component, evidence ND, reference GO_REF:0000015, assigned by CGD, qualifier `is_active_in`. The unrestricted query returns nine annotations, all MF or BP (GO:0004311 IBA, IEA and IDA PMID:23493556; GO:0004659 IEA; GO:0008299 IEA and IBA; GO:0033386 IDA PMID:23493556; plus GO:0003674 ND). UniProt A0A1D8PNS6 has zero sequence features and no SUBCELLULAR LOCATION comment. The only proteomics cross-reference is PaxDb 237561-A0A1D8PNS6, which is whole-cell abundance and carries no fraction information; there are no PRIDE, ProteomicsDB, jPOST, MassIVE or EPD cross-references on the entry.

Two tools could not deliver a result and this is stated plainly rather than treated as a negative:

- The PRIDE REST archive endpoints v2 and v3 returned HTTP 200 while ignoring the `keyword` parameter, returning the same default project list for every query. No programmatic search of *C. albicans* organellar proteomics datasets was possible. PeptideAtlas has no published *C. albicans* build.
- The EBI Tools REST service returned HTTP 400 with "You have been temporarily blocked from submitting new sequence analysis jobs", so Phobius, SignalP, TMHMM and InterProScan could not be run. The targeting-signal values above come from hand-implemented scoring, not from those tools.

The two candidate *C. albicans* mitochondria-enriched proteomics papers were retrieved in full text from Europe PMC. [PMID: 38442003](https://pubmed.ncbi.nlm.nih.gov/38442003/) resolves to PMC10986575 (open access, inEPMC Y, hasSuppl N); its full text XML of 89,455 characters contains zero occurrences of BTS1, geranylgeranyl, prenyl, GGPP, isoprenoid, ERG20, C5_01080 or A0A1D8PNS6. [PMID: 42003614](https://pubmed.ncbi.nlm.nih.gov/42003614/) resolves to PMC13170289 (open access, hasSuppl Y); its 132,581-character full text likewise contains zero occurrences of any of those eight strings. The supplementary payload for PMC13170289 is a zip archive; two retrieval attempts returned a read timeout at 40 seconds and the executor blocks the `zipfile` module, so the protein-level table could not be opened.

<i class="fa-solid fa-magnifying-glass"></i> Nothing here says Bts1 was absent from a mitochondrial fraction. The honest statement is that no *C. albicans* proteomic, fractionation or organellar dataset has been interrogated at protein level for this protein, and that the named endpoints on the named date could not deliver one.

### Finding 9: the enzymology cannot close the argument

A branch-point prenyl donor must be made where its consumers can draw from, so the consumers' locations were checked in *C. albicans* specifically:

| Protein | Accession | CC annotations | Evidence |
|---|---|---|---|
| Ram2 | A0A1D8PEN1 | GO:0005953, GO:0005737 | IBA, GO_REF:0000033 |
| Ram1 | A0A1D8PLY3 | GO:0005965 | IBA |
| Bet2 | A0A1D8PU24 | GO:0005968 | IBA |
| Bet4 | A0A1D8PD57 | GO:0005737, GO:0005968 | IBA |
| Cdc43 | A0A1D8PSW8 | GO:0005953, CAAX-protein geranylgeranyltransferase complex | IDA, CGD |

Cdc43's IDA is to a complex term that specifies no compartment. The two primary *C. albicans* GGTase I papers measure enzymology and substrate partitioning, not enzyme location: [PMID: 10376828](https://pubmed.ncbi.nlm.nih.gov/10376828/) purified GGTase I to near homogeneity from whole-cell material, and [PMID: 10633104](https://pubmed.ncbi.nlm.nih.gov/10633104/) scored the membranous against cytosolic distribution of the substrates Rho1p and Cdc42p in *cdc43* null mutants. The latter is the closest thing to a compartment constraint in this organism, and what it measures is where the geranylgeranylated substrates end up, not where the transferase or the donor-synthesising enzyme sits. Reading an enzyme location out of it would be inferring a compartment from a downstream phenotype.

## Mechanistic model and interpretation

The causal chain the seed asks about, and where each link breaks, is shown below. Dashed arrows mark links that do not carry.

```dot
digraph bts1_cc {
  rankdir=LR;
  "A0A1D8PNS6\n332 aa" -> "No PTS1, no MTS\nno SP, no TM";
  "No PTS1, no MTS\nno SP, no TM" -> "Soluble\nalpha-bundle enzyme";
  "No PTS1, no MTS\nno SP, no TM" -> "GO:0005829\ncytosol" [style=dashed, label="LR 0.81\nprediction error"];
  "No PTS1, no MTS\nno SP, no TM" -> "GO:0005777 peroxisome\nEXCLUDED" [label="Asp331 at -2"];
  "ScBts1 Q12051" -> "GO:0005739 HDA\nPMID:14562095";
  "GO:0005739 HDA\nPMID:14562095" -> "Sole support\n19 of 187";
  "GO:0005739 HDA\nPMID:14562095" -> "Absent from\n4 mito datasets";
  "GO:0005739 HDA\nPMID:14562095" -> "GO:0005739\nin C. albicans" [style=dashed, label="no determinant\nto transfer"];
  "Terminal windows\n25.0% and 23.8% id" -> "No determinant\nto retain or lose";
  "No determinant\nto retain or lose" -> "GO:0005739\nin C. albicans" [style=dashed];
  "Family cytosol IDA\nhuman, mouse, plant" -> "GO:0005829\ncytosol" [style=dashed, label="no fungal SF44\nmeasurement"];
  "Consumers Ram1, Ram2\nBet2, Bet4: IBA only" -> "Compartment\nfrom enzymology" [style=dashed];
  "GO:0005575 ND\nGO_REF:0000015" -> "RETAIN";
}
```

Three legs of evidence were available and each fails for a different reason.

The **sequence leg** returns an all-negative enumeration, which is the right answer for a soluble trans-prenyltransferase and almost no answer at all about compartment. Measuring its power converts this from an impression into a number: a negative presequence call has a likelihood ratio of 0.81 and shifts a 17.8% prior by 2.9 percentage points. The one exception is the PTS1 result, which is a positive exclusion rather than a failure to find, and which the 42-sequence clade survey generalises: no fungal GGPP synthase has a PTS1 and the terminus of the clade is free to vary.

The **orthology leg** does not fail for lack of a measurement. It fails because the single measurement is weak and because nothing connects it to a transferable feature. The *S. cerevisiae* mitochondrion call is sole-support in its screen, invisible to four dedicated mitochondrial datasets that do recover cytosolic contaminants, and the only mitochondrion annotation in its protein family. The alignment then shows that the regions where a determinant would live are at 25.0% and 23.8% identity against 46.3% for the catalytic core. Selection on this protein acts on catalysis. Orthology, family membership and sequence analysis are one inference checked three ways, and their shared conclusion is "soluble enzyme of conserved catalytic architecture".

The **enzymology leg** fails because its premise requires knowing where the consumers are, and in *C. albicans* every GGPP consumer is placed by IBA or by a complex term naming no compartment.

What survives is the family-level cytosol measurement: IDA in human GGPS1 and mouse Ggps1 inside PTHR12001:SF44, IDA in *A. thaliana* GGPS1 and HDA in *S. pombe* Spo9 outside it. That is positive measurement in four species and the strongest open lead. It is not an experimental-grade basis for a *C. albicans* annotation, because SF44 contains no fungal cytosol measurement and the nearest fungal one belongs to a different PANTHER family.

## Evidence matrix

| Citation | Evidence type | Stance | Claim tested | Key finding | Context | Confidence and limitations |
|---|---|---|---|---|---|---|
| [PMID: 14562095](https://pubmed.ncbi.nlm.nih.gov/14562095/) | localization, high-throughput imaging | qualifies | Does the orthologue have a measured location? | GO:0005739 mitochondrion, HDA, the only experiment-based CC on Q12051 | *S. cerevisiae*, C-terminal GFP fusions, 75% of the proteome binned into 22 categories | Moderate as a screen, low as a single call: sole-support in 19 of 187, C-terminal tag occludes C-terminal determinants, no independent replication found |
| [PMID: 7665600](https://pubmed.ncbi.nlm.nih.gov/7665600/) | mutant phenotype | qualifies | Does the founding orthologue paper locate Bts1? | Identifies BTS1 as the GGPP synthase; disruption impedes geranylgeranylation and gives cold sensitivity; no localization experiment | *S. cerevisiae* deletion and suppression genetics | High for enzyme identity, silent on compartment |
| QuickGO and SGD records, 2026-12-08 | database | supports | Is any cytosol statement on the orthologue experimental? | Cytosol is RCA (GO_REF:0000123), cytoplasm is IEA (GO_REF:0000044), UniProt comment is ECO:0000250 | curated records | High. Database-level support, and the three statements are not independent |
| QuickGO corroboration analysis, 2026-12-08 | computational over curated data | supports | How well corroborated is the mitochondrion call? | 168 of 187 corroborated, 19 not, ScBts1 among the 19; 8 of the 19 also carry cytosol or cytoplasm | *S. cerevisiae* GO record | High for the counts. Reflects the curated record, not raw data |
| PMID:11914276, 14576278, 16823961, 24769239 | direct assay, organellar proteomics | refutes transfer | Does any dedicated mitochondrial dataset report Bts1? | 0 of 4, while Cit1 is 4 of 4 and the cytosolic Pgk1 is 2 of 4 | *S. cerevisiae* mitochondrial preparations | Moderate. Absence from an SGD annotation is not absence from the raw supplementary table |
| GO:0005811 and GO:0005777 membership, 2026-12-08 | database with controls | supports | Is there a peroxisome or lipid droplet association for the orthologue? | Bts1 absent from both; Erg1, Erg6, Erg7 and Pex5 present | *S. cerevisiae*, 72 and 123 proteins | High. The comparison sets contain pathway-matched positive controls |
| 42-sequence fungal PTS1 survey, 2026-12-08 | structural and evolutionary | supports | Is the 2-of-3 PTS1 score meaningful? | 0 of 42 match at all three positions; 38 distinct C-terminal tripeptides; 6 near-misses | reviewed fungal GGPP synthases across three phyla | Moderate to high. Protein-name-defined set mixing housekeeping and cluster enzymes |
| Presequence calibration, 2026-12-08 | computational | qualifies | How much does a negative presequence call tell us? | 22.6% sensitivity, 4.4% FPR, likelihood ratio 0.81, 17.8% to 14.9% | 6066 reviewed *S. cerevisiae* proteins | High for the measurement. The heuristic is a reimplementation, not TargetP or MitoFates |
| Needleman-Wunsch alignment, 2026-12-08 | structural and evolutionary | supports | Does *C. albicans* retain the feature behind the *S. cerevisiae* location? | Core 46.3%, presequence window 25.0%, PTS1 window 23.8%; no shared terminal feature | A0A1D8PNS6 against Q12051, 352 columns | High for the numbers. The question is unanswerable because no determinant is known in either protein |
| O95749 and Q9WTN0 records (PMID:32403198, 10101267, GO_REF:0000052) | localization | competing | Does the family have a measured location? | Cytosol IDA in human and mouse GGPS1 inside PTHR12001:SF44 | mammalian cells | Moderate. Positive measurement, but no fungal SF44 member has been measured and no determinant is mapped |
| O59703 and P34802 records (PMID:16823372, 27707890) | localization | competing | Is there a fungal or plant cytosol measurement? | *S. pombe* Spo9 cytosol and nucleus HDA; *A. thaliana* GGPS1 cytosol IDA plus plastid | fission yeast and plant | Moderate. Spo9 is PTHR11525:SF0, a functional analogue, and the plant enzyme is dual-localised |
| [PMID: 10633104](https://pubmed.ncbi.nlm.nih.gov/10633104/) | direct assay, fractionation | qualifies | Can the enzymology place Bts1? | Rho1p and Cdc42p shift from membranous to cytosolic fractions in *cdc43* mutants | *C. albicans* null mutants | High for the substrates, no information about the enzyme or the donor synthase |
| [PMID: 10376828](https://pubmed.ncbi.nlm.nih.gov/10376828/) | direct assay, purification | qualifies | Where is the *C. albicans* GGPP consumer? | GGTase I purified to near homogeneity from whole-cell material; heterodimeric zinc metalloenzyme | *C. albicans* | High for enzymology, no compartment information |
| [PMID: 38442003](https://pubmed.ncbi.nlm.nih.gov/38442003/) and [PMID: 42003614](https://pubmed.ncbi.nlm.nih.gov/42003614/) | dataset retrieval | neither | Does a *C. albicans* mitochondrial proteomics study detect Bts1? | Zero occurrences of eight search strings in 89,455 and 132,581 characters of full text; one supplementary zip unopenable | *C. albicans* mitochondria-enriched proteomes | Retrieval result only. Not a biological negative |
| [PMID: 31131706](https://pubmed.ncbi.nlm.nih.gov/31131706/) | mutant phenotype | context | Do prenylation mutants bear on Bts1 localization? | GGTase I subunit loss reduces *C. albicans* pathogenicity and *A. fumigatus* hyphal growth | fungal virulence models | High for phenotype, downstream of the activity and silent on compartment |

## GO curation implications

All entries below are leads requiring curator verification.

| GO term | Name | Current state on A0A1D8PNS6 | Recommended action | Basis |
|---|---|---|---|---|
| GO:0005575 | cellular_component | ND, GO_REF:0000015, CGD, is_active_in | <i class="fa-solid fa-circle-check"></i> **Retain** | No compartment can be assigned from any available line of evidence |
| GO:0005829 | cytosol | absent | Do not add on this analysis. Record as the strongest open lead | Family IDA and HDA in four species, but no fungal measurement inside PTHR12001:SF44 and no transferable determinant |
| GO:0005737 | cytoplasm | absent | Do not add | Would be a generalisation of an unsupported cytosol call |
| GO:0005739 | mitochondrion | absent | Do not add | Orthologue call is sole-support (19 of 187), absent from 4 mitochondrial datasets, family outlier, no determinant to transfer |
| GO:0005777 | peroxisome | absent | Do not add. <i class="fa-solid fa-circle-xmark"></i> Positively excluded | Asp331 at position -2; 0 of 42 fungal GGPP synthases carry a PTS1; ScBts1 absent from the 123-protein peroxisome proteome |
| GO:0005811 | lipid droplet | absent | Do not add | ScBts1 absent from the 72-protein lipid droplet proteome that contains Erg1, Erg6 and Erg7 |

The aspect at issue is CC only. Nothing in this analysis bears on the MF and BP record for A0A1D8PNS6 (GO:0004311, GO:0004659, GO:0008299, GO:0033386), which rests on *C. albicans* enzymology in PMID:23493556 and is unaffected.

If a curator decides the family-level cytosol measurement warrants an annotation, the appropriate codes are ISS or IBA with the specific cited support (O95749 and Q9WTN0 IDA inside SF44), and the annotation should be recorded as inference from the family, not as sequence-based support. That distinction is the point of the whole exercise: the sequence analysis adds nothing independent.

## Mechanistic scope

The direct gene-product activity is catalysis: Bts1 condenses farnesyl diphosphate with isopentenyl diphosphate to form the C20 allylic isoprenoid geranylgeranyl diphosphate, a branch-point donor. This is established for *C. albicans* in PMID:23493556 (GO:0004311 IDA, GO:0033386 IDA) and for the *S. cerevisiae* orthologue in [PMID: 7665600](https://pubmed.ncbi.nlm.nih.gov/7665600/), which identified BTS1 as the yeast geranylgeranyl diphosphate synthase and showed that disruption impedes geranylgeranylation of many cellular proteins and makes cells cold sensitive.

Everything downstream of that is a separate layer. Impaired protein geranylgeranylation, cold sensitivity, altered Rho1p and Cdc42p partitioning in *cdc43* mutants ([PMID: 10633104](https://pubmed.ncbi.nlm.nih.gov/10633104/)), and the hyphal and virulence phenotypes of prenyltransferase mutants ([PMID: 31131706](https://pubmed.ncbi.nlm.nih.gov/31131706/)) are consequences of removing the donor or the transferase, and none of them locates Bts1. This report treats the substrate-partitioning result in PMID:10633104 as a measurement about Rho1p and Cdc42p, which is what it is, and declines to read an enzyme compartment out of it.

## Conflicts and alternatives

<i class="fa-solid fa-scale-balanced"></i> **The orthologue's measured location conflicts with the family's.** *S. cerevisiae* Bts1 is annotated to mitochondrion; the human, mouse, *A. thaliana* and *S. pombe* enzymes are annotated to cytosol by IDA or HDA. One of these is an outlier, and the quantitative properties of the *S. cerevisiae* call (sole support in its screen, absent from four dedicated mitochondrial datasets) point to it being the outlier. This cannot be settled from the records retrieved.

**Paralog and family confusion is a real hazard here, and it bit once during the run.** O74405 looked like the *S. pombe* GGPP synthase and is set11, a ribosomal lysine N-methyltransferase carrying cytosol and nucleolus annotations that would have entered the family map as spurious support. The correct entry is O59703 (spo9, SPBC36.06c, 351 aa), which then turned out to sit in PTHR11525:SF0, the FPP synthase family, rather than PTHR12001:SF44. Every accession in this report was verified against its returned protein name, gene name, organism and length before use.

**Database carry-over is the mechanism behind the cytosol impression.** UniProt Q12051 carries "Cytoplasm" at ECO:0000250, SGD carries cytosol at RCA (GO_REF:0000123), and UniProt carries cytoplasm at IEA (GO_REF:0000044). A reader scanning the record sees cytoplasm or cytosol three times and could mistake that for three lines of support. All three are computational and none is independent of the others.

**A method artefact could explain the mitochondrion call.** The screen in PMID:14562095 uses C-terminal GFP fusions. That tag position occludes any C-terminal determinant, and 42.1% of the 19 sole-support proteins from that screen also carry a cytosol or cytoplasm annotation, which is the pattern of an image scored into a bin a second method does not reproduce. This is a hypothesis about the call, not a demonstration that it is wrong.

**The fungal GGPP synthase set is heterogeneous.** The 42-sequence PTS1 survey mixes the housekeeping SF44 clade with cluster-encoded secondary-metabolite enzymes. The conclusion drawn from it, no PTS1 anywhere and 38 distinct termini, is insensitive to that mixing, because it is a statement about the absence of a constraint.

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> **Prediction tools could not be run.** The EBI Tools REST endpoint returned HTTP 400 with a temporary block message, so Phobius, SignalP, TMHMM and InterProScan produced no output. All targeting-signal values here come from hand-implemented scoring of published feature definitions. A trained predictor such as MitoFates or TargetP would give a calibrated probability instead of a three-criterion pass or fail, and the sensitivity figure in Finding 6 would be higher for such a tool. What limits the test is the fraction of the mitochondrial proteome that has a presequence at all, so a better tool would not change the conclusion that no compartment can be assigned.

**No *C. albicans* protein-level dataset was interrogated.** PRIDE's REST API ignores its own `keyword` parameter at v2 and v3; PeptideAtlas has no *C. albicans* build; the one supplementary protein table that might contain the answer (PMC13170289) is a zip archive the executor cannot open. This gap matters because a single mitochondria-enriched fraction result, positive or negative, would be the first organism-specific localization datum for this protein. It is resolvable in minutes by a curator with browser access.

**The dataset cross-check reflects the curated record.** Absence of an SGD annotation from PMID:11914276, 14576278, 16823961 or 24769239 is not identical to absence from those papers' raw supplementary tables, because SGD curates selectively.

**No determinant is known for any GGPP synthase localization.** The human and mouse cytosol IDAs rest on imaging, not on a mapped targeting element. Without one, no retain-or-lack test can be run between any pair of species in this family, so the regional-conservation result in Finding 7 is a statement about the absence of a candidate, not about the loss of a known element.

**One structural inference is untested.** The all-alpha fold assignment for CaBts1 comes from 41.6% identity to the Q12051 structure PDB 2DH4, not from a *C. albicans* structure or model evaluated here.

**The ND record itself is a curator decision, not a measurement.** Retaining it is the recommendation of this report, and the recommendation would change the moment any direct *C. albicans* localization experiment exists.

## Discriminating tests

<i class="fa-solid fa-microscope"></i> **N-terminally tagged GFP fusion in *C. albicans*.** A C-terminal tag occludes the only region that could carry a C-terminal determinant and is the tag position used in the screen that produced the contested mitochondrion call. An N-terminal fusion expressed from the native locus, imaged against MitoTracker and a peroxisomal marker, would give the first organism-specific localization datum. Tools exist: [PMID: 18467040](https://pubmed.ncbi.nlm.nih.gov/18467040/) describes Tn5-based transposons that generate GFP fusions in *C. albicans*, including a construct intended for full-length fusions in proteins where N- or C-terminal tagging may alter localization.

<i class="fa-solid fa-vial"></i> **Differential centrifugation with Western blot against epitope-tagged Bts1.** Scoring the cytosolic, mitochondrial and peroxisomal fractions for Bts1 alongside Pgk1, Atp2 and a Pex marker would distinguish the three live hypotheses directly, and would calibrate against the known cytosolic contamination of mitochondrial preparations that Finding 3 documents.

<i class="fa-solid fa-database"></i> **Open the PMC13170289 supplementary protein table.** Search for C5_01080W_A, the orf19 identifier and A0A1D8PNS6. If the protein appears in the mitochondria-enriched fraction of that study, the mitochondrion hypothesis gains its first organism-specific support; if it is absent while cytosolic markers are present, the inference of Finding 3 applies again.

<i class="fa-solid fa-dna"></i> **Re-examine the ScBts1 call in the raw images from the yeast GFP collection.** The question is whether the fluorescence pattern is punctate-mitochondrial or diffuse with mitochondrial exclusion. Image-based reanalysis of that collection is established practice ([PMID: 38472305](https://pubmed.ncbi.nlm.nih.gov/38472305/), [PMID: 22161327](https://pubmed.ncbi.nlm.nih.gov/22161327/)), and a diffuse pattern would resolve the family outlier.

<i class="fa-solid fa-flask"></i> **Map the determinant, if any, in human GGPS1.** Domain-swap or truncation analysis identifying what holds GGPS1 in the cytosol would create a feature that can be tested for retention in *C. albicans* Bts1. Without it, no orthology transfer in this family can ever be checked, which is the structural reason this report cannot close.

## Evidence base

The literature behind each finding, and what each paper does and does not establish.

[PMID: 14562095](https://pubmed.ncbi.nlm.nih.gov/14562095/) is the source of the only experiment-based cellular-component annotation in the entire orthology chain. The abstract describes the construction and analysis of yeast strains expressing full-length, chromosomally tagged green fluorescent protein fusion proteins, classifying proteins representing 75% of the yeast proteome into 22 distinct subcellular localization categories. Two properties of that design matter here: the tag is C-terminal, so a C-terminal determinant would be occluded, and the classification is high-throughput binning rather than a dedicated study of one protein.

[PMID: 7665600](https://pubmed.ncbi.nlm.nih.gov/7665600/) is the founding *S. cerevisiae* BTS1 paper. It reports that the suppressor gene BTS1 encodes the yeast geranylgeranyl diphosphate synthase, that BTS1 is not essential for vegetative growth, and that disrupting it impedes the geranylgeranylation of many cellular proteins and renders cells cold sensitive for growth. It establishes enzyme identity and phenotype and contains no localization experiment, which is why PMID:14562095 stands alone.

[PMID: 10633104](https://pubmed.ncbi.nlm.nih.gov/10633104/) is the only *C. albicans* fractionation result in this pathway. The abstract states that the subcellular distribution of two GGTase I substrates, Rho1p and Cdc42p, shifted from the membranous fraction to the cytosolic fraction in *cdc43* mutants, with elevated levels of both proteins compared with the parent strain. It measures where prenylated substrates end up and says nothing about where the transferase or the donor-synthesising enzyme sits.

[PMID: 10376828](https://pubmed.ncbi.nlm.nih.gov/10376828/) characterises the *C. albicans* GGPP consumer. GGTase I was purified to near homogeneity and found to be a heterodimeric magnesium-dependent zinc metalloenzyme with selectivity for CaaL-containing protein substrates. Purification from bulk cell material yields enzymology and subunit identity, which is why the consumers remain placed only by inference and the enzymological argument cannot close.

[PMID: 31131706](https://pubmed.ncbi.nlm.nih.gov/31131706/) supplies the pathway context. It reports that GGTase I enzymes contribute to virulence in *Cryptococcus neoformans* and to the yeast-to-hyphal transition in *C. albicans*, and that virulence studies with tetracycline-repressible RAM2 or CDC43 expression showed reduced pathogenicity in a murine model of disseminated infection. These are downstream phenotypes of removing a prenyltransferase and they do not place Bts1.

[PMID: 38442003](https://pubmed.ncbi.nlm.nih.gov/38442003/) and [PMID: 42003614](https://pubmed.ncbi.nlm.nih.gov/42003614/) are the two candidate organism-specific datasets. The first performed mitochondrial proteomic analysis on *C. albicans*, *N. glabrata*, *P. kudriavzevii* and *C. auris* and identified 417, 165 and 25 differentially expressed mitochondrial proteins in resistant *C. albicans*, *N. glabrata* and *C. auris*. The second reports a proteome enriched for mitochondria from fluconazole and iron treated cells. Neither full text mentions BTS1, geranylgeranyl, prenyl, GGPP, isoprenoid, ERG20, C5_01080 or A0A1D8PNS6, and the one supplementary protein table with `hasSuppl Y` could not be opened. This is recorded as a retrieval result.

[PMID: 18467040](https://pubmed.ncbi.nlm.nih.gov/18467040/) supports the first discriminating test. It describes three Tn5-based transposons that incorporate a GFP coding sequence to generate fusion proteins in *C. albicans*, including Tn5-CaGFP-FL, which generates plasmid libraries of GFP insertions in proteins where N- or C-terminal tagging may alter localization. That is precisely the concern raised by the C-terminal tag in PMID:14562095.

[PMID: 38472305](https://pubmed.ncbi.nlm.nih.gov/38472305/) and [PMID: 22161327](https://pubmed.ncbi.nlm.nih.gov/22161327/) establish that reanalysis of the yeast ORF-GFP collection is routine. The first imaged the global yeast ORF-GFP collection and applied a self-supervised method to generate protein feature profiles from single-cell images, including techniques to distinguish multi-localising proteins. The second reviews how the yeast GFP collection has been used for proteome-wide localization and abundance screens. Either approach could revisit the ScBts1 image directly.

[PMID: 38734059](https://pubmed.ncbi.nlm.nih.gov/38734059/) provides context for the lipid droplet question. It studies sterol C24-methyltransferase Erg6 as one of the major lipid droplet proteins in yeast, and reports reciprocal enrichment of Erg6p and the perilipin Pet10p in lipid droplets of the corresponding deletion mutants. Erg6 is the pathway-matched positive control in the GO:0005811 membership test of Finding 5, and it is present where Bts1 is absent.

## Proposed follow-up actions and curation leads

All items below are leads requiring curator verification.

### Candidate references with snippets to verify

| PMID | Snippet to verify | Why it matters |
|---|---|---|
| 14562095 | "Here we describe the construction and analysis of a collection of yeast strains expressing full-length, chromosomally tagged green fluorescent protein fusion proteins. We classify these proteins, representing 75% of the yeast proteome, into 22 distinct subcellular localization categories" | The sole source of the GO:0005739 annotation on ScBts1, with the method caveats (C-terminal tag, high-throughput binning) attached to it |
| 7665600 | "This suppressor gene, called BTS1, encodes the yeast geranylgeranyl diphosphate synthase. BTS1 is not essential for the vegetative growth of cells; however, disrupting it impedes the geranylgeranylation of many cellular proteins and renders cells cold sensitive for growth." | The founding orthologue paper establishes enzyme identity and phenotype and reports no localization experiment |
| 10633104 | "The subcellular distribution of two GGTase I substrates, Rho1p and Cdc42p, was shifted from the membranous fraction to the cytosolic fraction in the cdc43 mutants, and levels of these two proteins were elevated compared to those in the parent strain." | The only *C. albicans* fractionation result in this pathway, and it measures the substrates rather than Bts1 or GGTase I |
| 10376828 | "GGTase I was purified to near homogeneity and also found to be a heterodimeric magnesium-dependent, zinc metalloenzyme displaying selectivity for CaaL-containing protein substrates." | The *C. albicans* consumer was characterised from bulk material, which yields no compartment, so the enzymology argument cannot close |
| 18467040 | "This transposon can generate plasmid libraries of GFP insertions in proteins where N- or C-terminal tagging may alter localization." | Supplies the reagent for the N-terminal fusion experiment that would produce the first organism-specific datum |

### Suggested action changes

<i class="fa-solid fa-arrow-right"></i> Retain GO:0005575 ND, GO_REF:0000015, CGD on A0A1D8PNS6, and record in the review that the retention is an evidenced decision rather than a gap.

<i class="fa-solid fa-arrow-right"></i> Add a note recording that the *S. cerevisiae* orthologue's only experimental CC is mitochondrion, not cytosol, so any future reviewer reaching for orthology transfer imports GO:0005739 and should see the three reasons not to.

<i class="fa-solid fa-arrow-right"></i> Record GO:0005777 peroxisome as positively excluded with its basis (Asp331 at position -2; 0 of 42 fungal GGPP synthases match the PTS1 consensus), so the near-miss 2-of-3 score does not resurface later as a weak peroxisomal lead.

<i class="fa-solid fa-arrow-right"></i> Record the family cytosol measurements (O95749 IDA, Q9WTN0 IDA, P34802 IDA, O59703 HDA) in the review as the strongest open lead, with the PANTHER family of each stated, so a later curator can see that Spo9 is PTHR11525:SF0 and does not count it as a fungal orthologue measurement.

### Open questions for the curator

<i class="fa-solid fa-circle-question"></i> Does the PMC13170289 mitochondria-enriched protein table contain C5_01080W_A?

<i class="fa-solid fa-circle-question"></i> Should the family-level cytosol measurements inside PTHR12001:SF44 (O95749 IDA, Q9WTN0 IDA) support an ISS annotation of GO:0005829 on A0A1D8PNS6, given that no fungal member of SF44 has been measured? This report declines to make that call and records it as a lead.

<i class="fa-solid fa-circle-question"></i> Is a PAINT propagation of GO:0005829 on the SF44 node warranted now that the family evidence is tabulated, or does the single conflicting mitochondrion annotation on Q12051 block it?

### Suggested experiments

<i class="fa-solid fa-flask"></i> N-terminal GFP fusion at the native *C. albicans* BTS1 locus, imaged against MitoTracker and a peroxisomal marker.

<i class="fa-solid fa-flask"></i> Differential centrifugation with Western blot against epitope-tagged Bts1, scored alongside Pgk1, Atp2 and a Pex marker.

<i class="fa-solid fa-flask"></i> Domain-swap mapping of the cytosolic determinant in human GGPS1, which would create the feature that makes any transfer in this family testable.

### Provenance

Tables under `provenance/`: `table1_targeting_signal_scorecard.csv` (9 rows), `table2_cc_evidence_inventory.csv` (10 rows), `table3_go_decision.csv` (6 rows), `table4_mito_dataset_crosscheck.csv` (8 proteins by 5 datasets), `table5_family_cc_annotations.csv` (45 rows), `table6_family_summary.csv` (6 proteins), `table7_compartment_membership.csv`, `table8_fungal_cterm_pts1.csv` (42 rows), `table9_mts_calibration.csv` (6066 rows), `table10_regional_conservation.csv` (3 rows), plus the cached sequence sets `scer_proteome_seqs.csv` (6067 entries), `scer_mito_exp_accessions.csv` (1111 entries) and `ca_sc_seqs.npy`.

Figures `plot_1.png` through `plot_8.png` each plot the output of code executed in this run. No figure here summarises an analysis that was not performed.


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
- [OpenScientist plot 6](openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](openscientist_artifacts/provenance_plot_6.png)
- [OpenScientist plot 7](openscientist_artifacts/provenance_plot_7.json)
![OpenScientist plot 7](openscientist_artifacts/provenance_plot_7.png)
- [OpenScientist plot 8](openscientist_artifacts/provenance_plot_8.json)
![OpenScientist plot 8](openscientist_artifacts/provenance_plot_8.png)
- [OpenScientist scer mito exp accessions](openscientist_artifacts/provenance_scer_mito_exp_accessions.csv)
- [OpenScientist scer proteome seqs](openscientist_artifacts/provenance_scer_proteome_seqs.csv)
- [OpenScientist table10 regional conservation](openscientist_artifacts/provenance_table10_regional_conservation.csv)
- [OpenScientist table1 targeting signal scorecard](openscientist_artifacts/provenance_table1_targeting_signal_scorecard.csv)
- [OpenScientist table2 cc evidence inventory](openscientist_artifacts/provenance_table2_cc_evidence_inventory.csv)
- [OpenScientist table3 go decision](openscientist_artifacts/provenance_table3_go_decision.csv)
- [OpenScientist table4 mito dataset crosscheck](openscientist_artifacts/provenance_table4_mito_dataset_crosscheck.csv)
- [OpenScientist table5 family cc annotations](openscientist_artifacts/provenance_table5_family_cc_annotations.csv)
- [OpenScientist table6 family summary](openscientist_artifacts/provenance_table6_family_summary.csv)
- [OpenScientist table7 compartment membership](openscientist_artifacts/provenance_table7_compartment_membership.csv)
- [OpenScientist table8 fungal cterm pts1](openscientist_artifacts/provenance_table8_fungal_cterm_pts1.csv)
- [OpenScientist table9 mts calibration](openscientist_artifacts/provenance_table9_mts_calibration.csv)

## Reference Validation

Checked with `linkml-reference-validator` 0.9.1.

| Outcome | Count |
| --- | --- |
| References checked | 27 |
| Resolved | 27 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 27 |
| On topic | 0 |
| Off topic | 0 |

All extracted references resolved successfully.