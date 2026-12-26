---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-07T13:58:52.554413'
end_time: '2026-12-07T14:36:04.685781'
duration_seconds: 2232.13
template_file: templates/gene_hypothesis_deep_research.md
template_variables:
  organism: CHLRE
  gene: MITH1
  gene_symbol: MITH1
  uniprot_accession: A0A2K3DMK6
  taxon_id: NCBITaxon:3055
  taxon_label: Chlamydomonas reinhardtii
  focus_type: free_text
  hypothesis_slug: kgap-mith1-membrane-element
  hypothesis_text: 'What molecular activity MITH1 performs is unknown, and the tractable
    question is whether its sequence carries a membrane-binding element that the published
    work did not look for. Already recorded and not to be re-derived: that MITH1 is
    a 1,304-residue nuclear-encoded pyrenoid protein of Chlamydomonas reinhardtii,
    a distant homologue of SAGA1 and SAGA2 but with no CBM20 starch-binding domain
    and no detectable Rubisco-binding motif, that its sequence is dominated by long
    predicted coiled-coil segments flanked by disordered low-complexity termini, that
    it localises to the pyrenoid thylakoid tubules and is most concentrated on the
    peripheral cylindrical ones, that it sits on the stromal matrix-facing side and
    co-pellets with membranes in a detergent-sensitive way, that it redistributes
    between the whole tubule network at high CO2 and the peripheral tubules at limiting
    CO2, that it binds SAGA1 as its most abundant specific interactor and depends
    on SAGA1 to reach the pyrenoid, and that it is required to extend membranes through
    the matrix after SAGA1 has started them, with mith1 mutants having thylakoids
    that stop at the matrix surface. Single analysis only. The question is what, if
    anything, in this sequence could touch a membrane. Detergent-sensitive co-pelleting
    with no transmembrane segment is the signature of peripheral association, so enumerate
    the candidate mechanisms and test each against the sequence: an amphipathic helix,
    which has a definite signature of periodic hydrophobic and charged faces and can
    be scored along the sequence; a basic patch that would bind anionic lipid headgroups,
    reporting where the most basic windows lie and how basic they are against a background
    for this protein; a hydrophobic insertion loop; or no element at all, in which
    case the association would have to be entirely through SAGA1 or another partner,
    which is a legitimate and important answer. Report positions and scores rather
    than impressions, confirm any residue you name against the local UniProt record,
    and say how confident each assignment is given that long coiled-coil and low-complexity
    regions generate false positives in exactly these scans. Then ask what the geometry
    demands: a protein that extends membrane tubules through a matrix and sits on
    the convex stromal face either shapes the membrane itself, which needs a curvature-active
    element, or acts as a spacer or tether, which does not. State which of those the
    mutant phenotype actually distinguishes, and whether the redistribution between
    tubule populations with CO2 is informative about either. Finally state whether
    a molecular activity can be assigned at all. If the honest answer is that MITH1
    is a coiled-coil scaffold whose only established activity is binding SAGA1, say
    that plainly; a structural-scaffold verdict with no catalytic or lipid-binding
    activity is a real result and is more useful than a speculative mechanism. Do
    not propose a GO molecular-function term that the sequence analysis cannot support,
    and do not treat co-pelleting as evidence of direct lipid binding.'
  term_context: No specific term context supplied.
  reference_context: No specific reference context supplied.
  source_file: genes/CHLRE/MITH1/MITH1-ai-review.yaml
  source_selector: free-text
  source_context_yaml: "hypothesis: 'What molecular activity MITH1 performs is unknown,\
    \ and the tractable question is whether\n  its sequence carries a membrane-binding\
    \ element that the published work did not look for. Already recorded\n  and not\
    \ to be re-derived: that MITH1 is a 1,304-residue nuclear-encoded pyrenoid protein\
    \ of Chlamydomonas\n  reinhardtii, a distant homologue of SAGA1 and SAGA2 but\
    \ with no CBM20 starch-binding domain and no detectable\n  Rubisco-binding motif,\
    \ that its sequence is dominated by long predicted coiled-coil segments flanked\n\
    \  by disordered low-complexity termini, that it localises to the pyrenoid thylakoid\
    \ tubules and is most\n  concentrated on the peripheral cylindrical ones, that\
    \ it sits on the stromal matrix-facing side and\n  co-pellets with membranes in\
    \ a detergent-sensitive way, that it redistributes between the whole tubule\n\
    \  network at high CO2 and the peripheral tubules at limiting CO2, that it binds\
    \ SAGA1 as its most abundant\n  specific interactor and depends on SAGA1 to reach\
    \ the pyrenoid, and that it is required to extend membranes\n  through the matrix\
    \ after SAGA1 has started them, with mith1 mutants having thylakoids that stop\
    \ at the\n  matrix surface. Single analysis only. The question is what, if anything,\
    \ in this sequence could touch\n  a membrane. Detergent-sensitive co-pelleting\
    \ with no transmembrane segment is the signature of peripheral\n  association,\
    \ so enumerate the candidate mechanisms and test each against the sequence: an\
    \ amphipathic\n  helix, which has a definite signature of periodic hydrophobic\
    \ and charged faces and can be scored along\n  the sequence; a basic patch that\
    \ would bind anionic lipid headgroups, reporting where the most basic\n  windows\
    \ lie and how basic they are against a background for this protein; a hydrophobic\
    \ insertion loop;\n  or no element at all, in which case the association would\
    \ have to be entirely through SAGA1 or another\n  partner, which is a legitimate\
    \ and important answer. Report positions and scores rather than impressions,\n\
    \  confirm any residue you name against the local UniProt record, and say how\
    \ confident each assignment\n  is given that long coiled-coil and low-complexity\
    \ regions generate false positives in exactly these\n  scans. Then ask what the\
    \ geometry demands: a protein that extends membrane tubules through a matrix\n\
    \  and sits on the convex stromal face either shapes the membrane itself, which\
    \ needs a curvature-active\n  element, or acts as a spacer or tether, which does\
    \ not. State which of those the mutant phenotype actually\n  distinguishes, and\
    \ whether the redistribution between tubule populations with CO2 is informative\
    \ about\n  either. Finally state whether a molecular activity can be assigned\
    \ at all. If the honest answer is that\n  MITH1 is a coiled-coil scaffold whose\
    \ only established activity is binding SAGA1, say that plainly;\n  a structural-scaffold\
    \ verdict with no catalytic or lipid-binding activity is a real result and is\
    \ more\n  useful than a speculative mechanism. Do not propose a GO molecular-function\
    \ term that the sequence analysis\n  cannot support, and do not treat co-pelleting\
    \ as evidence of direct lipid binding.'\nfocus_type: free_text\ncontext: []\n\
    reference_id: []"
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
provider_job_id: 4f8140f6-ca53-4fb8-bc36-b778ec700acc
provider_job_url: https://www.openscientist.io/job/4f8140f6-ca53-4fb8-bc36-b778ec700acc
run_metadata:
  job_id: 4f8140f6-ca53-4fb8-bc36-b778ec700acc
citation_count: 9
reference_validation:
  total_references: 9
  verified: 9
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 1
  quotes_valid: 0
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:40525547
  relevance_assessed: 9
  on_topic: 2
  needs_review: true
  validator_version: 0.3.1rc1
artifact_count: 36
artifact_sources:
  openscientist_artifacts_zip: 36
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
- filename: provenance_mechanism_scorecard.csv
  path: openscientist_artifacts/provenance_mechanism_scorecard.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist mechanism scorecard
- filename: provenance_mith1_conservation_pvalues.csv
  path: openscientist_artifacts/provenance_mith1_conservation_pvalues.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist mith1 conservation pvalues
- filename: provenance_mith1_helix_scan.csv
  path: openscientist_artifacts/provenance_mith1_helix_scan.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist mith1 helix scan
- filename: provenance_mith1_kd_scan.csv
  path: openscientist_artifacts/provenance_mith1_kd_scan.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist mith1 kd scan
- filename: provenance_mith1_orthologue_conservation.csv
  path: openscientist_artifacts/provenance_mith1_orthologue_conservation.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist mith1 orthologue conservation
- filename: provenance_mith1_positional_null.csv
  path: openscientist_artifacts/provenance_mith1_positional_null.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist mith1 positional null
- filename: provenance_mith1_reference_panel.csv
  path: openscientist_artifacts/provenance_mith1_reference_panel.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist mith1 reference panel
- filename: provenance_mith1_vs_remodellers.csv
  path: openscientist_artifacts/provenance_mith1_vs_remodellers.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist mith1 vs remodellers
- filename: provenance_mith1_windows_full.csv
  path: openscientist_artifacts/provenance_mith1_windows_full.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist mith1 windows full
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
- filename: provenance_presequence_benchmark.csv
  path: openscientist_artifacts/provenance_presequence_benchmark.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist presequence benchmark
