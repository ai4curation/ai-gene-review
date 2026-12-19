---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-18T01:21:19.286971'
end_time: '2026-12-18T06:44:32.829572'
duration_seconds: 19393.54
template_file: templates/gene_hypothesis_deep_research.md
template_variables:
  organism: EMENI
  gene: mstE
  gene_symbol: mstE
  uniprot_accession: Q5B0S0
  taxon_id: NCBITaxon:227321
  taxon_label: Aspergillus nidulans FGSC A4
  focus_type: free_text
  hypothesis_slug: kgap-mste-transport-mode
  hypothesis_text: 'It is unknown whether Aspergillus nidulans MstE moves D-glucose
    by facilitated diffusion or by proton symport, and the question is whether sequence
    and comparative analysis can decide the transport mode, calibrated against transporters
    whose mode has actually been measured. Already recorded and not to be re-derived:
    that MstE (AN5860) is a 562-residue sugar porter of the major facilitator superfamily
    with twelve predicted transmembrane helices, that it mediates the low-affinity
    component of D-glucose uptake, that it is expressed in germinating conidia and
    hyphae under glucose and other repressing carbon sources in a CreA-dependent way,
    that an MstE-sGFP fusion localises to the cell periphery, that deleting mstE abolishes
    the low-affinity glucose uptake component without a morphological phenotype, and
    that a local analysis (file:EMENI/mstE/mstE-bioinformatics/RESULTS.md) already
    argues against, without proving the absence of, XylE-type proton coupling. No
    uncoupler, proton-flux or electrophysiological measurement has been reported for
    MstE. Single analysis only. Go further than the local analysis by making the comparison
    a calibrated one rather than a single-sequence inspection. Identify the specific
    residues that distinguish measured proton-coupled sugar porters from measured
    uniporters within this family, naming them in their own source numbering and then
    in MstE''s numbering via an alignment you state the basis of, and confirm every
    MstE residue you name against the local UniProt record. The canonical discriminator
    is the acidic proton donor-acceptor in the first transmembrane helix, present
    in proton-coupled members and replaced by a neutral residue in uniporters, together
    with the charge-pair geometry of the A-motif between the N- and C-terminal halves;
    treat these as hypotheses to test rather than rules to apply, and report what
    MstE actually carries at each. Then calibrate: assemble a panel of sugar porters
    whose transport mode has been experimentally determined, both symporters and uniporters,
    score the same positions in all of them, and state how well the discriminator
    separates the two classes in that panel. A discriminator that misclassifies members
    of the panel cannot settle MstE, and you should say so plainly if that is what
    you find. Report where MstE falls, and whether it falls cleanly or at a boundary.
    Then ask what the clade adds: state what is actually measured for other SF92 members,
    naming Neurospora crassa GLT-1 specifically and saying whether its transport mode
    was measured or only inferred, and resist restating one inference as several lines
    of support. Consider also whether the kinetics constrain the answer: MstE carries
    the low-affinity component, and state whether low-affinity and high-affinity fungal
    hexose transporters differ systematically in transport mode across cases where
    both the affinity and the mode were measured, giving the cases rather than the
    generalisation, and say whether that association is strong enough to carry weight
    here or is merely suggestive. Finally state whether a molecular-function assignment
    can be made. If the honest answer is that the mode cannot be determined from sequence
    and the inherited carbohydrate:proton symporter activity should not be applied
    to MstE, say that plainly; a verdict that the inherited term is unsupported is
    a real and useful result. Do not convert a residue-pattern prediction into a transport-mode
    annotation, do not treat the low-affinity correlation as mechanism, and do not
    propose a proton symporter molecular-function term unless the analysis supports
    proton coupling in this protein specifically.'
  term_context: No specific term context supplied.
  reference_context: No specific reference context supplied.
  source_file: genes/EMENI/mstE/mstE-ai-review.yaml
  source_selector: free-text
  source_context_yaml: "hypothesis: 'It is unknown whether Aspergillus nidulans MstE\
    \ moves D-glucose by facilitated diffusion\n  or by proton symport, and the question\
    \ is whether sequence and comparative analysis can decide the transport\n  mode,\
    \ calibrated against transporters whose mode has actually been measured. Already\
    \ recorded and not\n  to be re-derived: that MstE (AN5860) is a 562-residue sugar\
    \ porter of the major facilitator superfamily\n  with twelve predicted transmembrane\
    \ helices, that it mediates the low-affinity component of D-glucose\n  uptake,\
    \ that it is expressed in germinating conidia and hyphae under glucose and other\
    \ repressing carbon\n  sources in a CreA-dependent way, that an MstE-sGFP fusion\
    \ localises to the cell periphery, that deleting\n  mstE abolishes the low-affinity\
    \ glucose uptake component without a morphological phenotype, and that\n  a local\
    \ analysis (file:EMENI/mstE/mstE-bioinformatics/RESULTS.md) already argues against,\
    \ without proving\n  the absence of, XylE-type proton coupling. No uncoupler,\
    \ proton-flux or electrophysiological measurement\n  has been reported for MstE.\
    \ Single analysis only. Go further than the local analysis by making the comparison\n\
    \  a calibrated one rather than a single-sequence inspection. Identify the specific\
    \ residues that distinguish\n  measured proton-coupled sugar porters from measured\
    \ uniporters within this family, naming them in their\n  own source numbering\
    \ and then in MstE''s numbering via an alignment you state the basis of, and confirm\n\
    \  every MstE residue you name against the local UniProt record. The canonical\
    \ discriminator is the acidic\n  proton donor-acceptor in the first transmembrane\
    \ helix, present in proton-coupled members and replaced\n  by a neutral residue\
    \ in uniporters, together with the charge-pair geometry of the A-motif between\
    \ the\n  N- and C-terminal halves; treat these as hypotheses to test rather than\
    \ rules to apply, and report what\n  MstE actually carries at each. Then calibrate:\
    \ assemble a panel of sugar porters whose transport mode\n  has been experimentally\
    \ determined, both symporters and uniporters, score the same positions in all\n\
    \  of them, and state how well the discriminator separates the two classes in\
    \ that panel. A discriminator\n  that misclassifies members of the panel cannot\
    \ settle MstE, and you should say so plainly if that is\n  what you find. Report\
    \ where MstE falls, and whether it falls cleanly or at a boundary. Then ask what\n\
    \  the clade adds: state what is actually measured for other SF92 members, naming\
    \ Neurospora crassa GLT-1\n  specifically and saying whether its transport mode\
    \ was measured or only inferred, and resist restating\n  one inference as several\
    \ lines of support. Consider also whether the kinetics constrain the answer:\n\
    \  MstE carries the low-affinity component, and state whether low-affinity and\
    \ high-affinity fungal hexose\n  transporters differ systematically in transport\
    \ mode across cases where both the affinity and the mode\n  were measured, giving\
    \ the cases rather than the generalisation, and say whether that association is\n\
    \  strong enough to carry weight here or is merely suggestive. Finally state whether\
    \ a molecular-function\n  assignment can be made. If the honest answer is that\
    \ the mode cannot be determined from sequence and\n  the inherited carbohydrate:proton\
    \ symporter activity should not be applied to MstE, say that plainly;\n  a verdict\
    \ that the inherited term is unsupported is a real and useful result. Do not convert\
    \ a residue-pattern\n  prediction into a transport-mode annotation, do not treat\
    \ the low-affinity correlation as mechanism,\n  and do not propose a proton symporter\
    \ molecular-function term unless the analysis supports proton coupling\n  in this\
    \ protein specifically.'\nfocus_type: free_text\ncontext: []\nreference_id: []"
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
provider_job_id: fb642f81-9636-4255-b941-c2ec85f2c399
provider_job_url: https://www.openscientist.io/job/fb642f81-9636-4255-b941-c2ec85f2c399
run_metadata:
  job_id: fb642f81-9636-4255-b941-c2ec85f2c399
citation_count: 14
reference_validation:
  total_references: 14
  verified: 13
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.071
  quotes_checked: 1
  quotes_valid: 1
  relevance_assessed: 13
  on_topic: 1
  off_topic: 1
  off_topic_references:
  - PMID:24581151
  unresolved_references:
  - PMID:16402921
  needs_review: true
  validator_version: 0.9.1
artifact_count: 27
artifact_sources:
  openscientist_artifacts_zip: 27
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
- filename: provenance_affinity_vs_mode_cases.csv
  path: openscientist_artifacts/provenance_affinity_vs_mode_cases.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist affinity vs mode cases
- filename: provenance_evidence_matrix.csv
  path: openscientist_artifacts/provenance_evidence_matrix.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist evidence matrix
- filename: provenance_fungal_split_enumeration.csv
  path: openscientist_artifacts/provenance_fungal_split_enumeration.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist fungal split enumeration
- filename: provenance_fungal_split_enumeration_annotated.csv
  path: openscientist_artifacts/provenance_fungal_split_enumeration_annotated.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist fungal split enumeration annotated
- filename: provenance_go_decision_table.csv
  path: openscientist_artifacts/provenance_go_decision_table.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist go decision table
- filename: provenance_mode_separating_columns.csv
  path: openscientist_artifacts/provenance_mode_separating_columns.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist mode separating columns
- filename: provenance_msa_refanchored_GLUT1columns.csv
  path: openscientist_artifacts/provenance_msa_refanchored_GLUT1columns.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist msa refanchored GLUT1columns
- filename: provenance_mstE_residue_verification.csv
  path: openscientist_artifacts/provenance_mstE_residue_verification.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist mstE residue verification
