---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-08T05:47:26.388893'
end_time: '2026-12-08T05:47:28.453507'
duration_seconds: 2.06
template_file: templates/gene_hypothesis_deep_research.md
template_variables:
  organism: BACSU
  gene: plsC
  gene_symbol: plsC
  uniprot_accession: O07584
  taxon_id: NCBITaxon:224308
  taxon_label: Bacillus subtilis subsp. subtilis str. 168
  focus_type: free_text
  hypothesis_slug: kgap-plsc-s-enantiomer-rate
  hypothesis_text: 'Can the published coupled-system experiment establish any stereo-preference
    for PlsC at all? Decide that one question and stop.


    Already established; do not re-derive. In a coupled liposome system containing
    PlsY, PlsC converts both enantiomers of lysophosphatidic acid into phosphatidic
    acid with significantly more of the (R) product. No rate on a defined (S) substrate
    exists: that substrate is not commercially available and had to be generated in
    situ, so its lower concentration and the enzyme''s preference are confounded,
    as the authors themselves state. No kinetic constants exist for either enantiomer.
    The enzyme carries the HXXXXD acyltransferase motif, is the only PlsC/AGPAT-family
    protein in the genome, is indispensable, and uses acyl-ACP.


    The single task. Set out the design of that experiment: how the (S) substrate
    was generated, and at what concentration relative to the (R). Then state whether
    the reported product ratio is consistent with equal catalytic efficiency on the
    two enantiomers once the concentration difference is accounted for. Do that arithmetic
    explicitly if the reported numbers permit it, and say plainly if they do not.
    A result compatible with no stereo-preference at all is as valuable as one that
    requires a real preference; say which the data permit, and whether they exclude
    either.


    Stop there. Do not analyse active-site structure, do not survey PlsC-family structures,
    and do not attempt the pathway-wide arithmetic over enantiomer pools. An unresolved
    verdict is acceptable and preferable to a strained one. Do not infer a physiological
    rate from a product ratio in a coupled system where substrate concentrations differ,
    which is the specific error this gap is exposed to, and do not propose a GO annotation
    naming the glycerol-1-phosphate reaction for this enzyme.'
  term_context: No specific term context supplied.
  reference_context: No specific reference context supplied.
  source_file: genes/BACSU/plsC/plsC-ai-review.yaml
  source_selector: free-text
  source_context_yaml: "hypothesis: |-\n  Can the published coupled-system experiment\
    \ establish any stereo-preference for PlsC at all? Decide that one question and\
    \ stop.\n\n  Already established; do not re-derive. In a coupled liposome system\
    \ containing PlsY, PlsC converts both enantiomers of lysophosphatidic acid into\
    \ phosphatidic acid with significantly more of the (R) product. No rate on a defined\
    \ (S) substrate exists: that substrate is not commercially available and had to\
    \ be generated in situ, so its lower concentration and the enzyme's preference\
    \ are confounded, as the authors themselves state. No kinetic constants exist\
    \ for either enantiomer. The enzyme carries the HXXXXD acyltransferase motif,\
    \ is the only PlsC/AGPAT-family protein in the genome, is indispensable, and uses\
    \ acyl-ACP.\n\n  The single task. Set out the design of that experiment: how the\
    \ (S) substrate was generated, and at what concentration relative to the (R).\
    \ Then state whether the reported product ratio is consistent with equal catalytic\
    \ efficiency on the two enantiomers once the concentration difference is accounted\
    \ for. Do that arithmetic explicitly if the reported numbers permit it, and say\
    \ plainly if they do not. A result compatible with no stereo-preference at all\
    \ is as valuable as one that requires a real preference; say which the data permit,\
    \ and whether they exclude either.\n\n  Stop there. Do not analyse active-site\
    \ structure, do not survey PlsC-family structures, and do not attempt the pathway-wide\
    \ arithmetic over enantiomer pools. An unresolved verdict is acceptable and preferable\
    \ to a strained one. Do not infer a physiological rate from a product ratio in\
    \ a coupled system where substrate concentrations differ, which is the specific\
    \ error this gap is exposed to, and do not propose a GO annotation naming the\
    \ glycerol-1-phosphate reaction for this enzyme.\nfocus_type: free_text\ncontext:\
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
    max_iterations: 5
    use_hypotheses: false
    investigation_mode: autonomous
    poll_interval: 30
    timeout: 3600
provider_instance_url: https://www.openscientist.io
provider_job_id: 9d37f0bb-c97e-4aa5-808a-4e38886a11a8
provider_job_url: https://www.openscientist.io/job/9d37f0bb-c97e-4aa5-808a-4e38886a11a8
run_metadata:
  job_id: 9d37f0bb-c97e-4aa5-808a-4e38886a11a8
citation_count: 2
reference_validation:
  total_references: 4
  verified: 4
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 2
  quotes_valid: 1
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:17557823
  relevance_assessed: 4
  on_topic: 0
  needs_review: true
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
- filename: provenance_fig4C_BsPlsC_source_data_tidy.csv
  path: openscientist_artifacts/provenance_fig4C_BsPlsC_source_data_tidy.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist fig4C BsPlsC source data tidy
- filename: provenance_identifiability_scan.csv
  path: openscientist_artifacts/provenance_identifiability_scan.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist identifiability scan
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
- filename: provenance_plsC_stereopreference_arithmetic.csv
  path: openscientist_artifacts/provenance_plsC_stereopreference_arithmetic.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plsC stereopreference arithmetic
- filename: provenance_provenance_contamination_sensitivity.csv
  path: openscientist_artifacts/provenance_provenance_contamination_sensitivity.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist contamination sensitivity
- filename: provenance_provenance_eps_estimator_ensemble.csv
  path: openscientist_artifacts/provenance_provenance_eps_estimator_ensemble.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist eps estimator ensemble
- filename: provenance_srcdata_Source Data Files_Figure 2_2B_BsPlsY_Gel_paper.png
  path: openscientist_artifacts/provenance_srcdata_Source Data Files_Figure 2_2B_BsPlsY_Gel_paper.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist BsPlsY Gel paper
- filename: provenance_srcdata_Source Data Files_Figure 2_2B_Gel_EcPlsY_paper.png
  path: openscientist_artifacts/provenance_srcdata_Source Data Files_Figure 2_2B_Gel_EcPlsY_paper.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist Gel EcPlsY paper
- filename: provenance_srcdata_Source Data Files_Figure 2_2B_Gel_FakA_paper.png
  path: openscientist_artifacts/provenance_srcdata_Source Data Files_Figure 2_2B_Gel_FakA_paper.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist Gel FakA paper
- filename: provenance_srcdata_Source Data Files_Figure 2_2B_Gel_FakB_paper.png
  path: openscientist_artifacts/provenance_srcdata_Source Data Files_Figure 2_2B_Gel_FakB_paper.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist Gel FakB paper
- filename: provenance_srcdata_Source Data Files_Figure 3_3B_Gel_FadD_paper.png
  path: openscientist_artifacts/provenance_srcdata_Source Data Files_Figure 3_3B_Gel_FadD_paper.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist Gel FadD paper
- filename: provenance_srcdata_Source Data Files_Figure 3_3B_Gel_PlsB_paper.png
  path: openscientist_artifacts/provenance_srcdata_Source Data Files_Figure 3_3B_Gel_PlsB_paper.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist Gel PlsB paper
- filename: provenance_srcdata_Source Data Files_Figure 4_4A_Gel_Bsubtilis PlsC_paper.png
  path: openscientist_artifacts/provenance_srcdata_Source Data Files_Figure 4_4A_Gel_Bsubtilis
    PlsC_paper.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist Gel Bsubtilis PlsC paper
- filename: provenance_srcdata_Source Data Files_Figure 4_4A_Gel_EcPlsC_paper.png
  path: openscientist_artifacts/provenance_srcdata_Source Data Files_Figure 4_4A_Gel_EcPlsC_paper.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist Gel EcPlsC paper
---

## Question

# AIGR Gene Hypothesis Deep Research

You are evaluating one focused gene curation hypothesis for AI Gene Review.
This is not a general gene overview. Use the seed hypothesis and source context
below to search for evidence that supports, refutes, narrows, or competes with
the proposed curation decision.

## Target Gene

- **Organism code:** BACSU
- **Taxon:** Bacillus subtilis subsp. subtilis str. 168 (NCBITaxon:224308)
- **Gene directory:** plsC
- **Gene symbol:** plsC
- **UniProt accession:** O07584

## Focus

- **Focus type:** free_text
- **Hypothesis slug:** kgap-plsc-s-enantiomer-rate
- **Source file:** genes/BACSU/plsC/plsC-ai-review.yaml
- **Source selector:** free-text