- filename: provenance_presequence_benchmark_v2.csv
  path: openscientist_artifacts/provenance_presequence_benchmark_v2.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist presequence benchmark v2
- filename: provenance_presequence_percentiles.csv
  path: openscientist_artifacts/provenance_presequence_percentiles.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist presequence percentiles
- filename: provenance_tm_benchmark_viridiplantae.csv
  path: openscientist_artifacts/provenance_tm_benchmark_viridiplantae.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist tm benchmark viridiplantae
- filename: provenance_tm_soluble_training.csv
  path: openscientist_artifacts/provenance_tm_soluble_training.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist tm soluble training
- filename: provenance_tm_vs_soluble_posterior.csv
  path: openscientist_artifacts/provenance_tm_vs_soluble_posterior.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist tm vs soluble posterior
---

## Question

# AIGR Gene Hypothesis Deep Research

You are evaluating one focused gene curation hypothesis for AI Gene Review.
This is not a general gene overview. Use the seed hypothesis and source context
below to search for evidence that supports, refutes, narrows, or competes with
the proposed curation decision.

## Target Gene

- **Organism code:** CHLRE
- **Taxon:** Chlamydomonas reinhardtii (NCBITaxon:3055)
- **Gene directory:** MITH1
- **Gene symbol:** MITH1
- **UniProt accession:** A0A2K3DMK6

## Focus

- **Focus type:** free_text
- **Hypothesis slug:** kgap-mith1-membrane-element
- **Source file:** genes/CHLRE/MITH1/MITH1-ai-review.yaml
- **Source selector:** free-text

## Seed Hypothesis

What molecular activity MITH1 performs is unknown, and the tractable question is whether its sequence carries a membrane-binding element that the published work did not look for. Already recorded and not to be re-derived: that MITH1 is a 1,304-residue nuclear-encoded pyrenoid protein of Chlamydomonas reinhardtii, a distant homologue of SAGA1 and SAGA2 but with no CBM20 starch-binding domain and no detectable Rubisco-binding motif, that its sequence is dominated by long predicted coiled-coil segments flanked by disordered low-complexity termini, that it localises to the pyrenoid thylakoid tubules and is most concentrated on the peripheral cylindrical ones, that it sits on the stromal matrix-facing side and co-pellets with membranes in a detergent-sensitive way, that it redistributes between the whole tubule network at high CO2 and the peripheral tubules at limiting CO2, that it binds SAGA1 as its most abundant specific interactor and depends on SAGA1 to reach the pyrenoid, and that it is required to extend membranes through the matrix after SAGA1 has started them, with mith1 mutants having thylakoids that stop at the matrix surface. Single analysis only. The question is what, if anything, in this sequence could touch a membrane. Detergent-sensitive co-pelleting with no transmembrane segment is the signature of peripheral association, so enumerate the candidate mechanisms and test each against the sequence: an amphipathic helix, which has a definite signature of periodic hydrophobic and charged faces and can be scored along the sequence; a basic patch that would bind anionic lipid headgroups, reporting where the most basic windows lie and how basic they are against a background for this protein; a hydrophobic insertion loop; or no element at all, in which case the association would have to be entirely through SAGA1 or another partner, which is a legitimate and important answer. Report positions and scores rather than impressions, confirm any residue you name against the local UniProt record, and say how confident each assignment is given that long coiled-coil and low-complexity regions generate false positives in exactly these scans. Then ask what the geometry demands: a protein that extends membrane tubules through a matrix and sits on the convex stromal face either shapes the membrane itself, which needs a curvature-active element, or acts as a spacer or tether, which does not. State which of those the mutant phenotype actually distinguishes, and whether the redistribution between tubule populations with CO2 is informative about either. Finally state whether a molecular activity can be assigned at all. If the honest answer is that MITH1 is a coiled-coil scaffold whose only established activity is binding SAGA1, say that plainly; a structural-scaffold verdict with no catalytic or lipid-binding activity is a real result and is more useful than a speculative mechanism. Do not propose a GO molecular-function term that the sequence analysis cannot support, and do not treat co-pelleting as evidence of direct lipid binding.

## Term and Decision Context

No specific term context supplied.

## Reference Context

No specific reference context supplied.

## Source Context YAML