- filename: provenance_panel_TM1_discriminator.csv
  path: openscientist_artifacts/provenance_panel_TM1_discriminator.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist panel TM1 discriminator
- filename: provenance_panel_metadata.csv
  path: openscientist_artifacts/provenance_panel_metadata.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist panel metadata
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
---

## Question

# AIGR Gene Hypothesis Deep Research

You are evaluating one focused gene curation hypothesis for AI Gene Review.
This is not a general gene overview. Use the seed hypothesis and source context
below to search for evidence that supports, refutes, narrows, or competes with
the proposed curation decision.

## Target Gene

- **Organism code:** EMENI
- **Taxon:** Aspergillus nidulans FGSC A4 (NCBITaxon:227321)
- **Gene directory:** mstE
- **Gene symbol:** mstE
- **UniProt accession:** Q5B0S0

## Focus

- **Focus type:** free_text
- **Hypothesis slug:** kgap-mste-transport-mode
- **Source file:** genes/EMENI/mstE/mstE-ai-review.yaml
- **Source selector:** free-text

## Seed Hypothesis

It is unknown whether Aspergillus nidulans MstE moves D-glucose by facilitated diffusion or by proton symport, and the question is whether sequence and comparative analysis can decide the transport mode, calibrated against transporters whose mode has actually been measured. Already recorded and not to be re-derived: that MstE (AN5860) is a 562-residue sugar porter of the major facilitator superfamily with twelve predicted transmembrane helices, that it mediates the low-affinity component of D-glucose uptake, that it is expressed in germinating conidia and hyphae under glucose and other repressing carbon sources in a CreA-dependent way, that an MstE-sGFP fusion localises to the cell periphery, that deleting mstE abolishes the low-affinity glucose uptake component without a morphological phenotype, and that a local analysis (file:EMENI/mstE/mstE-bioinformatics/RESULTS.md) already argues against, without proving the absence of, XylE-type proton coupling. No uncoupler, proton-flux or electrophysiological measurement has been reported for MstE. Single analysis only. Go further than the local analysis by making the comparison a calibrated one rather than a single-sequence inspection. Identify the specific residues that distinguish measured proton-coupled sugar porters from measured uniporters within this family, naming them in their own source numbering and then in MstE's numbering via an alignment you state the basis of, and confirm every MstE residue you name against the local UniProt record. The canonical discriminator is the acidic proton donor-acceptor in the first transmembrane helix, present in proton-coupled members and replaced by a neutral residue in uniporters, together with the charge-pair geometry of the A-motif between the N- and C-terminal halves; treat these as hypotheses to test rather than rules to apply, and report what MstE actually carries at each. Then calibrate: assemble a panel of sugar porters whose transport mode has been experimentally determined, both symporters and uniporters, score the same positions in all of them, and state how well the discriminator separates the two classes in that panel. A discriminator that misclassifies members of the panel cannot settle MstE, and you should say so plainly if that is what you find. Report where MstE falls, and whether it falls cleanly or at a boundary. Then ask what the clade adds: state what is actually measured for other SF92 members, naming Neurospora crassa GLT-1 specifically and saying whether its transport mode was measured or only inferred, and resist restating one inference as several lines of support. Consider also whether the kinetics constrain the answer: MstE carries the low-affinity component, and state whether low-affinity and high-affinity fungal hexose transporters differ systematically in transport mode across cases where both the affinity and the mode were measured, giving the cases rather than the generalisation, and say whether that association is strong enough to carry weight here or is merely suggestive. Finally state whether a molecular-function assignment can be made. If the honest answer is that the mode cannot be determined from sequence and the inherited carbohydrate:proton symporter activity should not be applied to MstE, say that plainly; a verdict that the inherited term is unsupported is a real and useful result. Do not convert a residue-pattern prediction into a transport-mode annotation, do not treat the low-affinity correlation as mechanism, and do not propose a proton symporter molecular-function term unless the analysis supports proton coupling in this protein specifically.

## Term and Decision Context

No specific term context supplied.

## Reference Context

No specific reference context supplied.

## Source Context YAML