## Seed Hypothesis

Can the published coupled-system experiment establish any stereo-preference for PlsC at all? Decide that one question and stop.

Already established; do not re-derive. In a coupled liposome system containing PlsY, PlsC converts both enantiomers of lysophosphatidic acid into phosphatidic acid with significantly more of the (R) product. No rate on a defined (S) substrate exists: that substrate is not commercially available and had to be generated in situ, so its lower concentration and the enzyme's preference are confounded, as the authors themselves state. No kinetic constants exist for either enantiomer. The enzyme carries the HXXXXD acyltransferase motif, is the only PlsC/AGPAT-family protein in the genome, is indispensable, and uses acyl-ACP.

The single task. Set out the design of that experiment: how the (S) substrate was generated, and at what concentration relative to the (R). Then state whether the reported product ratio is consistent with equal catalytic efficiency on the two enantiomers once the concentration difference is accounted for. Do that arithmetic explicitly if the reported numbers permit it, and say plainly if they do not. A result compatible with no stereo-preference at all is as valuable as one that requires a real preference; say which the data permit, and whether they exclude either.

Stop there. Do not analyse active-site structure, do not survey PlsC-family structures, and do not attempt the pathway-wide arithmetic over enantiomer pools. An unresolved verdict is acceptable and preferable to a strained one. Do not infer a physiological rate from a product ratio in a coupled system where substrate concentrations differ, which is the specific error this gap is exposed to, and do not propose a GO annotation naming the glycerol-1-phosphate reaction for this enzyme.

## Term and Decision Context

No specific term context supplied.

## Reference Context

No specific reference context supplied.

## Source Context YAML