```yaml
hypothesis: 'What molecular activity MITH1 performs is unknown, and the tractable question is whether
  its sequence carries a membrane-binding element that the published work did not look for. Already recorded
  and not to be re-derived: that MITH1 is a 1,304-residue nuclear-encoded pyrenoid protein of Chlamydomonas
  reinhardtii, a distant homologue of SAGA1 and SAGA2 but with no CBM20 starch-binding domain and no detectable
  Rubisco-binding motif, that its sequence is dominated by long predicted coiled-coil segments flanked
  by disordered low-complexity termini, that it localises to the pyrenoid thylakoid tubules and is most
  concentrated on the peripheral cylindrical ones, that it sits on the stromal matrix-facing side and
  co-pellets with membranes in a detergent-sensitive way, that it redistributes between the whole tubule
  network at high CO2 and the peripheral tubules at limiting CO2, that it binds SAGA1 as its most abundant
  specific interactor and depends on SAGA1 to reach the pyrenoid, and that it is required to extend membranes
  through the matrix after SAGA1 has started them, with mith1 mutants having thylakoids that stop at the
  matrix surface. Single analysis only. The question is what, if anything, in this sequence could touch
  a membrane. Detergent-sensitive co-pelleting with no transmembrane segment is the signature of peripheral
  association, so enumerate the candidate mechanisms and test each against the sequence: an amphipathic
  helix, which has a definite signature of periodic hydrophobic and charged faces and can be scored along
  the sequence; a basic patch that would bind anionic lipid headgroups, reporting where the most basic
  windows lie and how basic they are against a background for this protein; a hydrophobic insertion loop;
  or no element at all, in which case the association would have to be entirely through SAGA1 or another
  partner, which is a legitimate and important answer. Report positions and scores rather than impressions,
  confirm any residue you name against the local UniProt record, and say how confident each assignment
  is given that long coiled-coil and low-complexity regions generate false positives in exactly these
  scans. Then ask what the geometry demands: a protein that extends membrane tubules through a matrix
  and sits on the convex stromal face either shapes the membrane itself, which needs a curvature-active
  element, or acts as a spacer or tether, which does not. State which of those the mutant phenotype actually
  distinguishes, and whether the redistribution between tubule populations with CO2 is informative about
  either. Finally state whether a molecular activity can be assigned at all. If the honest answer is that
  MITH1 is a coiled-coil scaffold whose only established activity is binding SAGA1, say that plainly;
  a structural-scaffold verdict with no catalytic or lipid-binding activity is a real result and is more
  useful than a speculative mechanism. Do not propose a GO molecular-function term that the sequence analysis
  cannot support, and do not treat co-pelleting as evidence of direct lipid binding.'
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

# MITH1 (A0A2K3DMK6, *Chlamydomonas reinhardtii*): does the sequence carry a membrane-binding element?

Hypothesis slug: `kgap-mith1-membrane-element` | Gene directory: `genes/CHLRE/MITH1/` | Source file: `MITH1-ai-review.yaml` | Focus type: free_text

## Summary

MITH1 carries exactly one candidate membrane element, and it is not the kind the hypothesis expected. The amphipathic-helix mechanism is refuted with a calibrated control. The basic-patch mechanism is weakly supported and most parsimoniously read as a disordered polyampholyte. The surviving candidate is residues **176-200, GFNFGAVGATVLGGIGAFLGLQQFG**, a conserved glycine-zipper segment that a classifier trained on 1,069 real annotated thylakoid transmembrane helices against 406 real annotated soluble helices (5-fold cross-validated ROC AUC 0.994) assigns to the transmembrane class with P = 1.000, above the median of the real TM helices themselves (0.992). It is the only segment in 1,304 residues that does so. Every internal control scores 0.000: MITH1's own coiled coil at 420-444, its basic patch at 71-95, SAGA1's coiled coil at 1224-1248, and both reference peripheral membrane-binding helices (*Arabidopsis* VIPP1 helix 0, *E. coli* PspA helix 0).

Despite that, **no GO molecular-function term beyond protein binding to SAGA1 is supportable**, because segment class is not an activity. MITH1 is a 1,304-residue protein with 795 residues (61%) of annotated coiled coil, no Pfam, PROSITE, CDD or CAZy entry, and no nucleotide-, metal- or lipid-binding motif in any domain database. The structural-scaffold verdict asked for in the hypothesis is the correct one. Detergent-sensitive co-pelleting is nowhere treated here as evidence of direct lipid binding.

Two premises of the review need correcting. First, detergent-sensitive co-pelleting does not establish peripheral association, because detergent solubilises integral membrane proteins as well. The discriminating extractions (alkaline carbonate at pH 11, high salt, urea) were not reported. Second, the conventional Kyte-Doolittle 1.6 threshold that declared MITH1 transmembrane-free has roughly 50% sensitivity in this compartment: 49% of 777 curator-annotated thylakoid TM helices fall below it. The inference "no predicted TM segment, therefore peripheral" does not hold.

On geometry, the architecture supports a spacer or tether reading, with 176-200 as a possible membrane anchor. The *mith1* mutant phenotype does not distinguish curvature generation from spacing or tethering, and the CO2-dependent redistribution between tubule populations is uninformative about either. Verdict: **partially supported**.

---

## Executive judgment

**Verdict: partially supported.**

The hypothesis asked four questions and this analysis answers all four, with one positive, two negatives and one question left open at the mechanistic level.

| Candidate mechanism | Best site | Metric | Calibration | Verdict | Confidence |
|---|---|---|---|---|---|
| <i class="fa-solid fa-circle-xmark"></i> (a) Amphipathic helix | 178-195 NFGAVGATVLGGIGAFLG | ⟨H⟩ 0.66, ⟨μH⟩ 0.39, composite 0.99 | VIPP1 helix 0 1.48, PspA helix 0 1.37, GCN4 coiled coil ⟨μH⟩ 0.426 at ⟨H⟩ 0.06 | **Refuted** | High |
| <i class="fa-solid fa-scale-balanced"></i> (b) Basic patch for anionic lipid | 71-88 KSKEARAAARRERRAKKR | 10/18 K+R, z = +8, shuffle p = 0.012 | Net only +5 over 69-95; inside Disordered 60-180 and compositional bias 68-80; 0/7 positional conservation | **Weakly supported, likely artifact** | Low |
| <i class="fa-solid fa-circle-check"></i> (c) Hydrophobic insertion element | 176-200 GFNFGAVGATVLGGIGAFLGLQQFG | ⟨H⟩ 0.78, net charge 0, KD19 1.51, 76% helical, P(TM class) = 1.000 | Classifier CV ROC AUC 0.994; real TM median 0.992, soluble median 0.001 | **Supported as a membrane-class element; function unresolved** | Moderate to high for class, low for function |
| <i class="fa-solid fa-circle-xmark"></i> (d) No element at all | n/a | n/a | n/a | **Not supported** | Moderate |

The amphipathic-helix mechanism is refuted because MITH1's apparent amphipathicity is a coiled-coil false positive. Its highest-moment window anywhere in the protein, 211-228 at ⟨μH⟩ = 0.493, has mean hydrophobicity of only -0.07 and sits inside the UniProt-annotated coiled coil 208-313. The GCN4 leucine zipper negative control scores ⟨μH⟩ = 0.426 at ⟨H⟩ = 0.06, statistically and compositionally identical. A lipid-binding amphipathic helix needs both axes, and MITH1 has only one. The same pipeline recovers helix 0 in VIPP1 (74-91, correctly past the transit peptide) and PspA (3-20), so this is a controlled true negative.

The basic-patch mechanism is nominally significant (p = 0.012 against a 2,000-shuffle composition-matched null) and fails on three independent grounds: the segment is a polyampholyte whose net charge drops to +5 over 69-95, it falls exactly on UniProt's own annotated compositional bias "Basic and acidic residues, 68-80", and 0 of 7 Volvocales orthologues place their best match near any structural landmark.

The element at 176-200 survives every background-calibrated test applied to it. What it *does* is undetermined. The classifier identifies segment class, and its negative set is drawn from solved structures that under-represent deeply buried apolar interfaces, so a bilayer-spanning anchor, a monotopic or re-entrant hairpin, and a hydrophobic SAGA1-binding interface all remain open. A glycine zipper inside a bilayer mediates transmembrane dimerisation, so the membrane reading and the interface reading are compatible rather than exclusive.

<i class="fa-solid fa-triangle-exclamation"></i> The most important caveat: every positive statement here about MITH1's sequence comes from computation on a single sequence with background calibration, not from experiment. No lipid-binding, insertion, extraction or curvature assay has been run on MITH1 by anyone.

---

## Key findings

### <i class="fa-solid fa-circle-xmark"></i> Finding 1: MITH1 has no amphipathic lipid-binding helix, and the moment signal it does have is a coiled coil

All 1,287 overlapping 18-residue windows of UniProt A0A2K3DMK6 (1,304 aa, crc64 39C185F8661AB8AA) were scanned with the Fauchere-Pliska octanol-water scale on a 100° α-helical wheel, the HeliQuest convention. The maximum mean hydrophobic moment in the whole protein is ⟨μH⟩ = 0.493 at residues 211-228 (LAQAVERLGEKLEDKEKE), with ⟨H⟩ = -0.07 and net charge -2. The next seven highest-moment windows (210-227, 285-308, 207-225) all lie inside UniProt-annotated coiled coils (208-313, 396-633, 683-710, 739-990), and all have ⟨H⟩ between -0.07 and +0.16.

The discrimination is two-dimensional. UniProt-fetched positive controls separate from MITH1 on mean hydrophobicity, not on moment: α-synuclein 1-18 (P37840) ⟨H⟩ 0.34 / ⟨μH⟩ 0.41; influenza M2 45-62 (P06821) ⟨H⟩ 0.45 / ⟨μH⟩ 0.40; the designed class-A helix 18A ⟨H⟩ 0.31 / ⟨μH⟩ 0.56. The GCN4 leucine zipper negative control (P03069, 249-266) scores ⟨μH⟩ 0.426 at ⟨H⟩ 0.06. MITH1 sits in the GCN4 zone.

A heptad coiled coil presents a hydrophobic seam that produces a helical-wheel moment without a lipid-competent hydrophobic face. This is the exact false positive the hypothesis warned about, and it is what MITH1 generates.

<i class="fa-solid fa-triangle-exclamation"></i> The single-number Gautier discriminant D = 0.944⟨μH⟩ + 0.33z is misleading for this protein. It exceeds the 0.68 lipid-binding cutoff in 276 of 1,287 windows (21.4%), driven entirely by the charge term: the 12 highest-D windows have ⟨μH⟩ of only 0.08-0.33, far below any reference helix, and 11 of 12 have negative or near-zero ⟨H⟩. The observed maximum D (2.81) is not significant against a composition-matched shuffled null (1,000 shuffles, max-statistic empirical p = 0.052). Any future automated amphipathicity call on MITH1, SAGA1 or their orthologues should be rejected unless it reports ⟨H⟩ and ⟨μH⟩ separately.

{{figure:plot_1.png|caption=Conservation of the two candidate membrane elements across nine Volvocales orthologues, by ungapped motif scan and by property-based scan. The hydrophobic element at 176-200 holds its position and its hydrophobic character across the clade; the basic patch at 71-88 does not.}}

### <i class="fa-solid fa-circle-check"></i> Finding 2: A conserved Gly/Ala-rich hydrophobic element at 176-200 is the only plausible membrane-contacting feature

Residues 176-200 are GFNFGAVGATVLGGIGAFLGLQQFG, verified residue by residue against the UniProt record (G176, F177, N178, F179, G180, A184, G188, A192, L196, Q197, Q198, F199, G200). The 18-mer 179-196 has ⟨H⟩ = 0.78, higher than any reference amphipathic helix tested (18A 0.31, α-synuclein 0.34, influenza M2 0.45), with ⟨μH⟩ = 0.368 and net charge exactly 0: there is no K, R, D or E in the 25-mer. It is the global Kyte-Doolittle maximum of the protein (⟨KD19⟩ = 1.51 at 178-196). Zero windows in the entire protein exceed 1.6.

Composition is 36% Gly and 8% Ala, with small-residue spacing G176-G180-A184-G188-A192, five GxxxG/GxxxA motifs in the canonical glycine-zipper register, plus four aromatics (F177, F179, F193, F199) and six branched aliphatics (V182, V186, L187, I190, L194, L196).

Conservation across the eight-member UniRef50_A0A9W6BN39 Volvocales cluster:

| Species | Sequence at the aligned position |
|---|---|
| *C. reinhardtii* (MITH1) | GFNFGAVGATVLGGIGAFLGLQQFG |
| *C. schloesseri* | GFNFGAVGATVLGGIGAFLGLQQFG |
| *C. incerta* | GFNFGAVGATVLGGIGAFLGLQQFG |
| *E. debaryana* | GFNIQAVGATVLGGIGAFLGLQQFQ |
| *Gonium pectorale* | GFNLGAMGATVLGGLGALLGIQQLK |
| *Volvox carteri* | GFNLGSVGASVLGGLGALFGIQQLQ |
| *Volvox africanus* | GFNLTAVGVSVLGGLGAIFGIQQFQ |
| *Pleodorina starrii* | GFNLTAVGASVLGGLGSILGFQQFQ |

12 of 25 columns are invariant and 24 of 25 conserve hydrophobic class.

<i class="fa-solid fa-magnifying-glass"></i> **A methodological correction made during this work.** Naive percent-identity conservation is uninformative in this protein. 200 random 25-mers from MITH1 reach 61-67% mean best-ungapped identity against the same orthologues because of extreme composition bias (19.6% Ala, 10.5% Glu, 10.4% Leu, 10.4% Ser, 8.9% Gln), with a 95th percentile of 92-96%. The element's 64-88% identity is therefore not itself significant, and the initial reading of those identity numbers as evidence was wrong. The identity argument was discarded and replaced with a positional-coincidence test: the best ungapped match to MITH1 176-200 lies within 8 residues of that orthologue's own global KD19 maximum in 4 of 7 orthologues, against a null of 150 random MITH1 25-mers scanned identically (null mean 0.13 hits, 95th percentile 1, empirical **p = 0.0067**). The basic patch scores 0 of 7 by the same test.

{{figure:plot_2.png|caption=Background-calibrated conservation. Random 25-mers from MITH1 reach 61-67 percent mean best-ungapped identity against the same Volvocales orthologues, so percent identity is saturated by composition bias and cannot distinguish a conserved element from background. The positional-coincidence test replaces it.}}

{{figure:plot_3.png|caption=Residue numbering verified against the UniProt record, helical wheel of MITH1 179-196, and the Volvocales alignment of the conserved hydrophobic element. The wheel shows hydrophobic residues on every face, which is the signature of a membrane-embedded or buried helix and not of an amphipathic one.}}

### <i class="fa-solid fa-triangle-exclamation"></i> Finding 3: The "no transmembrane segment" claim rests on a threshold that excludes half of real thylakoid TM helices

A benchmark was built from UniProt by the query `(ft_transmem:*) AND (reviewed:true) AND (taxonomy_id:33090) AND (cc_scl_term:SL-0209)`: 777 curator-annotated transmembrane helices from 198 reviewed Viridiplantae thylakoid-membrane proteins. Their Kyte-Doolittle window-19 maxima have median 1.62, mean 1.61, interquartile range 1.33 to 1.92, and minimum -0.84. **49% of genuinely annotated TM helices score below the conventional 1.6 cutoff**, so the cutoff has roughly 50% sensitivity in this compartment.

MITH1 179-196 scores KD19 = 1.51, the 40th percentile of real TM helices. Its ⟨H⟩ = 0.78 is the 21st percentile (benchmark mean 0.90, range 0.24 to 1.36). It contains zero charged residues, as do 43% of the benchmark helices. Its glycine content, 33.3% over the 18-mer, is near the 100th percentile against a benchmark mean of 9.7%, although the benchmark maximum is 52.4%, so it is extreme and not outside the observed range.

An internal control makes the point that high ⟨H⟩ alone is cheap in these alanine-rich algal proteins. SAGA1 (A0A2K3D7T6) reaches almost the same maximum mean hydrophobicity, ⟨H⟩ = 0.76, but its most hydrophobic 25-mer is GRQAAAGAAAAAAAAAAAGAGAARP, 17 of 25 Ala with no aromatics and no branched aliphatics, a low-complexity poly-Ala tract. MITH1 176-200 is distinguished by its aromatic and branched-aliphatic content.

{{figure:plot_4.png|caption=MITH1 179-196 placed in the distribution of 777 real UniProt-annotated transmembrane helices from Viridiplantae thylakoid proteins, with the MITH1 and SAGA1 domain architectures below. Half of real TM helices fall below the 1.6 Kyte-Doolittle threshold, so the threshold cannot exclude membrane insertion.}}

### <i class="fa-solid fa-circle-check"></i> Finding 4: The element sits in the positional slot of SAGA1's CBM20 domain and is absent from SAGA1

SAGA1 was located as UniProt A0A2K3D7T6 (CHLRE_11g467712v5, Cre11.g467712), 1,626 aa, confirming the published gene identity. Its UniProt record carries Domain CBM20 at 178-308, Disordered at 91-180, 329-358, 1257-1288, 1380-1405 and 1512-1626, and Coiled coil at 431-486, 519-599 and 687-789, with Pfam, PROSITE, SMART and InterPro cross-references that MITH1 entirely lacks.

The two proteins share an architectural frame: N-terminal disorder terminating at residue 180 in both, then a discrete module, then coiled coils. In SAGA1 that module is CBM20 at 178-308. In MITH1 the equivalent position 176-200 holds the Gly-rich hydrophobic element, immediately before the first MITH1 coiled coil at 208.

The element is paralogue-specific. The best ungapped match to GFNFGAVGATVLGGIGAFLGLQQFG anywhere in SAGA1 is ESPRGGAGAAAAGPEAARLRAELEG at position 1393, only 28% identical and not hydrophobic. SAGA1 has no window above the TM threshold either (global KD19 maximum 1.45 at residue 392). Eight CBM20-containing *C. reinhardtii* proteins (Pfam PF00686) were scanned the same way and none contains a comparable element, with best matches at 20-36% identity landing mostly on poly-Gly or unrelated tracts.

<i class="fa-solid fa-triangle-exclamation"></i> Caveat on family assignment: PANTHER PTHR43941, the only family shared by MITH1 and SAGA1-like proteins, returns over 60 *C. reinhardtii* members of lengths 196 to 4,661 aa, so it is a generic long-coiled-coil family and membership is not by itself evidence of specific homology. Subfamily queries (PTHR43941 SF1, SF2, SF3) all returned n = 0, so subfamily-level resolution was unavailable.

Confidence that SAGA1 lacks the element is high. Confidence in the positional-slot interpretation is moderate: either MITH1 lost the CBM20 module SAGA1 retains and holds a hydrophobic element in its place, or the coincidence is incidental and the element is simply what sits between the disordered N-terminus and the first coiled coil.

### <i class="fa-solid fa-circle-check"></i> Finding 5: A pipeline that finds helix 0 in VIPP1 and PspA finds nothing like it in MITH1

The identical 18-residue window scan was run on the two best-characterised coiled-coil membrane-remodelling proteins of this compartment. In both, the single best-scoring window by the joint criterion min(⟨H⟩/0.30, ⟨μH⟩/0.40) is their established N-terminal amphipathic helix 0.

| Protein | Best window | Sequence | ⟨H⟩ | ⟨μH⟩ | Composite score |
|---|---|---|---|---|---|
| *E. coli* PspA (P0AFM6) | 3-20 | IFSRFADIVNANINALLE | 0.57 | 0.55 | 1.37 |
| *A. thaliana* VIPP1 (O80796) | 74-91 | LFERFSRVVKSYANALIS | 0.47 | 0.59 | 1.48 |
| SAGA1 (A0A2K3D7T6) | 1224-1241 | IAELQEAVVKYRETISDL | 0.35 | 0.51 | 1.17 |
| **MITH1 (A0A2K3DMK6)** | **178-195** | **NFGAVGATVLGGIGAFLG** | **0.66** | **0.39** | **0.99** |

VIPP1's hit at 74-91 rather than 1-18 is the correct answer, because VIPP1 carries a chloroplast transit peptide and 74-91 is the N-terminus of the mature protein, the positional homologue of PspA 3-20. The method therefore handles a protein with a transit peptide, the same situation as MITH1. No MITH1 window approaches the ⟨μH⟩ of 0.55-0.59 shown by both reference helix-0 elements, and MITH1's best window scores on bulk hydrophobicity.

An independent structural check used ESMFold on MITH1 150-260. AlphaFold DB has no entry for this accession: the API returned zero entries and the direct file URLs for model versions v2, v3 and v4 all returned HTTP 404. This is reported as a failed lookup, not inferred. The ESMFold model gives:

| Segment | Mean Cα d(i, i+4) | Helical fraction | Mean pLDDT |
|---|---|---|---|
| 150-175 Gly/Ser linker | 11.94 Å | 0% | 46 |
| **176-200 candidate element** | **6.68 Å** | **76%** | **44** |
| 201-207 junction | 7.51 Å | 57% | - |
| 208-255 coiled coil | 6.15 Å | 100% | 81 |

The element is a discrete helix of about 25 residues, set off from the extended Gly/Ser linker that precedes it, which is the right length and character for a single membrane-spanning or deeply interfacial helix. <i class="fa-solid fa-triangle-exclamation"></i> pLDDT 44 is expected for a hydrophobic helix modelled without a bilayer or a tertiary partner and should not be read as evidence against the helix, but it is low and the result is weighted accordingly.

{{figure:plot_5.png|caption=Left, the amphipathic-helix pipeline validated on VIPP1 and PspA recovers their known helix 0 and finds no equivalent anywhere in MITH1. Right, the ESMFold helicity profile of MITH1 150-260 shows 176-200 as a discrete helix between an extended Gly/Ser linker and the first coiled coil.}}

### <i class="fa-solid fa-circle-check"></i> Finding 6: MITH1 176-200 is compositionally indistinguishable from a real transmembrane helix

This is the result that changed the standing of the element. A logistic classifier was trained on eight compositional features (mean Fauchere-Pliska hydrophobicity, hydrophobic moment, Kyte-Doolittle mean, and the Gly, Pro, aromatic, charged and polar fractions), using 1,069 UniProt-annotated transmembrane helices of length 18-26 from 482 reviewed Viridiplantae thylakoid-membrane proteins as positives, and 406 PDB-derived annotated helices of the same length from 229 reviewed Viridiplantae non-membrane proteins as negatives. Five-fold cross-validated **ROC AUC = 0.994 ± 0.003**. The largest standardised coefficients are Kyte-Doolittle mean (+2.39), Gly fraction (+1.73) and hydrophobic moment (-1.30).

| Segment | Sequence | P(transmembrane class) |
|---|---|---|
| **MITH1 176-200 candidate element** | GFNFGAVGATVLGGIGAFLGLQQFG | **1.000** |
| MITH1 46-64 presequence h-region | LLGGTAAILASFTSPASAA | 0.751 |
| MITH1 420-444 coiled coil | LQMQQQSSRLEMESMREELDSARSI | 0.000 |
| MITH1 71-95 basic patch | KSKEARAAARRERRAKKRQGLETSA | 0.000 |
| AtVIPP1 74-96 helix 0 (peripheral) | LFERFSRVVKSYANALISSFEDP | 0.000 |
| EcPspA 3-25 helix 0 (peripheral) | IFSRFADIVNANINALLEKAEDP | 0.000 |
| SAGA1 1224-1248 coiled coil | IAELQEAVVKYRETISDLNADLAEL | 0.000 |

MITH1 176-200 scores above the median of the 1,069 real TM helices (0.992) and above all 406 soluble helices (median 0.001). The earlier single-feature framing (KD19 = 1.51, the 40th percentile) understated the element, because one hydrophobicity threshold is a weak discriminator while the multivariate composition separates the classes almost perfectly.

<i class="fa-solid fa-triangle-exclamation"></i> Three limits on this result. The classifier assigns segment class, not function. Its negative set is drawn from solved structures and under-represents deeply buried apolar interfaces, so insertion is not separated from burial. The positive-inside rule is uninformative here: the N-flank 161-175 (SSSNTSSGNGSGGGG) has net charge 0 and the C-flank 201-215 (KTSDSSKAAALAQAV) net +1, so there is no charge asymmetry to read a topology from.

{{figure:plot_8.png|caption=Left, MITH1 176-200 placed in the P(transmembrane class) distributions of 1,069 real annotated TM helices and 406 real annotated soluble helices, from a classifier with 5-fold cross-validated ROC AUC 0.994. Right, MITH1 176-200 against its own internal controls and against the two reference peripheral helix-0 elements, all of which score zero.}}

### <i class="fa-solid fa-triangle-exclamation"></i> Finding 7: An unresolved conflict in the N-terminal targeting architecture

Residues 1-89 contain a KD19 hydrophobicity maximum of 1.23 at residues 46-64 (LLGGTAAILASFTSPASA), the 93.4th percentile of 287 UniProt-reviewed Viridiplantae proteins carrying an annotated chloroplast transit peptide (median 0.705, 90th percentile 1.128; only 6.6% of that set exceed 1.23). The h-region is preceded by a Ser/Arg-rich stroma-targeting segment (MLRSAKPLISKQRCVPKSSRAIKLRCLATLDNNESRSPTPSRR, 1-43) and followed immediately by two overlapping AxA-type motifs, A61-S62-A63 and A63-A64-A65, with the mature sequence continuing A64-E65-T66. That is the canonical architecture of a bipartite presequence whose second domain is a lumenal transfer domain cleaved by thylakoidal processing peptidase, which would deliver the mature protein to the thylakoid lumen.

The feature is present across the clade: in *Volvox carteri* the orthologue's global KD19 maximum is at residue 13, and in *Gonium pectorale* and *Pleodorina starrii* at residues 50 and 52, all in the same N-terminal presequence region.

<i class="fa-solid fa-triangle-exclamation"></i> The direct comparator could not be assembled at usable size. Only 6 reviewed Viridiplantae entries carry both a thylakoid lumen subcellular location (SL-0212) and an annotated chloroplast transit peptide, so the lumen-versus-non-lumen discrimination is formally unresolved. MITH1 sits at the 83.3rd percentile of those 6. TargetP and SignalP were not reachable programmatically from this environment, so no published predictor call supports or contradicts this. The alternative reading, that 46-64 is an uncleaved hydrophobic anchor rather than a cleaved transfer domain, is not excluded by the sequence, and the classifier in Finding 6 scores it P = 0.751 for the transmembrane class.

Either way, 176-200 is retained in the mature chain, so the candidate element survives both readings.

{{figure:plot_6.png|caption=MITH1's hydrophobic h-region at 46-64 placed against the presequence hydrophobicity distribution of 287 UniProt-reviewed plastid transit peptides, with the KD19 profile of residues 1-89 showing the h-region and the AxA-type processing motifs at 61-65.}}

### <i class="fa-solid fa-database"></i> Finding 8: No catalytic domain anywhere, zero existing GO annotations, no architectural match to any chloroplast curvature generator

InterPro (API query on A0A2K3DMK6) returns exactly three hits, all coiled-coil structural superfamilies with no catalytic or ligand-binding assignment: CATH-Gene3D G3DSA:1.10.287.1490 at 251-398, 708-875 and 930-1100; SUPERFAMILY SSF57997 "Tropomyosin" at 556-843 and 999-1172; PANTHER PTHR43941 "MAR-binding filament-like" at 751-1060. UniProt cross-references list SMR, STRING, PaxDb, KEGG and OrthoDB 543797at2759, with no Pfam, PROSITE, CDD or CAZy entry. No CBM20, and no nucleotide-, metal- or lipid-binding motif.

QuickGO annotation search for geneProductId A0A2K3DMK6 returns **numberOfHits = 0**. The same query for SAGA1 (A0A2K3D7T6) returns 2. There is no existing MITH1 GO term to retain, remove or generalise, and no electronic annotation carried over from the PANTHER family assignment. This is a de novo curation decision.

Architecture comparison against the chloroplast proteins with demonstrated membrane activity:

| Protein | Length | Architecture | Demonstrated activity | Resemblance to MITH1 |
|---|---|---|---|---|
| CURT1A (O04616) | 164 aa | Two TM helices, oligomerises | Tubulates liposomes in vitro | None |
| VIPP1 (O80796) | 330 aa | Coiled coil plus N-terminal amphipathic helix 0 | Membrane remodelling, PspA/ESCRT-III superfamily | Coiled coil only; MITH1 lacks helix 0 |
| PspA (P0AFM6) | 222 aa | Coiled coil plus helix 0 | Membrane remodelling | Coiled coil only; MITH1 lacks helix 0 |
| FZL | dynamin-like | GTPase | Thylakoid remodelling | None; no nucleotide motif in MITH1 |
| **MITH1** | **1,304 aa** | **795 residues (61%) coiled coil, one hydrophobic helix at 176-200** | **None demonstrated** | - |

MITH1 does not resemble any protein class with demonstrated curvature-generating activity in chloroplasts. Absence of a recognised curvature module is not proof of absence of activity, and no positive sequence support for curvature generation exists.

{{figure:plot_7.png|caption=The evidence matrix, GO decision table and mechanism scorecard emitted as computed CSV provenance, built from the numbers produced by the preceding scans. The four candidate mechanisms are scored each against its own background rather than against a shared arbitrary threshold.}}

---

## Evidence matrix

| # | Citation | Evidence type | Stance | Claim tested | Key finding | Context | Confidence and limitations |
|---|---|---|---|---|---|---|---|
| 1 | [PMID: 39211136](https://pubmed.ncbi.nlm.nih.gov/39211136/) | Mutant phenotype, localization | Supports (context) | MITH1 is a pyrenoid tubule protein required for tubule extension | "MITH1 localizes to the tubules and is necessary for their extension through the pyrenoid." SAGA1 initiates, MITH1 extends | *C. reinhardtii*, fluorescence, EM, mutant | High for the phenotype. The phenotype is loss of extension, which does not identify a molecular activity |
| 2 | This work, UniProt A0A2K3DMK6, 1,287-window scan | Computational | <i class="fa-solid fa-circle-xmark"></i> Refutes | MITH1 carries a lipid-binding amphipathic helix | Best composite 0.99 against 1.48 (VIPP1 helix 0) and 1.37 (PspA helix 0); max ⟨μH⟩ 0.493 at ⟨H⟩ -0.07, inside coiled coil 208-313; GCN4 control identical | 18-mer windows, 100° wheel, Fauchere-Pliska | High. Pipeline validated on two positive controls. Cannot exclude a helix that folds only on binding |
| 3 | This work, discriminant audit | Computational | Qualifies | D > 0.68 identifies lipid-binding helices here | 276/1,287 windows (21.4%) pass, driven by the charge term alone; max D 2.81 not significant against a shuffled null (p = 0.052) | Same scan, 1,000 shuffles | High. The single-number discriminant is unreliable in coiled-coil-rich, charge-rich proteins |
| 4 | This work, 2,000-shuffle null plus UniProt features | Computational | <i class="fa-solid fa-scale-balanced"></i> Weakly supports then qualifies | A basic patch binds anionic lipid headgroups | 71-88 z = +8, 10/18 K+R, p = 0.012; but net +5 over 69-95, inside Disordered 60-180 and bias 68-80, 0/7 positional conservation | Max-statistic empirical null | Low. Disordered polyampholytes generate this signature without lipid binding. The shuffle does not model low-complexity blockiness, so p = 0.012 overstates the case |
| 5 | This work, 8 Volvocales orthologues | Structural/evolutionary | <i class="fa-solid fa-circle-check"></i> Supports | 176-200 is a conserved element rather than composition noise | Positional-coincidence 4/7 against null mean 0.13, p = 0.0067; 12/25 invariant, 24/25 invariant by hydrophobic class | UniRef50_A0A9W6BN39 | Moderate. Percent-identity nulls are saturated (random 25-mers reach 61-67%), so a positional test replaced them. Eight orthologues from one algal order |
| 6 | This work, 777 annotated thylakoid TM helices | Computational benchmark | Qualifies | Absence of a KD19 > 1.6 peak means MITH1 is peripheral | 49% of real annotated thylakoid TM helices fall below 1.6; MITH1's 1.51 is the 40th percentile | UniProt reviewed Viridiplantae, `ft_transmem` | High for the benchmark. It removes an argument against insertion; it does not prove insertion |
| 7 | This work, ESMFold on 150-260 | Computational structure | Supports | 176-200 forms a helix | 76% helical (mean Cα d(i,i+4) 6.68 Å) between a 0% helical Gly/Ser linker and a 100% helical coiled coil | pLDDT 44 for the element, 81 for the coiled coil | Low to moderate. AlphaFold DB returns no entry (404 on v2, v3, v4); isolated fragment, low confidence |
| 8 | This work, 287 plastid transit peptides | Computational benchmark | <i class="fa-solid fa-triangle-exclamation"></i> Conflicts | MITH1 has a simple stromal transit peptide | h-region 46-64 at the 93.4th percentile of transit-peptide hydrophobicity, followed by AxA at 61-65 | UniProt reviewed Viridiplantae | Low. Only 6 reviewed lumenal comparators exist; TargetP and SignalP not reachable |
| 9 | This work, 1,069 TM vs 406 soluble helices | Computational classifier | <i class="fa-solid fa-circle-check"></i> Supports | 176-200 is a membrane-embedded segment rather than a soluble helix | P(TM class) = 1.000, above the median of real TM helices (0.992); MITH1 coiled coil, basic patch, SAGA1 coiled coil, VIPP1 helix 0 and PspA helix 0 all 0.000 | UniProt reviewed Viridiplantae, 8 features, CV ROC AUC 0.994 ± 0.003 | Moderate to high for class assignment. Negative set is PDB-derived and under-represents buried apolar interfaces, so insertion is not separated from burial. Positive-inside rule uninformative (flanks 0 and +1) |
| 10 | QuickGO API | Database | Context | MITH1 already has GO annotation | 0 annotations for A0A2K3DMK6; 2 for SAGA1 (A0A2K3D7T6) | QuickGO annotation search at time of query | High. De novo annotation decision, not a revision |
| 11 | [PMID: 23839788](https://pubmed.ncbi.nlm.nih.gov/23839788/) | Direct assay, literature comparator | Qualifies | MITH1 resembles a known thylakoid curvature protein | "In vitro, Arabidopsis CURT1A proteins oligomerize and induce tubulation of liposomes, implying that CURT1 proteins suffice to induce membrane curvature." CURT1A is 164 aa with two TM helices | *A. thaliana*, in vitro liposome assay | High for the comparison. Sets the experimental standard MITH1 has not been tested against |
| 12 | [PMID: 34654749](https://pubmed.ncbi.nlm.nih.gov/34654749/) | Review-level | Qualifies | Other chloroplast proteins have demonstrated bending capacity | "Among chloroplast thylakoid membrane-localized proteins, to date, only Curvature thylakoid 1 (CURT1) proteins were shown to exhibit intrinsic membrane-bending capacity." | *A. thaliana* | High. Sets the bar for a curvature-active assignment |
| 13 | [PMID: 25216398](https://pubmed.ncbi.nlm.nih.gov/25216398/) | Direct assay, literature comparator | Competing interpretation | The Gly-zipper at 176-200 identifies a bilayer anchor | "Interactions between α-helices within the hydrophobic environment of lipid bilayers are integral to the folding and function of transmembrane proteins" | ADCK3 TM domain, computational prediction plus experimental validation | High for the principle. A Gly-zipper inside a bilayer mediates dimerisation, so membrane and interface readings are compatible |

### Resources that could not be accessed

Stated plainly, with no inferred substitute:

- **AlphaFold DB** has no model for A0A2K3DMK6. The API returned zero entries and the direct file URLs for v2, v3 and v4 all returned HTTP 404. ESMFold was used instead on a 111-residue fragment, and its confidence is reported as-is.
- **TargetP and SignalP** have no programmatic endpoint reachable from this environment, so Finding 7 rests on a hand-built UniProt benchmark rather than a published predictor call.
- **PANTHER subfamily queries** (PTHR43941 SF1, SF2, SF3) all returned n = 0, so subfamily-level resolution of the SAGA1/MITH1 family was unavailable.
- One QuickGO parse for SAGA1 raised a type error on a null field after the headline count was captured. The count (2) is reported; the per-term breakdown is not.
- Two PubMed queries returned zero results: "SAGA1 pyrenoid starch Chlamydomonas Rubisco membrane tubule" and "amphipathic helix hydrophobic moment lipid binding prediction HeliQuest".

---

## Mechanistic model and interpretation

The immediate molecular question is what, in this sequence, could touch a membrane. The answer is one segment, and its identity is unresolved between two readings that the sequence cannot separate.

```dot
digraph mith1 {
  rankdir=LR;
  "MITH1 sequence\n1304 aa" -> "Coiled coil\n795 aa, 61%";
  "MITH1 sequence\n1304 aa" -> "Disordered termini\n60-180 and C-term";
  "MITH1 sequence\n1304 aa" -> "Element 176-200\nGly zipper, P(TM)=1.000";
  "Coiled coil\n795 aa, 61%" -> "Rod / spacer\narchitecture";
  "Disordered termini\n60-180 and C-term" -> "Basic patch 71-88\npolyampholyte" [style=dashed];
  "Basic patch 71-88\npolyampholyte" -> "Anionic lipid binding" [style=dashed, label="refuted by\nconservation"];
  "Element 176-200\nGly zipper, P(TM)=1.000" -> "Membrane anchor\nor re-entrant hairpin" [style=dashed];
  "Element 176-200\nGly zipper, P(TM)=1.000" -> "Hydrophobic\nSAGA1 interface" [style=dashed];
  "Membrane anchor\nor re-entrant hairpin" -> "Tubule membrane\nengagement";
  "Hydrophobic\nSAGA1 interface" -> "SAGA1 binding\n(established)";
  "Rod / spacer\narchitecture" -> "Tubule membrane\nengagement";
  "SAGA1 binding\n(established)" -> "Pyrenoid targeting\n(SAGA1-dependent)";
  "Tubule membrane\nengagement" -> "Tubule extension\nthrough matrix";
  "Pyrenoid targeting\n(SAGA1-dependent)" -> "Tubule extension\nthrough matrix";
}
```

### What the mutant phenotype actually distinguishes

<i class="fa-solid fa-circle-question"></i> **Nothing, between the two geometric models.** The hypothesis posed the choice correctly: a protein that extends tubules through a matrix and sits on the convex stromal face either shapes the membrane, which needs a curvature-active element, or holds membranes apart and anchors them to the matrix, which does not. A tubule that stops at the matrix surface in *mith1* is what you get if the membrane cannot be bent far enough to penetrate, and it is equally what you get if nothing anchors or spaces the advancing membrane against the matrix so that extension stalls. The phenotype is loss of extension, which both models predict. It does not discriminate.

### Whether the CO2 redistribution is informative

<i class="fa-solid fa-circle-xmark"></i> **No.** MITH1 moves between the whole tubule network at high CO2 and the peripheral tubules at limiting CO2. Relocation of a protein between two membrane populations reports a change in where it is retained, which depends on its binding partners and on the tubule geometry it encounters. A curvature generator and a tether would both redistribute if their retention site redistributed. The observation constrains regulation, not mechanism.

### What the evidence does support

The spacer or tether reading, with 176-200 as a possible membrane anchor. MITH1 is a long coiled-coil rod anchored to SAGA1, which it requires to reach the pyrenoid at all, and carrying one segment with the composition of a membrane-embedded helix. SAGA1 starts the tubules, MITH1 extends them. In a spacer model, MITH1 is the element that keeps the advancing membrane engaged with the matrix after SAGA1 has nucleated it. This is the reading with the best architectural fit, and it is a model and not a demonstrated mechanism.

### GO curation implications

<i class="fa-solid fa-triangle-exclamation"></i> All of these are leads requiring curator verification. MITH1 currently has zero GO annotations, so every row is a de novo decision.

| Aspect | Term | Decision | Basis and evidence code |
|---|---|---|---|
| MF | GO:0005515 protein binding | **Accept**, IPI with SAGA1 in the `with` field | SAGA1 is MITH1's most abundant specific interactor. This is the least informative term available and the only molecular activity the evidence establishes. The report recommends it because no more informative MF term is supported, which is the stated exception |
| MF | GO:0008289 lipid binding | **Reject** | No direct binding data. Detergent-sensitive co-pelleting is not evidence of direct lipid binding |
| MF | GO:0005543 phospholipid binding | **Reject** | No amphipathic helix, no conserved basic patch, no recognised lipid-binding fold, no CBM20, no Pfam or PROSITE entry |
| MF | GO:0003674 molecular_function (ND) | Alternative to GO:0005515 only | Use if local policy disallows a bare protein-binding annotation. Prefer GO:0005515 with the IPI `with` field, which carries more information |
| BP | GO:0061024 membrane organization | **Accept**, IMP | *mith1* thylakoids stop at the pyrenoid matrix surface and fail to extend. This is the best-supported statement about MITH1 |
| BP | GO:0009658 chloroplast organization | Accept as parent | Same mutant phenotype, if no pyrenoid-specific child term exists |
| BP | Membrane tubulation terms | **Reject** | No curvature-active element found, and extension failure does not distinguish bending from spacing |
| CC | GO:0009535 chloroplast thylakoid membrane | **Accept**, IDA | Imaging plus membrane co-pelleting. Attach no sidedness qualifier, given the presequence conflict in Finding 7 |
| CC | Pyrenoid microcompartment child term | **Accept**, IDA | Concentrated on peripheral cylindrical tubules, SAGA1-dependent targeting |
| CC | GO:0016021 integral component of membrane | **Reject for now**, flag as the leading alternative | 176-200 classifies as transmembrane at P = 1.000 against real helices, which is a prediction and not an experiment. Assert only after carbonate extraction or protease-protection data |

The one addition this analysis makes beyond the published paper is a **sequence feature note**, not a GO term: record 176-200 as a conserved Gly-zipper segment whose composition matches the transmembrane class (P = 1.000, classifier CV ROC AUC 0.994), with the positional-conservation statistic p = 0.0067 attached. It should not be converted into a molecular-function assertion.

---

## Evidence base

Nine papers were reviewed. Four bear directly on the findings.

[PMID: 39211136](https://pubmed.ncbi.nlm.nih.gov/39211136/), *Biogenesis, engineering and function of membranes in the CO2-fixing pyrenoid*, is the primary source for MITH1. Three verified snippets anchor the analysis. "MITH1 localizes to the tubules and is necessary for their extension through the pyrenoid" establishes the localization and the phenotype that any proposed membrane element has to be consistent with. "SAGA1 localizes to the regions where thylakoid membranes transition into tubules and is necessary to initiate tubule formation" fixes SAGA1 as the initiation factor and MITH1 as the extension factor, which is the division of labour the architecture comparison tests. "Homologous proteins SAGA1 and MITH1 mediate the biogenesis of the pyrenoid membrane tubules in the model alga Chlamydomonas reinhardtii" establishes the homology that licenses the paralogue comparison in Finding 4.

[PMID: 23839788](https://pubmed.ncbi.nlm.nih.gov/23839788/), *Arabidopsis CURVATURE THYLAKOID1 proteins modify thylakoid architecture by inducing membrane curvature*, provides the experimental standard for calling a chloroplast protein curvature-active: "In vitro, Arabidopsis CURT1A proteins oligomerize and induce tubulation of liposomes, implying that CURT1 proteins suffice to induce membrane curvature." It also identifies the family: "We report the identification of the CURVATURE THYLAKOID1 (CURT1) protein family, conserved in plants and cyanobacteria." MITH1 has never been tested in this assay, and its architecture (1,304 aa, 61% coiled coil) has nothing in common with CURT1A (164 aa, two TM helices).

[PMID: 34654749](https://pubmed.ncbi.nlm.nih.gov/34654749/), *Curvature thylakoid 1 proteins modulate prolamellar body morphology and promote organized thylakoid biogenesis in Arabidopsis thaliana*, states the bar explicitly: "Among chloroplast thylakoid membrane-localized proteins, to date, only Curvature thylakoid 1 (CURT1) proteins were shown to exhibit intrinsic membrane-bending capacity." Any curvature-active assignment for MITH1 would be the second such claim in the compartment and would need the same evidence.

[PMID: 25216398](https://pubmed.ncbi.nlm.nih.gov/25216398/), *A Gly-zipper motif mediates homodimerization of the transmembrane domain of the mitochondrial kinase ADCK3*, supplies the competing interpretation for the element at 176-200: "Interactions between α-helices within the hydrophobic environment of lipid bilayers are integral to the folding and function of transmembrane proteins." A Gly-zipper inside a bilayer mediates transmembrane dimerisation, so the classifier result and a protein-protein interface reading are compatible. The segment could be a transmembrane helix that packs against another helix, including one in SAGA1.

Five further papers provide compartment context rather than direct support. [PMID: 40844042](https://pubmed.ncbi.nlm.nih.gov/40844042/) reviews thylakoid membrane remodelling proteins and names the three classes used as architectural comparators here: "VIPP1, a member of the evolutionarily conserved PspA/ESCRT-III superfamily; FZL, a dynamin-like GTPase; and CURT1, a curvature-inducing protein unique to photosynthetic organisms." [PMID: 40525547](https://pubmed.ncbi.nlm.nih.gov/40525547/) shows that curvature regions of spinach thylakoids are enriched in CURT1 and in lipids and that their bulk lipids assume a non-bilayer isotropic phase. [PMID: 29374108](https://pubmed.ncbi.nlm.nih.gov/29374108/) and [PMID: 31615849](https://pubmed.ncbi.nlm.nih.gov/31615849/) document CURT1 dosage effects and phosphorylation dynamics in *Arabidopsis*. [PMID: 24388270](https://pubmed.ncbi.nlm.nih.gov/24388270/) notes CURT1-like domains in some cyanobacterial aminoacyl-tRNA synthetases. None of these describes MITH1 or a protein with MITH1's architecture.

---

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> Every positive statement here about MITH1's sequence comes from computation on a single sequence with background calibration. The ESMFold model has pLDDT 44 over the element of interest. The conservation test uses eight orthologues from one algal order. The presequence benchmark lacks a usable lumenal comparator (n = 6). No lipid-binding, insertion, extraction or curvature assay has been run on MITH1 by anyone.

| # | Gap | What was checked | Why it matters for curation | What would resolve it |
|---|---|---|---|---|
| 1 | Whether 176-200 inserts into the bilayer, packs against SAGA1, or self-associates | Composition classifier (P = 1.000 TM class), ESMFold helicity, Gly-zipper register, orthologue conservation | Determines whether a membrane CC qualifier or an MF interface term is defensible | Liposome flotation with the purified fragment; Gly-to-Leu substitution in a complementation background |
| 2 | Whether MITH1 is peripheral or integral | Detergent sensitivity is reported in the literature; it does not discriminate, since detergent solubilises integral proteins | The sequence predicts integral and the published framing assumes peripheral. The most consequential open gap | Carbonate pH 11, 2 M NaCl and 6 M urea extraction of the membrane pellet |
| 3 | Whether the mature protein faces the stroma or the lumen | 287-protein transit-peptide benchmark; AxA motifs at 61-65; TargetP and SignalP unreachable; only 6 lumenal comparators exist | Determines whether a sidedness qualifier can be attached to the CC term | Protease protection on isolated tubule membranes; N-terminal sequencing of mature MITH1 |
| 4 | Whether MITH1 has any curvature activity | Architecture compared against CURT1A, VIPP1, PspA and FZL; no match | Decides whether a membrane-tubulation BP term is ever justifiable | Liposome tubulation assay on full-length MITH1, the CURT1 assay of PMID 23839788 |
| 5 | What the 795 residues of coiled coil do | UniProt coiled-coil annotation; InterPro returns only structural superfamilies | A rod length and oligomeric state would test the spacer model quantitatively | Negative-stain or cryo-EM of purified MITH1; SEC-MALS for oligomeric state |
| 6 | What drives the CO2-dependent redistribution | Reasoned from the published observation; no new data | Determines whether the redistribution can ever support a mechanistic claim | Phosphoproteomics across the CO2 shift; redistribution in a *saga1* background |
| 7 | Whether the PTHR43941 family assignment means anything specific | Family returns over 60 *C. reinhardtii* members of 196 to 4,661 aa; subfamily queries returned n = 0 | Guards against family-level electronic annotation transfer | Subfamily-resolved HMM search once PANTHER subfamily data is reachable |

---

## Proposed follow-up experiments and discriminating tests

<i class="fa-solid fa-flask"></i> Ranked by how much each would change the curation decision.

| Test | Distinguishes | Prediction if 176-200 is a membrane anchor | Prediction if it is a protein interface |
|---|---|---|---|
| <i class="fa-solid fa-vial"></i> Gly-to-Leu substitution of G176, G180 and G188 in a *mith1* complementation background | Zipper function, the single most informative experiment | Loses membrane association, keeps SAGA1 binding | Loses SAGA1 binding, keeps membrane association |
| <i class="fa-solid fa-vial"></i> Carbonate pH 11, 2 M NaCl and 6 M urea extraction of the membrane pellet | Peripheral vs integral | Resists carbonate and salt | Released by carbonate |
| <i class="fa-solid fa-flask"></i> Liposome flotation with purified MITH1 176-230 against liposomes of defined lipid composition (MGDG, DGDG, SQDG, PG) | Direct lipid binding | Floats with liposomes | Stays in the load fraction |
| <i class="fa-solid fa-flask"></i> Liposome tubulation assay on full-length MITH1, the CURT1A assay of PMID 23839788 | Curvature generation vs spacer | Tubulates | Binds without deforming |
| <i class="fa-solid fa-vial"></i> Protease protection on isolated tubule membranes | Stromal vs lumenal topology | Mature N-terminus protected if lumenal | Digested if stromal |
| <i class="fa-solid fa-dna"></i> N-terminal sequencing or N-terminomics of mature MITH1 | Cleavage site, resolving Finding 7 | Mature protein starts near A64 if the lumenal transfer domain is real | Starts near residue 45 if only the stromal transit peptide is cleaved |
| <i class="fa-solid fa-microscope"></i> Cryo-ET of *mith1* tubule ends | Curvature vs spacing | Tubule tips show relaxed, uncurved membrane | Tubule tips keep curvature but lose matrix engagement |

### Curation leads

<i class="fa-solid fa-arrow-right"></i> All of the following are leads requiring curator verification.

1. **Add a sequence feature note** for residues 176-200 (GFNFGAVGATVLGGIGAFLGLQQFG): a conserved Gly-zipper segment, positional-conservation p = 0.0067 across eight Volvocales orthologues, P(transmembrane class) = 1.000 from a classifier with CV ROC AUC 0.994. Record it as a prediction of segment class with function undetermined. Do not convert it to an MF term.
2. **Flag the presequence conflict.** The h-region at 46-64 sits at the 93.4th percentile of plastid transit-peptide hydrophobicity and is followed by AxA motifs at 61-65. A curator should not silently inherit the stromal-facing topology as a sequence-supported fact.
3. **Flag the detergent inference.** Detergent-sensitive co-pelleting is being used in the review as evidence of peripheral association. It is not, because detergent solubilises integral membrane proteins. The peripheral claim rests on an experiment that was not run.
4. **Flag the hydrophobicity threshold.** The 1.6 Kyte-Doolittle cutoff has roughly 50% sensitivity on real thylakoid TM helices, so "no TM segment predicted" should not be recorded as evidence of a peripheral protein in plastid membrane proteins. A multivariate composition model on the same data reaches ROC AUC 0.994 and calls 176-200 transmembrane.
5. **Flag the amphipathicity method.** Any future automated amphipathicity call on MITH1, SAGA1 or their orthologues should be rejected unless it reports ⟨H⟩ and ⟨μH⟩ separately. The single-number Gautier discriminant passes 21.4% of MITH1's windows on charge alone.
6. **Note the annotation baseline.** MITH1 carries 0 GO annotations and SAGA1 carries 2, so the family is effectively unannotated and every term above is de novo.

### Candidate references with snippets to verify

| PMID | Snippet to verify | Use |
|---|---|---|
| 39211136 | "MITH1 localizes to the tubules and is necessary for their extension through the pyrenoid." | CC and BP terms, IDA and IMP |
| 39211136 | "SAGA1 localizes to the regions where thylakoid membranes transition into tubules and is necessary to initiate tubule formation." | Division of labour between the paralogues |
| 39211136 | "homologous proteins SAGA1 and MITH1 mediate the biogenesis of the pyrenoid membrane tubules in the model alga Chlamydomonas reinhardtii" | Homology premise for the architecture comparison |
| 23839788 | "In vitro, Arabidopsis CURT1A proteins oligomerize and induce tubulation of liposomes, implying that CURT1 proteins suffice to induce membrane curvature." | Standard for a curvature-active assignment |
| 34654749 | "Among chloroplast thylakoid membrane-localized proteins, to date, only Curvature thylakoid 1 (CURT1) proteins were shown to exhibit intrinsic membrane-bending capacity." | Bar MITH1 would have to clear |
| 25216398 | "Interactions between α-helices within the hydrophobic environment of lipid bilayers are integral to the folding and function of transmembrane proteins" | Competing interpretation of the Gly-zipper at 176-200 |

### Computed provenance

The following files were written by the executed code and accompany this report: `mith1_helix_scan.csv` (all 1,287 18-mer windows with H, μH, z, D, KR, DE, coiled-coil and disorder flags), `mith1_kd_scan.csv`, `mith1_reference_panel.csv`, `mith1_windows_full.csv`, `mith1_orthologue_conservation.csv`, `mith1_conservation_pvalues.csv`, `mith1_positional_null.csv`, `tm_benchmark_viridiplantae.csv`, `mith1_vs_remodellers.csv`, `presequence_benchmark.csv`, `presequence_benchmark_v2.csv`, `presequence_percentiles.csv`, `tm_soluble_training.csv`, `tm_vs_soluble_posterior.csv`, `evidence_matrix.csv`, `go_decision_table.csv` and `mechanism_scorecard.csv`, together with plots 1 through 8. Every figure in this report was produced by code that ran during the investigation; none is a hand-drawn illustration of an analysis that was not performed.


## Artifacts

- [OpenScientist final report](openscientist_artifacts/final_report.html)
- [OpenScientist final report](openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](openscientist_artifacts/provenance.json)
- [OpenScientist evidence matrix](openscientist_artifacts/provenance_evidence_matrix.csv)
- [OpenScientist go decision table](openscientist_artifacts/provenance_go_decision_table.csv)
- [OpenScientist mechanism scorecard](openscientist_artifacts/provenance_mechanism_scorecard.csv)
- [OpenScientist mith1 conservation pvalues](openscientist_artifacts/provenance_mith1_conservation_pvalues.csv)
- [OpenScientist mith1 helix scan](openscientist_artifacts/provenance_mith1_helix_scan.csv)
- [OpenScientist mith1 kd scan](openscientist_artifacts/provenance_mith1_kd_scan.csv)
- [OpenScientist mith1 orthologue conservation](openscientist_artifacts/provenance_mith1_orthologue_conservation.csv)
- [OpenScientist mith1 positional null](openscientist_artifacts/provenance_mith1_positional_null.csv)
- [OpenScientist mith1 reference panel](openscientist_artifacts/provenance_mith1_reference_panel.csv)
- [OpenScientist mith1 vs remodellers](openscientist_artifacts/provenance_mith1_vs_remodellers.csv)
- [OpenScientist mith1 windows full](openscientist_artifacts/provenance_mith1_windows_full.csv)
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
- [OpenScientist presequence benchmark](openscientist_artifacts/provenance_presequence_benchmark.csv)
- [OpenScientist presequence benchmark v2](openscientist_artifacts/provenance_presequence_benchmark_v2.csv)
- [OpenScientist presequence percentiles](openscientist_artifacts/provenance_presequence_percentiles.csv)
- [OpenScientist tm benchmark viridiplantae](openscientist_artifacts/provenance_tm_benchmark_viridiplantae.csv)
- [OpenScientist tm soluble training](openscientist_artifacts/provenance_tm_soluble_training.csv)
- [OpenScientist tm vs soluble posterior](openscientist_artifacts/provenance_tm_vs_soluble_posterior.csv)

## Reference Validation

Checked with `linkml-reference-validator` 0.3.1rc1.

| Outcome | Count |
| --- | --- |
| References checked | 9 |
| Resolved | 9 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 0 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 9 |
| On topic | 2 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:40525547` *(abstract only)*: "VIPP1, a member of the evolutionarily conserved PspA/ESCRT-III superfamily; FZL, a dynamin-like GTPase; and CURT1, a curvature-inducing protein unique to photosynthetic organisms."
  - closest text in source: "These regions are devoid of chlorophyll-containing proteins but contain the curvature-inducing CURVATURE THYLAKOID1 (CURT1) proteins and are enriched in lipids"