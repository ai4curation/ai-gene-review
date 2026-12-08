---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-11-28T23:20:40.023630'
end_time: '2026-11-29T00:02:48.886996'
duration_seconds: 2528.86
template_file: templates/gene_hypothesis_deep_research.md
template_variables:
  organism: human
  gene: KCNJ6
  gene_symbol: KCNJ6
  uniprot_accession: P48051
  taxon_id: NCBITaxon:9606
  taxon_label: Homo sapiens
  focus_type: core_function
  hypothesis_slug: core-function-kcnj6-girk2-is-expressed-and-functional-in-human-adipocytes-or-adipocyte-precursor
  hypothesis_text: KCNJ6/GIRK2 is expressed and functional in human adipocytes or
    adipocyte precursors, so that the generalized lipodystrophy of Keppen-Lubinsky
    syndrome arises cell-autonomously in adipose tissue rather than secondarily through
    hypothalamic or autonomic neurons that express GIRK2
  term_context: No specific term context supplied.
  reference_context: No specific reference context supplied.
  source_file: genes/human/KCNJ6/KCNJ6-ai-review.yaml
  source_selector: free-text
  source_context_yaml: "hypothesis: KCNJ6/GIRK2 is expressed and functional in human\
    \ adipocytes or adipocyte precursors, so that\n  the generalized lipodystrophy\
    \ of Keppen-Lubinsky syndrome arises cell-autonomously in adipose tissue\n  rather\
    \ than secondarily through hypothalamic or autonomic neurons that express GIRK2\n\
    focus_type: core_function\ncontext: []\nreference_id: []"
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
    max_iterations: 3
    use_hypotheses: false
    investigation_mode: autonomous
    poll_interval: 30
    timeout: 7200
provider_instance_url: https://www.openscientist.io
provider_job_id: 8b2daa2c-250d-48c8-9a1a-2c234b9e8ad9
provider_job_url: https://www.openscientist.io/job/8b2daa2c-250d-48c8-9a1a-2c234b9e8ad9
run_metadata:
  job_id: 8b2daa2c-250d-48c8-9a1a-2c234b9e8ad9
citation_count: 24
reference_validation:
  total_references: 24
  verified: 24
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 6
  quotes_valid: 6
  relevance_assessed: 24
  on_topic: 6
  validator_version: 0.3.1rc1
artifact_count: 21
artifact_sources:
  openscientist_artifacts_zip: 21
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
- filename: provenance_cellxgene_adipose_celltypes_KCNJ6.csv
  path: openscientist_artifacts/provenance_cellxgene_adipose_celltypes_KCNJ6.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist cellxgene adipose celltypes KCNJ6
- filename: provenance_cellxgene_adipose_fisher_KCNJ6.csv
  path: openscientist_artifacts/provenance_cellxgene_adipose_fisher_KCNJ6.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist cellxgene adipose fisher KCNJ6
- filename: provenance_cellxgene_wmg_KCNJ6_panel_all_tissues.csv
  path: openscientist_artifacts/provenance_cellxgene_wmg_KCNJ6_panel_all_tissues.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist cellxgene wmg KCNJ6 panel all tissues
- filename: provenance_evidence_matrix_KCNJ6_adipocyte_hypothesis.csv
  path: openscientist_artifacts/provenance_evidence_matrix_KCNJ6_adipocyte_hypothesis.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist evidence matrix KCNJ6 adipocyte hypothesis
- filename: provenance_go_decision_table_KCNJ6.csv
  path: openscientist_artifacts/provenance_go_decision_table_KCNJ6.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist go decision table KCNJ6
- filename: provenance_gtex_KCNJ6_persample_summary.csv
  path: openscientist_artifacts/provenance_gtex_KCNJ6_persample_summary.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gtex KCNJ6 persample summary
- filename: provenance_gtex_bulk_medianTPM_KCNJ6_panel.csv
  path: openscientist_artifacts/provenance_gtex_bulk_medianTPM_KCNJ6_panel.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gtex bulk medianTPM KCNJ6 panel
- filename: provenance_gtex_snrnaseq_KCNJ6_panel.csv
  path: openscientist_artifacts/provenance_gtex_snrnaseq_KCNJ6_panel.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gtex snrnaseq KCNJ6 panel
- filename: provenance_gtex_snrnaseq_celltype_KCNJ6_panel.csv
  path: openscientist_artifacts/provenance_gtex_snrnaseq_celltype_KCNJ6_panel.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gtex snrnaseq celltype KCNJ6 panel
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
- filename: provenance_quickgo_P48051_annotations.csv
  path: openscientist_artifacts/provenance_quickgo_P48051_annotations.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist quickgo P48051 annotations
---

## Question

# AIGR Gene Hypothesis Deep Research

You are evaluating one focused gene curation hypothesis for AI Gene Review.
This is not a general gene overview. Use the seed hypothesis and source context
below to search for evidence that supports, refutes, narrows, or competes with
the proposed curation decision.

## Target Gene

- **Organism code:** human
- **Taxon:** Homo sapiens (NCBITaxon:9606)
- **Gene directory:** KCNJ6
- **Gene symbol:** KCNJ6
- **UniProt accession:** P48051

## Focus

- **Focus type:** core_function
- **Hypothesis slug:** core-function-kcnj6-girk2-is-expressed-and-functional-in-human-adipocytes-or-adipocyte-precursor
- **Source file:** genes/human/KCNJ6/KCNJ6-ai-review.yaml
- **Source selector:** free-text

## Seed Hypothesis

KCNJ6/GIRK2 is expressed and functional in human adipocytes or adipocyte precursors, so that the generalized lipodystrophy of Keppen-Lubinsky syndrome arises cell-autonomously in adipose tissue rather than secondarily through hypothalamic or autonomic neurons that express GIRK2

## Term and Decision Context

No specific term context supplied.

## Reference Context

No specific reference context supplied.

## Source Context YAML

