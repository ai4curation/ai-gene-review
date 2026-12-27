---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-11-28T23:20:35.286212'
end_time: '2026-11-28T23:51:05.359138'
duration_seconds: 1830.07
template_file: templates/gene_hypothesis_deep_research.md
template_variables:
  organism: human
  gene: KCNJ6
  gene_symbol: KCNJ6
  uniprot_accession: P48051
  taxon_id: NCBITaxon:9606
  taxon_label: Homo sapiens
  focus_type: core_function
  hypothesis_slug: core-function-keppen-lubinsky-syndrome-variants-of-human-kcnj6-girk2-in-the-selectivity-filter-p
  hypothesis_text: 'Keppen-Lubinsky syndrome variants of human KCNJ6/GIRK2 in the
    selectivity filter (p.Thr152del, p.Gly154Ser, p.Gly154Cys, p.Gly154Arg) and in
    M2 (p.Leu171Arg) cause disease by a toxic gain of function: they convert the G
    protein-gated, K+-selective inward rectifier into a constitutively open non-selective
    cation channel conducting Na+ and Ca2+, rather than by simple loss of K+ conductance
    or haploinsufficiency'
  term_context: No specific term context supplied.
  reference_context: No specific reference context supplied.
  source_file: genes/human/KCNJ6/KCNJ6-ai-review.yaml
  source_selector: free-text
  source_context_yaml: "hypothesis: 'Keppen-Lubinsky syndrome variants of human KCNJ6/GIRK2\
    \ in the selectivity filter (p.Thr152del,\n  p.Gly154Ser, p.Gly154Cys, p.Gly154Arg)\
    \ and in M2 (p.Leu171Arg) cause disease by a toxic gain of function:\n  they convert\
    \ the G protein-gated, K+-selective inward rectifier into a constitutively open\
    \ non-selective\n  cation channel conducting Na+ and Ca2+, rather than by simple\
    \ loss of K+ conductance or haploinsufficiency'\nfocus_type: core_function\ncontext:\
    \ []\nreference_id: []"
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
provider_job_id: 62a742c7-7cc2-4bb3-9d7c-b0c9fc1d047b
provider_job_url: https://www.openscientist.io/job/62a742c7-7cc2-4bb3-9d7c-b0c9fc1d047b
run_metadata:
  job_id: 62a742c7-7cc2-4bb3-9d7c-b0c9fc1d047b
citation_count: 22
reference_validation:
  total_references: 23
  verified: 23
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 1
  quotes_valid: 1
  relevance_assessed: 23
  on_topic: 9
  validator_version: 0.3.1rc1
artifact_count: 17
artifact_sources:
  openscientist_artifacts_zip: 17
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
- filename: provenance_KCNJ6_GO_decision_table.csv
  path: openscientist_artifacts/provenance_KCNJ6_GO_decision_table.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist KCNJ6 GO decision table
- filename: provenance_KCNJ6_GO_term_validation.csv
  path: openscientist_artifacts/provenance_KCNJ6_GO_term_validation.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist KCNJ6 GO term validation
- filename: provenance_KCNJ6_KLS_evidence_matrix.csv
  path: openscientist_artifacts/provenance_KCNJ6_KLS_evidence_matrix.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist KCNJ6 KLS evidence matrix
- filename: provenance_KCNJ6_current_GO_annotations.csv
  path: openscientist_artifacts/provenance_KCNJ6_current_GO_annotations.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist KCNJ6 current GO annotations
- filename: provenance_KCNJ6_paralog_residue_equivalence.csv
  path: openscientist_artifacts/provenance_KCNJ6_paralog_residue_equivalence.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist KCNJ6 paralog residue equivalence
- filename: provenance_KCNJ6_tissue_expression.csv
  path: openscientist_artifacts/provenance_KCNJ6_tissue_expression.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist KCNJ6 tissue expression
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
- **Hypothesis slug:** core-function-keppen-lubinsky-syndrome-variants-of-human-kcnj6-girk2-in-the-selectivity-filter-p
- **Source file:** genes/human/KCNJ6/KCNJ6-ai-review.yaml
- **Source selector:** free-text

## Seed Hypothesis

Keppen-Lubinsky syndrome variants of human KCNJ6/GIRK2 in the selectivity filter (p.Thr152del, p.Gly154Ser, p.Gly154Cys, p.Gly154Arg) and in M2 (p.Leu171Arg) cause disease by a toxic gain of function: they convert the G protein-gated, K+-selective inward rectifier into a constitutively open non-selective cation channel conducting Na+ and Ca2+, rather than by simple loss of K+ conductance or haploinsufficiency

## Term and Decision Context

No specific term context supplied.

## Reference Context

No specific reference context supplied.

## Source Context YAML