```yaml
hypothesis: 'It is unknown whether Aspergillus nidulans MstE moves D-glucose by facilitated diffusion
  or by proton symport, and the question is whether sequence and comparative analysis can decide the transport
  mode, calibrated against transporters whose mode has actually been measured. Already recorded and not
  to be re-derived: that MstE (AN5860) is a 562-residue sugar porter of the major facilitator superfamily
  with twelve predicted transmembrane helices, that it mediates the low-affinity component of D-glucose
  uptake, that it is expressed in germinating conidia and hyphae under glucose and other repressing carbon
  sources in a CreA-dependent way, that an MstE-sGFP fusion localises to the cell periphery, that deleting
  mstE abolishes the low-affinity glucose uptake component without a morphological phenotype, and that
  a local analysis (file:EMENI/mstE/mstE-bioinformatics/RESULTS.md) already argues against, without proving
  the absence of, XylE-type proton coupling. No uncoupler, proton-flux or electrophysiological measurement
  has been reported for MstE. Single analysis only. Go further than the local analysis by making the comparison
  a calibrated one rather than a single-sequence inspection. Identify the specific residues that distinguish
  measured proton-coupled sugar porters from measured uniporters within this family, naming them in their
  own source numbering and then in MstE''s numbering via an alignment you state the basis of, and confirm
  every MstE residue you name against the local UniProt record. The canonical discriminator is the acidic
  proton donor-acceptor in the first transmembrane helix, present in proton-coupled members and replaced
  by a neutral residue in uniporters, together with the charge-pair geometry of the A-motif between the
  N- and C-terminal halves; treat these as hypotheses to test rather than rules to apply, and report what
  MstE actually carries at each. Then calibrate: assemble a panel of sugar porters whose transport mode
  has been experimentally determined, both symporters and uniporters, score the same positions in all
  of them, and state how well the discriminator separates the two classes in that panel. A discriminator
  that misclassifies members of the panel cannot settle MstE, and you should say so plainly if that is
  what you find. Report where MstE falls, and whether it falls cleanly or at a boundary. Then ask what
  the clade adds: state what is actually measured for other SF92 members, naming Neurospora crassa GLT-1
  specifically and saying whether its transport mode was measured or only inferred, and resist restating
  one inference as several lines of support. Consider also whether the kinetics constrain the answer:
  MstE carries the low-affinity component, and state whether low-affinity and high-affinity fungal hexose
  transporters differ systematically in transport mode across cases where both the affinity and the mode
  were measured, giving the cases rather than the generalisation, and say whether that association is
  strong enough to carry weight here or is merely suggestive. Finally state whether a molecular-function
  assignment can be made. If the honest answer is that the mode cannot be determined from sequence and
  the inherited carbohydrate:proton symporter activity should not be applied to MstE, say that plainly;
  a verdict that the inherited term is unsupported is a real and useful result. Do not convert a residue-pattern
  prediction into a transport-mode annotation, do not treat the low-affinity correlation as mechanism,
  and do not propose a proton symporter molecular-function term unless the analysis supports proton coupling
  in this protein specifically.'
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

# Can sequence decide the transport mode of *Aspergillus nidulans* MstE?

**Gene:** mstE (AN5860), *Aspergillus nidulans* FGSC A4 (NCBITaxon:227321)
**UniProt:** Q5B0S0, 562 aa, CRC64 DD78E8921D07009F, 12 annotated TM helices
**Hypothesis slug:** kgap-mste-transport-mode
**Source file:** genes/EMENI/mstE/mstE-ai-review.yaml

---

## Executive judgment

<i class="fa-solid fa-circle-question"></i> **Verdict on the mechanism: unresolved.** The transport mode of MstE cannot be determined from sequence. <i class="fa-solid fa-circle-xmark"></i> **Verdict on the inherited annotation: over-annotated.** GO:0005351 carbohydrate:proton symporter activity, present on Q5B0S0 by IBA from GO_Central, is not supported for this protein and should not be applied.

Both reasons are computed, not asserted. The seed hypothesis named two canonical discriminators and asked that they be treated as hypotheses to test rather than rules to apply. Both fail calibration.

The acidic proton donor/acceptor in TM1 (XylE Asp27, replaced by Asn29 in GLUT1) was scored across a panel of 19 sugar porters whose transport mode has actually been measured. It achieves **sensitivity 9/9 = 1.00** but **specificity 5/10 = 0.50**. Five proteins measured as pure facilitators carry the acidic residue anyway: *S. cerevisiae* HXT1 (D82), HXT6 (D82), HXT7 (D82), GAL2 (D88) and *Candida intermedia* GXF1 (D61). Inside the fungal subset the discriminator has **zero resolving power**: the two measured fungal symporters (GXS1 D43, *A. niger* MstA D36) and all five measured fungal uniporters carry the identical Asp state. A discriminator that misclassifies five members of its own calibration panel, and that separates nothing at all within the clade the query belongs to, cannot settle MstE. That is the plain statement the seed hypothesis asked for.

The A-motif charge-pair limb fails harder. Cross-domain charge-pair capacity is present in 8/8 measured symporters, 8/8 measured uniporters and in MstE: **sensitivity 100%, specificity 0%**. The A-motif salt-bridge network is a structural requirement of the sugar porter fold itself, needed for the rocker-switch cycle in symporters and uniporters alike. MstE carries a textbook-complete A-motif (Ala119-Pro-Ile-Ala-Asp123-Arg124-Ile-Gly126-Arg127-Lys128), and that fact carries no information about proton coupling.

Going past the two named positions, an unbiased scan of all 492 columns of a GLUT1-anchored alignment of the 20-protein panel found exactly **2 columns** that perfectly separate the 9 measured symporters from the 10 measured uniporters (label-permutation null: mean 0.1, 95th percentile 0, P = 0.006). At both of them MstE carries a residue found in neither class: **Trp134** at the GLUT1-99 equivalent and **Tyr386** at the GLUT1-348 equivalent. A classifier built from the panel abstains on this query. The result also rules out the objection that the local analysis simply looked at the wrong residue: there is no better residue to look at.

**Where MstE falls: outside both classes, not at a boundary between them.** At the TM1 position MstE carries **Ser67**, verified against Q5B0S0 inside annotated TM1 (51-69), in context GFIFGY**S**TGQISG. No measured panel member carries Ser there; the 19 measured proteins split into 14 acidic (Asp/Glu) and 5 neutral (Asn/Val).

The one result that carries real weight is evolutionary. The loss of the TM1 acidic residue is **fixed across MstE's entire orthologue lineage**: 0 of 144 close orthologues are acidic (Ser 118, Ala 25) across six Eurotiomycete genera, against 113 of 126 distant paralogues in the same UniRef50 cluster (Fisher exact p = 6.7e-62). Purifying selection has not restored the residue in 144 sequences. This removes the known mechanism for XylE-type proton coupling. It does not demonstrate uniport, and the report does not claim it does.

<i class="fa-solid fa-triangle-exclamation"></i> **Most important caveat:** absence of a proton donor/acceptor is an argument against one specific mechanism, not a positive measurement of facilitated diffusion. No uncoupler, proton-flux, medium-alkalinisation or electrophysiological measurement has ever been reported for MstE. The honest curation position is that the mode is unmeasured, and that no mode-specifying molecular function term should be asserted in either direction.

---

## Key findings

### Finding 1: The TM1 acidic discriminator misclassifies half the measured uniporters

The panel was built from sugar porters whose transport mode has an experimental measurement, not an inference. Scoring used a hand-implemented Needleman-Wunsch global alignment with BLOSUM62 and affine gaps (open -11, extend -1), since Biopython is unavailable in the executor. **The alignment method was validated before being trusted**, against three independently asserted literature equivalences, all reproduced exactly: XylE D27 = GLUT1 N29 (computed N29), = *A. thaliana* STP10 D42 (computed D42), = *Parachlorella kessleri* HUP1 D44 (computed D44).

All 9 measured proton symporters carry an acidic residue: XylE D27, AraE D39, GalP D32, *S. epidermidis* GlcP D22, HUP1 D44, AtSTP1 D40, AtSTP10 D42, *C. intermedia* GXS1 D43, *A. niger* MstA D36. Of 10 measured uniporters, only 5 carry the neutral residue the rule predicts.

| Classification statistic | Value | Interpretation |
|---|---|---|
| Sensitivity, P(acidic given symport) | 9/9 = 1.00 | Every measured symporter carries it |
| Specificity, P(non-acidic given uniport) | 5/10 = 0.50 | Half the measured uniporters carry it too |
| PPV, P(symport given acidic) | 9/14 = 0.64 | Barely better than the panel base rate |
| NPV, P(uniport given non-acidic) | 5/5 = 1.00 | But all 5 are GLUT-clade |
| Fungal subset resolving power | 0/7 separated | All 7 measured fungal porters carry Asp |

The NPV of 1.00 looks decisive and is not. All five non-acidic panel members (GLUT1 N29, GLUT3 N27, GLUT4 N41, GLUT5 N35, *T. brucei* THT1 V53) are mammalian or trypanosomatid proteins of one clade, so the perfect reverse direction rests on roughly one or two phylogenetically independent observations. No measured fungal uniporter lacks the acidic residue.

Sequence identity to XylE across the panel is 22-34%, inside the twilight zone, so every comparison rests on the validated anchor rather than on global identity.

{{figure:plot_1.png|caption=Calibrated scoring of the TM1 proton donor/acceptor position across sugar porters with an experimentally measured transport mode. The alignment was validated by exact recovery of three literature-asserted equivalences (GLUT1 N29, HUP1 D44, AtSTP10 D42) before any panel member was scored. Sensitivity is 100%, specificity 50%.}}

This matches the conclusion of the primary biochemical and simulation work on the same pair of proteins. [PMID: 28617850](https://pubmed.ncbi.nlm.nih.gov/28617850/) states the discriminator ("Previous studies of XylE and GLUT1 suggest that the variation between an acidic residue (Asp27 in XylE) and a neutral one (Asn29 in GLUT1) is a key element for their mechanistic divergence") and then reports that it is insufficient: "The models and subsequent experimental validation suggest that multiple residue substitutions are required to produce the thermodynamic and functional distinction between XylE and GLUT1."

The matched fungal pair that breaks the rule most cleanly comes from [PMID: 16402921](https://pubmed.ncbi.nlm.nih.gov/16402921/): "Here we report the isolation of genes encoding both transporters, designated GXF1 (glucose/xylose facilitator 1) and GXS1 (glucose/xylose symporter 1) respectively." Both carry Asp at the XylE-27-equivalent position in this analysis, yet one facilitates and one symports.

### Finding 2: MstE carries Ser67, a state absent from every measured sugar porter

Positions 61-73 of Q5B0S0 are G61-F62-I63-F64-G65-Y66-**S67**-T68-G69-Q70-I71-S72-G73, confirmed directly against the retrieved UniProt record. Residue 67 lies inside the UniProt-annotated first transmembrane helix (51-69), which is where a proton donor/acceptor has to be for the XylE mechanism to work. Its absence is therefore at the mechanistically relevant location, not in a loop.

The nearest sequence neighbours in the panel have nearly identical flanking sequence and differ at the position itself.

| Protein | TM1 context | Position residue | Measured mode |
|---|---|---|---|
| MstE (Q5B0S0) | GFIFGY**S**TGQISG | Ser67 | not measured |
| *S. cerevisiae* HXT1 | GFIFGW**D**TGTISG | Asp82 | facilitated diffusion |
| *C. intermedia* GXF1 | GFVFGF**D**TGTISG | Asp61 | facilitated diffusion |
| *U. maydis* Hxt1 | GFLFGW**D**TGQISG | Asp | not in measured panel |
| *A. niger* MstA | GIFFGY**D**SGYISG | Asp36 | H+ symport, measured |

MstE lacks the Asp that every measured symporter carries, which removes the positive structural argument for proton coupling. It equally lacks the Asn that the measured animal uniporters carry. Its own fungal relatives retain Asp whether they symport or facilitate. The residue state is uninterpretable as a transport mode.

UniProt Q5B0S0 records GO:0005351 carbohydrate:proton symporter activity with evidence code IBA from GO_Central, alongside GO:0055056 D-glucose transmembrane transporter activity and GO:0015578 mannose transmembrane transporter activity, both IDA from AspGD. PANTHER places the protein in PTHR48022:SF92.

### Finding 3: The A-motif charge-pair limb has zero discriminating power

<i class="fa-solid fa-circle-xmark"></i> The second discriminator named in the seed hypothesis fails as a classifier. The MFS A-motif window (aligned to GLUT1 84-93) and its C-domain charge partner window (aligned to GLUT1 325-337) were extracted by the same validated alignment across the measured panel. Cross-domain charge-pair capacity, defined as at least one basic residue in the A-motif window plus at least one acidic residue in the C-domain window, is present in 8/8 measured symporters (XylE, AraE, GalP, GlcP_Sepi, HUP1, AtSTP1, AtSTP10, GXS1), 8/8 measured uniporters (GLUT1, GLUT3, GLUT4, GLUT5, HXT1, HXT6, HXT7, GAL2, with GXF1 and THT1 likewise), and in MstE. Sensitivity 100%, specificity 0%: the feature is invariant and carries no information about mode.

MstE residues verified against Q5B0S0: A-motif Ala119 (inside TM2), Asp123, Arg124, Gly126, Arg127, Lys128 in the cytoplasmic loop immediately after TM2 (context VAAPIA**D**R**IGRK**LSMS); C-domain charge partner Glu366, Arg370, Arg371 between TM8 and TM9 (context PGLYIV**E**HFG**RR**ASLMV); sugar-porter PESPR motif Pro242-Glu243-Ser244-Pro245-Arg246 immediately after TM6 (context FL**PESPR**YAYR).

MstE carries a complete, canonical A-motif. That must not be read as evidence for symport.

{{figure:plot_2.png|caption=Distribution of the TM1 proton-donor residue across the MstE orthologue cluster, with the A-motif charge-pair analysis on the measured panel. The A-motif is present in every panel member of both classes and in MstE, giving specificity 0.}}

### Finding 4: The loss of the acidic residue is fixed across the whole MstE lineage

UniRef50_Q5B0S0 was retrieved in full (283 members, 270 scorable at the sugar-porter TM1 box G-x3-G-[YWFL]-X-[TSAG]-G). Partitioning by 4-mer Jaccard similarity to Q5B0S0 at a 0.15 threshold separates a close orthologue group from a distant paralogous remainder. The two partitions differ sharply in relatedness (median Jaccard 0.265 versus 0.056, Mann-Whitney p = 4.6e-14), so the partition is a real ortholog/paralog split and not an arbitrary cut.

| Partition | n | Acidic at TM1 position | States observed |
|---|---|---|---|
| Close orthologues of MstE | 144 | **0** | Ser 118, Ala 25 |
| Distant paralogues in same cluster | 126 | **113** | Asp 100, Glu 13, Val 13 |

Fisher exact p = 6.7e-62, odds ratio infinite. The close group spans *Aspergillus* 81, *Penicillium* 51, *Talaromyces* 7, *Paecilomyces* 3, *Penicilliopsis* 1, *Petromyces* 1.

<i class="fa-solid fa-lightbulb"></i> MstE's Ser67 is not an isolated substitution or a gene-model artefact. The acidic residue was lost once in the ancestor of this subfamily and has stayed lost across at least six Eurotiomycete genera, with Ser and Ala the only states seen. This is the strongest circumstantial argument available against XylE-type proton coupling in MstE. It remains circumstantial, because it removes a known mechanism without demonstrating an alternative.

This analysis also corrected an earlier reading of my own. On a first pass the Asp-carrying members of the cluster looked like close relatives that retained the residue; the paralogue control showed they are a distant group.

Only two *A. nidulans* FGSC A4 proteins fall in this cluster: Q5B0S0 (MstE, Ser67, Jaccard 1.000, PANTHER PTHR48022:SF92) and Q5B7X3 / ANIA_03357 (Asp67, Jaccard 0.061, PTHR48022:SF91). The latter also carries GO:0005351 by IBA. The same inherited term is being propagated to a sequence that does carry the acidic residue and to one that does not, so the inherited term is insensitive to the one feature that would distinguish them. Neither AN6669 (mstA) nor AN4277 (mstC) is in this UniRef50 cluster.

{{figure:plot_3.png|caption=Paralogue control. Partitioning UniRef50_Q5B0S0 by 4-mer relatedness separates 144 close orthologues of MstE, none acidic at the TM1 position, from 126 distant paralogues, 113 of which are acidic. The right panel gives the taxonomic composition of the orthologue group.}}

{{figure:plot_4.png|caption=Fisher exact test on the orthologue versus paralogue acidic-residue partition (p = 6.7e-62), with the directional performance of the acidic-residue rule on the measured panel. PPV is 0.64; NPV is 1.00 but rests on five proteins of a single clade.}}

### Finding 5: The only measured filamentous fungal sugar porter is *A. niger* MstA, and it carries the Asp that MstE lacks

*A. niger* MstA was located through NCBI E-utilities as GenBank AAL89822.1, whose record carries `/gene="mstA"`, the authors vanKuyk, Diderich, MacCabe, Herrero and Ruijter, and the title "Aspergillus niger mstA encodes a sugar:H+ symporter", confirming identity with the characterised protein of [PMID: 14717659](https://pubmed.ncbi.nlm.nih.gov/14717659/). UniProt searches for *A. niger* mstA by gene name, by literature cross-reference and by EMBL accession all returned nothing usable, which is stated here rather than worked around silently.

That paper reports both the affinity and the mode on the same protein: "although able to transport D-fructose (K(m), 4.5+/-1.0 mM), D-xylose (K(m), 0.3+/-0.1 mM) and D-mannose (K(m), 60+/-20 microM), MSTA has a preference for D-glucose (K(m), 25+/-10 microM)", and "pH changes associated with sugar transport indicate that MSTA catalyses monosaccharide/H+ symport."

Adding it to the panel gives 19 porters with an experimentally measured mode. Within *A. nidulans* FGSC A4 the four relevant paralogues score as follows.

| Protein | Accession | Length | PANTHER | TM1 context | Residue | Mode evidence |
|---|---|---|---|---|---|---|
| MstA / AN6669 | Q5AYG1 | 534 | SF6 | GIFFGY**D**SGYING | Asp36 | GO:0005358 IDA from AspGD, needs verification |
| MstC / SorA / AN4277 | Q5B5A3 | 584 | SF91 | GIIFGY**D**TGQISG | Asp69 | none |
| ANIA_03357 | Q5B7X3 | 550 | SF91 | acidic | Asp67 | GO:0005351 IBA only |
| **MstE / AN5860** | **Q5B0S0** | **562** | **SF92** | **GFIFGY*S*TGQISG** | **Ser67** | **none** |

The within-genus comparison cuts both ways. It shows that the Asp state in *Aspergillus* is compatible with measured proton symport, so MstE's Ser is a real departure from the one congeneric protein whose mechanism is known. It also shows the discriminator cannot classify inside fungi, because every measured fungal uniporter carries the same Asp.

The consequence for curation is asymmetric. Asp in an *Aspergillus* sugar porter is uninformative, so the IBA-inherited GO:0005351 on MstC and ANIA_03357 rests on nothing residue-level. MstE lacks even that, and lacks it lineage-wide.

### Finding 6: The SF92 clade adds no transport-mode measurement; GLT-1's mode was never measured

The seed hypothesis asked specifically about *Neurospora crassa* GLT-1 and asked that one inference not be restated as several lines of support.

<i class="fa-solid fa-circle-xmark"></i> **GLT-1's transport mode was never measured.** The only functional characterisation reports a kinetic constant and nothing about energetics. [PMID: 28115989](https://pubmed.ncbi.nlm.nih.gov/28115989/): "Using RNA sequencing coupled with functional transport analyses, we assigned GLT-1 (Km = 18.42 ± 3.38 mM) and HGT-1/-2 (Km = 16.13 ± 0.95 and 98.97 ± 22.02 µM) to the low- and high-affinity glucose transport systems, respectively." No uncoupler, proton-flux, electrophysiological or membrane-potential measurement appears for GLT-1. The follow-up work addresses transcriptional control through RCO-3, COL-26 and CRE-1 ([PMID: 33509260](https://pubmed.ncbi.nlm.nih.gov/33509260/), [PMID: 36354936](https://pubmed.ncbi.nlm.nih.gov/36354936/)) rather than coupling. GLT-1 was first identified in a transcriptomic survey as "one glucose transporter GLT-1 (NCU01633)" ([PMID: 24581151](https://pubmed.ncbi.nlm.nih.gov/24581151/)), again without coupling data.

MstE and GLT-1 share a measured property (low-affinity glucose uptake in a filamentous fungus) and share the same gap. The clade cannot be used as independent support for proton coupling in MstE, because the clade's best-characterised member has exactly the same unmeasured property. Citing GLT-1 alongside the IBA annotation would restate a single inference as two lines of support.

The clade does strengthen one thing: the functional architecture. In both organisms a single low-affinity transporter carries the low-affinity component alongside separate high-affinity paralogues. [PMID: 24751997](https://pubmed.ncbi.nlm.nih.gov/24751997/): "Independent systems of high and low affinity effect glucose uptake in the filamentous fungus Aspergillus nidulans. Low-affinity uptake is known to be mediated by the product of the mstE gene", and "Overall, our data define MstC/SorA as a high-affinity glucose transporter expressed in germinating conidia, and MstA as a high-affinity glucose transporter that operates in vegetative hyphae under conditions of carbon limitation."

### Finding 7: The affinity-versus-mode association is a prior, not evidence

The seed hypothesis asked for the cases rather than the generalisation. Here are the fungal cases where both the affinity and the mode were measured on the same system.

| Organism / system | Affinity | Mode | Mode measured? | Citation |
|---|---|---|---|---|
| *C. intermedia* GXF1 | low, xylose K = 50 mM | facilitated diffusion | yes | [16402921](https://pubmed.ncbi.nlm.nih.gov/16402921/), [12702245](https://pubmed.ncbi.nlm.nih.gov/12702245/) |
| *D. hansenii*, glucose-grown | low | facilitated diffusion, CCCP-insensitive | yes | [10427054](https://pubmed.ncbi.nlm.nih.gov/10427054/) |
| *S. cerevisiae* HXT1 / HXT3 | low | facilitated diffusion | yes | [8318258](https://pubmed.ncbi.nlm.nih.gov/8318258/) |
| *C. intermedia* GXS1 | high, xylose Km 0.2 mM | H+ symport | yes | [16402921](https://pubmed.ncbi.nlm.nih.gov/16402921/) |
| *K. lactis* Frt1 | high, fructose Km 0.16 mM | H+ symport, medium alkalinisation | yes | [12677461](https://pubmed.ncbi.nlm.nih.gov/12677461/) |
| *A. niger* MstA | high, glucose Km 25 µM | H+ symport | yes | [14717659](https://pubmed.ncbi.nlm.nih.gov/14717659/) |
| *D. hansenii*, derepressed | high | H+ symport, CCCP-sensitive | yes | [10427054](https://pubmed.ncbi.nlm.nih.gov/10427054/) |
| <i class="fa-solid fa-scale-balanced"></i> *S. cerevisiae* HXT6 / HXT7 | **high**, glucose Km 1-2 mM | **facilitated diffusion** | yes | [8318258](https://pubmed.ncbi.nlm.nih.gov/8318258/) |
| *S. cerevisiae* trehalose, high-affinity | Km 4 mM | H+ symport | yes | [8647137](https://pubmed.ncbi.nlm.nih.gov/8647137/) |
| *S. cerevisiae* trehalose, low-affinity | Km > 100 mM | facilitated diffusion | yes | [8647137](https://pubmed.ncbi.nlm.nih.gov/8647137/) |
| *A. nidulans* MstE | low | **unmeasured** | no | [16418173](https://pubmed.ncbi.nlm.nih.gov/16418173/), [24751997](https://pubmed.ncbi.nlm.nih.gov/24751997/) |
| *A. nidulans* MstA, MstC | high | **unmeasured** | no | [24751997](https://pubmed.ncbi.nlm.nih.gov/24751997/) |
| *N. crassa* GLT-1 | low, Km 18.42 ± 3.38 mM | **unmeasured** | no | [28115989](https://pubmed.ncbi.nlm.nih.gov/28115989/) |

Low affinity goes with facilitated diffusion in **3 of 3** measured cases. High affinity goes with symport in only **5 of 6**, because *S. cerevisiae* HXT6 and HXT7 are kinetically high-affinity facilitators.

The association has a thermodynamic rationale: proton coupling buys concentrative uptake that is only worth its energetic cost when the substrate is scarce, and a low-affinity symporter would spend protons on a sugar the cell could take by diffusion. The evidence is still weak for annotating a single protein. Three low-affinity cases is a small sample, two of them are whole-cell systems rather than cloned proteins, and the dataset carries ascertainment bias because uncoupler sensitivity is usually tested on the high-affinity component. *S. cerevisiae* shows the reverse implication failing outright.

<i class="fa-solid fa-triangle-exclamation"></i> The correct use of this result is as a prior that makes facilitated diffusion the more plausible mode for MstE. It is not evidence that can carry a GO molecular function annotation. Treating the low-affinity correlation as mechanism is the error the seed hypothesis warns against, and this report does not make it.

{{figure:plot_5.png|caption=Consolidated calibration. Left, the TM1 discriminator across the full measured panel. Centre, the fungal subset, where all seven measured porters carry Asp regardless of mode. Right, the affinity-versus-mode contingency over the cases where both were measured.}}

### Finding 8: No position in the protein classifies mode in a way that applies to MstE

Rather than testing only the two positions the seed hypothesis names, every column of a GLUT1-anchored alignment of the full 20-protein panel was scored. Each member was globally aligned to GLUT1 (P11166) by the same validated Needleman-Wunsch procedure; the sanity check at column 29 returns GLUT1 N, XylE D, *A. niger* MstA D, MstE S, as expected. A column counts as a perfect separator when no member of either class has a gap there and the residue set of the 9 measured symporters is disjoint from that of the 10 measured uniporters.

**Exactly 2 of 492 columns qualify.**

| GLUT1 column | Symporter states | Uniporter states | MstE residue | MstE in either class? |
|---|---|---|---|---|
| 99 | A, G, I, S | F, M, N, V | **Trp134** | no |
| 348 | G, I, L, Q, T | A, C, F, M, S, V | **Tyr386** | no |

Against 10000 random reshufflings of the 9/10 class labels, the null separator count has mean 0.1 and 95th percentile 0, giving P(null >= 2) = 0.006. Two separators is more than chance. The canonical TM1 position (GLUT1 29) is not among them, because 5 of 10 measured uniporters carry the acidic residue there.

<i class="fa-solid fa-lightbulb"></i> This is the strongest form of the question the seed hypothesis asks: not whether the textbook discriminator works, but whether any position works. Two positions carry class information, and neither can be applied to MstE, because MstE carries a residue at each that no measured protein of either class carries. A data-driven classifier abstains on this query.

Two columns out of 492 is also a thin basis. With 9 versus 10 proteins, a pair of columns that happen to be disjoint is a weak signal rather than a mechanistic one. A purely taxonomic split of the same 19 proteins (bacteria plus plants plus alga, n = 7, versus animals plus protozoan plus fungi, n = 12) yields 5 separators, with zero overlap with the two mode separators.

{{figure:plot_6.png|caption=Unbiased scan of all 492 GLUT1-anchored alignment columns for positions separating the 9 measured symporters from the 10 measured uniporters, with the label-permutation null (P = 0.006) and the exact phylogeny-controlled enumeration within fungi.}}

### Finding 9: Within fungi the apparent mode signal is taxonomic distance

Restricting the panel to the 7 fungal porters with a measured mode (symporters GXS1 and *A. niger* MstA; uniporters HXT1, HXT6, HXT7, GAL2, GXF1) makes exact enumeration of all C(7,2) = 21 possible 2-versus-5 splits feasible.

The true split by transport mode gives **164** perfectly separating columns, the highest of the 21 (rank 1/21, exact p = 0.048). Taken alone, that looks like a mechanistic signal. Annotating each split by species composition removes that reading.

| Split (isolated pair) | Separators | Modes |
|---|---|---|
| GXS1 + *A. niger* MstA | 164 | symporter + symporter (the true mode split) |
| GXF1 + *A. niger* MstA | 78 | uniporter + symporter |
| GXF1 + GXS1 | 75 | uniporter + symporter |

The three splits that isolate two non-*Saccharomyces* proteins occupy the top three ranks, and two of the three mix transport modes, which a genuine mechanistic signal could not do. Mean separator count is 105.7 when both isolated proteins are non-*S. cerevisiae*, 21.9 when one is, and 11.3 when neither is. Spearman correlation between the number of non-*S. cerevisiae* proteins in the isolated pair and the separator count is rho = 0.578, p = 0.0061. Eight of the 21 splits give zero separators, all of them splits that break up the four near-identical *S. cerevisiae* paralogues.

<i class="fa-solid fa-circle-xmark"></i> The 164 columns are explained by the fact that four of the five fungal uniporters are *S. cerevisiae* paralogues. Within fungi there is no sequence position that tracks transport mode once the phylogenetic structure of the panel is controlled for. Combined with the result that all seven measured fungal porters carry the TM1 acidic residue, fungal sugar porter sequence carries essentially no usable information about proton coupling at the resolution of this panel.

{{figure:plot_7.png|caption=Phylogeny control. All 21 two-versus-five splits of the seven measured fungal porters, annotated by species composition. The three top-ranked splits are the three that isolate non-Saccharomyces proteins, and two of them mix transport modes, so the apparent mode signal is taxonomic.}}

### Finding 10: Every MstE residue named was verified against UniProt, and two position assignments were wrong

The seed hypothesis required that every MstE residue named be confirmed against the local UniProt record. That requirement did its job.

Q5B0S0 was retrieved programmatically: 562 residues, CRC64 DD78E8921D07009F, 12 annotated transmembrane helices at 51-69, 102-122, 129-148, 160-176, 188-207, 219-241, 310-332, 344-365, 372-389, 409-434, 446-468, 474-495. All 17 named residues were checked.

| Residue | Role | Context in Q5B0S0 | Topology | Verified |
|---|---|---|---|---|
| Ser67 | TM1 proton donor/acceptor position | GFIFGY**S**TGQISG | inside TM1 (51-69) | <i class="fa-solid fa-circle-check"></i> |
| Ala119 | A-motif | VAA**P**IADRIGRK | inside TM2 (102-122) | <i class="fa-solid fa-circle-check"></i> |
| Asp123, Arg124, Gly126, Arg127, Lys128 | A-motif charge pair | VAAPIA**D**R**I**G**RK**LSMS | cytoplasmic loop after TM2 | <i class="fa-solid fa-circle-check"></i> |
| Pro242, Glu243, Ser244, Pro245, Arg246 | PESPR motif | FL**PESPR**YAYR | immediately after TM6 (219-241) | <i class="fa-solid fa-circle-check"></i> |
| Glu366, Arg370, Arg371 | C-domain charge partner | PGLYIV**E**HFG**RR**ASLMV | between TM8 (344-365) and TM9 (372-389) | <i class="fa-solid fa-circle-check"></i> |
| **Trp134** | unbiased-scan separator, GLUT1 99 | KLSMSF**W**SIIHIV | TM3 region (129-148) | <i class="fa-solid fa-circle-check"></i> corrected |
| **Tyr386** | unbiased-scan separator, GLUT1 348 | WMAICF**Y**IWASVG | TM9 region (372-389) | <i class="fa-solid fa-circle-check"></i> corrected |

<i class="fa-solid fa-triangle-exclamation"></i> **Self-correction.** Two positions reported in iteration 4 as the unbiased-scan separators were wrong. I reported **Trp94** and **Tyr337**; verification showed Q5B0S0 position 94 is Val and position 337 is Ser. The error came from counting non-gap characters in a GLUT1-anchored alignment row, which silently drops MstE's insertions relative to GLUT1 and so undercounts. Re-mapping through the full pairwise alignment, which keeps insertions, gives the corrected positions **Trp134** and **Tyr386**. The residue identities (Trp, Tyr) and the conclusion are unchanged. 17 of 17 named residues now match the record exactly.

No amount of internal consistency checking would have caught this. Only the check against the external record did.

One topology detail supports the mechanistic reading: Ser67 sits inside the annotated TM1 helix, which is where a proton donor/acceptor would have to be, so its absence is at the mechanistically relevant location rather than in a loop. The A-motif residues sit in the cytoplasmic loop after TM2 and the PESPR motif immediately after TM6, both as expected for a canonical sugar porter.

---

## Mechanistic model and interpretation

The question is whether MstE couples D-glucose movement to the proton-motive force or lets glucose run down its own gradient. The structural basis of the distinction in this family is well described: a protonatable carboxylate in TM1 accepts and releases a proton in phase with the rocker-switch alternating-access cycle, and the A-motif salt-bridge network between the N- and C-terminal halves sets the conformational energetics of that cycle. MstE has the second feature intact and the first absent.

```dot
digraph mste {
  rankdir=TB;
  "MstE Q5B0S0\n562 aa, 12 TM, SF92" -> "TM1 position 67\ncarries Ser, not Asp";
  "MstE Q5B0S0\n562 aa, 12 TM, SF92" -> "A-motif complete\nD123 R124 G126 R127 K128";
  "MstE Q5B0S0\n562 aa, 12 TM, SF92" -> "Low-affinity glucose\nuptake component";

  "TM1 position 67\ncarries Ser, not Asp" -> "Lineage-wide loss\n0/144 orthologues acidic\nFisher p=6.7e-62";
  "Lineage-wide loss\n0/144 orthologues acidic\nFisher p=6.7e-62" -> "XylE-type proton\ncoupling mechanism\nis absent";

  "A-motif complete\nD123 R124 G126 R127 K128" -> "Specificity 0\nin measured panel" [style=dashed];
  "Specificity 0\nin measured panel" -> "No information\nabout mode";

  "Low-affinity glucose\nuptake component" -> "3/3 measured low-affinity\nfungal systems facilitate" [style=dashed];
  "3/3 measured low-affinity\nfungal systems facilitate" -> "Prior favouring\nfacilitated diffusion" [style=dashed];

  "XylE-type proton\ncoupling mechanism\nis absent" -> "Mode unresolved\nno measurement exists";
  "No information\nabout mode" -> "Mode unresolved\nno measurement exists";
  "Prior favouring\nfacilitated diffusion" -> "Mode unresolved\nno measurement exists" [style=dashed];

  "Mode unresolved\nno measurement exists" -> "GO:0005351 (IBA)\nnot supported, drop";
  "Mode unresolved\nno measurement exists" -> "GO:0055056 (IDA)\nmode-neutral, retain";
}
```

Three lines converge on the same place. The sequence does not carry the symport mechanism, so the inherited symport term has no structural footing. The sequence also does not carry a uniporter signature, so nothing positive can be substituted. The kinetic prior leans towards facilitated diffusion without reaching annotation strength. The protein's mode is an open experimental question with a leaning answer.

The asymmetry between "mechanism absent" and "mode determined" is the whole point. Proton coupling in MFS carriers is not exclusively dependent on a TM1 carboxylate; other members of the superfamily use different protonatable residues at other positions. Ruling out the XylE route does not rule out every route. That is why the verdict on the mechanism is unresolved and not refuted.

---

## Evidence matrix

| Citation | Evidence type | Stance | Claim tested | Key finding | Context | Confidence and limitations |
|---|---|---|---|---|---|---|
| [PMID: 28617850](https://pubmed.ncbi.nlm.nih.gov/28617850/) | Structural/computational plus biochemical validation | Refutes the discriminator | A single TM1 residue determines mode | "multiple residue substitutions are required to produce the thermodynamic and functional distinction between XylE and GLUT1" | XylE/GLUT1, simulation plus experimental validation | High. Addresses the exact residue pair used as the discriminator |
| [PMID: 16402921](https://pubmed.ncbi.nlm.nih.gov/16402921/) | Direct assay | Qualifies | Measured modes for a matched fungal pair | GXF1 facilitator, GXS1 symporter, both carry Asp at the XylE-27 equivalent | *C. intermedia*, cloned genes | High for mode; the Asp scoring is this analysis |
| [PMID: 14717659](https://pubmed.ncbi.nlm.nih.gov/14717659/) | Direct assay | Qualifies | Mode and affinity of a filamentous fungal porter | "pH changes associated with sugar transport indicate that MSTA catalyses monosaccharide/H+ symport"; glucose Km 25 ± 10 µM | *A. niger* MstA, heterologous expression | High. The one filamentous fungal calibration point; it carries Asp36, MstE does not |
| [PMID: 24751997](https://pubmed.ncbi.nlm.nih.gov/24751997/) | Mutant phenotype plus kinetics | Qualifies | MstE carries low-affinity uptake; MstA/MstC carry high affinity | "Low-affinity uptake is known to be mediated by the product of the mstE gene"; MstA and MstC are high-affinity | *A. nidulans* | High for affinity and expression. Reports no energetics for any of the three |
| [PMID: 16418173](https://pubmed.ncbi.nlm.nih.gov/16418173/) | Mutant phenotype plus localization | Background | MstE identity, regulation, localization | Deletion abolishes low-affinity kinetics; MstE-sGFP at the periphery; CreA-dependent | *A. nidulans* conidia and hyphae | High. Stated in the seed as already recorded; no mode measurement |
| [PMID: 28115989](https://pubmed.ncbi.nlm.nih.gov/28115989/) | Direct assay, kinetics only | Refutes clade support | Is GLT-1's mode measured? | Km = 18.42 ± 3.38 mM assigned to the low-affinity system; no energetics reported | *N. crassa*, heterologous transport analyses | High. The absence of a coupling measurement is the finding |
| [PMID: 24581151](https://pubmed.ncbi.nlm.nih.gov/24581151/) | Computational, transcriptomic | Qualifies | GLT-1 identification | "one glucose transporter GLT-1 (NCU01633)" identified and characterized for substrate | *N. crassa* RNA-seq | Moderate. Substrate only, no coupling |
| [PMID: 33509260](https://pubmed.ncbi.nlm.nih.gov/33509260/) | Mutant phenotype, transcriptional | Background | Regulation of the dual-affinity system | RCO-3/COL-26 module controls glt-1, hgt-1, hgt-2 | *N. crassa* | High for regulation, irrelevant to coupling |
| [PMID: 36354936](https://pubmed.ncbi.nlm.nih.gov/36354936/) | Mutant phenotype | Background | CCR control of glucose transporter genes | glt-1 and hgt-1 upregulated in the cre-1 mutant | *N. crassa* | High for regulation, irrelevant to coupling |
| [PMID: 12702245](https://pubmed.ncbi.nlm.nih.gov/12702245/) | Direct assay | Qualifies | Low-affinity fungal system mode | "low-affinity transport system (K = 50 mM) appeared to operate through a facilitated-diffusion mechanism"; high-affinity xylose/proton symport Km 0.2 mM | *C. intermedia* PYCC 4715 | High. One of the 3 low-affinity measured cases |
| [PMID: 10427054](https://pubmed.ncbi.nlm.nih.gov/10427054/) | Direct assay | Qualifies | Paired low/high affinity modes | "Glucose and xylose were transported by cells grown on glucose via a specific low-affinity facilitated diffusion system"; derepressed high-affinity systems CCCP-sensitive | *D. hansenii*, whole cells | Moderate. Whole-cell system, not a cloned protein |
| [PMID: 8318258](https://pubmed.ncbi.nlm.nih.gov/8318258/) | Direct assay with review-level synthesis | Competing | Does high affinity imply symport? | Yeast monosaccharide transporters "act by a facilitated diffusion mechanism" with both high- and low-affinity kinetic components | *S. cerevisiae* | High. The counterexample that breaks the converse |
| [PMID: 12677461](https://pubmed.ncbi.nlm.nih.gov/12677461/) | Direct assay | Qualifies | High-affinity fungal symport | Frt1 Km 0.16 ± 0.02 mM; "Uptake of fructose was accompanied by an initial alkalization of the medium, indicating a proton-coupled uptake mechanism" | *K. lactis* | High |
| [PMID: 8647137](https://pubmed.ncbi.nlm.nih.gov/8647137/) | Direct assay | Qualifies | Non-hexose control on affinity versus mode | "a high-affinity H+-trehalose symporter (Km = 4 mM), and a low-affinity transport activity (Km > 100 mM) that could be a facilitated diffusion process" | *S. cerevisiae* | Moderate. The low-affinity assignment is hedged in the source |
| This analysis, computed | Structural/evolutionary, computational | Refutes the hypothesis that sequence can decide | Calibrated discriminator performance | TM1 sensitivity 9/9, specificity 5/10; A-motif specificity 0; 2/492 columns separate and MstE is in neither class; orthologue loss 0/144 versus 113/126, Fisher p = 6.7e-62 | 20-protein panel, UniRef50_Q5B0S0, UniProt Q5B0S0 | Moderate to high. Alignment validated against 3 literature anchors; all 17 named residues verified; panel size limits the unbiased scan |

---

## GO curation implications

<i class="fa-solid fa-triangle-exclamation"></i> All items below are leads requiring curator verification, not curation decisions.

| GO term | Current state on Q5B0S0 | Recommended lead | Reason |
|---|---|---|---|
| GO:0005351 carbohydrate:proton symporter activity (MF) | IBA, GO_Central | <i class="fa-solid fa-circle-xmark"></i> **Do not apply. Remove or mark unsupported.** | Asserts a transport mode never measured in this protein. The structural basis of the asserted mechanism is absent at the verified residue Ser67 and absent lineage-wide. The discriminator that would support it has specificity 0.50 overall and zero resolving power within fungi |
| GO:0055056 D-glucose transmembrane transporter activity (MF) | IDA, AspGD | <i class="fa-solid fa-circle-check"></i> **Retain as the primary molecular function.** | Mode-neutral, directly supported by the deletion kinetics ([PMID: 16418173](https://pubmed.ncbi.nlm.nih.gov/16418173/), [PMID: 24751997](https://pubmed.ncbi.nlm.nih.gov/24751997/)). The most informative MF the evidence supports |
| GO:0015578 mannose transmembrane transporter activity (MF) | IDA | Retain, verify the source assay | Mode-neutral; verification of the originating experiment is a separate question |
| GO:0005358 high-affinity D-glucose:proton symporter activity (MF) | IDA on *A. nidulans* MstA (Q5AYG1), not on MstE | <i class="fa-solid fa-circle-question"></i> **Separate lead: verify the reference.** | [PMID: 24751997](https://pubmed.ncbi.nlm.nih.gov/24751997/) reports affinity and expression for MstA and MstC but no uncoupler, pH-shift or electrophysiological measurement. The symport claim may be a carry-over from the measured *A. niger* orthologue ([PMID: 14717659](https://pubmed.ncbi.nlm.nih.gov/14717659/)) |
| GO:0005351 on ANIA_03357 (Q5B7X3) | IBA | <i class="fa-solid fa-circle-question"></i> Flag as the same propagation issue | The identical IBA term reaches a protein that carries the acidic residue and one that does not, so the term is insensitive to the distinguishing feature |
| GO:1904659 glucose transmembrane transport (BP) | IDA/IMP where present | Retain | Mode-neutral, supported by the deletion phenotype |
| GO:0005886 plasma membrane (CC) | IDA | Retain | MstE-sGFP peripheral fluorescence ([PMID: 16418173](https://pubmed.ncbi.nlm.nih.gov/16418173/)) |

**The explicit statement the seed hypothesis asked for:** the transport mode cannot be determined from sequence, and the inherited carbohydrate:proton symporter activity should not be applied to MstE. No proton symporter molecular function term is proposed, because the analysis does not support proton coupling in this protein specifically.

**What this report does not do.** It does not convert the Ser67 finding into a facilitated-diffusion annotation. No uniporter-specific term is proposed as a mode-specifying substitute. A residue-pattern prediction is not a transport-mode annotation in either direction. The low-affinity correlation is reported as a prior and is not used as mechanism. "Protein binding" is not recommended anywhere, since GO:0055056 is a more informative supported term.

---

## Mechanistic scope

The direct molecular activity under test is the movement of D-glucose across the plasma membrane by MstE, and specifically whether that movement is thermodynamically coupled to the inward proton gradient.

**Direct gene-product activity, supported.** MstE transports D-glucose across the plasma membrane. The deletion abolishes the low-affinity component of glucose uptake kinetics ([PMID: 16418173](https://pubmed.ncbi.nlm.nih.gov/16418173/)), and MstE-sGFP fluorescence at the periphery of conidia and hyphae places the protein where plasma-membrane transport happens. Residue 67 sits inside annotated TM1, within the translocation pathway.

**Direct activity, unmeasured.** The coupling stoichiometry, the direction of net proton flux during turnover, the sensitivity of uptake to protonophores, and the electrogenicity of the transport cycle. None of these has been measured for MstE.

**Downstream and inferred, kept separate.** The absence of a morphological phenotype in the deletion is a whole-organism observation and says nothing about coupling. CreA-dependent expression under repressing carbon sources is regulatory, constraining when MstE is present rather than how it works. The substitution of the low-affinity component by a high-affinity system in the deletion strain is a compensatory physiological response, not a property of MstE. The low-affinity kinetic constant is a property of the transport cycle but does not fix its energetics, as *S. cerevisiae* HXT6 and HXT7 demonstrate.

**Evolutionary inference, explicitly labelled as such.** The lineage-wide loss of the TM1 carboxylate is a statement about 144 sequences, not a measurement on one protein. It licenses "the XylE mechanism is not available to this subfamily" and does not license "this protein is a uniporter".

---

## Conflicts and alternatives

<i class="fa-solid fa-scale-balanced"></i> **The within-genus comparison argues both ways.** *A. niger* MstA, the one filamentous fungal porter with a measured mode, is a symporter carrying Asp36 in essentially the same TM1 context as MstE's Ser67 ([PMID: 14717659](https://pubmed.ncbi.nlm.nih.gov/14717659/)). That makes MstE's Ser a real departure. The same comparison shows the Asp state carries no classifying power, since every measured fungal uniporter has it.

**Database carry-over, two instances.** The GO:0005358 IDA on *A. nidulans* MstA (Q5AYG1) is the sharper one: the cited *A. nidulans* work reports affinity and expression, not energetics, so the proton symporter element of that term may have been imported from the *A. niger* measurement. The GO:0005351 IBA reaching both MstE (Ser67) and ANIA_03357 (Asp67) is the second: a phylogenetic term propagating indifferently to sequences that differ at the one residue the term's mechanism depends on.

**Paralogue confusion, corrected during the run.** UniRef50_Q5B0S0 contains two populations. On a first reading the Asp-carrying members looked like close relatives, which would have made MstE an isolated substitution within an otherwise acidic group. The 4-mer relatedness control showed those members are a distant paralogous group (median Jaccard 0.056 versus 0.265), reversing the interpretation.

**Phylogenetic confound, detected and controlled.** Within fungi, a 164-column separation that exactly matches the mode split looks compelling until the species composition is annotated. Four of five fungal uniporters are *S. cerevisiae* paralogues, so splits that keep them together produce long diagnostic-looking lists regardless of mode. Two of the three top-ranked splits mix modes.

**Alternative mechanism not excluded.** MFS proton coupling does not require a TM1 carboxylate specifically. Other superfamily members protonate residues at other positions. Ruling out the XylE route is narrower than ruling out proton coupling. This is the main reason the verdict is unresolved.

**Alternative that the data cannot distinguish.** MstE could be a facilitator, a proton symporter using a non-canonical donor, or a carrier whose coupling depends on conditions (pH, membrane potential, substrate concentration). Nothing in sequence separates these.

**Residue-numbering artefact, found and fixed.** Two positions reported mid-run (Trp94, Tyr337) were wrong by the size of MstE's insertions relative to GLUT1. Verification against Q5B0S0 caught it; the corrected positions are Trp134 and Tyr386.

---

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> **Panel size.** Nineteen proteins with a measured mode, of which 7 are fungal and 4 of those are *S. cerevisiae* paralogues. The effective number of independent fungal observations is closer to 3 or 4 than to 7. The unbiased scan's two separating columns rest on a 9-versus-10 split, which is thin. The permutation null (P = 0.006) says two columns is more than chance, not that two columns are mechanistic.

**Twilight-zone identity.** Pairwise identity to XylE across the panel is 22-34%. Every equivalence depends on the alignment being right at that position. The method was validated by exact recovery of GLUT1 N29, XylE D27, HUP1 D44 and AtSTP10 D42, which is the strongest available check, but it is a check on four positions rather than on the whole alignment.

**Structure not used directly.** No experimental structure of MstE exists, and this analysis used sequence alignment rather than structural superposition. A structure-based alignment, or an AlphaFold model superposed on XylE and GLUT1, would test the TM1 equivalence independently of sequence alignment. This was not run.

**Ascertainment bias in the affinity-versus-mode cases.** Protonophore sensitivity is usually tested on the high-affinity component, so measured low-affinity symporters may be under-represented in the literature. Two of the three low-affinity cases are whole-cell systems rather than cloned proteins.

### Specific gaps that matter for curation

| Gap | What was checked | Why it matters | What would resolve it |
|---|---|---|---|
| MstE's actual transport mode | All of PubMed for MstE energetics; nothing found. The seed confirms none exists | This is the whole question. Everything else is inference | A protonophore or medium-alkalinisation assay on MstE |
| Whether a non-TM1 proton donor exists in MstE | The unbiased 492-column scan found no mode-associated position applicable to MstE | If MstE protonates a different residue, no TM1 Asp is not no symport | Structure-based pKa calculation on an MstE model, plus mutagenesis of candidate buried carboxylates |
| Provenance of GO:0005358 IDA on *A. nidulans* MstA | [PMID: 24751997](https://pubmed.ncbi.nlm.nih.gov/24751997/) reports Km and expression, no energetics | If the term is an orthologue carry-over it should be corrected independently of the MstE decision | Curator check of the AspGD annotation's source reference and figure |
| Whether MstE's Ser67 is functionally substituting | Sequence only: 118 Ser, 25 Ala across 144 orthologues | Ser is polar and could in principle join a hydrogen-bond network, though it cannot be protonated and deprotonated like a carboxylate | S67D and S67N substitutions in MstE, assayed for uptake and for proton flux |
| *N. crassa* GLT-1 mode | [PMID: 28115989](https://pubmed.ncbi.nlm.nih.gov/28115989/) reports Km only | The clade's best-characterised member would calibrate SF92 directly | A CCCP-sensitivity assay on GLT-1 in a heterologous host |
| Whether the SF6/SF91/SF92 split tracks mode | Scored *A. nidulans* MstA (SF6, D36), MstC (SF91, D69), ANIA_03357 (SF91, D67), MstE (SF92, S67) | Only MstE's subfamily lacks the residue; a mode measurement on any SF92 member would be informative far beyond MstE | Mode measurement on any SF92 protein |

---

## Proposed follow-up experiments and discriminating tests

<i class="fa-solid fa-flask"></i> **1. Medium alkalinisation on glucose addition.** Express MstE in an *S. cerevisiae* hxt-null strain, starve for energy, add D-glucose and record external pH. This is the assay that established *A. niger* MstA as a symporter ([PMID: 14717659](https://pubmed.ncbi.nlm.nih.gov/14717659/)) and Frt1 in *K. lactis* ([PMID: 12677461](https://pubmed.ncbi.nlm.nih.gov/12677461/)). A symporter alkalinises the medium; a facilitator does not. This single experiment would settle the question and make everything in this report unnecessary.

<i class="fa-solid fa-flask"></i> **2. Protonophore sensitivity.** Measure labelled glucose uptake by MstE with and without CCCP or DNP. Symport collapses with the proton-motive force; facilitated diffusion does not. This is how the *D. hansenii* high- and low-affinity systems were distinguished ([PMID: 10427054](https://pubmed.ncbi.nlm.nih.gov/10427054/)). Run it against *A. nidulans* MstA in the same host as a positive control, since MstA's own mode is itself unverified in *A. nidulans*.

<i class="fa-solid fa-vial"></i> **3. Accumulation above the external concentration.** A symporter concentrates its substrate against its gradient; a facilitator equilibrates. Measure steady-state intracellular versus external concentration of a non-metabolisable glucose analogue.

<i class="fa-solid fa-heart-pulse"></i> **4. Two-electrode voltage clamp in *Xenopus* oocytes.** Proton-coupled sugar transport is electrogenic and generates a substrate-dependent inward current. This is the direct physical measurement and distinguishes modes without relying on metabolic context.

<i class="fa-solid fa-dna"></i> **5. Reciprocal substitution.** Make MstE S67D and test whether it gains proton coupling; make *A. niger* MstA D36S or D36N and test whether it loses it. If D36S abolishes symport in MstA but S67D does not confer it in MstE, the TM1 residue is necessary but not sufficient, which is what [PMID: 28617850](https://pubmed.ncbi.nlm.nih.gov/28617850/) concluded for XylE and GLUT1. This test connects the computational finding here to a mechanism.

<i class="fa-solid fa-magnifying-glass"></i> **6. Structure-based re-anchoring.** Superpose an AlphaFold model of Q5B0S0 on XylE and GLUT1 structures and confirm the TM1 equivalence structurally rather than by sequence alignment. Compute pKa values for all buried ionisable residues in the model to look for an alternative proton donor. This is cheap, needs no bench work, and would close the alternative-mechanism gap.

---

## Curation leads

<i class="fa-solid fa-triangle-exclamation"></i> Each item below is a lead for a curator to verify, not an applied decision.

### Lead 1: GO:0005351 on Q5B0S0 should not be applied

**Action change:** from accepted IBA to removed or marked unsupported.
**Grounds:** no measurement of proton coupling exists for MstE; the structural basis of the asserted mechanism is absent at the verified residue Ser67 inside TM1 (51-69) and absent across 144 orthologues; the discriminator that would support the inference has specificity 0.50 overall and no resolving power within fungi.
**References to cite for the absence of measurement:** [PMID: 16418173](https://pubmed.ncbi.nlm.nih.gov/16418173/) and [PMID: 24751997](https://pubmed.ncbi.nlm.nih.gov/24751997/), neither of which reports energetics.

### Lead 2: GO:0055056 is the most informative supported molecular function

**Action:** retain as primary.
**Snippet to verify** ([PMID: 24751997](https://pubmed.ncbi.nlm.nih.gov/24751997/)): "Independent systems of high and low affinity effect glucose uptake in the filamentous fungus Aspergillus nidulans. Low-affinity uptake is known to be mediated by the product of the mstE gene."

### Lead 3: verify the GO:0005358 IDA on *A. nidulans* MstA (Q5AYG1)

**Question for the curator:** does the AspGD source for this IDA contain a pH-shift, uncoupler or electrophysiological measurement on *A. nidulans* MstA, or was the proton symporter element imported from the *A. niger* orthologue?
**Snippet to verify on the *A. niger* side** ([PMID: 14717659](https://pubmed.ncbi.nlm.nih.gov/14717659/)): "pH changes associated with sugar transport indicate that MSTA catalyses monosaccharide/H+ symport."
**Snippet to check against on the *A. nidulans* side** ([PMID: 24751997](https://pubmed.ncbi.nlm.nih.gov/24751997/)): "Overall, our data define MstC/SorA as a high-affinity glucose transporter expressed in germinating conidia, and MstA as a high-affinity glucose transporter that operates in vegetative hyphae under conditions of carbon limitation."

### Lead 4: flag the same IBA propagation on ANIA_03357 (Q5B7X3)

The identical GO:0005351 IBA reaches Q5B7X3 (Asp67, PTHR48022:SF91) and Q5B0S0 (Ser67, SF92). A phylogenetic term that propagates indifferently across the residue its mechanism requires is worth flagging to GO_Central.

### Lead 5: do not cite *N. crassa* GLT-1 as clade support for symport

**Snippet to verify** ([PMID: 28115989](https://pubmed.ncbi.nlm.nih.gov/28115989/)): "Using RNA sequencing coupled with functional transport analyses, we assigned GLT-1 (Km = 18.42 ± 3.38 mM) and HGT-1/-2 (Km = 16.13 ± 0.95 and 98.97 ± 22.02 µM) to the low- and high-affinity glucose transport systems, respectively."
This is an affinity measurement. The paper reports no coupling data for GLT-1.

### Lead 6: do not use the low-affinity kinetics as mechanism

**Counterexample snippet to verify** ([PMID: 8318258](https://pubmed.ncbi.nlm.nih.gov/8318258/)): "Yeast cells show two transporters for monosaccharides, the so-called glucose and galactose transporters that act by a facilitated diffusion mechanism. In the case of glucose transport, which also acts upon D-fructose and D-mannose, two components with high- and low-affinity constants have been identified kinetically."
High affinity does not imply proton symport in *S. cerevisiae*, which breaks the converse of the association.

### Suggested experiments to record against the gene

Medium alkalinisation on glucose addition in an hxt-null host; CCCP sensitivity of MstE-mediated uptake; MstE S67D and *A. niger* MstA D36S reciprocal substitutions.

---

## Provenance

Every number in this report comes from code that was executed, with the output retained. No figure was drawn to imply an analysis that was not run.

| File | Contents |
|---|---|
| `panel_TM1_discriminator.csv` | 22 proteins: accession, measured mode, lineage, residue at the TM1 position, position number, sequence context, literature anchor, anchor check, acidic flag |
| `msa_refanchored_GLUT1columns.csv` | The 20 x 492 GLUT1-anchored alignment matrix used for the unbiased scan |
| `panel_metadata.csv` | Protein, accession, measured mode, lineage |
| `mode_separating_columns.csv` | GLUT1 position, symporter states, uniporter states, MstE residue, MstE class assignment |
| `fungal_split_enumeration.csv`, `fungal_split_enumeration_annotated.csv` | All 21 two-versus-five splits with separator counts, species composition and modes |
| `affinity_vs_mode_cases.csv` | 13 rows: organism, system, affinity, mode, whether the mode was measured, PMID, whether it fits the rule |
| `mstE_residue_verification.csv` | 17 rows: claimed residue, role, position, expected, observed in Q5B0S0, verified flag, context, topology |
| `evidence_matrix.csv` | 15 rows, the evidence matrix above in tabular form |
| `go_decision_table.csv` | 8 rows, the GO decision table above in tabular form |
| `plot_1.png` to `plot_7.png` | All generated by executed code, embedded above |

**Methods actually used.** Needleman-Wunsch global alignment, BLOSUM62, affine gaps (open -11, extend -1), hand-implemented because Biopython is unavailable in the executor. Alignment validated by exact recovery of GLUT1 N29, XylE D27, HUP1 D44 and AtSTP10 D42. Reference-anchored multiple alignment built by aligning each panel member pairwise to GLUT1, so columns are GLUT1 residue positions. Perfect-separator scan over all 492 columns with a 10000-draw label-permutation null. Exact enumeration of all C(7,2) = 21 fungal splits as a phylogeny control, with Spearman correlation against species composition. UniRef50 cluster retrieved in full through the UniProtKB stream endpoint; ortholog/paralog partition by 4-mer Jaccard similarity at threshold 0.15, tested by Fisher exact and Mann-Whitney. All MstE residues verified against the retrieved UniProt Q5B0S0 JSON record including its transmembrane feature annotations.

**Tools that could not be accessed programmatically, stated plainly.** Biopython is not installed in the executor, so the alignment was hand-implemented. UniProt searches for *A. niger* mstA by gene name (`gene:mstA AND taxonomy_id:5061`), by literature cross-reference (`lit_pubmed:14717659`) and by EMBL accession (`xref:embl-AJ495634`) all returned nothing; the protein was located through NCBI E-utilities as GenBank AAL89822.1 instead. The UniProt stream endpoint rejects queries with roughly 150 OR'd accessions (HTTP 400) and the UniRef members FASTA endpoint returns HTTP 400, so bulk retrieval used `uniref_cluster_50:` as a UniProtKB stream query. No structure prediction or structural superposition was run.


## Artifacts

- [OpenScientist final report](openscientist_artifacts/final_report.html)
- [OpenScientist final report](openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](openscientist_artifacts/provenance.json)
- [OpenScientist affinity vs mode cases](openscientist_artifacts/provenance_affinity_vs_mode_cases.csv)
- [OpenScientist evidence matrix](openscientist_artifacts/provenance_evidence_matrix.csv)
- [OpenScientist fungal split enumeration](openscientist_artifacts/provenance_fungal_split_enumeration.csv)
- [OpenScientist fungal split enumeration annotated](openscientist_artifacts/provenance_fungal_split_enumeration_annotated.csv)
- [OpenScientist go decision table](openscientist_artifacts/provenance_go_decision_table.csv)
- [OpenScientist mode separating columns](openscientist_artifacts/provenance_mode_separating_columns.csv)
- [OpenScientist msa refanchored GLUT1columns](openscientist_artifacts/provenance_msa_refanchored_GLUT1columns.csv)
- [OpenScientist mstE residue verification](openscientist_artifacts/provenance_mstE_residue_verification.csv)
- [OpenScientist panel TM1 discriminator](openscientist_artifacts/provenance_panel_TM1_discriminator.csv)
- [OpenScientist panel metadata](openscientist_artifacts/provenance_panel_metadata.csv)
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

## Reference Validation

Checked with `linkml-reference-validator` 0.9.1.

| Outcome | Count |
| --- | --- |
| References checked | 14 |
| Resolved | 13 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 13 |
| On topic | 1 |
| Off topic | 1 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:16402921` (7 mentions) - Identifier did not resolve to a record

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:24581151` (5 mentions) - Transcriptional comparison of the filamentous fungus Neurospora crassa growing on three major monosaccharides D-glucose, D-xylose and L-arabinose.
  - shared terms: glucose

Weighed against this report's own most characteristic terms: `mste`, `residue`, `mode`, `proton`, `tm1`, `measured`, `msta`, `class`, `protein`, `symporter`, `transport`, `sequence`, `q5b0s0`, `coupling`, `mechanism`, `niger`, `fa-solid`, `glucose`, `symport`, `carrie`.