```yaml
hypothesis: KCNJ6/GIRK2 is expressed and functional in human adipocytes or adipocyte precursors, so that
  the generalized lipodystrophy of Keppen-Lubinsky syndrome arises cell-autonomously in adipose tissue
  rather than secondarily through hypothalamic or autonomic neurons that express GIRK2
focus_type: core_function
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

# AIGR gene hypothesis deep research: KCNJ6 (GIRK2), core function

**Gene:** human KCNJ6 / GIRK2, UniProt P48051, NCBITaxon:9606
**Gene directory:** `genes/human/KCNJ6` (source `genes/human/KCNJ6/KCNJ6-ai-review.yaml`, selector `free-text`)
**Focus type:** `core_function`
**Hypothesis slug:** `core-function-kcnj6-girk2-is-expressed-and-functional-in-human-adipocytes-or-adipocyte-precursor`

**Seed hypothesis (verbatim):** "KCNJ6/GIRK2 is expressed and functional in human adipocytes or adipocyte precursors, so that the generalized lipodystrophy of Keppen-Lubinsky syndrome arises cell-autonomously in adipose tissue rather than secondarily through hypothalamic or autonomic neurons that express GIRK2."

No data files were supplied with this job. Every quantitative result below was computed during the investigation from public resources queried programmatically: the GTEx Portal API v2 (bulk v8 and single-nucleus v9), the CZ CELLxGENE Discover WMG v2 census, the IMPC Solr endpoints at EBI, the Human Protein Atlas JSON API, the UniProt REST API, and the EBI QuickGO annotation service. Executed code, computed tables and figures are saved in `provenance/`. Where a resource could not be queried within the executor's limits, that is stated plainly and no result is claimed.

---

## Summary

<i class="fa-solid fa-circle-xmark"></i> **Verdict: refuted.** KCNJ6/GIRK2 is not expressed at a level compatible with a functional channel in human adipocytes or adipocyte precursors, and the generalized lipodystrophy of Keppen-Lubinsky syndrome (KPLBS) does not arise cell-autonomously in adipose tissue.

The hypothesis contains two linked claims, and both fail against independent evidence. The expression claim fails at adipocyte resolution in two separate human single-cell resources. In the CZ CELLxGENE census of roughly 500,000 human adipose-tissue cells, KCNJ6 is detected in 0.255% of adipocytes (185 of 72,582), 0.074% of subcutaneous adipocytes (9 of 12,205) and 0.097% of omental adipocytes (15 of 15,436), while ADIPOQ and PLIN1 are detected in 65.2% and 86.4% of the very same cells. In GTEx v9 single-nucleus data, KCNJ6 is present in 1.36% of breast adipocyte nuclei against a flat cross-cell-type median of 1.16% (IQR 0.81-1.82%), which is the signature of ambient RNA rather than of expression. Bulk GTEx v8 sets the same ceiling: median 0.025 TPM in subcutaneous adipose (n=663) and 0.007 TPM in visceral omentum (n=541), against 7.46 TPM in cerebellum, a 299-fold difference.

The requirement claim fails in mouse. IMPC tested Kcnj6 null homozygotes across 213 parameters, including the DEXA body-composition procedure, and every adipose readout is null: fat mass p=0.815 (effect size -0.40), fat/body weight p=0.764, lean mass p=0.519, bone mineral density p=0.281. Of 33 significant genotype-phenotype calls, 30 are behavioural or neurological, with hyperactivity reaching p=6.7e-16. Zero are adipose. Bscl2 (seipin, congenital generalized lipodystrophy type 2) run through the identical pipeline gives fat mass p=1.9e-9 and fat/body weight p=1.2e-11, so the assay detects lipodystrophy when it is present.

The most informative single statistic comes from inside the fat pad itself. The hypothesis frames adipocyte-autonomous expression against expression in neurons that innervate or neighbour the tissue. Within human adipose tissue, the KCNJ6 signal partitions 56 to 1 in favour of the neural compartment: neuron associated cells reach 12.58% detection (239 of 1,900) against 0.255% in adipocytes, Fisher exact odds ratio 56.3, p < 1e-300. The gradient inside adipose tissue tracks neural content, not adipogenic identity. On top of this, the KPLBS alleles are dominant gain-of-function selectivity-filter lesions producing a non-selective cation leak, and a toxic leak can only damage a cell that transcribes the channel. The lipodystrophy is best read as a downstream disease manifestation arising in KCNJ6-expressing neurons and neuroendocrine cells, with incomplete penetrance, against an invariant neurological phenotype.

---

## Key findings

### F001. KCNJ6 is at the bottom of the human tissue expression range in adipose

<i class="fa-solid fa-chart-column"></i> GTEx v8 bulk RNA-seq across 54 tissues places adipose among the lowest-expressing tissues in the body for KCNJ6. Median TPM is 7.46 in cerebellum (n=241), 3.81 in pituitary, 3.63 in substantia nigra and 1.77 in hypothalamus, against 0.025 in subcutaneous adipose (n=663), 0.007 in visceral omentum (n=541), 0.009 in breast mammary tissue (n=459) and 0.053 in cultured fibroblasts (n=504). The cerebellum to subcutaneous-adipose median ratio is 299-fold; the hypothalamus to adipose ratio is 71-fold.

Per-sample detection makes the same point without relying on a median. All 241 cerebellum samples exceed 1 TPM and 76.2% of hypothalamus samples exceed 1 TPM, against 0.151% of subcutaneous adipose samples and 0.0% of visceral adipose samples. The 90th percentile across 663 subcutaneous adipose samples is 0.099 TPM, an order of magnitude below the threshold at which a transcript would be expected to support a measurable channel conductance.

Bulk tissue is a mixture, so this result on its own sets a ceiling rather than closing the question. Adipose tissue contains adipocytes, preadipocytes, endothelium, macrophages, pericytes and nerve fibres, and a rare-cell signal can be diluted below a tissue median. That limitation is addressed directly by F002 and F005, which measure the same gene at single-cell resolution with adipocyte markers as internal controls.

{{figure:plot_1.png|caption=KCNJ6 in human adipose compared with brain. Left, GTEx v8 per-sample bulk TPM, showing subcutaneous and visceral adipose at 0.025 and 0.007 TPM against 7.46 TPM in cerebellum. Right, GTEx v9 single-nucleus detection per cell type with ADIPOQ and PLIN1 as adipocyte-positive controls, confirming that the nuclei are genuine adipocytes with adequate capture depth.}}

### F002. Single-nucleus data place adipocyte KCNJ6 exactly at the ambient-RNA floor

<i class="fa-solid fa-dna"></i> In GTEx v9 snRNA-seq, breast adipocyte nuclei (n=1,761) show KCNJ6 in 24 nuclei, 1.36%, with mean expression including zeros of 0.027. The same nuclei detect ADIPOQ in 1,059 of 1,761 (60.1%, mean 1.62) and PLIN1 at comparable adipocyte-restricted levels, which confirms both the identity of the cells and the sensitivity of the assay.

The interpretive step that matters is the cross-cell-type comparison. Across all 44 GTEx snRNA-seq cell types with at least 200 nuclei, KCNJ6 detection is flat at a median of 1.16% (IQR 0.81-1.82%, full range 0.9-4.5%), with no cell type showing enrichment. Adipocytes sit at 1.17 times that median. A flat, tissue-independent detection rate in this range is the signature of ambient RNA or index hopping, not of cell-type expression. The contrast with a genuinely cell-type-restricted transcript is stark: ADIPOQ is 0.13-0.24% in every non-adipocyte cell type, giving a 250-460 fold adipocyte enrichment.

<i class="fa-solid fa-triangle-exclamation"></i> The GTEx snRNA-seq pilot does not include subcutaneous or visceral adipose depots, contains no adipocyte precursor population, and includes no neuronal tissue as an internal positive control for KCNJ6. Those three gaps are exactly what the CELLxGENE census in F005 closes.

### F003. All reported KPLBS variants sit in the selectivity filter or the M2 pore helix and act by loss of K+ selectivity

<i class="fa-solid fa-dna"></i> UniProt P48051 (423 aa) annotates the pore-forming H5 helix at residues 139-150, a pore-forming segment at 151-157, and the selectivity filter at 152-157 with sequence T-T-I-G-Y-G, the canonical GYG occupying 154-156. Mapping the reported disease variants onto this feature table puts every one of them in the pore:

| Variant | Position in P48051 | Structural element | Report |
|---------|--------------------|--------------------|--------|
| p.Thr152del | 152 | selectivity filter | [PMID: 25620207](https://pubmed.ncbi.nlm.nih.gov/25620207/) |
| p.Gly154Ser | 154 | selectivity filter, first G of GYG | [PMID: 25620207](https://pubmed.ncbi.nlm.nih.gov/25620207/) |
| p.Gly154Cys | 154 | selectivity filter, first G of GYG | [PMID: 36071510](https://pubmed.ncbi.nlm.nih.gov/36071510/) |
| p.Gly154Arg | 154 | selectivity filter, first G of GYG | [PMID: 34964963](https://pubmed.ncbi.nlm.nih.gov/34964963/) |
| p.Leu171Arg | 171 | M2 pore-lining helix (167-188) | [PMID: 29852244](https://pubmed.ncbi.nlm.nih.gov/29852244/) |

Direct electrophysiology confirms the functional consequence. G154C shows "a widened selectivity filter that resulted in loss of potassium selectivity, aberrant sodium permeation, and loss of inward rectification, indicating a severe gain-of-function phenotype" ([PMID: 43080660](https://pubmed.ncbi.nlm.nih.gov/43080660/)). L171R "produced an aberrant basal inward current that lacked G protein activation, lost K+ selectivity and gained Ca2+ permeability" ([PMID: 29852244](https://pubmed.ncbi.nlm.nih.gov/29852244/)).

The orthologous mouse mutation, weaver (Girk2 G156S), has been studied for three decades and produces cerebellar granule cell and substantia nigra dopaminergic neuron death ([PMID: 12879981](https://pubmed.ncbi.nlm.nih.gov/12879981/), [PMID: 17093086](https://pubmed.ncbi.nlm.nih.gov/17093086/)) and male infertility ([PMID: 22054410](https://pubmed.ncbi.nlm.nih.gov/22054410/)). No lipodystrophy or adipose phenotype has been reported in the weaver literature.

<i class="fa-solid fa-lightbulb"></i> The mechanistic implication is direct. The KPLBS lesion converts GIRK2 from a G-protein-gated K+ conductance into a constitutive non-selective cation leak. That is a property of the channel protein and manifests wherever the channel is made. It supplies no evidence for an adipocyte-specific function, and a dominant toxic leak in GIRK2-expressing neurons and neuroendocrine cells is sufficient to explain the syndrome.

{{figure:plot_2.png|caption=Consolidated provenance figure. Panel 1, KCNJ6 bulk tissue ranking across GTEx v8. Panel 2, single-nucleus adipocyte detection of KCNJ6 against the ADIPOQ and PLIN1 adipocyte markers in the same nuclei. Panel 3, positions of the five reported KPLBS variants mapped onto the UniProt-annotated GIRK2 pore, with T152del and the three G154 substitutions inside the selectivity filter at 152-157 and L171R in the M2 helix.}}

### F004. Lipodystrophy is a variable feature of KCNJ6 disease, and the non-neuronal KCNJ6-expressing cells are endocrine

<i class="fa-solid fa-scale-balanced"></i> Penetrance separates the two phenotypic arms of KPLBS. Of the first four confirmed KCNJ6 cases, "All but one of the cases also had a severe form of lipodystrophy" ([PMID: 36071510](https://pubmed.ncbi.nlm.nih.gov/36071510/)). The L171R patient presented with "severe hyperkinetic movement disorder and developmental delay, similar to the Keppen-Lubinsky syndrome but without lipodystrophy" ([PMID: 29852244](https://pubmed.ncbi.nlm.nih.gov/29852244/)). The G154C patient had "mild intellectual disability, subtle dysmorphic features, obsessive-compulsive disorder, and an exaggerated startle response" despite the variant producing a severe gain-of-function phenotype in vitro ([PMID: 43080660](https://pubmed.ncbi.nlm.nih.gov/43080660/), [PMID: 36071510](https://pubmed.ncbi.nlm.nih.gov/36071510/)). Intellectual disability and developmental delay are present in every reported case. Lipodystrophy is not.

A cell-autonomous adipose mechanism predicts that lipodystrophy tracks channel dysfunction. It does not. A variant that is severely gain-of-function on the bench can produce no lipodystrophy at all, while neurodevelopmental impairment is invariant across the allelic series.

The second line comes from cell-type expression. The Human Protein Atlas lists KCNJ6 as brain and pituitary tissue-enhanced (brain 5.0 nTPM, pituitary gland 1.7 nTPM) and cell-type enhanced in retinal horizontal cells (445.1 nCPM), corticotrophs (407.4), pancreatic islet cells (369.5), somatotrophs (282.1), brain excitatory neurons (257.1), lactotrophs (233.6), retinal amacrine cells (182.5), enteroendocrine cells (130.4) and brain inhibitory neurons (121.1). The tissue cell-type enrichment list for KCNJ6 is adrenal medulla cells, pancreatic alpha cells, pancreatic beta cells, pituitary corticotropes, prostate glandular cells and gastric enteroendocrine cells. Adipocytes and preadipocytes appear in neither list, while ADIPOQ and PLIN1 are cell-type enriched in adipocytes at 678.4 and 1163.6 nCPM in the same resource.

### F005. Inside the fat pad, KCNJ6 partitions 56 to 1 into the neural compartment

<i class="fa-solid fa-database"></i> This is the most direct test of the seed hypothesis available, and it uses the hypothesis's own framing. The CZ CELLxGENE Discover census (WMG API, snapshot 1762972271) covers roughly 500,000 human adipose-tissue cells annotated to UBERON:0001013, including the 72,582 adipocytes and 51,616 preadipocytes that the GTEx snRNA-seq pilot lacks.

| Cell type in human adipose tissue | KCNJ6 detected | Percent | Fisher OR vs adipocyte (BH-adjusted p) |
|---|---|---|---|
| neuron associated cell | 239 / 1,900 | **12.58%** | 56.3 (p < 1e-300) |
| preadipocyte | 419 / 51,616 | 0.812% | 3.20 (p < 1e-4) |
| pericyte | — | 0.695% | — |
| endothelial cell | — | 0.634% | — |
| adipocyte | 185 / 72,582 | 0.255% | 1.00 (reference) |
| fibro/adipogenic progenitor | 36 / 15,984 | 0.225% | 0.883 (p = 0.54, ns) |
| adipose mesenchymal stem cell | 49 / 29,276 | 0.167% | 0.656 (p = 0.0074) |
| omental adipocyte | 15 / 15,436 | 0.097% | 0.381 (p = 6e-5) |
| subcutaneous adipocyte | 9 / 12,205 | 0.074% | 0.289 (p = 2e-5) |

Matched positive controls measured in the same cells: ADIPOQ 65.2% and PLIN1 86.4% in adipocytes, PDGFRA 27.8% in preadipocytes and 50.7% in fibro/adipogenic progenitors. The assay detects what is there.

Census-wide, the cell types with the highest KCNJ6 detection are hippocampal granule cells at 89.9% (30,751 of 34,220), forebrain neurons 88.2%, hippocampal neurons 75.8%, hippocampal pyramidal neurons 72.7%, chandelier PVALB interneurons 64.0%, H1 retinal horizontal cells 60.7%, stellate neurons 56.2% and substantia nigra dopaminergic neurons 49.8% (21,818 of 43,779). Those are the detection rates a functional GIRK2 conductance produces. Adipocytes at 0.255% and subcutaneous adipocytes at 0.074% are two to three orders of magnitude below them.

<i class="fa-solid fa-scale-balanced"></i> The preadipocyte result is the one point of friction and deserves to be stated carefully. Preadipocytes at 0.812% are significantly above adipocytes (OR 3.20, BH p < 1e-4) across 51,616 cells, so the difference is real as a statistic. Three reasons it does not rescue the hypothesis. The absolute rate sits inside the ambient-RNA band established in F002 (median 1.16%, IQR 0.81-1.82%). Pericytes at 0.695% and endothelial cells at 0.634% sit at the same level without anyone proposing a pericyte core function for GIRK2. And fibro/adipogenic progenitors, the other precursor population in the same tissue, are statistically indistinguishable from mature adipocytes (OR 0.883, p = 0.54), so the signal does not track adipogenic identity. The simplest reading is dissociation-associated background plus neural contamination, given that neuron associated cells in the same tissue reach 12.58%.

{{figure:plot_3.png|caption=KCNJ6 detection within human adipose tissue, CZ CELLxGENE census (~500,000 cells, UBERON:0001013). Adipocytes 0.255%, subcutaneous adipocytes 0.074%, preadipocytes 0.812%, against neuron associated cells at 12.58% (Fisher exact OR 56.3, BH p < 1e-300). ADIPOQ 65.2% and PLIN1 86.4% in the same adipocytes confirm the assay is not the limiting factor. Right panel, census-wide ranking showing KCNJ6 maxima in hippocampal granule cells (89.9%) and other neurons.}}

### F006. Mouse Kcnj6 nulls were tested by DEXA and have normal fat mass

<i class="fa-solid fa-heart-pulse"></i> The IMPC statistical-result core holds 213 tested parameters for Kcnj6. The Body Composition (DEXA lean/fat) procedure was run on homozygotes, and every readout is null.

| Parameter | Kcnj6 homozygote p | Effect size | Bscl2 homozygote p | Effect size |
|---|---|---|---|---|
| Fat mass | 0.815 | -0.40 | 1.9e-9 | -2.19 |
| Fat/body weight | 0.764 | +0.10 | 1.2e-11 | -2.56 |
| Lean mass | 0.519 | — | — | — |
| Lean/body weight | 0.719 | — | < 1e-16 | +4.69 |
| Bone mineral density | 0.281 | — | — | — |

Of 33 significant genotype-phenotype calls for Kcnj6, 30 are behaviour or neurological: hyperactivity across 8 Open Field parameters down to p=6.7e-16, impaired righting response p=3.5e-8, decreased anxiety-related response p=4.2e-10. Two are circulating amylase and one is mean corpuscular volume. There are zero adipose-tissue or body-composition calls. Bscl2, a genuine adipocyte-autonomous lipodystrophy gene tested in the identical standardised pipeline, produces a large fat-mass deficit and two adipose-tissue top-level MP calls.

<i class="fa-solid fa-triangle-exclamation"></i> The allele-class caveat is real and I state it rather than papering over it. KPLBS variants are dominant gain-of-function pore mutations producing a non-selective cation leak, not nulls, so a knockout cannot formally exclude a toxic gain-of-function acting in adipocytes. Two things close that residual gap. A gain-of-function channel cannot be toxic in a cell that does not transcribe the gene, which is what F001, F002 and F005 establish. And the relevant gain-of-function mouse, weaver (Girk2 G156S, orthologous to human G154S), has been characterised for three decades with no reported lipodystrophy.

### F007. GIRK2 has demonstrated channel function in pancreatic beta cells, giving an endocrine route to systemic fat loss

<i class="fa-solid fa-flask"></i> Human pancreatic islets express GIRK2 together with CIR/Kir3.4. Co-expression of CIR plus GIRK2 with the M2 receptor in Xenopus oocytes "resulted in expression of carbachol-activated strong inwardly rectifying currents", while either subunit alone gave only very small carbachol-induced currents ([PMID: 7592809](https://pubmed.ncbi.nlm.nih.gov/7592809/)). In mouse beta cells, cortistatin increased the activity of a small-conductance channel with GIRK characteristics, and "the cortistatin effects on membrane potential and GSIS were largely reduced in the presence of a GIRK channel antagonist and by down-regulation of GIRK2 with small interfering RNA" ([PMID: 30261212](https://pubmed.ncbi.nlm.nih.gov/30261212/)). This matches the HPA cell-type enrichment of KCNJ6 in pancreatic alpha and beta cells, pituitary corticotropes and somatotrophs, adrenal medulla cells and gastric enteroendocrine cells.

<i class="fa-solid fa-circle-xmark"></i> The seed hypothesis's own stated alternative needs splitting. In rat superior cervical ganglion neurons, which are postganglionic sympathetic neurons, "Current arising from the native expression of GIRK channels in SCG neurons was not observed" ([PMID: 9824716](https://pubmed.ncbi.nlm.nih.gov/9824716/)), and GIRK currents had to be reconstituted by heterologous GIRK1/GIRK2 expression ([PMID: 10066893](https://pubmed.ncbi.nlm.nih.gov/10066893/)). The peripheral autonomic arm of the alternative is itself weakly supported. The hypothalamic arm holds, with 1.77 TPM and 76.2% of GTEx samples above 1 TPM. A third route, neuroendocrine, was not in the original framing and has the better direct functional support.

### F008. The current GO annotation set contains no adipose, fat or lipid term

<i class="fa-solid fa-table"></i> An EBI QuickGO REST pull for geneProductId UniProtKB:P48051 returned 75 annotation records, collapsing to 18 unique rows across 9 distinct GO terms.

| Aspect | GO ID | Term | Evidence |
|---|---|---|---|
| MF | GO:0005242 | inward rectifier potassium channel activity | IEA InterPro; IDA [PMID: 10659995](https://pubmed.ncbi.nlm.nih.gov/10659995/); TAS [PMID: 7796919](https://pubmed.ncbi.nlm.nih.gov/7796919/) |
| MF | GO:0015467 | G-protein activated inward rectifier potassium channel activity | IEA GO_REF:0000120; TAS [PMID: 7550338](https://pubmed.ncbi.nlm.nih.gov/7550338/) |
| MF | GO:0005515 | protein binding | IPI [PMID: 12297500](https://pubmed.ncbi.nlm.nih.gov/12297500/), [PMID: 32296183](https://pubmed.ncbi.nlm.nih.gov/32296183/) |
| BP | GO:0006813 | potassium ion transport | IEA GO_REF:0000002; TAS [PMID: 7796919](https://pubmed.ncbi.nlm.nih.gov/7796919/) |
| BP | GO:1990573 | potassium ion import across plasma membrane | IBA GO_REF:0000033 |
| CC | GO:0005886 | plasma membrane | IBA (is_active_in); HDA [PMID: 16780588](https://pubmed.ncbi.nlm.nih.gov/16780588/); TAS Reactome R-HSA-1013012, R-HSA-1013020 |
| CC | GO:0008076 | voltage-gated potassium channel complex | IEA GO_REF:0000117; TAS [PMID: 7796919](https://pubmed.ncbi.nlm.nih.gov/7796919/) |
| CC | GO:0005794 | Golgi apparatus | HDA [PMID: 16780588](https://pubmed.ncbi.nlm.nih.gov/16780588/) |
| CC | GO:0016020 | membrane | IEA GO_REF:0000120 |

Terms matching `adipo|fat|lipid|triglycer|insulin|metabolic`: 0 of 9. Of the 75 records, 73 are `protein binding`, which inflates the record count without adding functional information.

The existing set already describes KCNJ6 as a G-protein gated inwardly rectifying K+ channel at the plasma membrane and nothing else. Adding an adipose-tissue or fat-cell differentiation term on the strength of the KPLBS lipodystrophy would introduce the first non-channel biological process term, supported only by a human disease phenotype in a tissue where expression data give no signal above ambient background.

{{figure:plot_4.png|caption=Three-panel summary of the refuting evidence. A, KCNJ6 detection by cell type in human adipose tissue from the CZ CELLxGENE census, with the Fisher exact comparisons against adipocytes and the ADIPOQ/PLIN1 positive controls. B, IMPC body composition by DEXA, Kcnj6 null homozygotes against Bscl2 null homozygotes run through the identical pipeline. C, GTEx v8 bulk tissue ranking on a log scale, cerebellum to subcutaneous adipose 299-fold.}}

---

## Evidence matrix

One row per evidence item. Machine-readable version: `provenance/evidence_matrix_KCNJ6_adipocyte_hypothesis.csv`.

| ID | Citation | Evidence type | Stance | Claim tested | Key finding | Context | Confidence and limitations |
|----|----------|---------------|--------|--------------|-------------|---------|----------------------------|
| E1 | GTEx v8 bulk, Portal API v2 (dbGaP phs000424) | database, computed here | <i class="fa-solid fa-circle-xmark"></i> refutes | KCNJ6 is transcribed in human adipose | Median TPM cerebellum 7.46 (n=241), pituitary 3.81, substantia nigra 3.63, hypothalamus 1.77, against subcutaneous adipose 0.025 (n=663) and visceral omentum 0.007 (n=541). Cerebellum/adipose 299x. 0.151% of subcutaneous and 0% of visceral samples exceed 1 TPM; subcutaneous 90th percentile 0.099 TPM | Human, 54 postmortem tissues, bulk polyA RNA-seq | High. Bulk adipose is a mixture, so a rare high subpopulation could be diluted. Addressed by E2 and E3 |
| E2 | GTEx v9 snRNA-seq, Portal API v2 | database, computed here | <i class="fa-solid fa-circle-xmark"></i> refutes | Adipocyte nuclei express KCNJ6 above background | Breast adipocyte nuclei n=1,761: KCNJ6 in 24 (1.36%, mean 0.027), ADIPOQ in 1,059 (60.1%, mean 1.62). Across 44 cell types with at least 200 nuclei, KCNJ6 is flat at median 1.16% (IQR 0.81-1.82%); adipocytes at 1.17x that median. ADIPOQ is 0.13-0.24% in every non-adipocyte type, a 250-460x enrichment | Human snRNA-seq, 8 tissues | High. snRNA-seq undercounts low-abundance transcripts; the flat cross-cell-type profile is the ambient-RNA signature, so 1.36% is a background estimate |
| E3 | CZ CELLxGENE Discover WMG v2, UBERON:0001013, snapshot 1762972271 | database, computed here | <i class="fa-solid fa-circle-xmark"></i> refutes | KCNJ6 is enriched in adipocytes or precursors | adipocyte 0.255% (185/72,582), subcutaneous adipocyte 0.074%, omental adipocyte 0.097%, preadipocyte 0.812% (419/51,616), adipose MSC 0.167%, FAP 0.225%, pericyte 0.695%, endothelial 0.634%, neuron associated cell 12.58% (239/1,900). Fisher vs adipocyte, BH: neuron associated OR 56.3 p<1e-300; preadipocyte OR 3.20 p<1e-4; subcutaneous adipocyte OR 0.289 p=2e-5; omental OR 0.381 p=6e-5; MSC OR 0.656 p=0.0074; FAP OR 0.883 p=0.54 ns. Controls in the same cells: ADIPOQ 65.2%, PLIN1 86.4%, PDGFRA 27.8% preadipocyte and 50.7% FAP | Human scRNA-seq census, ~500,000 adipose cells, 63 tissues total | High. The only adipose-resident cells with real KCNJ6 signal are the nerve-associated cells in the tissue |
| E4 | IMPC Kcnj6 (MGI), EBI Solr genotype-phenotype and statistical-result cores | mutant phenotype, computed here | <i class="fa-solid fa-circle-xmark"></i> refutes | Loss of Girk2 produces an adipose phenotype | 213 parameters tested. DEXA homozygotes: fat mass p=0.815 (-0.40), fat/body weight p=0.764 (+0.10), lean mass p=0.519, lean/body weight p=0.719, BMD p=0.281. 33 significant calls: 30 behavioural/neurological (8 Open Field parameters to p=6.7e-16, righting response p=3.5e-8, anxiety p=4.2e-10), 2 amylase, 1 MCV. Zero adipose. Bscl2 control: fat mass p=1.9e-9 (-2.19), fat/body weight p=1.2e-11 (-2.56), lean/body weight p<1e-16 (+4.69), 2 adipose-tissue MP calls | Mouse C57BL/6N, standardised IMPC pipeline | Medium-high. KPLBS alleles are gain-of-function, so a null does not model them. The test still asks whether Girk2 is required in adipose, and it is not |
| E5 | [PMID: 43080660](https://pubmed.ncbi.nlm.nih.gov/43080660/) | direct assay (electrophysiology + MD) | <i class="fa-solid fa-scale-balanced"></i> competing mechanism | KPLBS alleles act by loss of selectivity | G154C shows "a widened selectivity filter that resulted in loss of potassium selectivity, aberrant sodium permeation, and loss of inward rectification, indicating a severe gain-of-function phenotype" | Heterologous expression, human variant | High. Does not address which cell type suffers the leak in vivo |
| E6 | [PMID: 29852244](https://pubmed.ncbi.nlm.nih.gov/29852244/) | direct assay + case report | <i class="fa-solid fa-circle-xmark"></i> refutes / qualifies | Lipodystrophy is obligate given a pore mutation | L171R "produced an aberrant basal inward current that lacked G protein activation, lost K+ selectivity and gained Ca2+ permeability"; the patient had "severe hyperkinetic movement disorder and developmental delay, similar to the Keppen-Lubinsky syndrome but without lipodystrophy" | Human de novo variant, heterologous expression | High for the biophysics, n=1 for the lipodystrophy-free presentation |
| E7 | [PMID: 36071510](https://pubmed.ncbi.nlm.nih.gov/36071510/) | case series | <i class="fa-solid fa-scale-balanced"></i> qualifies | Penetrance of lipodystrophy in KPLBS | "All but one of the cases also had a severe form of lipodystrophy, resulting in tightly adherent facial skin and appearance of premature aging." Intellectual disability and the neurological phenotype are invariant; lipodystrophy is not | Human KPLBS cohort | Medium. Small total case count; ascertainment favours the full syndrome |
| E8 | UniProt P48051 feature table (REST) | structural/evolutionary | <i class="fa-solid fa-scale-balanced"></i> competing mechanism | KPLBS variants map to the pore | Selectivity filter 152-157 (T-T-I-G-Y-G, GYG 154-156), pore helix H5 139-150, M2 167-188. T152del, G154S, G154C, G154R in the filter; L171R in M2. Murine weaver G156S is the orthologous filter lesion | Human P48051 | High. Annotation-level, no experimental structure of the mutant channels |
| E9 | Human Protein Atlas, ENSG00000157542 | database, retrieved here | <i class="fa-solid fa-scale-balanced"></i> competing mechanism | Which non-neuronal cells express KCNJ6 | Cell-type enhanced in retinal horizontal cells 445.1 nCPM, corticotrophs 407.4, pancreatic islet cells 369.5, somatotrophs 282.1, brain excitatory neurons 257.1, lactotrophs 233.6, enteroendocrine cells 130.4. Tissue cell-type enrichment: adrenal medulla, pancreatic alpha and beta cells, pituitary corticotropes, gastric enteroendocrine, prostate glandular. Adipocytes absent from both lists; ADIPOQ and PLIN1 are adipocyte-enriched at 678.4 and 1163.6 nCPM in the same resource | Human, multi-tissue | Medium. Cell-type calls vary by dataset and antibody |
| E10 | [PMID: 30261212](https://pubmed.ncbi.nlm.nih.gov/30261212/) | direct assay | <i class="fa-solid fa-scale-balanced"></i> competing mechanism | GIRK2 is functional in an endocrine cell relevant to fat mass | "The cortistatin effects on membrane potential and GSIS were largely reduced in the presence of a GIRK channel antagonist and by down-regulation of GIRK2 with small interfering RNA" | Mouse pancreatic beta cells / islets | Medium-high. Islet, not adipocyte; links KCNJ6 to systemic metabolic control |
| E11 | [PMID: 7592809](https://pubmed.ncbi.nlm.nih.gov/7592809/) | direct assay | <i class="fa-solid fa-scale-balanced"></i> competing mechanism | GIRK2 forms a functional G-protein-gated channel with an islet partner | "co-injection of CIR plus GIRK2 along with M2 resulted in expression of carbachol-activated strong inwardly rectifying currents" | Xenopus oocytes, islet subunit composition | High for the biophysics, inference for the islet physiology |
| E12 | [PMID: 9824716](https://pubmed.ncbi.nlm.nih.gov/9824716/) | direct assay | <i class="fa-solid fa-circle-xmark"></i> refutes alternative sub-claim | Postganglionic sympathetic neurons carry native GIRK current | "Current arising from the native expression of GIRK channels in SCG neurons was not observed." | Rat superior cervical ganglion | Medium. Rat SCG only; other autonomic nodes untested |
| E13 | EBI QuickGO, UniProtKB:P48051, retrieved here | database | <i class="fa-solid fa-scale-balanced"></i> qualifies | Does any existing GO annotation place KCNJ6 in adipose biology | 75 records, 18 unique rows, 9 distinct terms. MF GO:0005242 (IDA), GO:0015467 (TAS), GO:0005515. BP only GO:0006813 and GO:1990573. CC GO:0005886, GO:0008076, GO:0005794, GO:0016020. Zero terms matching adipo/fat/lipid/triglycer/insulin/metabolic | Human P48051 | High. QuickGO snapshot on the retrieval date |
| E14 | [PMID: 25620207](https://pubmed.ncbi.nlm.nih.gov/25620207/) | genetics | <i class="fa-solid fa-scale-balanced"></i> competing mechanism | Residue positions of the original KPLBS variants | "two individuals shared an in-frame heterozygous deletion of three nucleotides (c.455_457del) leading to the loss of one amino acid (p.Thr152del). The third individual was heterozygous for a missense mutation (c.460G>A) which introduces an amino acid change from glycine to serine (p.Gly154Ser)" | Human KPLBS probands | High for the genetics, mapping onto the filter is inference from the UniProt feature table |

Stance tally: 5 refute or refute-and-qualify, 1 refutes an alternative sub-claim, 6 support a competing mechanism, 2 qualify. No evidence item supports the seed hypothesis.

---

## Mechanistic model and interpretation

The immediate molecular activity being tested is a G-protein gated inwardly rectifying potassium conductance. GIRK2 forms heterotetramers with GIRK1/KCNJ3 or GIRK4/KCNJ5 and homotetramers, is gated by Gbeta-gamma released from Gi/Go-coupled receptors, and conducts inward-rectifying K+ current that hyperpolarises the plasma membrane. Everything downstream of that, including fat mass, is a consequence of where the channel is made and what the cells that make it do.

The causal chain supported by the evidence runs through the nervous and neuroendocrine systems, not through the adipocyte.

```dot
digraph kplbs {
  rankdir=LR;
  "KCNJ6 pore variant\nT152del, G154S/C/R, L171R" -> "Widened selectivity filter\nloss of K+ selectivity";
  "Widened selectivity filter\nloss of K+ selectivity" -> "Constitutive non-selective\nNa+/Ca2+ cation leak";
  "Constitutive non-selective\nNa+/Ca2+ cation leak" -> "Chronic depolarisation in\nKCNJ6-expressing cells";
  "Chronic depolarisation in\nKCNJ6-expressing cells" -> "CNS neurons\ncerebellum, hippocampus, SN";
  "Chronic depolarisation in\nKCNJ6-expressing cells" -> "Hypothalamic neurons\n1.77 TPM, 76% of samples";
  "Chronic depolarisation in\nKCNJ6-expressing cells" -> "Neuroendocrine cells\nbeta, alpha, corticotrope, chromaffin";
  "CNS neurons\ncerebellum, hippocampus, SN" -> "Intellectual disability,\nmovement disorder\n(invariant)";
  "Hypothalamic neurons\n1.77 TPM, 76% of samples" -> "Generalised lipodystrophy\n(incomplete penetrance)" [style=dashed];
  "Neuroendocrine cells\nbeta, alpha, corticotrope, chromaffin" -> "Generalised lipodystrophy\n(incomplete penetrance)" [style=dashed];
  "CNS neurons\ncerebellum, hippocampus, SN" -> "Feeding difficulty,\nfailure to thrive" [style=dashed];
  "Feeding difficulty,\nfailure to thrive" -> "Generalised lipodystrophy\n(incomplete penetrance)" [style=dashed];
  "Adipocyte / preadipocyte\n0.07-0.81% detection" -> "Generalised lipodystrophy\n(incomplete penetrance)" [label="refuted", style=dashed];
}
```

The hypothesis and the evidence disagree on four points.

| Claim | Seed hypothesis | Evidence |
|---|---|---|
| Cell type of expression | adipocyte or adipocyte precursor | neuron first, neuroendocrine cell second (E1, E3, E9) |
| Mechanism of the KPLBS allele | implicit loss of adipocyte channel function | gain-of-function non-selective cation leak (E5, E6, E8) |
| Causal route to lipodystrophy | cell-autonomous in adipose | non-cell-autonomous, through KCNJ6-expressing neurons and neuroendocrine cells |
| Required for adipose development | yes | no (E4) |

Where KCNJ6 does act, by level of organisation:

- **Molecular.** Kir3 subunit, Gbeta-gamma gated, selectivity filter at P48051 152-157, inward-rectifying K+ conductance.
- **Cellular.** Active at the plasma membrane (GO:0005886, is_active_in IBA). Sets resting potential and dampens excitability downstream of Gi/Go-coupled receptor activation.
- **Tissue.** Neurons first: cerebellum 7.46 TPM, substantia nigra 3.63 TPM with 49.8% single-cell detection, hippocampal granule cells 89.9% detection. Neuroendocrine second: pituitary 3.81 TPM, adrenal medulla, pancreatic alpha and beta cells, gastric enteroendocrine cells.
- **Organismal.** Mouse null gives hyperactivity, impaired righting and reduced anxiety-like response with normal body composition. Human dominant pore alleles give developmental delay, a hyperkinetic movement disorder and, in most but not all cases, severe generalised lipodystrophy.

---

## GO curation implications

<i class="fa-solid fa-triangle-exclamation"></i> These are leads requiring curator verification, not annotations to apply. Machine-readable version: `provenance/go_decision_table_KCNJ6.csv`. Current annotation set: `provenance/quickgo_P48051_annotations.csv`.

| GO ID | Term | Aspect | Current status | Recommendation | Rationale |
|-------|------|--------|----------------|----------------|-----------|
| GO:0015467 | G-protein activated inward rectifier potassium channel activity | MF | present (IEA GO_REF:0000120; TAS PMID:7550338) | retain, consider evidence upgrade | This is the core function. TAS is currently the only literature-backed record. [PMID: 7592809](https://pubmed.ncbi.nlm.nih.gov/7592809/) gives direct heterologous evidence suitable for IDA, subject to curator verification |
| GO:0005242 | inward rectifier potassium channel activity | MF | present (IEA InterPro; IDA PMID:10659995; TAS PMID:7796919) | retain | Parent term, already IDA-supported |
| GO:0005886 | plasma membrane | CC | present (IBA is_active_in; HDA PMID:16780588; TAS Reactome x2) | retain | Site of channel activity |
| GO:0008076 | voltage-gated potassium channel complex | CC | present (IEA GO_REF:0000117; TAS PMID:7796919) | <i class="fa-solid fa-circle-question"></i> flag for review | GIRK2 is G-protein gated, not voltage gated. Curator to check whether an inward rectifier channel complex parent fits the Kir3 heterotetramer better |
| GO:0005794 | Golgi apparatus | CC | present (HDA PMID:16780588) | retain with caution | One high-throughput localisation record, plausibly biosynthetic transit. Should not be read as a site of channel activity |
| GO:1990573 | potassium ion import across plasma membrane | BP | present (IBA GO_REF:0000033) | retain | Direct consequence of the MF |
| GO:0006813 | potassium ion transport | BP | present (IEA; TAS PMID:7796919) | retain | Parent of GO:1990573 |
| GO:0005515 | protein binding | MF | present (IPI PMID:12297500, PMID:32296183; 73 of 75 records) | do not extend | Uninformative; inflates the record count without adding function. Not recommended as a final term |
| GO:0045444 | fat cell differentiation | BP | absent | <i class="fa-solid fa-circle-xmark"></i> **decline** | The term the seed hypothesis implies. Refuted by E1, E2, E3 and E4 |
| adipose CC / adipocyte location | any adipose-tissue cellular component | CC | absent | <i class="fa-solid fa-circle-xmark"></i> **decline** | No expression at adipocyte resolution. The only adipose-resident cells with real signal are neuron associated cells (12.58%, OR 56.3 vs adipocyte) |
| GPCR-gated K+ signalling BP (verify exact child under GO:0007186) | G protein-coupled receptor signalling resulting in potassium conductance | BP | absent | <i class="fa-solid fa-lightbulb"></i> candidate addition, verify first | Only two BP terms exist and neither captures the G-protein gating that distinguishes Kir3 from Kir2. This is the real annotation gap. Curator to select the exact child against [PMID: 7592809](https://pubmed.ncbi.nlm.nih.gov/7592809/) and PMID:10659995 |
| Keppen-Lubinsky lipodystrophy | n/a | phenotype | absent from GO, present in OMIM | keep out of GO BP | A dominant gain-of-function pore leak with incomplete lipodystrophy penetrance. Belongs in disease resources |

The practical outcome for `genes/human/KCNJ6/KCNJ6-ai-review.yaml`: record the seed hypothesis as a rejected core-function lead with E1-E4 attached, and redirect curation effort to the BP gap and the GO:0008076 term-fit question.

---

## Evidence base

### Papers that establish the disease genetics and mechanism

*Keppen-Lubinsky syndrome is caused by mutations in the inwardly rectifying K+ channel encoded by KCNJ6* ([PMID: 25620207](https://pubmed.ncbi.nlm.nih.gov/25620207/)) establishes the original allelic series, p.Thr152del and p.Gly154Ser. The abstract gives the exact nucleotide and residue changes, which I mapped onto the UniProt-annotated selectivity filter at 152-157. This paper supports the finding that the lesion is a pore defect.

*Structural and functional characterization of the KCNJ6 G154C variant reveals severe GIRK2 channel gain-of-function and opportunities for drug repurposing* ([PMID: 43080660](https://pubmed.ncbi.nlm.nih.gov/43080660/)) provides the direct electrophysiology and molecular dynamics showing a widened filter with sodium permeation and loss of inward rectification. It is the strongest support for reading KPLBS as a gain-of-function channelopathy rather than a loss of adipocyte channel function.

*Gain-of-function KCNJ6 Mutation in a Severe Hyperkinetic Movement Disorder Phenotype* ([PMID: 29852244](https://pubmed.ncbi.nlm.nih.gov/29852244/)) does double duty. It confirms the same loss-of-selectivity cation-leak mechanism for a second pore variant, L171R, and it documents a patient with severe channel dysfunction and no lipodystrophy. The second observation challenges any model in which lipodystrophy tracks channel damage cell-autonomously in fat.

*Expanding the spectrum of KCNJ6-related disorders* ([PMID: 36071510](https://pubmed.ncbi.nlm.nih.gov/36071510/)) states that all but one of the confirmed cases also had severe lipodystrophy. This is the penetrance datum that separates the invariant neurodevelopmental arm from the variable adipose arm.

*[Clinical characteristics and genetic analysis of an ethnic Han Chinese child with Keppen-Lubinsky syndrome due to a de novo KCNJ6 mutation]* ([PMID: 34964963](https://pubmed.ncbi.nlm.nih.gov/34964963/)) adds p.Gly154Arg and notes that the variant is predicted to affect the potassium selective filtration structure, with up-regulation of channel function. It extends the filter-clustering pattern to a third substitution at G154.

### Papers that establish where GIRK2 acts

*Pancreatic islet cells express a family of inwardly rectifying K+ channel subunits which interact to form G-protein-activated channels* ([PMID: 7592809](https://pubmed.ncbi.nlm.nih.gov/7592809/)) shows that GIRK2 with the islet partner CIR produces carbachol-activated strong inward rectification, while either subunit alone gives only very small currents. This is a direct assay of the core molecular function and supports an islet route for systemic metabolic effects.

*Cortistatin regulates glucose-induced electrical activity and insulin secretion in mouse pancreatic beta-cells* ([PMID: 30261212](https://pubmed.ncbi.nlm.nih.gov/30261212/)) shows GIRK2-specific siRNA knockdown reducing the cortistatin effect on membrane potential and glucose-stimulated insulin secretion. It establishes a functional endocrine role for GIRK2 that could affect fat mass systemically, which is the strongest competing mechanism identified here.

*Heterologous expression and coupling of G protein-gated inwardly rectifying K+ channels in adult rat sympathetic neurons* ([PMID: 9824716](https://pubmed.ncbi.nlm.nih.gov/9824716/)) reports that native GIRK current was not observed in superior cervical ganglion neurons. *Selective activation of heterologously expressed G protein-gated K+ channels by M2 muscarinic receptors in rat sympathetic neurones* ([PMID: 10066893](https://pubmed.ncbi.nlm.nih.gov/10066893/)) shows that carbachol increased inwardly rectifying current only in GIRK1+GIRK2 co-transfected cells, with no effect in non-transfected cells. Together these narrow the stated alternative by weakening its postganglionic sympathetic arm.

### Papers that establish the mouse gain-of-function phenotype

*Cell death in weaver mouse cerebellum* ([PMID: 12879981](https://pubmed.ncbi.nlm.nih.gov/12879981/)) and *Nigrostriatal dopaminergic neurodegeneration in the weaver mouse is mediated via neuroinflammation* ([PMID: 17093086](https://pubmed.ncbi.nlm.nih.gov/17093086/)) describe the weaver phenotype: cerebellar granule cell death, substantia nigra dopaminergic depletion, ataxia and locomotor hyperactivity. *Sperm GIRK2-containing K+ inward rectifying channels participate in sperm capacitation and fertilization* ([PMID: 22054410](https://pubmed.ncbi.nlm.nih.gov/22054410/)) adds male infertility in weaver with Girk2 nulls fertile. The weaver literature is three decades deep and reports no lipodystrophy, which is a meaningful absence given that weaver carries the orthologue of the human G154S KPLBS allele.

*The effect of GIRK2(wv) on neurite growth, protein expression, and viability in the CNS-derived neuronal cell line, CATH.A-differentiated* ([PMID: 15953684](https://pubmed.ncbi.nlm.nih.gov/15953684/)) shows that transfecting GIRK2(wv) kills cells in a dose-dependent manner and that MK801, which prevents Na+ influx through the mutant channel, prevents that death. The abstract concludes the results are consistent with weaver being a gain-of-function mutation causing disruption of cellular homeostasis through increased Na+ influx and chronic depolarisation. This is the cell-biological mechanism by which a non-selective leak kills a channel-expressing cell, and it requires the cell to express the channel.

### Database and dataset evidence computed here

GTEx v8 bulk and v9 single-nucleus (E1, E2), the CZ CELLxGENE Discover census (E3), the IMPC statistical-result and genotype-phenotype cores (E4), the Human Protein Atlas (E9), the UniProt feature table (E8) and EBI QuickGO (E13). These are database-level resources used for quantitative expression and phenotype comparison, with positive controls built into every comparison: ADIPOQ and PLIN1 for adipocyte identity, PDGFRA for precursor identity, and Bscl2 for the lipodystrophy phenotype in the IMPC pipeline.

### Literature searched and found not relevant

A set of papers on ATP-sensitive K+ channels in adipocytes and preadipocytes appeared in the searches: Kir6.1/Kir6.2/SUR2 in mesenchymal stromal cells ([PMID: 21820692](https://pubmed.ncbi.nlm.nih.gov/21820692/)), SUR2 in rat preadipocyte proliferation and differentiation ([PMID: 17294036](https://pubmed.ncbi.nlm.nih.gov/17294036/), [PMID: 19224154](https://pubmed.ncbi.nlm.nih.gov/19224154/)), MitoKATP in brown adipocyte differentiation ([PMID: 40643190](https://pubmed.ncbi.nlm.nih.gov/40643190/)) and nicotine effects on adipokine secretion through KATP ([PMID: 26837599](https://pubmed.ncbi.nlm.nih.gov/26837599/)). <i class="fa-solid fa-triangle-exclamation"></i> None of these concern KCNJ6. They involve KCNJ8/KCNJ11 (Kir6.1/Kir6.2) and the sulphonylurea receptors, a different Kir subfamily with different gating. They are a paralog-confusion hazard for anyone searching "potassium channel adipocyte" and finding support for an adipose role, and they do not support the seed hypothesis.

---

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> **No protein-level evidence in adipocytes, in either direction.** The verdict rests on transcript abundance and mouse genetics. No antibody or mass-spectrometry data for GIRK2 in human adipocytes was located. This is the main route by which the verdict could be overturned: a gain-of-function channel present at a protein level below the droplet scRNA-seq detection floor could still depolarise a cell. The discriminating tests below are therefore protein- and function-based.

**The mouse null is a loss-of-function test applied to a gain-of-function disease.** IMPC Kcnj6 homozygotes answer whether Girk2 is required in adipose, not whether the KPLBS allele damages adipose. I have stated this as a limitation rather than treating E4 as decisive on its own.

**Single-cell detection depends on protocol.** Adipocytes are large and fragile and are under-recovered in droplet protocols. That is why the snRNA-seq comparison in E2 matters: it uses nuclei, avoids the whole-cell recovery problem, and still shows KCNJ6 at background. The two resources also differ in dissociation, depth and ambient-RNA correction, which is why the ambient floor is estimated from the cross-cell-type distribution rather than assumed.

**No patch-clamp recording exists from a KPLBS-patient adipocyte** or from a differentiated patient iPSC adipocyte. This is the single most informative missing experiment.

**No adipose-specific or neuron-specific conditional knock-in of a KPLBS allele exists in mouse.** Without it, the cell-of-origin for the lipodystrophy cannot be assigned definitively, only by exclusion.

**Whether the lipodystrophy is failure of adipogenesis or loss of established fat is unknown.** The case reports do not resolve onset. A failure-to-form pattern would reopen the precursor question; a loss pattern favours a neural or endocrine driver.

**The lipodystrophy-free L171R case is unexplained** relative to the filter alleles. Allele-specific trafficking, modifier background and age at report are all possible and none was tested.

**Brown and beige adipose could not be separated** in the datasets queried, so a thermogenic-depot-specific role was not tested.

<i class="fa-solid fa-triangle-exclamation"></i> **GTEx eQTL interrogation was attempted and abandoned.** The paginated `/association/egene` query exceeded the executor's 60 s limit. No eQTL result is reported and none should be inferred.

---

## Proposed follow-up experiments and actions

<i class="fa-solid fa-flask"></i> **1. Patch-clamp of patient-derived adipocytes.** Differentiate iPSC or primary preadipocytes from a KPLBS patient carrying G154S or G154C and from an isogenic corrected control. Record whole-cell current with and without tertiapin-Q as a GIRK blocker, and ML297 as an activator control. A constitutive non-selective inward current in the patient line would support the hypothesis directly; its absence closes the protein-below-detection gap. This is the highest-yield single experiment.

<i class="fa-solid fa-flask"></i> **2. Conditional knock-in in mouse.** Adipoq-Cre-driven Kcnj6 G156S against a pan-neuronal or Nestin-Cre driver, both on a conditional knock-in background, with DEXA fat mass as the readout. If only the neuronal driver reproduces fat loss, the non-cell-autonomous route is established directly.

<i class="fa-solid fa-vial"></i> **3. Targeted proteomics.** Parallel reaction monitoring for GIRK2 peptides in isolated human subcutaneous adipocytes, with cerebellum as a positive control and a heavy-labelled spike-in to establish the detection floor. This resolves the protein-level gap quantitatively.

<i class="fa-solid fa-microscope"></i> **4. Immunostaining with neural co-staining.** Stain human adipose for GIRK2 together with PGP9.5 or TUBB3. If the GIRK2 signal co-localises with nerve fibres and not with perilipin-positive adipocyte membranes, it confirms the E3 interpretation that the adipose-tissue signal is neural in origin.

<i class="fa-solid fa-clock"></i> **5. Longitudinal fat phenotyping in KPLBS.** Serial imaging in young patients to determine whether adipose fails to form or is lost after formation.

<i class="fa-solid fa-arrow-right"></i> **6. Curation actions.** Record the seed hypothesis in `KCNJ6-ai-review.yaml` as a rejected core-function lead, with the E1-E4 expression and phenotype evidence attached. Open two separate leads: the GO:0008076 term-fit question for a G-protein gated rather than voltage-gated channel, and the missing GPCR-gated K+ signalling BP term. Both require curator verification against primary electrophysiology.

<i class="fa-solid fa-magnifying-glass"></i> **7. Worth a separate pass.** The census-wide ranking places KCNJ6 highest in hippocampal granule cells (89.9%) and forebrain neurons (88.2%), above the cerebellar and nigral populations that dominate the weaver literature. That distribution does not match where the classical phenotype is described and deserves its own curation review.

---

## Curation leads with exact snippets to verify

<i class="fa-solid fa-book-open"></i> Each snippet is verbatim from the abstract of the cited PMID and should be checked against the full text before being used as GO evidence.

| Lead | PMID | Snippet to verify | Proposed use |
|------|------|-------------------|--------------|
| Upgrade GO:0015467 from TAS to IDA | [7592809](https://pubmed.ncbi.nlm.nih.gov/7592809/) | "co-injection of CIR plus GIRK2 along with M2 resulted in expression of carbachol-activated strong inwardly rectifying currents" | Direct assay of G-protein activated inward rectifier activity |
| KPLBS allele is gain-of-function, keep out of normal-function BP | [43080660](https://pubmed.ncbi.nlm.nih.gov/43080660/) | "revealing a widened selectivity filter that resulted in loss of potassium selectivity, aberrant sodium permeation, and loss of inward rectification, indicating a severe gain-of-function phenotype" | Justification for declining GO:0045444 fat cell differentiation |
| Lipodystrophy is not obligate | [29852244](https://pubmed.ncbi.nlm.nih.gov/29852244/) | "who presented with clinical findings of severe hyperkinetic movement disorder and developmental delay, similar to the Keppen-Lubinsky syndrome but without lipodystrophy" | Penetrance note on the disease record |
| L171R biophysics | [29852244](https://pubmed.ncbi.nlm.nih.gov/29852244/) | "Heterologous expression of the mutant GIRK2 channel alone produced an aberrant basal inward current that lacked G protein activation, lost K+ selectivity and gained Ca2+ permeability" | Variant mechanism annotation |
| Penetrance in the case series | [36071510](https://pubmed.ncbi.nlm.nih.gov/36071510/) | "All but one of the cases also had a severe form of lipodystrophy, resulting in tightly adherent facial skin and appearance of premature aging." | Penetrance note |
| Original variant positions | [25620207](https://pubmed.ncbi.nlm.nih.gov/25620207/) | "two individuals shared an in-frame heterozygous deletion of three nucleotides (c.455_457del) leading to the loss of one amino acid (p.Thr152del). The third individual was heterozygous for a missense mutation (c.460G>A) which introduces an amino acid change from glycine to serine (p.Gly154Ser)" | Mapping variants to the selectivity filter |
| Endocrine function, competing mechanism | [30261212](https://pubmed.ncbi.nlm.nih.gov/30261212/) | "The cortistatin effects on membrane potential and GSIS were largely reduced in the presence of a GIRK channel antagonist and by down-regulation of GIRK2 with small interfering RNA" | Candidate beta-cell functional annotation, separate review |
| Sympathetic arm is weak | [9824716](https://pubmed.ncbi.nlm.nih.gov/9824716/) | "Current arising from the native expression of GIRK channels in SCG neurons was not observed." | Qualifier on the autonomic alternative |

---

## Hypotheses: supported and refuted

**Refuted**

- <i class="fa-solid fa-circle-xmark"></i> KCNJ6/GIRK2 is expressed in human adipocytes (E1, E2, E3).
- <i class="fa-solid fa-circle-xmark"></i> KCNJ6/GIRK2 is expressed in human adipocyte precursors at a level distinguishable from ambient background (E2, E3).
- <i class="fa-solid fa-circle-xmark"></i> KCNJ6/GIRK2 is required for normal adipose mass (E4).
- <i class="fa-solid fa-circle-xmark"></i> Keppen-Lubinsky lipodystrophy arises cell-autonomously in adipose tissue (E1 through E6 together).
- <i class="fa-solid fa-circle-xmark"></i> Lipodystrophy is an obligate consequence of a KCNJ6 pore mutation (E6, E7).
- <i class="fa-solid fa-circle-xmark"></i> Postganglionic sympathetic neurons are the GIRK2-expressing route to lipodystrophy (E12).

**Supported**

- <i class="fa-solid fa-circle-check"></i> KCNJ6 is a neuronal and neuroendocrine G-protein gated inward rectifier K+ channel at the plasma membrane (E1, E3, E9, E11, E13, plus the existing IDA for GO:0005242).
- <i class="fa-solid fa-circle-check"></i> KPLBS alleles cluster in the selectivity filter and M2 and act by gain of function through loss of K+ selectivity (E5, E6, E8, E14).
- <i class="fa-solid fa-circle-check"></i> Hypothalamic expression of KCNJ6 (1.77 TPM, 76.2% of samples above 1 TPM) is sufficient for a central route to be plausible (E1).
- <i class="fa-solid fa-circle-check"></i> No existing GO annotation for P48051 places KCNJ6 in adipose, fat or lipid biology (E13).

---

## Provenance

| File | Contents |
|------|----------|
| `provenance/evidence_matrix_KCNJ6_adipocyte_hypothesis.csv` | Evidence matrix, one row per evidence item |
| `provenance/go_decision_table_KCNJ6.csv` | GO decision table, 11 rows |
| `provenance/quickgo_P48051_annotations.csv` | Current GO annotation set, 75 records collapsing to 9 distinct terms |
| `provenance/gtex_bulk_medianTPM_KCNJ6_panel.csv` | KCNJ6, ADIPOQ, PLIN1, KCNJ3 median TPM across 54 GTEx tissues |
| `provenance/gtex_KCNJ6_persample_summary.csv` | Per-sample detection statistics, 7 tissues |
| `provenance/gtex_snrnaseq_KCNJ6_panel.csv`, `provenance/gtex_snrnaseq_celltype_KCNJ6_panel.csv` | GTEx v9 snRNA-seq per-cell-type detection |
| `provenance/cellxgene_wmg_KCNJ6_panel_all_tissues.csv` | CELLxGENE census, 63 tissues, 11,143 cell-type rows |
| `provenance/cellxgene_adipose_celltypes_KCNJ6.csv`, `provenance/cellxgene_adipose_fisher_KCNJ6.csv` | Adipose cell-type detection and BH-corrected Fisher exact tests |
| `provenance/plot_1.png` | GTEx bulk per-sample distributions and snRNA-seq detection with adipocyte controls |
| `provenance/plot_2.png` | Bulk tissue ranking, adipocyte detection against markers, KPLBS variant-to-pore map |
| `provenance/plot_3.png` | CELLxGENE adipose cell types and census-wide KCNJ6 ranking |
| `provenance/plot_4.png` | Three-panel summary: adipose cell types, IMPC body composition against Bscl2, bulk tissue ranking |


## Artifacts

- [OpenScientist final report](openscientist_artifacts/final_report.html)
- [OpenScientist final report](openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](openscientist_artifacts/provenance.json)
- [OpenScientist cellxgene adipose celltypes KCNJ6](openscientist_artifacts/provenance_cellxgene_adipose_celltypes_KCNJ6.csv)
- [OpenScientist cellxgene adipose fisher KCNJ6](openscientist_artifacts/provenance_cellxgene_adipose_fisher_KCNJ6.csv)
- [OpenScientist cellxgene wmg KCNJ6 panel all tissues](openscientist_artifacts/provenance_cellxgene_wmg_KCNJ6_panel_all_tissues.csv)
- [OpenScientist evidence matrix KCNJ6 adipocyte hypothesis](openscientist_artifacts/provenance_evidence_matrix_KCNJ6_adipocyte_hypothesis.csv)
- [OpenScientist go decision table KCNJ6](openscientist_artifacts/provenance_go_decision_table_KCNJ6.csv)
- [OpenScientist gtex KCNJ6 persample summary](openscientist_artifacts/provenance_gtex_KCNJ6_persample_summary.csv)
- [OpenScientist gtex bulk medianTPM KCNJ6 panel](openscientist_artifacts/provenance_gtex_bulk_medianTPM_KCNJ6_panel.csv)
- [OpenScientist gtex snrnaseq KCNJ6 panel](openscientist_artifacts/provenance_gtex_snrnaseq_KCNJ6_panel.csv)
- [OpenScientist gtex snrnaseq celltype KCNJ6 panel](openscientist_artifacts/provenance_gtex_snrnaseq_celltype_KCNJ6_panel.csv)
- [OpenScientist plot 1](openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist quickgo P48051 annotations](openscientist_artifacts/provenance_quickgo_P48051_annotations.csv)

## Reference Validation

Checked with `linkml-reference-validator` 0.3.1rc1.

| Outcome | Count |
| --- | --- |
| References checked | 24 |
| Resolved | 24 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 6 |
| Quoted claims found in source | 6 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 24 |
| On topic | 6 |
| Off topic | 0 |

All extracted references resolved successfully.