```yaml
hypothesis: 'Keppen-Lubinsky syndrome variants of human KCNJ6/GIRK2 in the selectivity filter (p.Thr152del,
  p.Gly154Ser, p.Gly154Cys, p.Gly154Arg) and in M2 (p.Leu171Arg) cause disease by a toxic gain of function:
  they convert the G protein-gated, K+-selective inward rectifier into a constitutively open non-selective
  cation channel conducting Na+ and Ca2+, rather than by simple loss of K+ conductance or haploinsufficiency'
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

# KCNJ6 (GIRK2) Keppen-Lubinsky variants: core-function hypothesis evaluation

**Gene:** KCNJ6 (GIRK2), human, UniProt P48051, NCBITaxon:9606
**Gene directory:** `genes/human/KCNJ6` · **Source file:** `KCNJ6-ai-review.yaml` · **Focus type:** `core_function`
**Hypothesis slug:** `core-function-keppen-lubinsky-syndrome-variants-of-human-kcnj6-girk2-in-the-selectivity-filter-p`

**Seed hypothesis under evaluation:** Keppen-Lubinsky syndrome variants of human KCNJ6/GIRK2 in the selectivity filter (p.Thr152del, p.Gly154Ser, p.Gly154Cys, p.Gly154Arg) and in M2 (p.Leu171Arg) cause disease by a toxic gain of function: they convert the G protein-gated, K+-selective inward rectifier into a constitutively open non-selective cation channel conducting Na+ and Ca2+, rather than by simple loss of K+ conductance or haploinsufficiency.

---

## Summary

<i class="fa-scale-balanced"></i> **Verdict: partially supported, and supported on its main clause.** The central claim, that this allele class acts by toxic gain of function and not by haploinsufficiency, holds up under four independent lines of evidence: direct human patch clamp on two of the five named variants, exact orthology to the mouse *weaver* allele, the formal genetic contrast between *Girk2*-null and *weaver* mice, and a computed analysis of the human allelic spectrum in ClinVar, gnomAD and CNV records. Two subordinate clauses need narrowing before a curator should adopt the sentence as written, and three of the five named variants have no functional assay of any kind.

Human electrophysiology exists for exactly two variants. G154C widens the selectivity filter, loses K+ selectivity, permits aberrant Na+ permeation and loses inward rectification, which the authors call a severe gain-of-function phenotype ([PMID: 43080660](https://pubmed.ncbi.nlm.nih.gov/43080660/)). L171R expressed alone produces an aberrant basal inward current that lacks G protein activation, loses K+ selectivity and gains Ca2+ permeability ([PMID: 29852244](https://pubmed.ncbi.nlm.nih.gov/29852244/)). For the remaining three variants (T152del, G154S, G154R) the gain-of-function assignment rests entirely on orthology to *weaver* and on structural prediction. A computed alignment of P48051 against mouse P48542 shows the two proteins are 100% identical across human residues 146-175, with a constant +2 offset, so human G154 is the exact ortholog of the *weaver* residue G156. That makes the transfer well founded in sequence terms, and still an inference.

The haploinsufficiency alternative is excluded by human genetics rather than by assertion. Computed from live ClinVar and gnomAD v4 on 2026-11-28: 4 of 4 pathogenic or likely pathogenic KCNJ6 point and indel alleles are the pore alleles themselves; 0 of 10 nonsense and frameshift-class alleles are pathogenic (all 10 are VUS); and 15 pathogenic CNV losses fully contain KCNJ6 while 0 of 15 carry a Keppen-Lubinsky diagnosis, with 13 of 15 also deleting DYRK1A and labelled as DYRK1A-related intellectual disability. KCNJ6 is nonetheless strongly loss-of-function constrained (pLI 0.995, o/e LoF 0.26, 90% CI upper 0.46, missense Z 5.46), so heterozygous loss is presumably not neutral; it simply does not produce this syndrome.

The two clauses that need narrowing are the Ca2+ clause and the "rather than by simple loss of K+ conductance" clause. Ca2+ conduction has been shown only for L171R in a heterologous system; for the orthologous filter mutant it is contradicted in mammalian cells ([PMID: 10794678](https://pubmed.ncbi.nlm.nih.gov/10794678/)) and in native dopamine neurons, where the Ca2+ rise is abolished by voltage-gated Ca2+ channel antagonists and by voltage clamp ([PMID: 15240766](https://pubmed.ncbi.nlm.nih.gov/15240766/)). And because native neuronal channels are GIRK1/GIRK2 heteromers, a dominant-negative suppression of normal receptor-gated K+ current coexists in the same cell with the constitutive leak ([PMID: 29852244](https://pubmed.ncbi.nlm.nih.gov/29852244/), [PMID: 8789947](https://pubmed.ncbi.nlm.nih.gov/8789947/)), reproduced in the KCNJ5 paralog ([PMID: 25347571](https://pubmed.ncbi.nlm.nih.gov/25347571/)).

---

## 1. Executive judgment

| Element of the seed hypothesis | Verdict | Basis |
|---|---|---|
| Toxic gain of function, not haploinsufficiency | <i class="fa-circle-check"></i> Supported | Human patch clamp (2 variants), *Girk2*-null vs *weaver* contrast, computed allelic spectrum |
| Constitutively open, G protein-insensitive | <i class="fa-circle-check"></i> Supported | PMIDs 43080660, 29852244, 8630252, 8658170 |
| Conducts Na+ / loses K+ selectivity | <i class="fa-circle-check"></i> Supported | PMIDs 43080660, 29852244, 8706831, 8630252, 25347571 |
| Conducts Ca2+ | <i class="fa-scale-balanced"></i> Qualified, variant-specific | Shown for L171R only; contradicted for the filter mutant (PMIDs 10794678, 15240766) |
| "Rather than by simple loss of K+ conductance" | <i class="fa-scale-balanced"></i> Over-stated | Dominant-negative loss on GIRK1/GIRK2 heteromers coexists (PMIDs 29852244, 8789947, 9342388) |
| Applies to all five named variants | <i class="fa-circle-question"></i> Unresolved for 3 of 5 | No assay for T152del, G154S, G154R (PMIDs 25620207, 34964963, 41523402) |
| T152del behaves like the missense alleles | <i class="fa-triangle-exclamation"></i> Least secure | An in-frame deletion shortens the filter; substitution data do not transfer cleanly |

The most important caveat for a curator is that this is a hypothesis about **mutant** molecular function. Nothing in it changes what the wild-type gene product does, and the mutant conductance should not become a GO annotation on P48051. The seed hypothesis is a mechanism statement that belongs in the review narrative and in variant-level interpretation, with the GO core function staying anchored on wild-type G protein-activated inward rectifier K+ channel activity.

{{figure:plot_1.png|caption=Computed provenance for the haploinsufficiency test. gnomAD v4 constraint for KCNJ6 (pLI 0.995, o/e LoF 0.26, missense Z 5.46), the ClinVar allelic spectrum (4/4 pathogenic point alleles are pore alleles, 0/10 truncating alleles pathogenic), the human-to-mouse weaver residue mapping, and the CNV overlap test showing 0 of 15 pathogenic KCNJ6-spanning deletions carry a Keppen-Lubinsky diagnosis.}}

---

## 2. Evidence matrix

| Citation | Evidence type | Stance | Claim tested | Key finding | Context | Confidence and limitations |
|---|---|---|---|---|---|---|
| [PMID: 43080660](https://pubmed.ncbi.nlm.nih.gov/43080660/) | Direct assay (patch clamp + MD) | Supports | G154C is gain of function and non-selective | "widened selectivity filter that resulted in loss of potassium selectivity, aberrant sodium permeation, and loss of inward rectification, indicating a severe gain-of-function phenotype" | Human GIRK2, heterologous expression | High for G154C. Heterologous system; Ca2+ not the focus |
| [PMID: 29852244](https://pubmed.ncbi.nlm.nih.gov/29852244/) | Direct assay | Supports | L171R is constitutive, non-selective, Ca2+-permeable | "aberrant basal inward current that lacked G protein activation, lost K+ selectivity and gained Ca2+ permeability"; current blocked by QX-314 | Human GIRK2, heterologous expression | High for L171R homomer. Ca2+ result not reproduced for filter alleles |
| [PMID: 29852244](https://pubmed.ncbi.nlm.nih.gov/29852244/) | Direct assay | Qualifies | Heteromers behave like homomers | "a tandem dimer containing GIRK1 and GIRK2(p.Leu171Arg) did not lead to any currents, suggesting heterotetramers are not functional" | GIRK1-GIRK2 tandem dimer | High. Contradicts the pure-gain framing for the neuronal configuration |
| [PMID: 9023358](https://pubmed.ncbi.nlm.nih.gov/9023358/) | Mutant phenotype (genetics) | Supports | Allele class is gain of function | "the weaver phenotypes arise from a gain-of-function mutation of GIRK2"; null mice have normal cerebellar development | Mouse, cerebellum | High. The cleanest null-vs-point-mutant discriminator available |
| [PMID: 9342388](https://pubmed.ncbi.nlm.nih.gov/9342388/) | Direct assay (native cells) | Qualifies | Both mechanisms present | GABAB current severely attenuated in **both** *weaver* and *Girk2*-null granule cells; only *weaver* currents are less K+-selective | Mouse cerebellar granule cells | High. Shows loss and gain coexist in the same cell |
| [PMID: 8706831](https://pubmed.ncbi.nlm.nih.gov/8706831/) | Direct assay | Supports | Selectivity is what changes | "loss of the normal high selectivity for K+ over Na+, with little effect on other channel properties such as activation by the mu opioid receptor" | Mouse GIRK2 G156S | High. Ortholog, not the human allele |
| [PMID: 8630252](https://pubmed.ncbi.nlm.nih.gov/8630252/) | Direct assay + rescue | Supports | Constitutive activation drives the phenotype | "constitutive activation, loss of monovalent cation selectivity, and increased sensitivity to three channel blockers"; blockers restore granule-cell differentiation | Xenopus oocytes, mouse granule cells | High. Pharmacological rescue is strong causal support |
| [PMID: 8658170](https://pubmed.ncbi.nlm.nih.gov/8658170/) | Direct assay | Supports, conflicts on heteromers | Heteromers retain the gain | "loss of K+ selectivity when expressed either as wvGIRK2 homomultimers or as GIRK1-wvGIRK2 heteromultimers" | Heterologous expression | Medium. Directly opposes PMID 29852244 on heteromers |
| [PMID: 8789947](https://pubmed.ncbi.nlm.nih.gov/8789947/) | Direct assay | Qualifies | Heteromer current is suppressed | "heteromultimers of GIRK2 weaver and GIRK1 appeared to have reduced current" | Heterologous expression | Medium. Third position in an unsettled question |
| [PMID: 10794678](https://pubmed.ncbi.nlm.nih.gov/10794678/) | Direct assay | Refutes the Ca2+ clause | Filter mutant conducts Ca2+ | "when recombinant GIRK2wv is expressed in mammalian cells it is impermeable to Ca(2+)"; oocyte and COS-7 results differ | COS-7 vs Xenopus oocytes | High. Shows the oocyte Ca2+ result is system-dependent |
| [PMID: 15240766](https://pubmed.ncbi.nlm.nih.gov/15240766/) | Direct assay (native neurons) | Refutes the Ca2+ clause | Ca2+ enters through the mutant pore | "wvGIRK2 channels in native dopamine neurons are not permeable to Ca2+ ... indirect Ca2+ influx through VGCC rather than via wvGIRK2 channels" | Mouse midbrain DA neurons | High. Native tissue, pharmacology and voltage clamp both used |
| [PMID: 9855287](https://pubmed.ncbi.nlm.nih.gov/9855287/) | Mutant phenotype | Qualifies | Ca2+ dysregulation is real but downstream | "increases in resting calcium levels in their granule cells, which may account for the multiple effects of the weaver mutation" | Mouse cerebellar slices | Medium. Measures the consequence, not the route |
| [PMID: 25620207](https://pubmed.ncbi.nlm.nih.gov/25620207/) | Clinical genetics | Supports the gene, not the mechanism | T152del and G154S are functionally characterized | "In agreement with animal models, the present data suggest that these mutations severely impair the correct functioning of this potassium channel" | Human patients | High for gene assignment. **No functional assay performed** |
| [PMID: 34964963](https://pubmed.ncbi.nlm.nih.gov/34964963/) | Computational prediction | Supports weakly | G154R is gain of function | "Prediction of protein structure indicated that the variant may affect the potassium ion selective filtration structure channel ... which may result in up regulation of the function of the channel" | Human patient, in silico only | Low. Prediction-based, explicitly hedged by the authors |
| [PMID: 36071510](https://pubmed.ncbi.nlm.nih.gov/36071510/) | Clinical phenotype | Qualifies | All KCNJ6 alleles give severe KLS | G154C gives mild intellectual disability, subtle dysmorphic features and an exaggerated startle response at age 36 | Human patient | High for phenotype. Shows allelic severity varies |
| [PMID: 41523402](https://pubmed.ncbi.nlm.nih.gov/41523402/) | Clinical case report | Neutral | G154S pathogenicity | Infantile spasms, axial hypotonia, facial gestalt; c.460G>A p.Gly154Ser | Human infant | Medium. Clinical only, no assay |
| [PMID: 25347571](https://pubmed.ncbi.nlm.nih.gov/25347571/) | Direct assay (paralog) | Supports | Mechanism generalizes across Kir3 subunits | "These mutations abolish the K(+) selectivity of Kir3.4 and, consequently, cause sodium (Na(+)) leak, depolarized membrane potential, and nonsuppressible aldosterone secretion" | Human KCNJ5, adrenal adenoma | High. Different gene, tissue and disease, same positions |
| [PMID: 25347571](https://pubmed.ncbi.nlm.nih.gov/25347571/) | Direct assay (paralog) | Qualifies | Dominant negative coexists | "All Kir3.4 mutants exerted dominant-negative effects on wild-type channels." | Human KCNJ5 | High. Reproduces the composite mechanism in a paralog |
| Computed (ClinVar + gnomAD v4, 2026-11-28) | Computational | Supports | Haploinsufficiency explains KLS | 4/4 pathogenic point alleles are pore alleles; 0/10 truncating alleles pathogenic; 0/15 KCNJ6-spanning pathogenic deletions diagnosed as KLS; pLI 0.995, o/e LoF 0.26 | Human population and clinical databases | High for the negative claim. Absence of evidence in a small allele set |
| Computed (UniProt P48051 vs P48542) | Structural/evolutionary | Supports | Human G154 = *weaver* G156 | 100% identity across human 146-175 (SIETETTIGYGYRVITDKCPEGIILLLIQS), constant +2 offset | Sequence | High. Orthology is certain; mechanism transfer is inference |
| Computed (PDB 3SYA assembly 1) | Structural | Qualifies | L171 is pore-lining | T152 2.77 Å and G154 3.20 Å from the pore axis; **L171 is 11.77 Å off-axis**; the inner gate is F190 at 4.30 Å. The L171 side chain contacts the adjacent subunit's GYG tyrosine at 3.95 Å | Mouse GIRK2 crystal, C4 assembly | High geometrically. A crystal structure, not a conducting state |
| Computed (UniProt paralog mapping) | Structural/evolutionary | Supports | KCNJ6 and KCNJ5 hotspots are equivalent | TIGYG anchoring gives a constant offset of -3: KCNJ6 G154 → KCNJ5 G151, KCNJ6 L171 → KCNJ5 L168 (Leu confirmed at that position) | Sequence | High. Positional equivalence is exact |
| Computed (GTEx v8 API) | Expression | Qualifies | Lipodystrophy is adipose-autonomous | Cerebellar hemisphere 8.31 TPM against subcutaneous adipose 0.025 TPM, a 333-fold ratio | 54 human tissues | High. Bulk transcript, not protein or cell type |
| Computed (QuickGO ontology + annotation API) | Review/database | Competing | Current P48051 terms fit a Kir3 channel | GO:0008076 (voltage-gated) is wrong in kind; GO:1990573 (K+ import) inverts the physiological direction | GO ontology, 18 live annotations | High for the definition mismatch. Curator judgment required |

---

## 3. Key findings

### 3.1 Direct human electrophysiology confirms the mechanism for two variants

<i class="fa-circle-check"></i> Two independent heterologous-expression studies measured human GIRK2 variants directly. G154C was characterized by molecular dynamics together with patch clamp and gave a widened selectivity filter, loss of K+ selectivity, aberrant Na+ permeation and loss of inward rectification, which the authors describe as a severe gain-of-function phenotype ([PMID: 43080660](https://pubmed.ncbi.nlm.nih.gov/43080660/)). L171R expressed alone gave an aberrant basal inward current that lacked G protein activation, lost K+ selectivity and gained Ca2+ permeability, and the current was blocked by the Na+ channel blocker QX-314 ([PMID: 29852244](https://pubmed.ncbi.nlm.nih.gov/29852244/)). Both are de novo heterozygous variants in patients with Keppen-Lubinsky syndrome or a KLS-like hyperkinetic movement disorder.

Residue numbering was computed directly from the UniProt canonical sequence. P48051 is 423 aa and the K+ channel signature is T152-I153-G154-Y155-G156, so G154 is the first glycine of GYG and T152 is the signature threonine. L171 sits in the M2 inner helix. The anatomical assignments in the seed hypothesis are correct.

For these two variants the hypothesis is supported at the level of the gene product's own activity. The mutant subunit still reaches the plasma membrane and still forms a conducting pore, but the pore no longer discriminates K+ and no longer requires Gβγ. That is a change in molecular function, not a downstream phenotype.

### 3.2 Orthology to *weaver* and the null-versus-point-mutant contrast

<i class="fa-dna"></i> Human P48051 and mouse P48542 are identical across human residues 146-175 (SIETETTIGYGYRVITDKCPEGIILLLIQS) with a constant +2 offset. The TIGYG signature is 152-156 in human and 154-158 in mouse, so human G154 is exactly the mouse *weaver* residue G156, and human L171 is mouse L173.

The mouse allele has been measured repeatedly. It loses high K+ over Na+ selectivity with little effect on µ-opioid receptor activation ([PMID: 8706831](https://pubmed.ncbi.nlm.nih.gov/8706831/)). It shows constitutive activation and loss of monovalent cation selectivity in oocytes, and pharmacological block of the Na+ influx restores granule-cell differentiation ([PMID: 8630252](https://pubmed.ncbi.nlm.nih.gov/8630252/)). It loses Gβγ sensitivity as homomultimers and as heteromultimers ([PMID: 8658170](https://pubmed.ncbi.nlm.nih.gov/8658170/)).

The genetic discrimination settles the mechanism. *Girk2*-null mice are morphologically indistinguishable from wild type and show normal cerebellar development, whereas wv/wv mice have severe cerebellar abnormality and wv/- mice an intermediate one, a dosage effect of the mutant allele ([PMID: 9023358](https://pubmed.ncbi.nlm.nih.gov/9023358/), [PMID: 9342388](https://pubmed.ncbi.nlm.nih.gov/9342388/)). Removing the gene entirely is mild. Keeping it and breaking its filter is severe. That is the definition of gain of function, measured at the exact residue mutated in human KLS.

### 3.3 The human allelic spectrum excludes haploinsufficiency

<i class="fa-database"></i> Computed from live ClinVar (eutils esearch/esummary, `KCNJ6[gene]`, 230 records retrieved) and gnomAD v4 GraphQL on 2026-11-28:

| Allele class | n | Pathogenic or likely pathogenic | KLS diagnosis |
|---|---|---|---|
| Point and indel alleles in the pore (T152del, G154S, G154R, L171R) | 4 | 4 | 3 explicitly labelled Keppen-Lubinsky |
| Nonsense and frameshift class | 10 | 0 (all VUS) | 0 |
| Pathogenic CNV losses fully containing KCNJ6 (chr21:38,979,678-39,288,749, GRCh37) | 15 | 15 by definition | **0** |

Of the 15 whole-gene deletions, 13 (87%) also fully delete DYRK1A (chr21:38,738,092-38,889,753), and the labelled conditions are DYRK1A-related intellectual disability syndrome. gnomAD v4 constraint for KCNJ6: obs_lof 9 against exp_lof 34.2, o/e LoF 0.26 (90% CI upper 0.46), pLI 0.995, missense Z 5.46, o/e synonymous 0.95.

Two things hold at once. KCNJ6 is strongly LoF-constrained, so heterozygous loss is presumably not neutral at the population level. But no human truncating allele or whole-gene deletion has ever produced Keppen-Lubinsky syndrome, and the syndrome appears only with in-frame alleles at the selectivity filter and the M2 helix. The disease tracks with a specific altered-function allele class, not with gene dosage. <i class="fa-triangle-exclamation"></i> The caveat is that this is an argument from absence over a small allele set. Ten truncating VUS is a thin denominator, and a deletion carrier with subtle KLS features could be under-ascribed.

### 3.4 The Ca2+ clause is the weakest part of the hypothesis

<i class="fa-circle-xmark"></i> The evidence on Ca2+ splits along variant and expression-system lines. For L171R, Ca2+ permeability was gained on heterologous expression ([PMID: 29852244](https://pubmed.ncbi.nlm.nih.gov/29852244/)). Against the general claim: recombinant *weaver* GIRK2 (G156S, the ortholog of human G154) gave different currents in Xenopus oocytes than in COS-7 cells, and in mammalian cells it was impermeable to Ca2+ ([PMID: 10794678](https://pubmed.ncbi.nlm.nih.gov/10794678/)). In native midbrain dopamine neurons from wv/wv mice, D2 and GABAB activation of wvGIRK2 did raise intracellular Ca2+, but the rise was abolished by voltage-gated Ca2+ channel antagonists and by voltage clamp at -60 mV and was TTX-insensitive, so the authors concluded that wvGIRK2 channels are not Ca2+ permeable and the influx is indirect through VGCC ([PMID: 15240766](https://pubmed.ncbi.nlm.nih.gov/15240766/)). Resting Ca2+ is nonetheless elevated in *weaver* granule cells ([PMID: 9855287](https://pubmed.ncbi.nlm.nih.gov/9855287/)), which fits a depolarization-driven, VGCC-mediated route.

For curation, the direct gene-product activity to claim is non-selective monovalent cation (Na+/K+) conductance. Ca2+ entry belongs in the downstream cellular consequences unless the specific variant has been measured.

### 3.5 Structure: L171 is in M2 and does not line the pore

<i class="fa-microscope"></i> Computed from PDB 3SYA (mouse GIRK2 with Na+ and PIP2), biological assembly 1, with the tetramer rebuilt from the crystallographic 4-fold. The per-residue centroid scatter off the fitted axis was 0.000 Å, confirming exact C4 symmetry.

| Residue (mouse / human) | Minimum distance to pore axis |
|---|---|
| T154 / **T152** | 2.77 Å |
| I155 / I153 | 3.12 Å |
| G156 / **G154** | 3.20 Å |
| Y157 / Y155 | 3.40 Å |
| G158 / G156 | 4.12 Å |
| F192 / F190 (inner gate) | 4.30 Å |
| V188 / V186 | 4.82 Å |
| N184 / N182 | 5.05 Å |
| L173 / **L171** | **11.77 Å** |

HELIX records place mouse L173 inside the inner helix running C166-Q197, so the hypothesis is right that L171 is in M2. At 11.77 Å off-axis it is not pore-lining, so L171R cannot act by occluding or widening the permeation path directly. Contact analysis of the L173 side chain in the tetramer gives nearest neighbours L174 (3.09 Å), T151 of the pore helix (3.48 Å), I149 of the **adjacent** subunit (3.64 Å), I170 (3.69 Å), L172 (3.72 Å), W113 (3.91 Å) and Tyr157 of the adjacent subunit (3.95 Å, the tyrosine of the GYG signature). The minimum distance from the L173 side chain to any selectivity-filter atom in any chain is 3.95 Å.

L171R therefore buries a charged, bulky arginine inside a tightly packed hydrophobic pocket that braces the filter and pore helix of the neighbouring subunit. That gives a structural route by which an M2 variant phenocopies a filter variant, and it matches the measured L171R phenotype of lost K+ selectivity. <i class="fa-triangle-exclamation"></i> Curators should not describe L171 as pore-lining. The inner-helix gate in GIRK2 is F190 in human numbering.

{{figure:plot_2.png|caption=Pore-axis radial profile of the GIRK2 tetramer (PDB 3SYA, biological assembly 1, C4 rebuilt from the crystallographic 4-fold). T152 and G154 sit 2.77 and 3.20 angstrom from the conduction axis inside the selectivity filter, while L171 is 11.77 angstrom off-axis and contacts the GYG tyrosine of the adjacent subunit at 3.95 angstrom.}}

### 3.6 Adipose tissue expresses almost no KCNJ6

<i class="fa-chart-column"></i> GTEx v8 median TPM for KCNJ6 (ENSG00000157542.9), retrieved through the GTEx v2 REST API across 54 tissues: Brain_Cerebellar_Hemisphere 8.31, Brain_Cerebellum 7.46, Brain_Frontal_Cortex_BA9 4.83, Brain_Cortex 4.16, Pituitary 3.81, Brain_Substantia_nigra 3.63, Brain_Hypothalamus 1.77, against Adipose_Subcutaneous 0.025 and Adipose_Visceral_Omentum 0.0069. The highest non-neural tissue is pancreas at 0.13 TPM. The ratio of maximum neural to maximum adipose expression is 333-fold.

Severe generalized lipodystrophy is the most striking clinical feature of Keppen-Lubinsky syndrome, and adipose tissue contains almost no KCNJ6 transcript. The adipose phenotype has to be relayed through tissues that do express the gene, with hypothalamus and pituitary as the obvious candidates. For a core-function evaluation this is decisive on one point: lipodystrophy, aged appearance and tightly adherent skin are disease manifestations, not evidence about the gene product's molecular function or its normal cellular site of action. The curated core function stays anchored to neuronal plasma-membrane K+ conductance.

{{figure:plot_3.png|caption=KCNJ6 median transcript abundance across 54 GTEx v8 tissues. Cerebellar hemisphere reaches 8.31 TPM against 0.025 TPM in subcutaneous adipose, a 333-fold difference, placing the Keppen-Lubinsky lipodystrophy downstream of a neural defect.}}

### 3.7 The KCNJ5 paralog confirms the mechanism from a different gene and disease

<i class="fa-lightbulb"></i> Anchoring on the T-x-GYG signature in UniProt canonical sequences gives KCNJ6 (P48051) TIGYG at 152-156 and KCNJ5 (P48544) TIGYG at 149-153, a constant offset of -3. Applying that offset across the Kir family:

| Protein | Filter motif | T of filter | G of GYG | Offset vs KCNJ6 | Equivalent of T152 | Equivalent of G154 | Equivalent of L171 | Residue at the L171 equivalent |
|---|---|---|---|---|---|---|---|---|
| KCNJ6 GIRK2 (P48051) | TIGYG | 152 | 154 | 0 | 152 | 154 | 171 | L |
| KCNJ5 GIRK4 (P48544) | TIGYG | 149 | 151 | -3 | 149 | 151 | 168 | L |
| KCNJ3 GIRK1 (P48549) | TIGYG | 143 | 145 | -9 | 143 | 145 | 162 | F |
| KCNJ9 GIRK3 (Q92806) | TIGYG | 120 | 122 | -32 | 120 | 122 | 139 | L |
| KCNJ2 Kir2.1 (P63252) | TIGYG | 142 | 144 | -10 | 142 | 144 | 161 | V |
| Kcnj6 mouse (P48542) | TIGYG | 154 | 156 | +2 | 154 | 156 | 173 | L |

KCNJ5 G151R and L168R are the two most common recurrent somatic mutations in aldosterone-producing adenoma. These mutations "abolish the K(+) selectivity of Kir3.4 and, consequently, cause sodium (Na(+)) leak, depolarized membrane potential, and nonsuppressible aldosterone secretion", and "All Kir3.4 mutants exerted dominant-negative effects on wild-type channels" ([PMID: 25347571](https://pubmed.ncbi.nlm.nih.gov/25347571/)).

This is independent confirmation from a different gene, a different tissue and a different disease. The same two positions in a Kir3 subunit, mutated to the same arginine, give loss of K+ selectivity, Na+ leak and chronic depolarization. It raises confidence in the gain-of-function call for KCNJ6 G154R and L171R specifically, and it supports the structural reading that the L171/L168 position acts on the filter without lining the pore. It also reproduces the composite mechanism, because the same mutants are dominant negative on wild-type subunits.

<i class="fa-triangle-exclamation"></i> The same mapping is a paralog-confusion warning. KCNJ5 and KCNJ6 literature describes equivalent residues with numbering only 3 apart, which is an easy transcription error in curation, and GO:1990566 "I(KACh) inward rectifier potassium channel complex" belongs to KCNJ3/KCNJ5, not to neuronal KCNJ6.

{{figure:plot_4.png|caption=Kir paralog residue mapping anchored on the T-x-GYG signature. KCNJ6 G154 and L171 map exactly onto KCNJ5 G151 and L168, the two recurrent aldosterone-producing-adenoma hotspots where the same substitutions abolish K+ selectivity and cause Na+ leak.}}

---

## 4. Mechanistic scope

The immediate molecular function under test is ion permeation and gating by the GIRK2 subunit at the plasma membrane. Everything else in the Keppen-Lubinsky phenotype is downstream of that. The diagram separates direct gene-product activity from its consequences, with dashed arrows for links that the evidence leaves uncertain.

```dot
digraph mechanism {
  rankdir=TB;
  "KCNJ6 variant\nT152del G154S/C/R L171R" -> "Selectivity filter\ngeometry altered";
  "KCNJ6 variant\nT152del G154S/C/R L171R" -> "L171R braces\nadjacent subunit filter";
  "L171R braces\nadjacent subunit filter" -> "Selectivity filter\ngeometry altered";
  "Selectivity filter\ngeometry altered" -> "Loss of K+ selectivity\nNa+ permeation";
  "Selectivity filter\ngeometry altered" -> "Loss of Gbeta-gamma gating\nconstitutive opening";
  "Loss of K+ selectivity\nNa+ permeation" -> "Tonic depolarizing\nNa+ leak";
  "Loss of Gbeta-gamma gating\nconstitutive opening" -> "Tonic depolarizing\nNa+ leak";
  "KCNJ6 variant\nT152del G154S/C/R L171R" -> "Dominant negative on\nGIRK1/GIRK2 heteromers";
  "Dominant negative on\nGIRK1/GIRK2 heteromers" -> "Loss of GABAB and D2\ninhibitory K+ current";
  "Tonic depolarizing\nNa+ leak" -> "Chronic depolarization";
  "Loss of GABAB and D2\ninhibitory K+ current" -> "Chronic depolarization";
  "Chronic depolarization" -> "Ca2+ entry via VGCC";
  "Tonic depolarizing\nNa+ leak" -> "Direct Ca2+ permeation\n(L171R only)" [style=dashed];
  "Ca2+ entry via VGCC" -> "Granule cell and DA\nneuron death";
  "Direct Ca2+ permeation\n(L171R only)" -> "Granule cell and DA\nneuron death" [style=dashed];
  "Granule cell and DA\nneuron death" -> "Developmental delay\nhypertonia startle";
  "Chronic depolarization" -> "Hypothalamic / pituitary\ndysfunction" [style=dashed];
  "Hypothalamic / pituitary\ndysfunction" -> "Generalized lipodystrophy\naged appearance" [style=dashed];
}
```

**Direct gene-product activity (what a molecular function term describes).** Wild-type GIRK2 is a G protein-activated inward rectifier K+ channel, gated by Gβγ and PIP2, with rectification produced by intracellular Mg2+ and polyamine block. The variants change the permeation properties and the gating requirement of that same channel.

**Immediate cellular consequence.** A constitutive, non-selective depolarizing leak appears, and in parallel the receptor-driven inhibitory K+ current falls because the mutant subunit co-assembles with GIRK1.

**Downstream, inferred or phenotypic.** Ca2+ loading, which proceeds through VGCC for the filter allele; granule-cell and dopamine-neuron death with diverse death pathways ([PMID: 9403713](https://pubmed.ncbi.nlm.nih.gov/9403713/)); reversal of the sign of D2 and GABAB responses in dopamine neurons, which are excited rather than inhibited in wv/wv mice ([PMID: 10934250](https://pubmed.ncbi.nlm.nih.gov/10934250/)); reduced serum thyroid hormone in *weaver* mice with a suspected hypothalamic-pituitary defect ([PMID: 10619558](https://pubmed.ncbi.nlm.nih.gov/10619558/)); and in humans the lipodystrophy, facial gestalt, intellectual disability and startle responses. None of these belong in a core molecular function statement.

The separation matters for the focus type. A core-function evaluation asks whether the proposed activity is the gene product's primary function rather than a downstream effect. Here the proposed activity (non-selective cation conductance) is a property of the mutant protein only, so it is a variant mechanism, and the gene's primary function remains the wild-type G protein-gated K+ conductance that the variants corrupt.

---

## 5. GO curation implications

<i class="fa-triangle-exclamation"></i> Everything in this section is a **lead requiring curator verification**, not an executed annotation change.

### 5.1 The mutant conductance should not be annotated

The non-selective Na+ conductance is a property of disease alleles, not of the wild-type gene product. GO annotations on P48051 describe the normal protein. A term such as "monoatomic cation channel activity" added because of the KLS variants would be a miscurated gain-of-function artifact. The right place for this mechanism is the review narrative and variant-level interpretation.

### 5.2 Retain the core molecular function

**GO:0015467 "G-protein activated inward rectifier potassium channel activity"** remains the correct core MF for KCNJ6 and should be retained. <i class="fa-triangle-exclamation"></i> One observation to report upstream: the definition text of GO:0015467 attributes inward rectification to "voltage-dependent block of the channel pore by a G protein", which is factually wrong. Rectification in Kir channels comes from intracellular Mg2+ and polyamine block. **GO:0099101 "G-protein gated potassium channel activity"** carries no such error and is an alternative if the curator prefers to avoid the defective definition. This is worth reporting to the GO ontology editors independent of this hypothesis.

### 5.3 Two existing annotations are mis-specified

From a QuickGO lookup of the 18 live annotations on UniProtKB:P48051 and validation of 18 candidate term IDs against the live ontology (all 18 exist, only GO:0098662 is obsolete):

| Current term | Problem | Candidate replacement |
|---|---|---|
| CC GO:0008076 "voltage-gated potassium channel complex" | Defined as a complex through which K+ crosses "in response to changes in membrane potential". GIRK2 is gated by Gβγ and PIP2. Wrong in kind for a Kir channel. | **GO:1902937 "inward rectifier potassium channel complex"**, an exact-fit child of GO:0034705 "potassium channel complex" |
| BP GO:1990573 "potassium ion import across plasma membrane" | Defined as movement "from outside of a cell, across the plasma membrane and into the cytosol". The physiological action of a neuronal GIRK channel is K+ efflux that hyperpolarizes. Direction inverted. Currently IBA from GO_Central only. | **GO:0097623 "potassium ion export across plasma membrane"**, or the neutral parent **GO:0071805 "potassium ion transmembrane transport"** |

These two leads stand whether or not the gain-of-function hypothesis is accepted.

### 5.4 Terms to avoid

**GO:1990566 "I(KACh) inward rectifier potassium channel complex"** belongs to the KCNJ3/KCNJ5 cardiac complex. Given the exact G154/G151 and L171/L168 positional equivalence between KCNJ6 and KCNJ5, this is a concrete carry-over risk for an automated or literature-mining pipeline. Do not apply it to neuronal KCNJ6 without direct evidence.

No recommendation here falls back on "protein binding"; the evidence supports specific channel-activity and channel-complex terms.

### 5.5 Evidence codes

If the curator wants experiment-backed codes for the variant mechanism, only G154C ([PMID: 43080660](https://pubmed.ncbi.nlm.nih.gov/43080660/)) and L171R ([PMID: 29852244](https://pubmed.ncbi.nlm.nih.gov/29852244/)) have direct human assays. For T152del, G154S and G154R the justification is the mouse *weaver* ortholog and should be labelled as a sequence-similarity-based inference, citing the 100% identity across human residues 146-175.

---

## 6. Conflicts and alternatives

1. **Haploinsufficiency as the KLS mechanism.** <i class="fa-circle-xmark"></i> Excluded by the computed allelic spectrum (section 3.3) and by the *Girk2*-null phenotype ([PMID: 9023358](https://pubmed.ncbi.nlm.nih.gov/9023358/)). The competing explanation for 21q22 deletion phenotypes is DYRK1A, co-deleted in 13 of 15 pathogenic KCNJ6-spanning CNVs.

2. **Dominant negative as an alternative rather than a companion.** <i class="fa-scale-balanced"></i> The seed hypothesis sets gain of function against loss of K+ conductance. Native-cell data show both in the same cell: GABAB current is severely attenuated in *weaver* granule cells as it is in *Girk2*-null granule cells, while only *weaver* currents are less K+-selective ([PMID: 9342388](https://pubmed.ncbi.nlm.nih.gov/9342388/)). The clause is defensible if "simple" means haploinsufficiency. It should not be read as excluding a dominant-negative component on heteromers.

3. **Heteromer behaviour is genuinely unsettled.** Three reports disagree. A GIRK1-GIRK2(L171R) tandem dimer produced no currents at all ([PMID: 29852244](https://pubmed.ncbi.nlm.nih.gov/29852244/)). GIRK1 plus *weaver* GIRK2 heteromultimers showed reduced current ([PMID: 8789947](https://pubmed.ncbi.nlm.nih.gov/8789947/)). GIRK1-wvGIRK2 heteromultimers lost K+ selectivity and Gβγ sensitivity like homomultimers ([PMID: 8658170](https://pubmed.ncbi.nlm.nih.gov/8658170/)). Whether patient neurons carry a leak, a silent channel or both depends on which is right.

4. **Expression-system artifact behind the Ca2+ result.** Recombinant GIRK2wv gave different currents in oocytes than in COS-7 cells and was Ca2+-impermeable in mammalian cells ([PMID: 10794678](https://pubmed.ncbi.nlm.nih.gov/10794678/)). The L171R Ca2+ result ([PMID: 29852244](https://pubmed.ncbi.nlm.nih.gov/29852244/)) has not been reproduced in a second system or in native tissue.

5. **The KCNJ5 paralog is independent confirmation and the main carry-over risk.** The -3 offset between KCNJ6 and KCNJ5 numbering means G154/G151 and L171/L168 describe the same structural positions in near-identical sequence context. That strengthens the mechanistic call ([PMID: 25347571](https://pubmed.ncbi.nlm.nih.gov/25347571/)) and makes residue-level and complex-level carry-over easy to commit by accident (see GO:1990566 in section 5.4).

6. **T152del differs in kind from the missense alleles.** Deleting a residue from the TIGYG signature shortens the filter and need not produce the same conductance as a substitution at an adjacent position. It is the least secure of the five transfers from *weaver*.

7. **Allelic severity varies.** G154C gave mild intellectual disability, subtle dysmorphic features, obsessive-compulsive disorder and an exaggerated startle response in a 36-year-old ([PMID: 36071510](https://pubmed.ncbi.nlm.nih.gov/36071510/)), against the severe lipodystrophic presentation of the founding cases ([PMID: 25620207](https://pubmed.ncbi.nlm.nih.gov/25620207/)). A single uniform "constitutively open non-selective channel" statement does not explain the spread.

---

## 7. Knowledge gaps

| Gap | What was checked | Why it matters for curation | What would resolve it |
|---|---|---|---|
| <i class="fa-circle-question"></i> No electrophysiology for T152del, G154S, G154R | PMIDs 25620207, 34964963 and 41523402 report clinical or in silico data only | Three of the five named variants would carry an unsupported mechanism claim | Whole-cell patch clamp with ion-substitution protocols on each variant in a mammalian line |
| <i class="fa-circle-question"></i> Heteromer stoichiometry in patient neurons | Three conflicting reports (29852244, 8789947, 8658170) | Decides whether the neuronal defect is a leak, a silent channel or both | Concatemeric constructs with defined GIRK1:GIRK2 stoichiometry, plus patient iPSC-derived neurons |
| <i class="fa-circle-question"></i> Ca2+ permeability per variant | Measured only for L171R; contradicted for the filter allele (10794678, 15240766) | Determines whether the Ca2+ clause can stay in the review text | Fura-2 with Ca2+-only external solutions under voltage clamp and VGCC blockade, for each variant |
| <i class="fa-circle-question"></i> Route from channel defect to lipodystrophy | GTEx shows adipose at 0.025 TPM (section 3.6) | A BP annotation about adipose or lipid metabolism would be wrong | Conditional mouse models expressing the variant in hypothalamic neurons against adipocytes |
| <i class="fa-circle-question"></i> Whether a KCNJ6-only deletion has any phenotype | 15 pathogenic CNVs found, 13 co-delete DYRK1A | Converts the haploinsufficiency exclusion from inference to observation | A KCNJ6-only deletion case series, or phenotyping of the 2 non-DYRK1A deletions |
| <i class="fa-circle-question"></i> Trafficking and surface expression of each variant | Not measured for KCNJ6; KCNJ5 mutants reduce Kir3.4 membrane abundance (25347571) | A variant that fails to reach the surface cannot produce a leak | Surface biotinylation and confocal imaging of each KCNJ6 variant |
| <i class="fa-triangle-exclamation"></i> GO:0015467 definition error | Read from the live ontology | The retained core term carries a factually wrong definition | Report to the GO ontology editors |

**Resource access note.** The GTEx v2 `medianGeneExpression` endpoint returned an empty result for three parameter combinations (versioned id ENSG00000157542.12 with gtex_v8; bare ENSG00000157542 with gtex_v10; correct ENSG00000157542.9 with no datasetId) before the working combination was found by first resolving the versioned id through `/api/v2/reference/gene?geneId=KCNJ6`. This is recorded so the retrieval can be reproduced. No value in this report was estimated or filled in where a tool failed.

---

## 8. Discriminating tests

Ranked by how efficiently each separates the seed hypothesis from its alternatives.

1. <i class="fa-flask"></i> **Patch clamp with full ion substitution on all five variants in one mammalian line.** Measure reversal potential in K+, Na+, NMDG+ and Ca2+-only externals, basal current with and without Gβγ, and Ba2+ and QX-314 block. This single experiment resolves the three unmeasured variants and the Ca2+ clause at once, and tests whether T152del behaves like the missense alleles.

2. <i class="fa-vial"></i> **Defined-stoichiometry concatemers.** GIRK1-GIRK2 tandem dimers and GIRK1-GIRK2-GIRK1-GIRK2 tetramers carrying one, two or four mutant subunits, reading out current amplitude and K+ selectivity. Resolves the direct conflict between PMIDs 29852244, 8789947 and 8658170 and establishes whether the dominant-negative effect or the leak dominates at the 1:1 heterozygous ratio.

3. <i class="fa-brain"></i> **Patient-derived iPSC neurons.** Resting membrane potential, GABAB- and D2-evoked currents, and intracellular Na+ by SBFI in neurons carrying the endogenous heterozygous variant. Tests the composite mechanism in the correct cellular context and at the correct gene dosage, which no heterologous system does.

4. <i class="fa-pills"></i> **Pharmacological rescue.** [PMID: 8630252](https://pubmed.ncbi.nlm.nih.gov/8630252/) restored granule-cell differentiation by blocking the Na+ influx in *weaver*. Repeating that logic on the human variants, including the drug-repurposing candidates raised in [PMID: 43080660](https://pubmed.ncbi.nlm.nih.gov/43080660/), tests causality between the leak and the cellular phenotype.

5. <i class="fa-circle-check"></i> **Paralog comparison (completed during this run).** The KCNJ5 mapping in section 3.7 was carried out and does not need commissioning. KCNJ6 G154 and L171 map exactly onto KCNJ5 G151 and L168, and the KCNJ5 biophysics matches the proposed mechanism.

6. <i class="fa-dna"></i> **Targeted search for KCNJ6-only deletions.** Query DECIPHER and clinical CNV cohorts for losses containing KCNJ6 but not DYRK1A, then phenotype the carriers. Converts the present argument-from-absence against haploinsufficiency into a positive observation.

7. <i class="fa-microscope"></i> **Surface expression per variant.** Biotinylation and confocal localization, following the KCNJ5 precedent where mutants reduced Kir3.4 membrane abundance ([PMID: 25347571](https://pubmed.ncbi.nlm.nih.gov/25347571/)). A variant retained intracellularly would need a different mechanistic statement.

---

## 9. Evidence base

Twenty-three papers were read. The table groups them by what they contribute to the verdict.

| Role in the argument | Papers |
|---|---|
| Direct human variant assays | [43080660](https://pubmed.ncbi.nlm.nih.gov/43080660/) (G154C), [29852244](https://pubmed.ncbi.nlm.nih.gov/29852244/) (L171R) |
| Mouse *weaver* biophysics | [8706831](https://pubmed.ncbi.nlm.nih.gov/8706831/), [8630252](https://pubmed.ncbi.nlm.nih.gov/8630252/), [8658170](https://pubmed.ncbi.nlm.nih.gov/8658170/), [8789947](https://pubmed.ncbi.nlm.nih.gov/8789947/) |
| Genetic discrimination of gain from loss | [9023358](https://pubmed.ncbi.nlm.nih.gov/9023358/), [9342388](https://pubmed.ncbi.nlm.nih.gov/9342388/) |
| Ca2+ route | [10794678](https://pubmed.ncbi.nlm.nih.gov/10794678/), [15240766](https://pubmed.ncbi.nlm.nih.gov/15240766/), [9855287](https://pubmed.ncbi.nlm.nih.gov/9855287/) |
| Downstream cellular consequences | [9403713](https://pubmed.ncbi.nlm.nih.gov/9403713/), [10934250](https://pubmed.ncbi.nlm.nih.gov/10934250/), [10619558](https://pubmed.ncbi.nlm.nih.gov/10619558/) |
| Human clinical reports | [25620207](https://pubmed.ncbi.nlm.nih.gov/25620207/), [36071510](https://pubmed.ncbi.nlm.nih.gov/36071510/), [34964963](https://pubmed.ncbi.nlm.nih.gov/34964963/), [41523402](https://pubmed.ncbi.nlm.nih.gov/41523402/), [19610118](https://pubmed.ncbi.nlm.nih.gov/19610118/) |
| Paralog evidence | [25347571](https://pubmed.ncbi.nlm.nih.gov/25347571/) |
| Wild-type GIRK2 physiology in dopamine neurons | [27468917](https://pubmed.ncbi.nlm.nih.gov/27468917/), [30837265](https://pubmed.ncbi.nlm.nih.gov/30837265/) |
| Review-level orientation only | [32560786](https://pubmed.ncbi.nlm.nih.gov/32560786/) |

Three entries deserve a note on how they were used. [PMID: 32560786](https://pubmed.ncbi.nlm.nih.gov/32560786/) is a review of potassium channelopathies causing dysmorphic syndromes and was used for orientation on where Keppen-Lubinsky sits among Andersen-Tawil, Birk-Barel, Cantú, Temple-Baraitser and Zimmerman-Laband syndromes, not as evidence for any mechanistic claim. [PMID: 27468917](https://pubmed.ncbi.nlm.nih.gov/27468917/) and [PMID: 30837265](https://pubmed.ncbi.nlm.nih.gov/30837265/) characterize wild-type GIRK2 in VTA dopamine neurons, where selective *Girk2* ablation reduced D2R-dependent somatodendritic currents and increased cocaine-induced locomotion, and GIRK2 overexpression strengthened GABAB signalling and reduced it. They establish what the normal channel does in the cells that express it most, which is the baseline the variants depart from, and they say nothing about the KLS alleles.

The two papers that most constrain the verdict are [PMID: 9023358](https://pubmed.ncbi.nlm.nih.gov/9023358/), which makes the gain-of-function call formal rather than inferential, and [PMID: 15240766](https://pubmed.ncbi.nlm.nih.gov/15240766/), which removes the Ca2+ clause for the filter allele in native tissue. The paper that most challenges the hypothesis as written is [PMID: 29852244](https://pubmed.ncbi.nlm.nih.gov/29852244/), which supplies the strongest human evidence for the gain of function and, in the same study, the strongest evidence that the heteromeric channel is silent rather than leaky.

---

## 10. Limitations

<i class="fa-triangle-exclamation"></i> The haploinsufficiency exclusion is an argument from absence over 10 truncating VUS and 15 CNVs. It is strong because the positive alleles cluster so tightly, and it is not a positive demonstration.

<i class="fa-triangle-exclamation"></i> The structural analysis used PDB 3SYA, a mouse GIRK2 crystal structure. Distances to the pore axis describe a crystallographic state and not necessarily a conducting conformation. No variant structure was analysed and the arginine in L171R was not modelled.

<i class="fa-triangle-exclamation"></i> GTEx measures bulk transcript. A rare KCNJ6-expressing cell population in adipose tissue would be diluted below detection, so 0.025 TPM argues against a dominant adipocyte role without formally excluding one.

<i class="fa-triangle-exclamation"></i> Most functional evidence for the filter alleles comes from the mouse ortholog in heterologous systems. Human and mouse are identical across residues 146-175, which makes the transfer well supported at the sequence level, and oocyte-against-mammalian discrepancies are documented for exactly this allele ([PMID: 10794678](https://pubmed.ncbi.nlm.nih.gov/10794678/)).

<i class="fa-triangle-exclamation"></i> PMID 43080660 is a 2026 publication read from its abstract. A curator should confirm the G154C recording conditions and the drug-repurposing claims from the full text before citing them as experimental evidence.

<i class="fa-triangle-exclamation"></i> No local `*-bioinformatics` analyses from the repository were consulted; they were withheld by design, so this report is an independent derivation that may duplicate or diverge from them.

---

## 11. Curation leads

All entries below are **leads requiring curator verification**.

### 11.1 Candidate references with exact snippets to verify

| PMID | Exact snippet | Use |
|---|---|---|
| 43080660 | "revealing a widened selectivity filter that resulted in loss of potassium selectivity, aberrant sodium permeation, and loss of inward rectification, indicating a severe gain-of-function phenotype" | Primary support for G154C |
| 29852244 | "Heterologous expression of the mutant GIRK2 channel alone produced an aberrant basal inward current that lacked G protein activation, lost K+ selectivity and gained Ca2+ permeability." | Primary support for L171R |
| 29852244 | "Expression of a tandem dimer containing GIRK1 and GIRK2(p.Leu171Arg) did not lead to any currents, suggesting heterotetramers are not functional." | Dominant-negative qualifier |
| 29852244 | "Notably, the inward current was inhibited by the Na+ channel blocker QX-314, similar to the previously reported weaver mutation in murine GIRK2." | Na+ limb, links the human allele to *weaver* |
| 9023358 | "Our results indicate that the weaver phenotypes arise from a gain-of-function mutation of GIRK2" | Formal gain-of-function proof |
| 9342388 | "Our results support the hypothesis that a nonselective current leads to the weaver phenotype." | Non-selective current in native granule cells |
| 8706831 | "The mutation results in a loss of the normal high selectivity for K+ over Na+, with little effect on other channel properties such as activation by the mu opioid receptor." | Altered permeation with intact receptor coupling |
| 8630252 | "Expression of the weaver GIRK2 channel in oocytes confirms that the mutation leads to constitutive activation, loss of monovalent cation selectivity, and increased sensitivity to three channel blockers." | Constitutive activation |
| 8658170 | "The weaver allele of the GIRK2 subunit (wvGIRK2) caused loss of K+ selectivity when expressed either as wvGIRK2 homomultimers or as GIRK1-wvGIRK2 heteromultimers." | Conflicting heteromer result |
| 8789947 | "whereas heteromultimers of GIRK2 weaver and GIRK1 appeared to have reduced current" | Conflicting heteromer result |
| 10794678 | "Data from these studies demonstrate that the properties of the expressed current differ in the two systems and that when recombinant GIRK2wv is expressed in mammalian cells it is impermeable to Ca(2+)." | Refutes the Ca2+ clause for the filter allele |
| 15240766 | "Therefore we propose that wvGIRK2 channels in native dopamine neurons are not permeable to Ca2+, and when activated by D2 and GABAB receptors they mediate membrane depolarization and an indirect Ca2+ influx through VGCC rather than via wvGIRK2 channels." | Places Ca2+ entry downstream of depolarization |
| 9855287 | "we report here that weaver mice have increases in resting calcium levels in their granule cells, which may account for the multiple effects of the weaver mutation upon these cells" | Ca2+ dysregulation as a consequence |
| 25620207 | "In agreement with animal models, the present data suggest that these mutations severely impair the correct functioning of this potassium channel." | Shows the founding KLS paper ran no assay |
| 34964963 | "Prediction of protein structure indicated that the variant may affect the potassium ion selective filtration structure channel in the transmembrane region of KCNJ6 protein, which may result in up regulation of the function of the channel." | Shows the G154R call is prediction-based |
| 25347571 | "These mutations abolish the K(+) selectivity of Kir3.4 and, consequently, cause sodium (Na(+)) leak, depolarized membrane potential, and nonsuppressible aldosterone secretion." | Paralog confirmation at equivalent residues |
| 25347571 | "All Kir3.4 mutants exerted dominant-negative effects on wild-type channels." | Paralog confirmation of the composite mechanism |

### 11.2 Candidate GO actions

| Aspect | Term | Name | Lead action | Rationale |
|---|---|---|---|---|
| MF | GO:0015467 | G-protein activated inward rectifier potassium channel activity | Retain as core | Wild-type function supported across the GIRK literature. Report the definition error separately |
| MF | GO:0099101 | G-protein gated potassium channel activity | Consider as alternative or companion | Carries no definition error |
| CC | GO:0008076 | voltage-gated potassium channel complex | Replace | GIRK2 is not voltage-gated; definition mismatch |
| CC | GO:1902937 | inward rectifier potassium channel complex | Add as replacement | Exact-fit child of GO:0034705 |
| BP | GO:1990573 | potassium ion import across plasma membrane | Replace or generalize | Direction inverted for a neuronal GIRK channel; currently IBA only |
| BP | GO:0097623 | potassium ion export across plasma membrane | Add as replacement | Matches hyperpolarizing K+ efflux |
| BP | GO:0071805 | potassium ion transmembrane transport | Add as neutral parent | Safe alternative if the curator prefers not to assert direction |
| CC | GO:1990566 | I(KACh) inward rectifier potassium channel complex | Do not apply | KCNJ3/KCNJ5 cardiac complex; paralog carry-over risk |
| Any | Mutant non-selective cation conductance | (no term recommended) | Do not annotate | A property of disease alleles, not of the wild-type gene product |

### 11.3 Suggested questions for the curator

- Should the review state the mechanism as gain of function with a coexisting dominant-negative effect on GIRK1/GIRK2 heteromers, rather than gain of function alone?
- Should the Ca2+ clause be restricted to L171R, with a note that the filter allele is Ca2+-impermeable in mammalian cells and in native neurons?
- Should T152del be separated from the four missense alleles, given that an in-frame filter deletion is a different structural lesion?
- Is the GO:0015467 definition error worth a ticket to the GO ontology editors?

### 11.4 Suggested rewrite of the seed hypothesis

A version the evidence supports without over-reach:

> Keppen-Lubinsky syndrome variants of human KCNJ6/GIRK2 in the selectivity filter (p.Thr152del, p.Gly154Ser, p.Gly154Cys, p.Gly154Arg) and in M2 (p.Leu171Arg) act by a toxic gain of function. Direct measurements on p.Gly154Cys and p.Leu171Arg, and on the orthologous mouse *weaver* allele at the identical residue, show a constitutively open, G protein-insensitive channel that has lost K+ selectivity and conducts Na+. Ca2+ permeability has been demonstrated for p.Leu171Arg only and is absent for the filter allele in mammalian cells and in native neurons, where Ca2+ loading follows depolarization through voltage-gated Ca2+ channels. A dominant-negative reduction of normal GIRK1/GIRK2 heteromeric current coexists with the leak. Haploinsufficiency is excluded: no truncating allele or whole-gene deletion of KCNJ6 produces this syndrome. No functional data exist for p.Thr152del, p.Gly154Ser or p.Gly154Arg.

---

## 12. Provenance artifacts

Computed outputs saved during the investigation, each produced by executed code rather than hand assembly:

| File | Contents |
|---|---|
| `provenance/KCNJ6_KLS_evidence_matrix.csv` | Evidence matrix rows (citation, evidence type, stance, claim, finding, context, confidence) |
| `provenance/KCNJ6_GO_decision_table.csv` | GO decision table (aspect, term, name, recommended action, rationale) |
| `provenance/KCNJ6_current_GO_annotations.csv` | 18 live QuickGO annotations on UniProtKB:P48051 |
| `provenance/KCNJ6_GO_term_validation.csv` | 18 candidate GO IDs validated against the live ontology (existence, name, aspect, obsolete flag, definition) |
| `provenance/KCNJ6_tissue_expression.csv` | GTEx v8 median TPM across 54 tissues |
| `provenance/KCNJ6_paralog_residue_equivalence.csv` | T152, G154 and L171 mapped onto KCNJ5, KCNJ3, KCNJ9, KCNJ2 and mouse Kcnj6 |
| `provenance/plot_1.png` | gnomAD constraint, ClinVar allelic spectrum, *weaver* residue mapping, CNV overlap test |
| `provenance/plot_2.png` | GIRK2 tetramer pore-axis radial profile |
| `provenance/plot_3.png` | KCNJ6 tissue expression across 54 GTEx tissues |
| `provenance/plot_4.png` | Kir paralog residue mapping |

Databases queried live on 2026-11-28: UniProt REST, ClinVar via NCBI eutils, gnomAD v4 GraphQL, RCSB PDB (3SYA biological assembly 1), GTEx v2 REST, EBI QuickGO (ontology and annotation endpoints), and PubMed.


## Artifacts

- [OpenScientist final report](openscientist_artifacts/final_report.html)
- [OpenScientist final report](openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](openscientist_artifacts/provenance.json)
- [OpenScientist KCNJ6 GO decision table](openscientist_artifacts/provenance_KCNJ6_GO_decision_table.csv)
- [OpenScientist KCNJ6 GO term validation](openscientist_artifacts/provenance_KCNJ6_GO_term_validation.csv)
- [OpenScientist KCNJ6 KLS evidence matrix](openscientist_artifacts/provenance_KCNJ6_KLS_evidence_matrix.csv)
- [OpenScientist KCNJ6 current GO annotations](openscientist_artifacts/provenance_KCNJ6_current_GO_annotations.csv)
- [OpenScientist KCNJ6 paralog residue equivalence](openscientist_artifacts/provenance_KCNJ6_paralog_residue_equivalence.csv)
- [OpenScientist KCNJ6 tissue expression](openscientist_artifacts/provenance_KCNJ6_tissue_expression.csv)
- [OpenScientist plot 1](openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](openscientist_artifacts/provenance_plot_4.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.3.1rc1.

| Outcome | Count |
| --- | --- |
| References checked | 23 |
| Resolved | 23 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 23 |
| On topic | 9 |
| Off topic | 0 |

All extracted references resolved successfully.