```yaml
hypothesis: |-
  Can the published coupled-system experiment establish any stereo-preference for PlsC at all? Decide that one question and stop.

  Already established; do not re-derive. In a coupled liposome system containing PlsY, PlsC converts both enantiomers of lysophosphatidic acid into phosphatidic acid with significantly more of the (R) product. No rate on a defined (S) substrate exists: that substrate is not commercially available and had to be generated in situ, so its lower concentration and the enzyme's preference are confounded, as the authors themselves state. No kinetic constants exist for either enantiomer. The enzyme carries the HXXXXD acyltransferase motif, is the only PlsC/AGPAT-family protein in the genome, is indispensable, and uses acyl-ACP.

  The single task. Set out the design of that experiment: how the (S) substrate was generated, and at what concentration relative to the (R). Then state whether the reported product ratio is consistent with equal catalytic efficiency on the two enantiomers once the concentration difference is accounted for. Do that arithmetic explicitly if the reported numbers permit it, and say plainly if they do not. A result compatible with no stereo-preference at all is as valuable as one that requires a real preference; say which the data permit, and whether they exclude either.

  Stop there. Do not analyse active-site structure, do not survey PlsC-family structures, and do not attempt the pathway-wide arithmetic over enantiomer pools. An unresolved verdict is acceptable and preferable to a strained one. Do not infer a physiological rate from a product ratio in a coupled system where substrate concentrations differ, which is the specific error this gap is exposed to, and do not propose a GO annotation naming the glycerol-1-phosphate reaction for this enzyme.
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

# Can the published coupled-system experiment establish any stereo-preference for B. subtilis PlsC?

**Gene:** plsC, *Bacillus subtilis* subsp. *subtilis* str. 168 (NCBITaxon:224308), UniProt **O07584** (PLSC_BACSU, 199 aa)
**Hypothesis slug:** kgap-plsc-s-enantiomer-rate
**Source file:** `genes/BACSU/plsC/plsC-ai-review.yaml`, free-text selector
**Primary source analysed:** Rieche P, Hoekzema M, Gan Q, Berrelkamp-Lahpor C, Ezissi N, Exterkate M, Driessen AJM (2026) *Bacterial lipid synthesizing enzymes PlsY and PlsC utilize both stereo-forms of glycerol-phosphate.* EMBO Rep. [PMID: 42286214](https://pubmed.ncbi.nlm.nih.gov/42286214/), DOI 10.1038/s44319-026-00827-z. Open access. Replicate-level source data retrieved from BioStudies **S-BSST3002**.

---

## Summary

No. The coupled-system experiment cannot establish a stereo-preference for *B. subtilis* PlsC in either direction. The reason is arithmetical and can be stated in one line: the product ratio the authors report as evidence of an (R) preference is **smaller** than the substrate ratio that generated it.

Both arms of the experiment started equal, at 10 mM glycerol-3-phosphate (G3P) or 10 mM glycerol-1-phosphate (G1P). What PlsC saw was not equal. (S)-lysophosphatidic acid is not commercially available, so it was generated in situ by liposome-reconstituted BsPlsY, and BsPlsY itself strongly prefers G3P. From the authors' own deposited replicates, the (R)-LPA pool exceeded the (S)-LPA pool by **5.57-fold** (95% CI 4.35-7.09, p = 0.0001). The phosphatidic acid product ratio was **3.59-fold** raw, or **4.83-fold** after subtracting the matched PlsC-independent background. Equal catalytic efficiency on both enantiomers predicts a product ratio of 5.57 if PlsC is sub-saturated and 1.00 if it is saturated by membrane LPA. The observed 4.83 falls between those two no-preference predictions and its 95% CI (2.96-7.69) contains 5.57.

Seven estimators of the relative specificity constant ε = (k_cat/K_m)_(S)/(k_cat/K_m)_(R), computed on the deposited replicates with 40,000 bootstrap resamples each, all have medians at or above 1. The most fully corrected of them, which removes the difference in both of PlsC's substrates, gives exactly **1.00 (95% CI 0.70-1.40)**. Pooling across estimator choice gives **ε = 1.50 (95% CI 0.77-3.04)**, with P(a real (R) preference is required) = **0.12**. Three objections that would each rescue the published reading were tested and all three failed in the direction that strengthens the no-preference conclusion. The data permit no stereo-preference at all, require none, and exclude neither direction below roughly 1.8-fold, which is the smallest effect an n = 3 design with this scatter could have detected at 80 % power.

The verdict is **unresolved** rather than refuted, for two reasons that are worth separating. The concentration-corrected estimators assume PlsC is first order in bilayer LPA. If the enzyme is instead saturated, the same data would require a 4.83-fold (R) preference. The parameter that fixes the sign, PlsC's K_m for LPA presented in a bilayer, is not recorded in UniProt and a targeted PubMed search returned no papers, so the gap is real and not merely unsearched.

---

## Executive judgment

<i class="fa-scale-balanced"></i> **Unresolved, and the directional claim is weakly supported at best.**

The experiment establishes that BsPlsC converts LPA made from either glycerol-phosphate enantiomer into phosphatidic acid. It does **not** establish a stereo-preference in either direction.

**What the data permit.** Anything from a 1.30-fold (R) preference to a 3.04-fold (S) preference. Equal catalytic efficiency on the two enantiomers is fully compatible with every number in the paper.

**What the data exclude.** The strong (R) preference that the raw bar heights suggest. They do not exclude a modest preference in either direction, and the limit on what they could ever have excluded is set by the replicate count: with the observed scatter (pooled SE on log ε of 0.156), ε must differ from 1 by at least **1.54-fold** to reach p < 0.05 and by **1.79-fold** for 80 % power at n = 3. A preference smaller than 1.8-fold could not have been detected by this design even if it were real and even if the substrate concentrations had been matched.

**The most important caveats**, in order of how much they move the answer:

1. <i class="fa-triangle-exclamation"></i> ε is model-dependent. It assumes PlsC is first order in LPA in both arms. The degree of saturation is unmeasured, and the required (R) preference runs from 0.75 to 4.83 across the plausible K_m range, so the data do not fix even the sign.
2. <i class="fa-triangle-exclamation"></i> n = 3, a single 30 min endpoint, and a non-steady-state coupled cascade.
3. <i class="fa-triangle-exclamation"></i> A second substrate also differs between arms, in the opposite direction. Oleoyl-CoA was 1.52-fold higher in the (S) arm, because the (R) arm consumed 97.4 % of the oleic acid pool.
4. <i class="fa-triangle-exclamation"></i> No chiral chromatography of the LPA or PA products was performed and the enantiomeric purity of the commercial G1P is not stated, so the "(S)" assignment rests entirely on the identity of the supplied glycerol-phosphate.
5. <i class="fa-triangle-exclamation"></i> The acyl donor throughout was FadD-generated oleoyl-CoA, while the only prior experimental study of this enzyme reports that PlsC "used only acyl-ACP as an acyl donor" ([PMID: 17557823](https://pubmed.ncbi.nlm.nih.gov/17557823/), carried by UniProt as ECO:0000269).

---

## Design of the experiment, as asked

| Element | Value |
|---|---|
| Why (S)-LPA was made in situ | "LPA containing a G1P backbone confirmation is not commercially available" (Results, PlsC section) |
| How it was generated | FakA/FakB generate acyl-phosphate from oleic acid and ATP; liposome-reconstituted BsPlsY acylates the supplied glycerol-phosphate to LPA; FadD generates oleoyl-CoA; BsPlsC then makes PA |
| Upstream substrate supplied | **10 mM G3P** (Sigma-Aldrich 94124) or **10 mM G1P** (Scientific Laboratory Supplies 92034). Equal. |
| Enzymes | 0.5 µM FakA, 1 µM FakB, 1 µM BsPlsY, 1 µM FadD, 1 µM BsPlsC |
| Buffer and membrane | 50 mM phosphate pH 7, 10 mM MgCl₂, 2 mM DTT, 1 mg/ml liposomes (DOPE:DOPC:DOPG 1:1:1), 10 mM ATP, 0.4 mM CoA, 0.6 mM oleic acid; 100 µl, 30 min, 37 °C |
| Readout | LC-MS integrated peak areas normalised to a DOPE internal standard; n = 3 |
| **Actual PlsC substrate concentration, (R) vs (S)** | **5.57-fold higher for (R)** (PlsY-only arms); 6.30-fold higher residual in the +PlsC arms; 6.11-fold by within-tube mass balance |
| Second substrate, oleoyl-CoA, (S) vs (R) | **1.52-fold higher in the (S) arm** (95% CI 1.01-2.29, p = 0.076) |
| Kinetic constants reported | **None**, for either enantiomer. Authors: "to verify this assumed enhanced affinity of PlsC for G3P/(R)-LPA, proper kinetic analysis is required. The current in vitro system is, however, unsuitable for such analysis, due to the coupling of enzymes." |

---

## Key findings

### <i class="fa-circle-check"></i> F1. The (S) substrate reaches PlsC at 1/5.57 of the (R) level, and a second substrate differs in the opposite direction

The two arms are not a matched comparison. From the deposited replicate table (BioStudies S-BSST3002, `Figure 4/4C/4C.xlsx`, DOPE-corrected peak areas, n = 3), the PlsY-only arms give LPA 18:1 at 0.5175 ± 0.0597 with G3P against 0.0929 ± 0.0069 with G1P, a ratio of **5.57** (95% CI 4.35-7.09, p = 0.0001). In the +PlsC arms the residual LPA ratio is 6.30 (95% CI 3.38-11.73, p = 0.0029).

The acyl donor differs too, and in the opposite direction. Oleoyl-CoA was 1.52-fold higher in the (S) arm, because less free oleic acid remained for FadD in the (R) arm. Any raw comparison of PA output between the two arms therefore measures the product of three things: BsPlsY's own stereo-preference, the acyl-CoA supply, and whatever BsPlsC does. It does not isolate the third.

### <i class="fa-circle-check"></i> F2. The product ratio is smaller than the substrate ratio, so no stereo-preference is needed to explain the data

| Quantity | (R) arm, G3P | (S) arm, G1P | Ratio R/S |
|---|---|---|---|
| LPA made, PlsY alone (substrate supply) | 0.5175 ± 0.0597 | 0.0929 ± 0.0069 | **5.57** |
| LPA residual, +PlsC | 0.3894 ± 0.1207 | 0.0604 ± 0.0087 | 6.30 |
| PA, +PlsC, raw | 0.03042 ± 0.00674 | 0.00835 ± 0.00067 | **3.59** |
| PA background, PlsY alone | 0.00154 | 0.00237 | |
| PA, +PlsC, background-subtracted | 0.02888 | 0.00598 | **4.83** |
| oleoyl-CoA, +PlsC | 0.02754 | 0.04249 | 0.65 |

**The bracketing test.** Under equal catalytic efficiency on both enantiomers, a sub-saturated PlsC (rate proportional to [LPA]) predicts a product ratio of **5.57**, and a saturated PlsC (rate independent of [LPA]) predicts **1.00**. The observed value is **4.83** (95% CI 2.96-7.69). It falls inside the interval bounded by the two no-preference predictions, and its confidence interval covers the sub-saturated prediction exactly.

**Four variants of the specificity constant**, computed as (substrate ratio)/(product ratio):

| PA estimate | Substrate estimate | ε | 95% CI | p(ε = 1) |
|---|---|---|---|---|
| raw | PlsY-only LPA | 1.54 | 1.00-2.38 | 0.050 |
| background-subtracted | PlsY-only LPA | **1.17** | **0.73-1.86** | **0.414** |
| raw | residual LPA | 1.75 | 0.92-3.34 | 0.073 |
| background-subtracted | residual LPA | 1.32 | 0.68-2.57 | 0.310 |

ε < 1 would mean (R) is preferred. No variant gives ε < 1. Two checks that need no cross-species ionisation assumption point the same way, because a ratio taken within a single lipid species cancels the mass-spectrometry response factor: the per-replicate PA/LPA ratio is 0.085 in the (R) arm against 0.141 in the (S) arm (ratio 1.67, Welch p = 0.14), and double normalisation to both substrates, PA/(LPA × acyl-CoA), gives 3.18 against 3.38, a ratio of 1.06 (p = 0.70).

{{figure:plot_1.png|caption=Substrate and product pools in the four PlsC-relevant conditions, the bracketing test against the two equal-efficiency predictions, and the relative specificity constant across four estimator variants. The observed background-subtracted product ratio of 4.83 sits between the sub-saturated prediction of 5.57 and the saturated prediction of 1.00.}}

### <i class="fa-circle-check"></i> F3. The method is not blind: the same arithmetic on the E. coli panel does detect a preference

Applying the identical calculation to Fig 4D, where EcPlsY is much less stereo-selective than its *B. subtilis* counterpart, the substrate ratio is only 1.17 while the background-subtracted product ratio is 1.88. That gives **ε = 0.62 (95% CI 0.42-0.92, p = 0.029)**. The confidence interval excludes 1, so a genuine (R) preference of roughly 1.6-fold is required for EcPlsC.

The design is therefore capable of revealing a stereo-preference when one is present. The *B. subtilis* null is not a failure of the readout. It arises because BsPlsY's own strong G3P preference makes the (S)-LPA supply 5.57-fold lower, which consumes essentially the entire observed product difference.

{{figure:plot_2.png|caption=Concentration-corrected stereo-preference with 95 percent confidence intervals. BsPlsC gives epsilon = 1.17 (CI 0.73-1.86), compatible with equal efficiency. EcPlsC on the same assay gives epsilon = 0.62 (CI 0.42-0.92), where a real (R) preference is required. The method has power; the B. subtilis result is a genuine null.}}

A data-integrity note that does not affect the *B. subtilis* conclusion: in `Figure 4/4D/4D.xlsx`, the averaged-block rows labelled "EcPlsY (G3P)" and "EcPlsY (G1P)" are transposed relative to the raw-replicate block, confirmed by exact numerical match across all four analytes. The 4C file is internally consistent in all five conditions. The EcPlsC conclusion holds under either labelling (ε = 0.62 or 0.46).

### <i class="fa-circle-question"></i> F4. One unmeasured number, PlsC's K_m for bilayer LPA, fixes even the sign of the answer

The bracketing test gives two limits. Scanning the whole range makes the dependence explicit. Modelling each arm as Michaelis-Menten at its measured operating LPA level ((R) 0.3894, (S) 0.0604) and asking what (R) preference factor φ is needed to reproduce the observed 4.83-fold product ratio:

- φ = **4.83** in the fully saturated limit (K_m to 0)
- φ = **0.75** in the first-order limit (K_m to infinity), which is a weak (S) preference
- φ = **1** exactly at K_m = 0.922 signal units, which is 2.4-fold the (R)-arm LPA level and corresponds to **30 % fractional saturation** of PlsC in the (R) arm

If PlsC is less than 30 % saturated in the (R) arm, no (R) preference is required. Above 30 %, a real preference is required, rising to 4.83-fold at full saturation. The paper reports no K_m, no V_max and no LPA titration for BsPlsC in any membrane, and DOPE-normalised peak area cannot be converted to a bilayer mole fraction because the authors state that ionisation efficiencies differ between lipid species.

{{figure:plot_3.png|caption=Identifiability scan. The (R) preference factor required to reproduce the observed product ratio, plotted against PlsC's unmeasured Km for bilayer LPA, with the no-preference crossover at 30 percent saturation. The two flux readouts are shown alongside. One unmeasured parameter decides whether these data imply a 4.8-fold (R) preference, none, or a weak (S) preference.}}

### <i class="fa-circle-check"></i> F5. A second confound, and an audit of the reported p values

Oleic acid mass balance in the PlsY-only arms, where FadD is absent and the only sink is acyl-phosphate then LPA, against a no-enzyme level of 0.01874: the (R)/G3P arm consumed **97.4 %** (95% CI 94.4-100 %, replicates 97.9, 96.0, 98.3). The (S)/G1P arm consumed 3.3 % (95% CI −59.5 to +66.1 %), which is not distinguishable from zero (one-sample t vs 0: t = 0.23, p = 0.84).

The (S)-arm measurement is too imprecise to give an independent flux-ratio estimate. The 17.5 % consumption predicted from the 5.57-fold LPA ratio falls well inside its interval, so the two readouts are compatible and no point estimate of the flux ratio can be taken from oleic acid. An earlier working estimate of 29.6-fold was retracted on this basis. What the oleic acid data do establish is donor exhaustion in the (R) arm: in the +PlsC arms FadD competes with FakA/B for a nearly spent pool, and measured oleoyl-CoA is 1.52-fold lower there. Both effects suppress (R)-PA, so 5.57 is a floor on the expected ratio under equal efficiency, and ε = 1.17 is a floor.

{{figure:plot_4.png|caption=Oleic acid consumed in each arm with confidence intervals, against the consumption predicted from the 5.57-fold LPA ratio. The (R) arm consumed 97.4 percent (CI 94.4-100). The (S) arm consumed 3.3 percent with an interval spanning zero, so it yields no independent flux estimate.}}

**The p value audit.** Checking the Fig 4C legend against the deposited replicates:

| Comparison | Legend | Student two-tailed | Welch two-tailed | Student one-tailed |
|---|---|---|---|---|
| PA, +PlsC G3P vs +PlsC G1P | **P = 0.0020 | 0.0049 | 0.0287 | 0.0024 |
| LPA, PlsY-only G3P vs G1P | ****P < 0.0001 | 0.00026 | 0.0013 | 0.00013 |
| LPA, G3P conditions pooled vs G1P pooled (n = 6) | 0.00001 | n/a | n/a | n/a |

The LPA legend value is reproducible only by pooling both G3P conditions against both G1P conditions. An exact two-sided permutation test on the PA comparison returns p = 0.100, which is the floor for a 3-versus-3 design. This changes no direction and no effect size. It matters because the published claim rests on the word "significantly", and with n = 3 and complete group separation no distribution-free test can do better than p = 0.10.

### <i class="fa-circle-check"></i> F6. BsPlsC was assayed with the one acyl donor prior experiment says it cannot use, and made PA from it anyway

UniProt O07584 FUNCTION carries ECO:0000269 from [PMID: 17557823](https://pubmed.ncbi.nlm.nih.gov/17557823/): "This enzyme utilizes acyl-ACP as fatty acyl donor, but not acyl-CoA". The CATALYTIC ACTIVITY entry is correspondingly ACP-only (EC 2.3.1.n4, RHEA:42296). The Rieche reconstitution supplied oleoyl-CoA throughout, generated in situ by FadD from 0.6 mM oleic acid, 0.4 mM CoA and 10 mM ATP. A regex sweep of the full text (PMC13400652, 70,094 characters after tag stripping) found 10 occurrences of ACP or acyl carrier, all in the introduction, discussion or reference list, and none as a reagent in the methods. The paper gives its reason: "acyl-ACP is not commercially available and structurally unstable in solution, which complicates chemical synthesis", and cites Exterkate et al. 2018, an *E. coli* system, for PlsC accepting acyl-CoA.

PA formation is nonetheless PlsC-dependent with acyl-CoA as the only donor. The (R) arm goes from 0.00154 to 0.03042, a 19.75-fold increase (Welch p = 0.0150); the (S) arm from 0.00237 to 0.00835, 3.52-fold (p = 0.0684). Exact permutation gives p = 0.050 in both arms, which is the 3-versus-3 one-sided floor, so the (S) arm is marginal.

Two consequences follow, pulling in opposite directions. The observation qualifies the UniProt line: BsPlsC does transfer an acyl group from acyl-CoA in a clean DOPE:DOPC:DOPG bilayer, where native *B. subtilis* membranes carry competing thioesterases and an endogenous acyl-ACP pool that could suppress a weak activity. "Not acyl-CoA" is too strong as an absolute. The second consequence is more damaging to the stereo-preference claim: the enzyme is being measured on a non-canonical donor and is likely running well below saturation, which is exactly the regime where equal efficiency predicts the product ratio to equal the substrate ratio of 5.57 rather than 1.

{{figure:plot_5.png|caption=PlsC-dependent PA formation with acyl-CoA as the only donor, residual oleoyl-CoA per arm, and the GO evidence-code inventory for O07584. The enzyme made PA 19.75-fold over the no-PlsC control in the (R) arm despite acyl-CoA being the donor UniProt records it as unable to use. All eight GO annotations are IEA or IBA.}}

### <i class="fa-circle-check"></i> F7. Consolidated across seven estimators, ε is 1.50 (95% CI 0.77-3.04)

A response-factor-free estimator was added that uses only the LPA channel, so the mass-spectrometry response factor cancels exactly and no background subtraction enters. For a first-order reaction the depleted fraction is f = 1 − exp(−kt), so kt = −ln(1 − f) and ε = ln(1 − f_S)/ln(1 − f_R). Measured fractional depletion was **24.8 %** in the (R) arm (LPA 0.5175 to 0.3894) and **35.0 %** in the (S) arm (0.0929 to 0.0604), giving ε = **1.52**. In fractional terms the enzyme worked through the minor enantiomer faster, which is the opposite of what an (R)-preferring enzyme does.

| Estimator | Median ε | 95% CI | P(ε < 1) |
|---|---|---|---|
| 1. PA ratio vs PlsY-only LPA ratio, raw | 1.53 | 1.20-1.96 | 0.000 |
| 2. Same, PA background-subtracted | 1.46 | 1.13-1.88 | 0.002 |
| 3. Residual LPA as substrate proxy | 1.76 | 1.21-2.57 | 0.001 |
| 4. Log-mean LPA exposure | 1.64 | 1.25-2.14 | 0.000 |
| 5. Fractional LPA depletion (LPA channel only) | 1.45 | 0.64-10.18 | 0.232 |
| 6. Dual-substrate correction (LPA × acyl-CoA) | **1.00** | **0.70-1.40** | **0.499** |
| **Pooled over estimator choice** | **1.50** | **0.77-3.04** | **0.122** |

Estimator 6 is the most fully corrected, since the two arms differ in both of PlsC's substrates, and it lands on exactly 1.00. Estimator 5 has a wide interval because the (R)+PlsC LPA replicates scatter from 0.295 to 0.526, which propagates badly through the logarithm of a small depletion; it is reported for its independence from the ionisation assumption, not for its precision.

**Minimum detectable effect.** The pooled SE on log ε across the four measured channels is 0.156 at n = 3.

| Replicates per arm | Significant at p < 0.05 | 80 % power |
|---|---|---|
| 3 (as published) | 1.54-fold | **1.79-fold** |
| 4 | 1.39-fold | 1.57-fold |
| 6 | 1.28-fold | 1.41-fold |
| 8 | 1.23-fold | 1.33-fold |
| 12 | 1.18-fold | 1.26-fold |
| 20 | 1.13-fold | 1.19-fold |

{{figure:plot_6.png|caption=Six estimators of the relative specificity constant with bootstrap confidence intervals, the pooled distribution over estimator choice (median 1.50, CI 0.77-3.04), and the smallest detectable fold-difference in catalytic efficiency as a function of replicate count. At n = 3 nothing below 1.79-fold is detectable at 80 percent power.}}

### <i class="fa-circle-check"></i> F8. Three objections that would favour an (R) preference all fail, and all fail in the same direction

**FadD diverts oleate**, so the +PlsC tubes may have received less LPA than the PlsY-only tubes used as the supply measure. Closing the glycerophospholipid mass balance inside each +PlsC tube: the (R) arm recovers LPA + PA = 0.4198 against a PlsY-only supply of 0.5175, an 18.9 % shortfall with 0.0275 of oleate diverted to acyl-CoA; the (S) arm recovers 0.0687 against 0.0929, a 26.0 % shortfall with 0.0425 diverted. The shortfall is proportionally similar in both arms, which is what justifies using the PlsY-only arms as the supply measure at all. The supply ratio measured within the +PlsC tubes is **6.11**, above 5.57, so correcting for diversion raises ε.

**Estimator 7, within-tube conversion efficiency.** PA/(LPA + PA) measured inside each +PlsC tube needs no cross-tube assumption, and the LPA-to-PA response factor is the same in both arms so it cancels in the ratio of ratios. The (R) arm gives 0.0772 (replicates 0.0661, 0.0521, 0.1134) and the (S) arm 0.1231 (0.1427, 0.1274, 0.0991), so **ε = 1.66 (95% CI 0.82-3.37, Welch p = 0.144)**. The (S) arm converted its pool more completely.

**The commercial G1P may contain G3P.** With PlsY selectivity measured at 5.57, a mole fraction *c* of G3P contamination gives an (R) fraction q = 5.57c/(5.57c + (1−c)) of the nominal (S)-LPA. First order gives PA_S/PA_R = (L_S/L_R)[q + ε(1−q)], so ε = [(PA_S/PA_R)(L_R/L_S) − q]/(1−q), with the observed A = (PA_S/PA_R)(L_R/L_S) = 1.153.

| G3P contamination | (R) fraction of the "(S)" pool | corrected ε |
|---|---|---|
| 0 % | 0.000 | 1.153 |
| 1 % | 0.053 | 1.162 |
| 5 % | 0.227 | 1.198 |
| 10 % | 0.382 | 1.248 |
| 20 % | 0.582 | 1.367 |

ε **rises** with contamination. Since d/dq[(A−q)/(1−q)] = (A−1)/(1−q)² and A = 1.153 > 1, contaminating (R)-LPA turns over at the lower of the two rates, so the genuinely (S) fraction must be more efficient still to account for the PA observed. An impure G1P stock cannot rescue the (R)-preference claim.

**A single replicate may be driving the result.** Across all 81 leave-one-out combinations of the four measured channels, ε ranges **1.17 to 1.91**, median 1.44. None falls below 1.

{{figure:plot_7.png|caption=Three objections that would each favour an (R) preference, each tested and each failing. Left: within-tube conversion efficiency, where the (S) arm converts its pool more completely (epsilon = 1.66). Centre: G3P contamination of the G1P stock moves epsilon away from an (R) preference, not toward it. Right: all 81 leave-one-out combinations give epsilon between 1.17 and 1.91, none below 1.}}

---

## Mechanistic model

The causal chain that produces the published bar heights, and where the confound enters:

```dot
digraph plsC {
  rankdir=LR;
  "10 mM G3P\n(equal input)" -> "BsPlsY\nprefers G3P";
  "10 mM G1P\n(equal input)" -> "BsPlsY\nprefers G3P";
  "BsPlsY\nprefers G3P" -> "(R)-LPA pool\n0.5175";
  "BsPlsY\nprefers G3P" -> "(S)-LPA pool\n0.0929";
  "(R)-LPA pool\n0.5175" -> "BsPlsC\n(stereo-preference\nunder test)";
  "(S)-LPA pool\n0.0929" -> "BsPlsC\n(stereo-preference\nunder test)";
  "0.6 mM oleic acid" -> "FakA/FakB\nacyl-phosphate" -> "BsPlsY\nprefers G3P";
  "0.6 mM oleic acid" -> "FadD\noleoyl-CoA";
  "FadD\noleoyl-CoA" -> "BsPlsC\n(stereo-preference\nunder test)" [style=dashed, label="1.52x lower\nin (R) arm"];
  "BsPlsC\n(stereo-preference\nunder test)" -> "(R)-PA 0.0304";
  "BsPlsC\n(stereo-preference\nunder test)" -> "(S)-PA 0.0084";
  "(R)-PA 0.0304" -> "Observed ratio\n3.59 raw / 4.83 bg-sub";
  "(S)-PA 0.0084" -> "Observed ratio\n3.59 raw / 4.83 bg-sub";
  "Observed ratio\n3.59 raw / 4.83 bg-sub" -> "epsilon = 1.50\n(CI 0.77-3.04)" [label="divide by\nsupply ratio 5.57"];
}
```

The logic of the verdict in one table:

| Scenario | Predicted (R)-PA / (S)-PA | Observed |
|---|---|---|
| Equal efficiency, PlsC sub-saturated | 5.57 | |
| Equal efficiency, PlsC saturated | 1.00 | |
| 1.6-fold (R) preference, sub-saturated | 8.9 | |
| **Measured, background-subtracted** | | **4.83 (95% CI 2.96-7.69)** |

The observed value sits inside the no-preference bracket, and its confidence interval covers the sub-saturated no-preference prediction exactly. The value an (R)-preferring enzyme of the magnitude implied by the authors' wording would produce lies outside the measured interval.

The reason the verdict stays unresolved rather than refuted is that the first row and the second row of that table are both no-preference predictions, and which one applies depends on a parameter nobody has measured. The identifiability scan quantifies this: the sign of the preference flips at 30 % fractional saturation of PlsC by bilayer LPA.

---

## Evidence matrix

| Citation | Evidence type | Stance | Claim tested | Key finding | Context | Confidence and limitations |
|---|---|---|---|---|---|---|
| [PMID: 42286214](https://pubmed.ncbi.nlm.nih.gov/42286214/), Fig 4C and Methods | Direct assay (coupled liposome reconstitution) | **Supports** utilisation of both enantiomers | BsPlsC can acylate LPA of both backbone configurations | PA formed above the no-PlsC control in both the G3P and G1P arms | Purified BsPlsY and BsPlsC in DOPE:DOPC:DOPG liposomes, oleoyl-CoA from FadD | High for the qualitative claim. The G1P-arm PA (0.0083) is 3.5-fold the matched no-PlsC background and 15-fold the no-enzyme control |
| [PMID: 42286214](https://pubmed.ncbi.nlm.nih.gov/42286214/), Fig 4C | Direct assay | **Qualifies and refutes** the (R)-preference reading | Is more (R)-PA evidence of (R) preference? | Product ratio 3.59 raw / 4.83 background-subtracted is less than the 5.57 substrate ratio | same | High. Arithmetic done on the authors' own replicate-level source data |
| BioStudies S-BSST3002, `Figure 4/4C/4C.xlsx` | Computational re-analysis of primary source data | **Refutes** a demonstrated (R) preference | ε = (k_cat/K_m)_(S)/(k_cat/K_m)_(R) | Seven estimators, medians 1.53, 1.46, 1.76, 1.64, 1.45, 1.00, 1.66; pooled ε = 1.50 (95% CI 0.77-3.04), P(ε < 1) = 0.12 | n = 3, single 30 min endpoint | Moderate. Most estimators assume first-order dependence on LPA; the pooled CI is wide |
| BioStudies S-BSST3002, LPA channel only | Computational re-analysis (response-factor-free) | **Refutes** a demonstrated (R) preference | Fractional depletion, ε = ln(1−f_S)/ln(1−f_R) | f = 24.8 % (R) vs 35.0 % (S), ε = 1.52. The minor pool was worked through faster | same | Moderate for direction, low for magnitude. The response factor cancels exactly, but the (R)+PlsC LPA replicates scatter 0.295-0.526 |
| BioStudies S-BSST3002, within-tube ratios | Computational re-analysis (estimator 7) | **Refutes** a demonstrated (R) preference | Conversion efficiency PA/(LPA+PA) inside each +PlsC tube | (R) 0.0772 vs (S) 0.1231, ε = 1.66 (95% CI 0.82-3.37, p = 0.144) | same | Moderate. Needs no cross-tube comparison; n = 3 keeps the CI wide |
| BioStudies S-BSST3002, `Figure 4/4D/4D.xlsx` | Computational re-analysis (orthologue control) | **Competing and contextual** | Does the design have power to detect a preference? | EcPlsC ε = 0.62 (95% CI 0.42-0.92, p = 0.029) | *E. coli* orthologues, same assay | Moderate. Establishes assay sensitivity; organism-specific, not transferable to BsPlsC |
| [PMID: 42286214](https://pubmed.ncbi.nlm.nih.gov/42286214/), Results, authors' own text | Author-stated limitation | **Qualifies** | Can the coupled system yield kinetics? | "we cannot rule out this result is partially impacted by the lower availability of (S)-LPA"; "the current in vitro system is... unsuitable for such analysis, due to the coupling of enzymes" | n/a | High. The authors do not claim a demonstrated preference |
| BioStudies S-BSST3002, oleic acid columns | Computational re-analysis (mass balance) | **Qualifies** | Was the acyl donor limiting? | (R) arm consumed 97.4 % of oleic acid (95% CI 94.4-100); (S) arm 3.3 % (CI −59.5 to +66.1, p = 0.84 vs 0). Oleoyl-CoA 1.52-fold lower in the (R) arm | same | Moderate-high for the (R) arm; the (S) arm measurement is uninformative. Adds a second confound acting against the (R)-preference reading |
| BioStudies S-BSST3002 vs Fig 4C legend | Computational re-analysis (statistics audit) | **Qualifies** | Are the reported p values reproducible? | PA: legend 0.0020 vs 0.0049 two-tailed / 0.0024 one-tailed. LPA: legend <0.0001 reproducible only by pooling conditions. Exact permutation floor for 3v3 is p = 0.10 | same | High. Does not change direction or effect size, only the stated precision |
| Identifiability scan (this work) | Computational | **Qualifies** | Does the experiment fix the sign of the preference? | Required φ spans 4.83 (saturated) to 0.75 (first order), crossing 1 at 30 % saturation; K_m unmeasured | Model over the measured operating LPA levels | Moderate. Model-dependent, but the conclusion, that the sign is unconstrained, holds across the whole model range |
| Power analysis of the published design (this work) | Computational | **Qualifies** | What preference could this experiment have detected? | At n = 3, ε must differ from 1 by ≥ 1.54-fold for p < 0.05 and ≥ 1.79-fold for 80 % power | SE on log ε = 0.156 across four measured channels | High. A limitation independent of the substrate-supply confound |
| Sensitivity analysis of G1P purity (this work) | Computational | **Qualifies**, direction against the concern | Could G3P contamination explain the result? | ε rises with contamination: 1.153 at 0 %, 1.198 at 5 %, 1.248 at 10 % | Model, using the measured 5.57 PlsY selectivity | Moderate. Model-dependent, but the sign of the derivative follows from A = 1.153 > 1 |
| Jackknife over the deposited replicates (this work) | Computational | **Refutes** a demonstrated (R) preference | Is the result driven by one replicate? | All 81 leave-one-out combinations give ε between 1.17 and 1.91; none below 1 | same | High for stability across replicates; says nothing about the saturation assumption |
| [PMID: 17557823](https://pubmed.ncbi.nlm.nih.gov/17557823/) | Direct assay in native membranes | **Competing** | Which acyl donor does BsPlsC use? | "PlsC used only acyl-ACP as an acyl donor" | Glycerol 3-P acylation in *B. subtilis* membranes | High for the native-membrane result. It is the ECO:0000269 source for the UniProt line "utilizes acyl-ACP as fatty acyl donor, but not acyl-CoA" |
| [PMID: 42286214](https://pubmed.ncbi.nlm.nih.gov/42286214/) vs [PMID: 17557823](https://pubmed.ncbi.nlm.nih.gov/17557823/) | Computational re-analysis (donor conflict) | **Qualifies** both | Does BsPlsC accept acyl-CoA? | PA formation is PlsC-dependent with oleoyl-CoA as the only donor: (R) 19.75-fold (p = 0.0150), (S) 3.52-fold (p = 0.0684). No ACP appears as a reagent anywhere | DOPE:DOPC:DOPG liposomes | Moderate. The (R) arm is solid; the (S) arm is marginal and permutation p = 0.050 is the 3v3 floor |
| [PMID: 42286214](https://pubmed.ncbi.nlm.nih.gov/42286214/) citing Palyzova et al. 2022 (J Chromatogr A 1676:463267) | Review-level comparative chemistry | **Competing** | Does the 3:1 in vivo R:S ratio corroborate a PlsC preference? | *B. subtilis* PG backbone is 3:1 to 4:1 R:S in vivo | Whole-cell lipidomics, chiral HPLC | The in vivo ratio is set upstream by the G1P/G3P pool and by PlsY. It cannot be used to attribute preference to PlsC |
| [PMID: 42286214](https://pubmed.ncbi.nlm.nih.gov/42286214/), Methods and Reagents table | Database and reagent record | **Qualifies** | Is the "(S)" assignment verified? | No chiral chromatography of LPA or PA products; G1P enantiomeric purity not stated | SLS Cat 92034 | The (S) assignment is inferred from substrate identity only |
| UniProt O07584 and QuickGO (this work) | Database record | **Contextual** | What does GO already assert, and on what evidence? | 8 annotations, all IEA or IBA; no BIOPHYSICOCHEMICAL PROPERTIES block, so no K_m anywhere | Retrieved 2026-12-08 | High. The GO:0003841 IBA derives from PANTHER PTN000046632 with Arabidopsis, yeast, mouse and human references only |

---

## GO curation implications

*All items below are leads requiring curator verification.*

1. <i class="fa-circle-xmark"></i> **Do not add a GO term naming the glycerol-1-phosphate or (S)-LPA reaction as a distinct activity.** The evidence supports only that BsPlsC turns over LPA of both backbone configurations in a reconstituted liposome system. It does not support treating (S)-LPA acylation as a separate characterised activity with its own kinetics.

2. <i class="fa-database"></i> **The current annotation set is entirely non-experimental, which is the real curation opportunity here.** QuickGO returns exactly 8 annotations for UniProtKB:O07584, all IEA or IBA: GO:0003841 MF (IEA, GO_REF:0000002, InterPro IPR004552), GO:0003841 MF (IBA, GO_REF:0000033, GO_Central), GO:0016746 MF (IEA, InterPro IPR002123), GO:0006654 BP (IBA), GO:0006644 BP (IEA, UniPathway UPA00085), GO:0008654 BP (IEA, InterPro), GO:0005886 CC (IEA, UniProtKB-SubCell SL-0039), GO:0016020 CC (IEA, InterPro). The GO:0003841 IBA comes from PANTHER PTN000046632 with eukaryotic references only (AGI AT4G30580, MGI:1914762, MGI:1932075, SGD S000002210, human O15120, P26647, Q99943). The molecular function of this indispensable single-copy bacterial acyltransferase therefore rests on domain matching plus phylogenetic transfer from plant, yeast, mouse and human AGPATs, with no bacterial experiment behind it. Retain GO:0003841 without stereochemical qualification, and upgrade its evidence code.

3. <i class="fa-triangle-exclamation"></i> **If any stereo-preference statement is present in the review text, downgrade it.** Acceptable wording: "converts LPA derived from either glycerol-phosphate enantiomer to phosphatidic acid in a reconstituted liposome system; no kinetic constants are available for either enantiomer and the reported product ratio does not establish a preference once the unequal substrate supply is accounted for." Do not state or imply that BsPlsC prefers (R)-LPA.

4. <i class="fa-arrow-right"></i> **Evidence code: GO:0003841 can be upgraded from IBA to IDA, from either of two papers.** The Fig 4C result (PMID 42286214) is a reconstituted in vitro assay with purified protein in a defined bilayer and fits IDA for the MF. PMID 17557823 is a second, independent candidate: it assayed glycerol 3-P acylation in *B. subtilis* membranes and is already the ECO:0000269 source for UniProt's FUNCTION line. Either removes the dependence on eukaryotic orthologues. Neither should be used as evidence for a BP or CC term, and neither is evidence about in vivo flux.

5. <i class="fa-scale-balanced"></i> **Flag the acyl-donor statement in UniProt as needing revision, with the qualification stated.** The FUNCTION line asserts BsPlsC "utilizes acyl-ACP as fatty acyl donor, but not acyl-CoA" (ECO:0000269, PMID 17557823), and the CATALYTIC ACTIVITY entry is ACP-only (EC 2.3.1.n4, RHEA:42296). In PMID 42286214 the enzyme made PA with oleoyl-CoA as the only donor, 19.75-fold over the PlsY-only control in the (R) arm (Welch p = 0.0150). "Not acyl-CoA" is too strong as an absolute. A curator should either soften it to indicate acyl-ACP is the physiological donor, or record both observations with their respective assay contexts. Do not add a second RHEA reaction on the strength of one n = 3 endpoint.

6. <i class="fa-circle-xmark"></i> **Do not propagate the E. coli result.** EcPlsC does show a concentration-corrected (R) preference (ε = 0.62, 95% CI 0.42-0.92). BsPlsC does not. Carrying the *E. coli* conclusion to the *B. subtilis* gene would be exactly the kind of orthologue carry-over this review is meant to catch.

---

## Mechanistic scope

**Direct gene-product activity under test.** BsPlsC (O07584) transfers an acyl group from acyl-CoA, used here as a surrogate for the physiological acyl-ACP, to the *sn*-2 position of membrane-embedded lysophosphatidic acid, giving phosphatidic acid. That is one enzymatic step, measured directly on purified protein in a defined bilayer.

**What is not direct.** The identity and amount of the LPA substrate. LPA is not added; it is the output of a two-enzyme upstream module (FakA/B then PlsY) whose own stereo-selectivity determines how much of each enantiomer PlsC ever encounters. The measured PA levels are a cascade output, not a PlsC rate. The 3.6-fold PA difference is a property of the system, and the arithmetic above shows it is mostly or entirely attributable to the upstream step.

**Downstream and inferred, and outside the scope of this question.** The 3:1 in vivo R:S backbone ratio in *B. subtilis* phosphatidylglycerol; the indispensability of *plsC*; the pathway-level consequences for the lipid divide. None of these constrains PlsC's intrinsic stereo-preference.

---

## Conflicts and alternatives

**The authors' own reading against the arithmetic.** The paper writes that BsPlsC "appear[s] to synthesize more (R)-configurated PA... suggesting that LPA containing the G3P backbone is the preferred substrate", while also stating the confound. The arithmetic shows the suggestion is not supported by the numbers: the product excess is smaller than the substrate excess. The authors' caution is correct and their directional phrasing is slightly stronger than their data.

**Partial saturation is a complete alternative explanation.** If PlsC is partially saturated by membrane LPA in the (R) arm and sub-saturated in the (S) arm, a no-preference enzyme produces exactly the observed intermediate ratio. The experiment does not measure in-membrane LPA mole fraction or any K_m, so this alternative cannot be excluded or confirmed.

**Opposing confound in the second substrate.** Oleoyl-CoA was 1.52-fold higher in the (S) arm. This inflates the (S) arm's PA and so pushes the apparent preference toward (R) being underestimated. Double normalisation to both substrates gives a ratio of 1.06 (p = 0.70). This cuts both ways and is a reason to treat any point estimate of ε as soft.

**The assay used the one donor prior experiment says this enzyme cannot use.** PMID 17557823 reports, from glycerol 3-P acylation in *B. subtilis* membranes, that "PlsC used only acyl-ACP as an acyl donor", and UniProt carries this as ECO:0000269. The Rieche reconstitution supplied oleoyl-CoA throughout, with no ACP as a reagent anywhere. Two readings follow, pulling opposite ways. The 2007 absolute is too strong, since BsPlsC does transfer from acyl-CoA in a clean bilayer. The reading more damaging to the stereo-preference claim is that the enzyme is measured on a non-canonical donor and so is likely running well below saturation, which is the regime where equal catalytic efficiency predicts a product ratio equal to the substrate ratio.

**Enantiomer assignment is inferential, but the impurity it allows does not change the answer.** LPA and PA enantiomers are indistinguishable by m/z and co-elute on the achiral C18 column used. The "(S)" label comes entirely from the supplied G1P, and no enantiomeric purity figure is reported. Because BsPlsY strongly prefers G3P, 5 % contamination would make 22.7 % of the nominal (S) pool actually (R). Quantified above, this moves ε from 1.153 to 1.198, further from an (R) preference, because the contaminating (R)-LPA turns over at the lower rate and the genuinely (S) fraction must compensate. The missing purity figure weakens the stereochemical claim in general; it does not create a route back to the published reading.

**In vivo heterochirality is not PlsC evidence.** The 3:1 to 4:1 R:S PG backbone ratio in *B. subtilis* (Palyzova et al. 2022, cited by the authors) is equally consistent with a non-selective PlsC acting on a pool already skewed 5-6:1 by PlsY and by G1P/G3P availability. It should not be used to support a PlsC-level claim.

**Source-data integrity note, E. coli panel only.** In `Figure 4/4D/4D.xlsx` the averaged-block rows labelled "EcPlsY (G3P)" and "EcPlsY (G1P)" are transposed relative to the raw-replicate block, confirmed by exact numerical match across all four analytes. The 4C file is internally consistent in all five conditions. A curator citing Fig 4D for *PlsY* stereo-selectivity should check which block the published bars were drawn from.

---

## Limitations and knowledge gaps

| Gap | What was checked | Why it matters | What would resolve it |
|---|---|---|---|
| K_m of BsPlsC for (R)- and (S)-LPA | Full text and all source data searched: no kinetic constants for either enantiomer, and the authors state the coupled system cannot give them. Checked beyond the paper: UniProt O07584 returns no BIOPHYSICOCHEMICAL PROPERTIES block, and a targeted PubMed search for PlsC/LPAAT kinetics returned 0 papers. The gap is real, not merely unsearched | The highest-value gap. The identifiability scan shows the required (R) preference spans 4.83 to 0.75 across the plausible K_m range, crossing 1 at 30 % saturation. This one number decides the sign of the answer | Defined-substrate assay with chemically synthesised (S)-LPA presented at a controlled bilayer mole fraction, varying [LPA] to get v versus S curves |
| Acyl donor limitation | Oleic acid mass balance computed from the deposited data: 97.4 % consumed in the (R) arm against 3.3 % (not different from 0) in the (S) arm; oleoyl-CoA 1.52-fold lower in the (R) arm | The two arms differ in *both* PlsC substrates, in opposite directions. Any single-ratio interpretation is compromised | Run the cascade with oleic acid in large excess, or pre-form and heat-inactivate the acyl-CoA, so the donor is matched |
| Statistical power | n = 3 per arm. Minimum detectable effect from the pooled SE on log ε (0.156): 1.54-fold at p < 0.05, 1.79-fold at 80 % power | The design could not have detected a stereo-preference below 1.8-fold even with matched substrates. This is a limitation independent of the supply confound | n = 6 reaches 1.41-fold at 80 % power, n = 20 reaches 1.19-fold. Choose n from the smallest preference worth claiming |
| Reported significance | Fig 4C legend p values checked against the deposited replicates; PA 0.0020 not reproducible two-tailed (0.0049); exact permutation floor is 0.10 at n = 3 | The published claim rests on "significantly more (R) product" | n ≥ 6 and a stated test with a stated tail |
| In-membrane LPA mole fraction in each arm | Only bulk DOPE-normalised peak areas are available; no mole-fraction calibration | Determines whether the first-order or the zero-order no-preference prediction applies | Quantitative LPA standard curve and liposome lipid quantification, converting peak area to mol % in the bilayer |
| Chiral verification of the products | No chiral chromatography reported; achiral C18 column; G1P enantiomeric purity not stated | If the G1P stock is not enantiopure, the (S) arm partly reports the (R) reaction, although the sensitivity analysis shows this moves ε away from an (R) preference | Chiral-phase HPLC-MS of the extracted LPA and PA, plus an e.e. determination of the G1P lot |
| Time course | Single 30 min endpoint for all conditions | A product ratio at one endpoint conflates rate with approach to completion, and the (S) arm may be closer to exhaustion | Sample at 2, 5, 10, 20, 30, 60 min and compare initial rates |
| Whether acyl-ACP behaves like acyl-CoA here | PMID 17557823 reports BsPlsC "used only acyl-ACP as an acyl donor" in native membranes; the assay uses FadD-generated acyl-CoA and contains no ACP. PA formation is still PlsC-dependent, 19.75-fold in the (R) arm (p = 0.0150) | The enzyme is characterised on a donor it was reported not to accept. If acyl-CoA is a poor donor, PlsC runs far below saturation, the regime where equal efficiency predicts the product ratio to equal the substrate ratio | Repeat the G3P/G1P comparison with purified *B. subtilis* holo-ACP charged by PlsX or an acyl-ACP synthetase, and measure v versus [donor] for both donors |

---

## Discriminating tests

Ranked by how efficiently each separates "no stereo-preference" from "modest (R) preference":

1. <i class="fa-flask"></i> **Decouple PlsC from PlsY.** Reconstitute BsPlsC into liposomes pre-loaded with chemically synthesised (S)-LPA at the *same* mole fraction used for commercial (R)-LPA (the authors already run this format for (R)-LPA at DOPG:DOPE:DOPC:LPA 3:3:3:1). A matched single-substrate comparison removes the entire confound in one step and needs no kinetics.
2. <i class="fa-chart-column"></i> **Raise the replicate count before claiming any preference.** Independent of the substrate confound, n = 3 cannot resolve anything below 1.79-fold at 80 % power. If the preference worth claiming is 2-fold or larger, n = 4 suffices; if it is the 1.2-fold to 1.5-fold range that would matter for the lipid-divide argument, n = 12 to 20 is required. This is the cheapest of the tests listed here.
3. <i class="fa-chart-line"></i> **Mole-fraction titration.** Vary LPA from well below to well above the apparent saturation point for each enantiomer and extract v_max and apparent K_m in the bilayer. This directly measures the one parameter the bracketing argument leaves open.
4. <i class="fa-vial"></i> **Direct competition, one tube.** Co-reconstitute equimolar (R)- and (S)-LPA with a chain-distinguishable acyl donor, run to partial conversion, and determine the PA enantiomer ratio by chiral-phase HPLC-MS. A competition experiment reports k_cat/K_m ratios directly and is immune to between-tube differences in enzyme amount, acyl-CoA supply and extraction recovery. This is the single most informative experiment.
5. <i class="fa-magnifying-glass"></i> **Chiral audit of the existing assay.** Run chiral-phase HPLC-MS on the archived extracts from the G1P arm to confirm the LPA and PA really are (S), and determine the e.e. of the G1P reagent lot.
6. <i class="fa-clock"></i> **Time course under matched substrate.** Initial-rate comparison at 10 % conversion or less for each enantiomer, which removes the endpoint artefact entirely.
7. <i class="fa-vial"></i> **Repeat with acyl-ACP.** Charge purified *B. subtilis* holo-ACP and compare the G3P and G1P arms with the physiological donor, which also tests whether the donor identity changes the acyl-acceptor selectivity.

---

## Curation leads

*All require curator verification.*

### Candidate references

- [PMID: 42286214](https://pubmed.ncbi.nlm.nih.gov/42286214/), DOI 10.1038/s44319-026-00827-z, Rieche et al. 2026, EMBO Rep. Source data: BioStudies **S-BSST3002**; MS raw files 10.60534/e7zrt-dgx12.
- [PMID: 17557823](https://pubmed.ncbi.nlm.nih.gov/17557823/), Paoletti, Lu, Schujman, de Mendoza, Rock 2007, J Bacteriol. Already cited by UniProt O07584 as the ECO:0000269 source for FUNCTION, DISRUPTION PHENOTYPE and SUBSTRATE SPECIFICITY, but carries no GO annotation. A second candidate for upgrading GO:0003841 from IBA to an experimental code.

### Exact snippets to verify in the source

- PMID 42286214, abstract: "While PlsB is strictly stereospecific for glycerol 3-phosphate, PlsY and PlsC can utilize both stereo-forms of the glycerol-phosphate."
- PMID 42286214, Results, PlsC section: "Although this seems to indicate that BsPlsC prefers (R)-LPA as substrate, we cannot rule out this result is partially impacted by the lower availability of (S)-LPA."
- PMID 42286214, Results, PlsC section: "However, to verify this assumed enhanced affinity of PlsC for G3P/(R)-LPA, proper kinetic analysis is required. The current in vitro system is, however, unsuitable for such analysis, due to the coupling of enzymes."
- PMID 42286214, Results, PlsC section: "LPA containing a G1P backbone confirmation is not commercially available."
- PMID 42286214, Methods: "Reactions containing PlsY were started with either 10 mM G3P (Sigma-Aldrich—Merck) or G1P (Scientific laboratory supplies Ltd)".
- PMID 17557823, abstract: "Analysis of glycerol 3-P acylation in B. subtilis membranes showed that PlsY was an acylphosphate-specific acyltransferase, whereas PlsC used only acyl-ACP as an acyl donor."

### Candidate action changes

- Record PMID 42286214 as direct in vitro support for the acyltransferase MF (GO:0003841) with an IDA-type evidence code, upgrading the current IBA that rests on Arabidopsis, yeast, mouse and human AGPATs.
- Add a free-text qualifier to the review: both LPA backbone configurations are accepted; **no stereo-preference is established**; **no kinetic constants exist** for either enantiomer. If a magnitude is wanted, the consolidated estimate is ε = 1.50 (95 % CI 0.77-3.04), compatible with equal efficiency, and the design could not have detected a preference below 1.8-fold.
- Soften the UniProt FUNCTION assertion "but not acyl-CoA": the enzyme formed PA from oleoyl-CoA in a reconstituted bilayer, 19.75-fold over the no-PlsC control in the (R) arm (p = 0.0150).
- Remove or soften any statement asserting an (R)/G3P preference for BsPlsC specifically.
- Do not create a GO term, or a reaction cross-reference, naming the glycerol-1-phosphate-derived substrate.

### Suggested questions for the authors

- What is the stated or measured enantiomeric excess of the G1P lot (SLS 92034) used in Fig 4C?
- Were the Fig 4C legend p values computed on the four conditions separately or on pooled G3P against pooled G1P? The deposited replicates reproduce the LPA value only under pooling.
- In `Figure 4/4D/4D.xlsx`, are the averaged-block rows for EcPlsY (G3P) and EcPlsY (G1P) correctly labelled? They are transposed relative to the raw-replicate block.
- Was FadD present in the PlsY-only control arms? Oleoyl-CoA is zero in those arms and non-zero only where PlsC was added.

---

## Provenance

Files written to `provenance/`:

- `srcdata.zip` and `srcdata/`: the authors' deposited Source Data Files (BioStudies S-BSST3002, 11,372,401 bytes), downloaded unmodified
- `fig4C_BsPlsC_source_data_tidy.csv`: tidy n = 3 replicate table extracted from `Figure 4/4C/4C.xlsx`
- `plsC_stereopreference_arithmetic.csv`: computed substrate ratios, product ratios, ε and CIs for BsPlsC and EcPlsC
- `identifiability_scan.csv`: required (R) preference φ as a function of PlsC's K_m for LPA, over 400 log-spaced points
- `eps_estimator_ensemble.csv`: median ε, 95 % CI and P(ε < 1) for each of six estimators, 40,000 bootstraps each
- `contamination_sensitivity.csv`: corrected ε as a function of G3P contamination of the G1P stock
- `plot_1.png` through `plot_7.png`: the computed figures embedded above
- `outputs/plsc_fulltext.txt` and `plsc_fulltext.txt`: Europe PMC full text of PMID 42286214

Database records retrieved programmatically on 2026-12-08: UniProt REST `https://rest.uniprot.org/uniprotkb/O07584.json` (status 200), QuickGO `https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=UniProtKB:O07584` (status 200, 8 hits), Europe PMC `PMC13400652/fullTextXML` (70,094 characters after tag stripping), BioStudies `S-BSST3002`.

Two resources did not return usable results and are reported as such rather than worked around: a UniProt query for kinetic data across EC 2.3.1.51 and EC 2.3.1.n4 returned HTTP 400 on the `cc_bpcp_kinetics` field, and the targeted PubMed search for PlsC/LPAAT K_m returned 0 papers.

All numbers in this report were computed from the authors' deposited replicate-level data. No value was estimated from a figure image. One intermediate result, a 29.6-fold flux ratio derived from oleic acid mass balance, was computed, found to divide by a quantity indistinguishable from zero, and retracted; the retraction is recorded in F5.


## Artifacts

- [OpenScientist final report](openscientist_artifacts/final_report.html)
- [OpenScientist final report](openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](openscientist_artifacts/provenance.json)
- [OpenScientist fig4C BsPlsC source data tidy](openscientist_artifacts/provenance_fig4C_BsPlsC_source_data_tidy.csv)
- [OpenScientist identifiability scan](openscientist_artifacts/provenance_identifiability_scan.csv)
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
- [OpenScientist plsC stereopreference arithmetic](openscientist_artifacts/provenance_plsC_stereopreference_arithmetic.csv)
- [OpenScientist contamination sensitivity](openscientist_artifacts/provenance_provenance_contamination_sensitivity.csv)
- [OpenScientist eps estimator ensemble](openscientist_artifacts/provenance_provenance_eps_estimator_ensemble.csv)
![OpenScientist BsPlsY Gel paper](openscientist_artifacts/provenance_srcdata_Source Data Files_Figure 2_2B_BsPlsY_Gel_paper.png)
![OpenScientist Gel EcPlsY paper](openscientist_artifacts/provenance_srcdata_Source Data Files_Figure 2_2B_Gel_EcPlsY_paper.png)
![OpenScientist Gel FakA paper](openscientist_artifacts/provenance_srcdata_Source Data Files_Figure 2_2B_Gel_FakA_paper.png)
![OpenScientist Gel FakB paper](openscientist_artifacts/provenance_srcdata_Source Data Files_Figure 2_2B_Gel_FakB_paper.png)
![OpenScientist Gel FadD paper](openscientist_artifacts/provenance_srcdata_Source Data Files_Figure 3_3B_Gel_FadD_paper.png)
![OpenScientist Gel PlsB paper](openscientist_artifacts/provenance_srcdata_Source Data Files_Figure 3_3B_Gel_PlsB_paper.png)
![OpenScientist Gel Bsubtilis PlsC paper](openscientist_artifacts/provenance_srcdata_Source Data Files_Figure 4_4A_Gel_Bsubtilis PlsC_paper.png)
![OpenScientist Gel EcPlsC paper](openscientist_artifacts/provenance_srcdata_Source Data Files_Figure 4_4A_Gel_EcPlsC_paper.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.9.1.

| Outcome | Count |
| --- | --- |
| References checked | 4 |
| Resolved | 4 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 4 |
| On topic | 0 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:17557823` *(abstract only)*: "utilizes acyl-ACP as fatty acyl donor, but not acyl-CoA"
  - closest text in source: "subtilis membranes showed that PlsY was an acylphosphate-specific acyltransferase, whereas PlsC used only acyl-ACP as an acyl donor"