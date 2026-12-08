---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-08T05:47:14.335409'
end_time: '2026-12-08T05:47:15.592282'
duration_seconds: 1.26
template_file: templates/gene_hypothesis_deep_research.md
template_variables:
  organism: BACSU
  gene: plsY
  gene_symbol: plsY
  uniprot_accession: Q45064
  taxon_id: NCBITaxon:224308
  taxon_label: Bacillus subtilis subsp. subtilis str. 168
  focus_type: free_text
  hypothesis_slug: kgap-plsy-g1p-in-vivo
  hypothesis_text: 'Does PlsY acylate sn-glycerol 1-phosphate in the living cell?
    Decide it on substrate availability alone, by comparing this enzyme''s Michaelis
    constants with the measured cellular pools.


    Already established; do not re-derive. Purified B. subtilis PlsY acylates glycerol
    1-phosphate as well as glycerol 3-phosphate in detergent with only minor differences
    in product levels; in liposomes it still acylates glycerol 1-phosphate but clearly
    prefers glycerol 3-phosphate; B. subtilis phosphatidylglycerol contains both glycerol-phosphate
    enantiomers; the organism lacks PlsB, so PlsY is its only glycerol-phosphate acyltransferase;
    the donor is acyl-phosphate. A companion run on the glycerol-1-phosphate dehydrogenase
    EgsA measured the cellular glycerol-1-phosphate pool at about 6 micromolar, from
    a combined glycerol-phosphate pool of roughly 30 micromolar at a 4 to 1 ratio
    of the 3-phosphate to the 1-phosphate enantiomer.


    The single task. State the Michaelis constants of PlsY for glycerol 3-phosphate
    and for glycerol 1-phosphate from the published assays, in detergent and in reconstituted
    membrane, quoting the values and saying plainly if either is unreported. Then
    compare each with the measured pool of the corresponding enantiomer and say what
    fraction of saturation each substrate reaches in the cell. If the 1-phosphate
    pool sits far below its Michaelis constant while the 3-phosphate pool approaches
    saturation, the heterochiral lipid fraction is supply-limited rather than specificity-limited,
    and an in vitro preference measured at saturating substrate is not the quantity
    that matters in vivo. Say so if the numbers support it and the opposite if they
    do not.


    Stop there. Do not analyse the downstream enzyme, the committing step, or the
    lipid-ratio consistency. An unresolved verdict is acceptable and preferable to
    a strained one. Do not infer an in vivo reaction from an in vitro activity measured
    at saturating substrate, which is the specific error this gap is exposed to, and
    do not propose a GO annotation for the glycerol-1-phosphate reaction unless the
    analysis supports it happening in the cell.'
  term_context: No specific term context supplied.
  reference_context: No specific reference context supplied.
  source_file: genes/BACSU/plsY/plsY-ai-review.yaml
  source_selector: free-text
  source_context_yaml: "hypothesis: |-\n  Does PlsY acylate sn-glycerol 1-phosphate\
    \ in the living cell? Decide it on substrate availability alone, by comparing\
    \ this enzyme's Michaelis constants with the measured cellular pools.\n\n  Already\
    \ established; do not re-derive. Purified B. subtilis PlsY acylates glycerol 1-phosphate\
    \ as well as glycerol 3-phosphate in detergent with only minor differences in\
    \ product levels; in liposomes it still acylates glycerol 1-phosphate but clearly\
    \ prefers glycerol 3-phosphate; B. subtilis phosphatidylglycerol contains both\
    \ glycerol-phosphate enantiomers; the organism lacks PlsB, so PlsY is its only\
    \ glycerol-phosphate acyltransferase; the donor is acyl-phosphate. A companion\
    \ run on the glycerol-1-phosphate dehydrogenase EgsA measured the cellular glycerol-1-phosphate\
    \ pool at about 6 micromolar, from a combined glycerol-phosphate pool of roughly\
    \ 30 micromolar at a 4 to 1 ratio of the 3-phosphate to the 1-phosphate enantiomer.\n\
    \n  The single task. State the Michaelis constants of PlsY for glycerol 3-phosphate\
    \ and for glycerol 1-phosphate from the published assays, in detergent and in\
    \ reconstituted membrane, quoting the values and saying plainly if either is unreported.\
    \ Then compare each with the measured pool of the corresponding enantiomer and\
    \ say what fraction of saturation each substrate reaches in the cell. If the 1-phosphate\
    \ pool sits far below its Michaelis constant while the 3-phosphate pool approaches\
    \ saturation, the heterochiral lipid fraction is supply-limited rather than specificity-limited,\
    \ and an in vitro preference measured at saturating substrate is not the quantity\
    \ that matters in vivo. Say so if the numbers support it and the opposite if they\
    \ do not.\n\n  Stop there. Do not analyse the downstream enzyme, the committing\
    \ step, or the lipid-ratio consistency. An unresolved verdict is acceptable and\
    \ preferable to a strained one. Do not infer an in vivo reaction from an in vitro\
    \ activity measured at saturating substrate, which is the specific error this\
    \ gap is exposed to, and do not propose a GO annotation for the glycerol-1-phosphate\
    \ reaction unless the analysis supports it happening in the cell.\nfocus_type:\
    \ free_text\ncontext: []\nreference_id: []"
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
provider_job_id: 6fd8df59-7160-4713-9bb7-34820805e200
provider_job_url: https://www.openscientist.io/job/6fd8df59-7160-4713-9bb7-34820805e200
run_metadata:
  job_id: 6fd8df59-7160-4713-9bb7-34820805e200
citation_count: 13
reference_validation:
  total_references: 13
  verified: 13
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 10
  quotes_valid: 9
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:31403336
  relevance_assessed: 13
  on_topic: 3
  needs_review: true
  validator_version: 0.9.1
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
- filename: provenance_table_GO_decision.csv
  path: openscientist_artifacts/provenance_table_GO_decision.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist table GO decision
- filename: provenance_table_assay_vs_cell_saturation.csv
  path: openscientist_artifacts/provenance_table_assay_vs_cell_saturation.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist table assay vs cell saturation
- filename: provenance_table_evidence_matrix.csv
  path: openscientist_artifacts/provenance_table_evidence_matrix.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist table evidence matrix
- filename: provenance_table_flux_ratio_vs_specificity.csv
  path: openscientist_artifacts/provenance_table_flux_ratio_vs_specificity.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist table flux ratio vs specificity
- filename: provenance_table_fraction_of_saturation.csv
  path: openscientist_artifacts/provenance_table_fraction_of_saturation.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist table fraction of saturation
- filename: provenance_table_linear_regime_check.csv
  path: openscientist_artifacts/provenance_table_linear_regime_check.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist table linear regime check
- filename: provenance_table_master_comparison.csv
  path: openscientist_artifacts/provenance_table_master_comparison.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist table master comparison
- filename: provenance_table_plsY_Km_values.csv
  path: openscientist_artifacts/provenance_table_plsY_Km_values.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist table plsY Km values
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
- **Gene directory:** plsY
- **Gene symbol:** plsY
- **UniProt accession:** Q45064

## Focus

- **Focus type:** free_text
- **Hypothesis slug:** kgap-plsy-g1p-in-vivo
- **Source file:** genes/BACSU/plsY/plsY-ai-review.yaml
- **Source selector:** free-text

## Seed Hypothesis

Does PlsY acylate sn-glycerol 1-phosphate in the living cell? Decide it on substrate availability alone, by comparing this enzyme's Michaelis constants with the measured cellular pools.

Already established; do not re-derive. Purified B. subtilis PlsY acylates glycerol 1-phosphate as well as glycerol 3-phosphate in detergent with only minor differences in product levels; in liposomes it still acylates glycerol 1-phosphate but clearly prefers glycerol 3-phosphate; B. subtilis phosphatidylglycerol contains both glycerol-phosphate enantiomers; the organism lacks PlsB, so PlsY is its only glycerol-phosphate acyltransferase; the donor is acyl-phosphate. A companion run on the glycerol-1-phosphate dehydrogenase EgsA measured the cellular glycerol-1-phosphate pool at about 6 micromolar, from a combined glycerol-phosphate pool of roughly 30 micromolar at a 4 to 1 ratio of the 3-phosphate to the 1-phosphate enantiomer.

The single task. State the Michaelis constants of PlsY for glycerol 3-phosphate and for glycerol 1-phosphate from the published assays, in detergent and in reconstituted membrane, quoting the values and saying plainly if either is unreported. Then compare each with the measured pool of the corresponding enantiomer and say what fraction of saturation each substrate reaches in the cell. If the 1-phosphate pool sits far below its Michaelis constant while the 3-phosphate pool approaches saturation, the heterochiral lipid fraction is supply-limited rather than specificity-limited, and an in vitro preference measured at saturating substrate is not the quantity that matters in vivo. Say so if the numbers support it and the opposite if they do not.

Stop there. Do not analyse the downstream enzyme, the committing step, or the lipid-ratio consistency. An unresolved verdict is acceptable and preferable to a strained one. Do not infer an in vivo reaction from an in vitro activity measured at saturating substrate, which is the specific error this gap is exposed to, and do not propose a GO annotation for the glycerol-1-phosphate reaction unless the analysis supports it happening in the cell.

## Term and Decision Context

No specific term context supplied.

## Reference Context

No specific reference context supplied.

## Source Context YAML

```yaml
hypothesis: |-
  Does PlsY acylate sn-glycerol 1-phosphate in the living cell? Decide it on substrate availability alone, by comparing this enzyme's Michaelis constants with the measured cellular pools.

  Already established; do not re-derive. Purified B. subtilis PlsY acylates glycerol 1-phosphate as well as glycerol 3-phosphate in detergent with only minor differences in product levels; in liposomes it still acylates glycerol 1-phosphate but clearly prefers glycerol 3-phosphate; B. subtilis phosphatidylglycerol contains both glycerol-phosphate enantiomers; the organism lacks PlsB, so PlsY is its only glycerol-phosphate acyltransferase; the donor is acyl-phosphate. A companion run on the glycerol-1-phosphate dehydrogenase EgsA measured the cellular glycerol-1-phosphate pool at about 6 micromolar, from a combined glycerol-phosphate pool of roughly 30 micromolar at a 4 to 1 ratio of the 3-phosphate to the 1-phosphate enantiomer.

  The single task. State the Michaelis constants of PlsY for glycerol 3-phosphate and for glycerol 1-phosphate from the published assays, in detergent and in reconstituted membrane, quoting the values and saying plainly if either is unreported. Then compare each with the measured pool of the corresponding enantiomer and say what fraction of saturation each substrate reaches in the cell. If the 1-phosphate pool sits far below its Michaelis constant while the 3-phosphate pool approaches saturation, the heterochiral lipid fraction is supply-limited rather than specificity-limited, and an in vitro preference measured at saturating substrate is not the quantity that matters in vivo. Say so if the numbers support it and the opposite if they do not.

  Stop there. Do not analyse the downstream enzyme, the committing step, or the lipid-ratio consistency. An unresolved verdict is acceptable and preferable to a strained one. Do not infer an in vivo reaction from an in vitro activity measured at saturating substrate, which is the specific error this gap is exposed to, and do not propose a GO annotation for the glycerol-1-phosphate reaction unless the analysis supports it happening in the cell.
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

# Does B. subtilis PlsY acylate sn-glycerol 1-phosphate in the living cell?

**Gene:** plsY, *Bacillus subtilis* subsp. *subtilis* str. 168 (NCBITaxon:224308)
**UniProt:** Q45064
**Hypothesis slug:** kgap-plsy-g1p-in-vivo
**Focus type:** free_text
**Source file:** genes/BACSU/plsY/plsY-ai-review.yaml
**Iterations completed:** 5. **Findings recorded:** 8. **Papers reviewed:** 32.

---

## Summary

**Verdict: unresolved.** The question was posed as a conditional: if the sn-glycerol 1-phosphate (G1P) pool sits far below its Michaelis constant while the sn-glycerol 3-phosphate (G3P) pool approaches saturation, then the heterochiral lipid fraction is supply-limited rather than specificity-limited. The numbers break that conditional on its second arm, so the dichotomy it offers does not apply and the verdict cannot be forced either way.

The first thing to state plainly, because it determines everything downstream: **no Michaelis constant has ever been reported for PlsY with sn-glycerol 1-phosphate, for any PlsY, from any organism, in any assay format.** There is also **no Michaelis constant for B. subtilis PlsY itself**, with either enantiomer, in either detergent or reconstituted membrane. Three values exist for the glycerol-phosphate site of a PlsY, all for G3P and all from orthologs: 0.1 mM for *S. pneumoniae* PlsY assayed in purified *E. coli* membranes expressing the enzyme ([PMID: 17308305](https://pubmed.ncbi.nlm.nih.gov/17308305/)), 1.14 mM for *Aquifex aeolicus* PlsY in detergent micelles ([PMID: 31403336](https://pubmed.ncbi.nlm.nih.gov/31403336/)), and 1.39 mM for the same enzyme in a lipid cubic phase bilayer ([PMID: 29167463](https://pubmed.ncbi.nlm.nih.gov/29167463/)). The seed hypothesis asks for values "in detergent and in reconstituted membrane"; the detergent value exists only for *A. aeolicus*, and PlsY alone has never been reconstituted into liposomes by anyone.

Against the measured pools of 24 µM G3P and 6 µM G1P ([PMID: 35767906](https://pubmed.ncbi.nlm.nih.gov/35767906/)), fractional saturation of the glycerol-phosphate site is **19.35 %, 2.06 % and 1.70 %** for G3P under the three Km values, and **5.66 %, 0.52 % and 0.43 %** for G1P if its Km is assumed equal to the G3P Km. The G1P arm of the conditional holds, by inference rather than by measurement: 6 µM is 17- to 232-fold below every published Km. The G3P arm fails under every published Km. A substrate at 19 % of saturation in the most favourable case, and 1.7 % in the least, is not approaching saturation. Both enantiomers therefore sit in the same first-order regime, where the in vivo flux ratio factorises exactly into a measured supply term of 0.25 and a specificity term `r = (kcat/Km)_G1P / (kcat/Km)_G3P` that has never been measured. Supply and specificity multiply, so neither can be declared the limiting one.

One directional conclusion survives, and it is the one the hypothesis was written to protect. The published demonstration that B. subtilis PlsY acylates G1P ([PMID: 42286214](https://pubmed.ncbi.nlm.nih.gov/42286214/)) used a single fixed 10 mM substrate, which is **87.8 % to 99.0 % of saturation** against every published Km and **1667-fold above the cellular G1P pool**. An assay run there reports a ratio of Vmax values. The cell runs on a ratio of kcat/Km values. These are different quantities, and the assay does not determine the second. No GO annotation for the glycerol-1-phosphate reaction is proposed. There is also no GO term available for it: an exhaustive QuickGO search returns zero acyltransferase terms naming glycerol-1-phosphate.

---

## Key findings

### <i class="fa-circle-xmark"></i> F001. The G1P Michaelis constant does not exist, for any PlsY, anywhere

The seed hypothesis asks for the Michaelis constants of PlsY for both enantiomers, in detergent and in reconstituted membrane. Three of those four cells in the table are empty, and the fourth is filled by an ortholog.

The two kinetic studies on PlsY both used *A. aeolicus* PlsY, the ortholog chosen for crystallography, and both used G3P only. Tang and Li 2019 report that "PlsY showed Michaelis-Menten kinetics behavior in micelles with a Vmax of 57.5 μmol min-1 mg-1, and Km of 1.14 mM G3P and 6.2 μM acyl phosphate" ([PMID: 31403336](https://pubmed.ncbi.nlm.nih.gov/31403336/)). Li et al. 2017 report Km 1.39 mM G3P, Vmax 34.55 µmol/min/mg and kcat 13.4 s⁻¹ in lipid cubic phase, alongside a 1.48 Å structure of an enzyme that "catalyses the committed and essential step in bacterial phospholipid biosynthesis by acylation of G3P, forming lysophosphatidic acid" ([PMID: 29167463](https://pubmed.ncbi.nlm.nih.gov/29167463/)). The third value, 0.1 mM, comes from Lu et al. 2007 on *S. pneumoniae* PlsY in native-like membranes, where "mutations of the conserved glycines in motif 2 to alanines resulted in a Km defect for glycerol 3-phosphate binding leading to the conclusion that this motif corresponded to the glycerol 3-phosphate binding site" ([PMID: 17308305](https://pubmed.ncbi.nlm.nih.gov/17308305/)).

The study that established the G1P activity reports no kinetic constants at all. Rieche et al. 2026 ran B. subtilis and E. coli PlsY at a single fixed 10 mM G3P or 10 mM G1P in detergent, with 0.5 mM oleate, 10 mM ATP and a FakA/FakB-coupled acyl-phosphate supply, and measured product levels over time. Their stated conclusion is qualitative: "While PlsB is strictly stereospecific for glycerol 3-phosphate, PlsY and PlsC can utilize both stereo-forms of the glycerol-phosphate" ([PMID: 42286214](https://pubmed.ncbi.nlm.nih.gov/42286214/)). The authors say directly why they could go no further: "to verify this assumed enhanced affinity ... proper kinetic analysis is required. The current in vitro system is, however, unsuitable for such analysis, due to the coupling of enzymes."

Any fractional-saturation figure for G1P therefore requires importing a Km from a different substrate and, in two of the three cases, from a hyperthermophilic Aquificota. That is an assumption, and every G1P number in this report carries it explicitly.

### <i class="fa-circle-xmark"></i> F002 and F003. The G3P pool never approaches saturation, under any published Km

Pools from Palyzová et al. 2022: "The total concentration of G3P and G1P was around 30 µM, with a ratio of G3P to G1P of 4:1" ([PMID: 35767906](https://pubmed.ncbi.nlm.nih.gov/35767906/)), giving 24 µM G3P and 6 µM G1P. Fractional saturation is v/Vmax = [S]/(Km + [S]).

| Km (source, assay format) | G3P, 24 µM | fold below Km | G1P, 6 µM (assuming Km(G1P) = Km(G3P)) | fold below Km | 10 mM in vitro assay |
|---|---|---|---|---|---|
| 0.10 mM, native-like membrane, *S. pneumoniae* ([PMID: 17308305](https://pubmed.ncbi.nlm.nih.gov/17308305/)) | **19.35 %** | 4.2 | **5.66 %** | 16.7 | 99.0 % |
| 1.14 mM, detergent micelle, *A. aeolicus* ([PMID: 31403336](https://pubmed.ncbi.nlm.nih.gov/31403336/)) | **2.06 %** | 47.5 | **0.52 %** | 190.0 | 89.8 % |
| 1.39 mM, lipid cubic phase, *A. aeolicus* ([PMID: 29167463](https://pubmed.ncbi.nlm.nih.gov/29167463/)) | **1.70 %** | 57.9 | **0.43 %** | 231.7 | 87.8 % |

{{figure:plot_1.png|caption=Michaelis-Menten saturation curves for the PlsY glycerol-phosphate site, with the measured cellular pools of 24 uM G3P and 6 uM G1P marked against the published Michaelis constants. Both enantiomers sit in the rising first-order part of the curve, far from the plateau.}}

The conclusion does not hinge on the single Palyzová value. Bennett et al. 2009 measured 49 µM intracellular G3P in glucose-grown *E. coli*, giving 32.9 %, 4.1 % and 3.4 % saturation under the same three Km values ([PMID: 19561621](https://pubmed.ncbi.nlm.nih.gov/19561621/)). That paper also sets the context for why this case is unusual: its headline result is that "metabolite concentration exceeds K(m) for most substrate-enzyme pairs". PlsY with glycerol-phosphate is a case where it does not.

{{figure:plot_2.png|caption=Fraction of saturation of the PlsY glycerol-phosphate site across all three published Michaelis constants, comparing the cellular G3P and G1P pools with the 10 mM substrate used in the in vitro enantiomer comparison. The assay bars sit at 88 to 99 percent; the cellular bars sit below 20 percent.}}

A linearity check confirms the regime. For G3P, [S]/Km is 0.24, 0.021 and 0.017, so the first-order approximation v ≈ (Vmax/Km)[S] is accurate to 24 %, 2.1 % and 1.7 %. For G1P it is accurate to 6.0 %, 0.5 % and 0.4 %. Both substrates are in the same regime and the small error largely cancels when the two rates are divided.

### <i class="fa-circle-xmark"></i> F005. Break-even analysis: no plausible pool correction rescues the seed premise

Because the pool measurement could not be verified at source, the next question is how wrong it would have to be for the seed premise to hold. The answer is: implausibly wrong at two of the three Km values, and modestly wrong at the third.

| Target saturation for G3P | Pool required at Km 0.10 mM | at Km 1.14 mM | at Km 1.39 mM |
|---|---|---|---|
| 50 % | 100 µM (4.2-fold rise) | 1.14 mM (47.5-fold) | 1.39 mM (57.9-fold) |
| 80 % | 400 µM (16.7-fold) | 4.56 mM (190-fold) | 5.56 mM (231.7-fold) |

A 4.6 mM glycerol-3-phosphate pool would place G3P among the most abundant metabolites in the cell. Bennett et al. report that "the total observed intracellular metabolite pool was approximately 300 mM. A small number of metabolites dominate the metabolome on a molar basis, with glutamate being the most abundant" ([PMID: 19561621](https://pubmed.ncbi.nlm.nih.gov/19561621/)). G3P is not in that set in any published absolute metabolomics dataset.

The 4.2-fold rise needed at the 0.1 mM membrane Km is the one correction that is not absurd, and it is the reason the verdict is unresolved rather than refuted. If the Palyzová "around 30 µM" turns out to be a concentration in the analysed extract rather than an intracellular concentration, a dilution factor of 4 would put G3P at 50 % saturation and revive the second arm of the conditional. That single unverified point is the largest lever on the whole analysis.

{{figure:plot_3.png|caption=Break-even sensitivity analysis. For each published Michaelis constant, the fold increase the cellular G3P pool would need for the seed premise of near-saturation to hold. Reaching 80 percent of saturation at the A. aeolicus Km would require a millimolar pool, which no metabolomics dataset reports for this metabolite.}}

### <i class="fa-scale-balanced"></i> F004. The active site is fully conserved, and the Km still spans 11-fold

Global Needleman-Wunsch alignment (BLOSUM62, gap open −11, extend −1) of UniProt PlsY sequences placed B. subtilis Q45064 (193 aa) and *S. pneumoniae* P0A4P9 (213 aa) against *A. aeolicus* O66905 (192 aa), the ortholog whose structure and kinetics are published. Global pairwise identity to *A. aeolicus* is **39.4 %** for B. subtilis and **42.1 %** for *S. pneumoniae*.

All six active-site residues identified in the 1.48 Å structure map onto both orthologs with identity preserved, **6 of 6**:

| *A. aeolicus* residue | Role in the 1.48 Å structure | B. subtilis Q45064 | *S. pneumoniae* P0A4P9 |
|---|---|---|---|
| Ser35 | phosphate clamp | Ser36 | Ser36 |
| Arg45 | phosphate clamp | Arg46 | Arg46 |
| Lys104 | phosphate clamp | Lys103 | Lys104 |
| Asn180 | phosphate clamp | Asn178 | Asn188 |
| Ser142 | contacts the glycerol 2-OH | Ser141 | Ser142 |
| His177 | contacts the glycerol 2-OH | His175 | His185 |

A positional sanity check confirmed the retrieved *A. aeolicus* sequence carries S, R, K, S, H, N at positions 35, 45, 104, 142, 177 and 180 as reported. Li et al. describe the basis for these assignments: "four additional substrate- and product-bound structures uncover the atomic details of its relatively inflexible active site" ([PMID: 29167463](https://pubmed.ncbi.nlm.nih.gov/29167463/)).

Despite 100 % conservation of the site, the published Km spans 0.1 mM to 1.39 mM, an 11- to 14-fold range. **Active-site conservation does not predict Km.** Organism and assay format are confounded in that spread, so no single number can be assigned to B. subtilis PlsY; the honest statement is that its true Km lies somewhere in a 0.1-1.4 mM band. The qualitative conclusion is insensitive to where in that band it falls, because the G3P pool is sub-saturating across the whole range.

The structure does carry one mechanistic prediction worth recording. The pocket anchors the substrate through a four-residue phosphate clamp and through the primary hydroxyl that accepts the acyl group, both achiral features. Only one pair of residues touches the single chiral centre at C2: Ser142 and His177 contacting the 2-OH. A site that reads the stereocentre through one contact pair is expected to discriminate enantiomers weakly, which is consistent with the near-equal G1P and G3P product levels Rieche et al. observed at saturating substrate. This is a prediction about the sign of `r`, not a measurement of its value.

### <i class="fa-lightbulb"></i> F007. Supply and specificity multiply, and only one factor has been measured

Because both enantiomers are in the first-order regime, the rate of each acylation is proportional to its own specificity constant times its own pool. The flux ratio factorises exactly:

```
flux(G1P) / flux(G3P)  =  ([G1P] / [G3P])  ×  r ,
     r = (kcat/Km)_G1P / (kcat/Km)_G3P
```

The supply term is measured: 6 µM / 24 µM = **0.25**. The specificity term `r` has never been measured for any PlsY.

| Specificity ratio r | Linear flux ratio | Exact, Km 0.10 mM | Exact, Km 1.14 mM | Exact, Km 1.39 mM |
|---|---|---|---|---|
| 0.01 | 0.0025 | 0.0031 | 0.0026 | 0.0025 |
| 0.05 | 0.0125 | 0.0155 | 0.0128 | 0.0127 |
| 0.10 | 0.0250 | 0.0308 | 0.0255 | 0.0254 |
| 0.25 | 0.0625 | 0.0764 | 0.0637 | 0.0635 |
| 0.50 | 0.1250 | 0.1505 | 0.1273 | 0.1269 |
| **1.00** (no discrimination) | **0.2500** | **0.2925** | **0.2539** | **0.2532** |

{{figure:plot_4.png|caption=Left: the in vivo G1P to G3P acylation flux ratio as a function of the unmeasured specificity ratio r, under each published Michaelis constant, with the linear limit 0.25 x r shown dashed. Right: fraction of saturation reached by the 10 mM in vitro assay compared with the cellular G3P and G1P pools. The assay sits at 88 to 99 percent, the cell at 0.4 to 19 percent.}}

Two things follow. The supply term alone places an **upper bound**: even if PlsY discriminated not at all between the enantiomers, the measured pool asymmetry caps G1P acylation at **25.3 % to 29.2 %** of the G3P flux, and any real preference for G3P pushes it lower. The analysis therefore puts a ceiling on the reaction without establishing a floor, and a floor is what a GO annotation would require.

The second thing is the one firm negative conclusion. The 10 mM substrate used by Rieche et al. gives 99.0 %, 89.8 % and 87.8 % saturation under the three Km values, 1667-fold above the cellular G1P pool. At that concentration both enantiomers are near the Vmax plateau, so the comparison measures the ratio of Vmax values. In the cell both are far below Km, so partitioning is governed by the ratio of kcat/Km values. Inferring an in vivo reaction from the first quantity is the specific error the hypothesis was written to guard against.

### <i class="fa-database"></i> F006. No GO term exists for glycerol-1-phosphate acylation, and the existing PlsY term is IEA-only

A QuickGO annotation search for UniProtKB:Q45064, run programmatically on 2026-12-08, returns five unique annotation rows:

| GO ID | Term | Aspect | Evidence | Reference | With/From |
|---|---|---|---|---|---|
| GO:0043772 | acyl-phosphate glycerol-3-phosphate acyltransferase activity | MF | IEA | GO_REF:0000120 | IPR003811, UR000100543 |
| GO:0008654 | phospholipid biosynthetic process | BP | IEA | GO_REF:0000120 | IPR003811, UR000100543 |
| GO:0006644 | phospholipid metabolic process | BP | IEA | GO_REF:0000041 | UPA00085 |
| GO:0005886 | plasma membrane (is_active_in) | CC | IBA | GO_REF:0000033 | PTN001250899, P60782 |
| GO:0005886 | plasma membrane (located_in) | CC | IEA | GO_REF:0000120 | IPR003811, SL-0039 |

**No molecular function annotation carries an experimental evidence code**, although UniProt lists Q45064 at proteinExistence level 1 (evidence at protein level) with three ECO:0000269 sources on the FUNCTION statement: [PMID: 17557823](https://pubmed.ncbi.nlm.nih.gov/17557823/), [PMID: 17645809](https://pubmed.ncbi.nlm.nih.gov/17645809/) and [PMID: 19282621](https://pubmed.ncbi.nlm.nih.gov/19282621/). The UniProt CATALYTIC ACTIVITY statement maps to RHEA:34075, which names sn-glycerol 3-phosphate (CHEBI:57597) explicitly.

An exhaustive QuickGO term search for glycerol-1-phosphate returns three terms, all dehydrogenases: GO:0050492 (glycerol-1-phosphate dehydrogenase [NAD+] activity), GO:0106357 and GO:0106358. **Zero acyltransferase terms.** Acting on the Rieche et al. result would require creating a new GO term plus a new Rhea reaction, not a routine annotation.

{{figure:plot_5.png|caption=Master comparison on a log concentration axis. For each published Michaelis constant, the cellular G1P pool (6 uM), the cellular G3P pool (24 uM), the Km itself and the 10 mM in vitro assay concentration, with the fraction of saturation each reaches. The gap between the assay point and the cellular points is the whole argument.}}

---

## Evidence matrix

| Citation | Evidence type | Stance | Claim tested | Key finding | Context | Confidence and limitations |
|---|---|---|---|---|---|---|
| [PMID: 42286214](https://pubmed.ncbi.nlm.nih.gov/42286214/) *Bacterial lipid synthesizing enzymes PlsY and PlsC utilize both stereo-forms of glycerol-phosphate* | Direct assay, coupled FakA/FakB-PlsY | <i class="fa-scale-balanced"></i> Qualifies | Purified B. subtilis PlsY acylates G1P as well as G3P | Comparable product levels from 10 mM G1P and 10 mM G3P in detergent. No Km reported for either enantiomer | B. subtilis PlsY, detergent micelle, 10 mM glycerol phosphate, 0.5 mM oleate, 10 mM ATP, 0.5 µM FakA, 1.0 µM FakB | The in vitro activity is well supported. Substrate was 88-99 % saturating and 1667-fold above the cellular G1P pool, so the comparison reports a Vmax ratio. PlsY alone was not reconstituted into liposomes |
| [PMID: 17308305](https://pubmed.ncbi.nlm.nih.gov/17308305/) *Topology and active site of PlsY* | Direct assay, kinetics | <i class="fa-scale-balanced"></i> Qualifies | Km of PlsY for the glycerol-phosphate site in a native-like membrane | Km 0.1 mM for sn-G3P; Km 0.03 mM for hexadecanoyl phosphate. Motif 2 identified as the G3P binding site by Km defect on glycine-to-alanine mutation | *S. pneumoniae* PlsY in purified *E. coli* membranes, pH 7.4, 37 °C | The most physiologically formatted PlsY kinetics available, and the most favourable value for the seed premise. Ortholog, not B. subtilis. No G1P measured |
| [PMID: 29167463](https://pubmed.ncbi.nlm.nih.gov/29167463/) *Structural insights into the committed step of bacterial phospholipid biosynthesis* | Structural plus kinetics | <i class="fa-scale-balanced"></i> Qualifies | Pocket architecture and Km in a bilayer | 1.48 Å structure, seven-transmembrane fold. Km(G3P) 1.39 mM, kcat 13.4 s⁻¹. Phosphate clamp Ser35/Arg45/Lys104/Asn180; Ser142 and His177 contact the glycerol 2-OH | *A. aeolicus* PlsY, lipid cubic phase (monoolein) | High confidence. Thermophile ortholog; 14-fold higher Km than the membrane value despite full active-site conservation |
| [PMID: 31403336](https://pubmed.ncbi.nlm.nih.gov/31403336/) *Developing a high-throughput assay for the integral membrane glycerol 3-phosphate acyltransferase* | Direct assay, kinetics | <i class="fa-scale-balanced"></i> Qualifies | Km in detergent micelles, the format used by Rieche et al. | Km(G3P) 1.14 mM, Vmax 57.5 µmol/min/mg, acyl-phosphate Km 6.2 µM | *A. aeolicus* PlsY, detergent micelle | High confidence. Supplies the detergent-format Km the hypothesis asks for, but for *A. aeolicus*, not B. subtilis |
| [PMID: 35767906](https://pubmed.ncbi.nlm.nih.gov/35767906/) *Chiral analysis of glycerol phosphates* | Direct assay, chiral metabolite quantification | <i class="fa-circle-check"></i> Supports (supply term) | Size and enantiomeric composition of the glycerol-phosphate pool | Combined pool around 30 µM at 4:1 G3P:G1P, giving 24 µM and 6 µM | B. subtilis cell extract, chiral chromatography | <i class="fa-triangle-exclamation"></i> Moderate. Paywalled: not in PMC, Europe PMC isOpenAccess=N, Semantic Scholar API returned HTTP 429, Cardiff ORCA repository PDF returned HTTP 403. Could not verify whether 30 µM is intracellular or extract concentration |
| [PMID: 19561621](https://pubmed.ncbi.nlm.nih.gov/19561621/) *Absolute metabolite concentrations and implied enzyme active site occupancy in E. coli* | Direct assay, absolute metabolomics | <i class="fa-circle-check"></i> Supports (cross-check) | Whether a 24 µM G3P pool is plausible, and whether a mM pool is | Intracellular G3P 49 µM in glucose-grown *E. coli*. Total metabolite pool around 300 mM, dominated by glutamate. Metabolite concentration exceeds Km for most substrate-enzyme pairs | *E. coli* K-12 | High confidence, different organism. Makes the 4.6-5.6 mM pool needed for 80 % saturation implausible |
| [PMID: 19282621](https://pubmed.ncbi.nlm.nih.gov/19282621/) *Involvement of PlsX and the acyl-phosphate dependent sn-glycerol-3-phosphate acyltransferase PlsY* | Mutant phenotype plus direct assay | <i class="fa-circle-check"></i> Supports (core function) | PlsY is the acyl-phosphate dependent G3P acyltransferase of B. subtilis | "Membrane fractions from B. subtilis cells catalyzed palmitoylphosphate-dependent acylation of [14C]-labeled G3P to synthesize [14C]-labeled LPA, whereas those from DeltaplsY cells did not" | B. subtilis membrane fractions, plsY deletion | High confidence for the G3P reaction in the native organism. No kinetic constants, no G1P tested |
| [PMID: 16949372](https://pubmed.ncbi.nlm.nih.gov/16949372/) *Acyl-phosphates initiate membrane phospholipid synthesis in Gram-positive pathogens* | Direct assay, pathway definition | <i class="fa-circle-check"></i> Supports (context) | Identity of the donor and the two-step PlsX/PlsY route | PlsX makes acyl-phosphate from acyl-ACP; PlsY transfers the fatty acid from acyl-phosphate to the 1-position of G3P. Most bacteria lack plsB | Gram-positive bacteria, biochemical reconstitution | High confidence. Establishes the donor chemistry assumed throughout, and why B. subtilis has no PlsB bypass |
| [PMID: 18558723](https://pubmed.ncbi.nlm.nih.gov/18558723/) *Identification and characterization of a bacterial glycerol-1-phosphate dehydrogenase: Ni(2+)-dependent AraM from Bacillus subtilis* | Direct assay, enzymology | <i class="fa-circle-check"></i> Supports (G1P supply route) | Whether B. subtilis has a route to G1P at all | AraM "reversibly reduces dihydroxyacetone phosphate (DHAP) to glycerol-1-phosphate (G1P) in a NADH-dependent manner" and is "the first identified G1PDH from bacteria" | Recombinant B. subtilis AraM in *E. coli* | High confidence. Establishes that the 6 µM G1P pool has an enzymatic source in this organism, which the supply argument requires |
| QuickGO and UniProt Q45064, retrieved 2026-12-08 | Review/database | <i class="fa-scale-balanced"></i> Qualifies | Current GO state and availability of a G1P term | GO:0043772 is IEA-only (GO_REF:0000120, IPR003811) despite proteinExistence level 1 and three ECO:0000269 references. CATALYTIC ACTIVITY maps to RHEA:34075, sn-G3P (CHEBI:57597). Zero acyltransferase terms exist for glycerol-1-phosphate | ebi.ac.uk/QuickGO/services, rest.uniprot.org | Database-level support. Retrieval is direct and reproducible; the curation reading is inference |
| This run, computed (`plot_1.png`-`plot_5.png`, `table_fraction_of_saturation.csv`) | Computational | <i class="fa-circle-xmark"></i> Refutes the second arm of the seed conditional | Does the cellular G3P pool approach saturation of PlsY? | No. 19.35 / 2.06 / 1.70 % under the three published Km values. Reaching 80 % needs a 16.7- to 231.7-fold larger pool | Michaelis-Menten fractional saturation from published Km values and measured pools | Arithmetic is exact. G1P figures assume Km(G1P) = Km(G3P) because no G1P Km exists |
| This run, computed (Needleman-Wunsch alignment, `table_evidence_matrix.csv`) | Structural/evolutionary, computational | <i class="fa-scale-balanced"></i> Qualifies | Can an ortholog Km be transferred to B. subtilis PlsY? | Global identity to *A. aeolicus* is 39.4 % (Q45064) and 42.1 % (P0A4P9). All 6 active-site residues conserved. The published Km still spans 11- to 14-fold | BLOSUM62, gap open −11, extend −1 | The alignment is a direct result; the kinetic inference is not. Transfer is order-of-magnitude only, and organism and assay format are confounded |

---

## Mechanistic model and interpretation

The reaction under test is direct and single-step. PlsY transfers an acyl group from acyl-phosphate to the sn-1 position of a glycerol phosphate, giving lysophosphatidic acid and orthophosphate. The donor arrives from PlsX (de novo, converting acyl-ACP to acyl-phosphate) or from FakA/FakB (exogenous fatty acid). Lu et al. established the two-step architecture: "PlsX produces a unique activated fatty acid by catalyzing the synthesis of fatty acyl-phosphate from acyl-acyl carrier protein, and then PlsY transfers the fatty acid from acyl-phosphate to the 1-position of G3P" ([PMID: 16949372](https://pubmed.ncbi.nlm.nih.gov/16949372/)). B. subtilis lacks PlsB, so this is the only route to lysophosphatidic acid, which is why the stereochemistry of this one enzyme determines the chirality of the entire membrane.

The G1P branch has a confirmed source. AraM is a NADH-dependent glycerol-1-phosphate dehydrogenase that "reversibly reduces dihydroxyacetone phosphate (DHAP) to glycerol-1-phosphate (G1P)", and Guldan et al. proposed that "AraM generates G1P for the synthesis of phosphoglycerolipids in Gram-positive bacterial species" ([PMID: 18558723](https://pubmed.ncbi.nlm.nih.gov/18558723/)). The 6 µM pool is a real metabolite with a real enzyme making it, not a contaminant.

```dot
digraph plsY_stereochemistry {
  rankdir=LR;
  "DHAP" -> "G3P\n24 uM" [label="GpsA"];
  "DHAP" -> "G1P\n6 uM" [label="AraM / EgsA"];
  "acyl-ACP" -> "acyl-phosphate" [label="PlsX"];
  "fatty acid" -> "acyl-phosphate" [label="FakA / FakB"];
  "G3P\n24 uM" -> "PlsY\n1.7-19.4% saturated";
  "G1P\n6 uM" -> "PlsY\n0.4-5.7% saturated";
  "acyl-phosphate" -> "PlsY\n1.7-19.4% saturated";
  "PlsY\n1.7-19.4% saturated" -> "homochiral LPA" [label="supply 0.80"];
  "PlsY\n0.4-5.7% saturated" -> "heterochiral LPA" [label="supply 0.20\nx r (unmeasured)", style=dashed];
  "heterochiral LPA" -> "heterochiral PG\n(not analysed here)" [style=dashed];
  "homochiral LPA" -> "homochiral PG\n(not analysed here)" [style=dashed];
}
```

The quantitative core is a decomposition, not a measurement of the thing in question. When both substrates for a single site are far below Km, the enzyme is a first-order catalyst for each of them independently, and the two rates do not compete for a saturated active site in the way the seed hypothesis's framing assumes. The flux ratio becomes a clean product of two factors, one of which was measured by chiral chromatography and one of which has never been measured by anyone.

| Factor | Value | Status |
|---|---|---|
| Supply, [G1P]/[G3P] | 0.25 | Measured ([PMID: 35767906](https://pubmed.ncbi.nlm.nih.gov/35767906/)), not independently verified |
| Specificity, r = (kcat/Km)_G1P / (kcat/Km)_G3P | unknown, spans at least two orders of magnitude | <i class="fa-circle-question"></i> Never measured for any PlsY |
| Product, flux(G1P)/flux(G3P) | 0.0025 to 0.29 | Determined only once r is known |

The seed hypothesis implicitly treated supply and specificity as competing explanations, one of which would turn out to be limiting. In the first-order regime they are factors in a product. Neither can be limiting in the sense the question asks, because scaling either one scales the output proportionally. A 4-fold increase in the G1P pool and a 4-fold increase in `r` have identical effects on the heterochiral fraction.

What the structure contributes is a prediction about the sign of `r`, not its value. Li et al. resolved "the atomic details of its relatively inflexible active site" ([PMID: 29167463](https://pubmed.ncbi.nlm.nih.gov/29167463/)). The pocket holds the substrate by a four-residue phosphate clamp and by the primary hydroxyl that accepts the acyl chain. Both of those are achiral. The only contacts to the single stereocentre at C2 are Ser142 and His177 to the 2-OH. One contact pair is thin ground on which to discriminate between enantiomers, which predicts `r` closer to 1 than to 0.01 and makes the observed in vitro G1P activity unsurprising. It does not make the in vivo reaction established, because weak discrimination at saturating substrate and weak discrimination at 0.5 % of saturation are measured by different constants.

---

## GO curation implications

All items below are leads requiring curator verification.

| GO ID | Term | Aspect | Current evidence | Recommended action | Rationale |
|---|---|---|---|---|---|
| GO:0043772 | acyl-phosphate glycerol-3-phosphate acyltransferase activity | MF | IEA, GO_REF:0000120, IPR003811, UR000100543 | <i class="fa-circle-check"></i> **Retain. Consider upgrading the evidence code** | The term definition is "acyl phosphate + sn-glycerol 3-phosphate = 1-acyl-sn-glycerol 3-phosphate + orthophosphate", matching RHEA:34075. UniProt rates Q45064 at protein existence level 1 with three ECO:0000269 sources. [PMID: 19282621](https://pubmed.ncbi.nlm.nih.gov/19282621/) contains a direct B. subtilis membrane assay with a ΔplsY negative control, which would support an experimental evidence code |
| (no term exists) | O-acylation of sn-glycerol 1-phosphate | MF | not annotated | <i class="fa-circle-xmark"></i> **Do not add** | Exhaustive QuickGO search returns zero acyltransferase terms naming glycerol-1-phosphate; the only G1P terms are the three dehydrogenases GO:0050492, GO:0106357, GO:0106358. Creating one would require a new GO term plus a new Rhea reaction. The substrate-availability analysis does not support the request |
| GO:0008654 | phospholipid biosynthetic process | BP | IEA, GO_REF:0000120 | Retain | Unaffected by the stereochemistry question. B. subtilis lacks PlsB, so PlsY carries the only route to lysophosphatidic acid ([PMID: 16949372](https://pubmed.ncbi.nlm.nih.gov/16949372/), [PMID: 19282621](https://pubmed.ncbi.nlm.nih.gov/19282621/)) |
| GO:0006644 | phospholipid metabolic process | BP | IEA, GO_REF:0000041, UPA00085 | Retain, or treat as redundant with GO:0008654 | Parent term, not informative on its own |
| GO:0005886 | plasma membrane | CC | IBA, GO_REF:0000033 (PTN001250899, P60782), plus IEA | Retain | Polytopic membrane protein, seven-transmembrane fold ([PMID: 29167463](https://pubmed.ncbi.nlm.nih.gov/29167463/)), topology mapped in [PMID: 17308305](https://pubmed.ncbi.nlm.nih.gov/17308305/). Not in dispute |

The reason not to add a glycerol-1-phosphate molecular function term is specific. Under GO practice an MF term asserts an activity the protein has. The only demonstration of the G1P reaction was run at 10 mM substrate, 87.8-99.0 % of saturation, roughly 1667-fold above the cellular pool. Asserting the reaction on evidence gathered that far outside the physiological concentration range would be an in vitro-only annotation of the kind the review process exists to catch. The analysis does not refute the reaction happening in vivo. It shows the published data cannot establish it either way.

---

## Conflicts and alternatives

<i class="fa-triangle-exclamation"></i> **The liposome claim in the seed context does not match the source.** The seed states that "in liposomes it still acylates glycerol 1-phosphate but clearly prefers glycerol 3-phosphate". The full text of [PMID: 42286214](https://pubmed.ncbi.nlm.nih.gov/42286214/) shows PlsY alone was not reconstituted into liposomes. The authors write that they "performed the FakA/B – PlsY coupled reaction in detergent, thereby avoiding potential differences in membrane reconstitution efficiency and topology". The liposomal G3P preference comes from the coupled PlsY-PlsC reaction, where PlsC contributes its own stereoselectivity, and the authors caution they "cannot rule out this result is partially impacted by the lower availability of (S)-LPA". This matters directly for the task: the "reconstituted membrane" Km the hypothesis asks for does not exist, and the one liposomal preference measurement is confounded by a second enzyme.

<i class="fa-triangle-exclamation"></i> **Ortholog Km transfer is weak, and the direction of the error is unknown.** All three Km values come from other organisms. The six active-site residues are 100 % conserved across B. subtilis, *S. pneumoniae* and *A. aeolicus* PlsY, and yet the measured Km spans 11- to 14-fold. Organism and assay format are confounded in that spread: the low value comes from native-like membranes and a mesophile, the high values from an engineered lipid environment and a hyperthermophile. Either variable could be responsible. The correct reading is that the true B. subtilis Km lies in a 0.1-1.4 mM band, and the qualitative conclusion is insensitive to where.

<i class="fa-triangle-exclamation"></i> **The pool measurement is unverified at source.** If the 30 µM figure in [PMID: 35767906](https://pubmed.ncbi.nlm.nih.gov/35767906/) is a concentration in the analysed extract rather than an intracellular concentration, the true pool is larger by the extraction dilution factor and every saturation percentage above is a lower bound. At the membrane Km of 0.1 mM a dilution factor of 4 would push G3P to 50 % saturation and revive the second arm of the seed conditional. This single point is the largest lever on the verdict and the reason it is unresolved rather than refuted.

<i class="fa-triangle-exclamation"></i> **Product inhibition is outside the model.** Lysophosphatidic acid inhibits *A. aeolicus* PlsY with an IC50 of 19 µM ([PMID: 31403336](https://pubmed.ncbi.nlm.nih.gov/31403336/)). The local LPA concentration at a membrane is not negligible, so the real in vivo rate is below the free-enzyme Michaelis-Menten estimate used here. This affects both enantiomers and largely cancels in the ratio.

<i class="fa-triangle-exclamation"></i> **Membrane surface concentration is not bulk concentration.** PlsY is polytopic and its glycerol-phosphate site sits near the bilayer interface. The local concentration of a negatively charged substrate near a membrane differs from the bulk cytoplasmic concentration in a way no published measurement constrains for this system. The direction depends on the local surface charge of the B. subtilis inner leaflet. This is the hardest unmodelled factor, and it also affects both enantiomers equally, so the ratio argument survives it better than the absolute saturation figures do.

**Not a conflict:** paralog confusion. B. subtilis has a single plsY and no plsB, so no paralog can be substituting for the activity measured in [PMID: 19282621](https://pubmed.ncbi.nlm.nih.gov/19282621/). PlsX is a separate enzyme acting one step upstream, and its membrane-association behaviour ([PMID: 31919098](https://pubmed.ncbi.nlm.nih.gov/31919098/), [PMID: 31796629](https://pubmed.ncbi.nlm.nih.gov/31796629/)) affects acyl-phosphate delivery, not glycerol-phosphate stereochemistry.

---

## Limitations and knowledge gaps

**1. <i class="fa-circle-question"></i> No Michaelis constant for sn-glycerol 1-phosphate, for any PlsY.** Checked: BRENDA EC 2.3.1.275, the three kinetic papers, and the full text of [PMID: 42286214](https://pubmed.ncbi.nlm.nih.gov/42286214/). This is the central gap. Without it the specificity term `r` is a free parameter spanning two orders of magnitude, and the in vivo flux ratio is undetermined to the same extent. One saturation curve resolves it.

**2. <i class="fa-circle-question"></i> No Michaelis constant for B. subtilis PlsY itself, in any format.** Checked: all four PlsY kinetic sources. Forces an 11- to 14-fold ortholog transfer with the two confounded variables described above. Resolved by assaying the B. subtilis enzyme.

**3. <i class="fa-triangle-exclamation"></i> Whether the 30 µM glycerol-phosphate pool is intracellular or extract concentration.** Checked: PubMed (returned a browser verification page), ScienceDirect (HTTP 403), Cardiff ORCA repository PDF (HTTP 403), Europe PMC (isOpenAccess=N, inPMC=N), Semantic Scholar API (HTTP 429). Not resolved, and reported here as unverified rather than assumed. It determines whether the G3P pool is at 19 % or near 50 % of saturation under the membrane Km, which is the difference between an unresolved and a partially supported verdict.

**4. <i class="fa-circle-question"></i> No Km measured in a reconstituted bilayer for PlsY alone.** Checked: [PMID: 42286214](https://pubmed.ncbi.nlm.nih.gov/42286214/) explicitly avoided reconstitution; [PMID: 29167463](https://pubmed.ncbi.nlm.nih.gov/29167463/) used lipid cubic phase, which is a bilayer but not a proteoliposome. The hypothesis asks for detergent and reconstituted-membrane values side by side; only the former exists, and only for an ortholog.

**5. <i class="fa-circle-question"></i> Whether the acyl-phosphate donor is itself limiting.** Its Km is 6.2 µM ([PMID: 31403336](https://pubmed.ncbi.nlm.nih.gov/31403336/)) and 0.03 mM for hexadecanoyl phosphate ([PMID: 17308305](https://pubmed.ncbi.nlm.nih.gov/17308305/)), both far below typical glycerol-phosphate Km values, so the donor site is likely the better-saturated one. The cellular acyl-phosphate concentration was not retrieved. This does not change the enantiomer ratio, which is what the hypothesis asks about.

**6. <i class="fa-triangle-exclamation"></i> Scope restrictions imposed by the hypothesis.** As instructed, the downstream enzyme PlsC, the committing step, and the consistency of the predicted flux ratio with the measured phosphatidylglycerol enantiomer ratio were not analysed. A full account of heterochiral lipid production would need all three, since PlsC also accepts both stereo-forms ([PMID: 42286214](https://pubmed.ncbi.nlm.nih.gov/42286214/)) and contributes its own selectivity.

---

## Proposed follow-up experiments and actions

### <i class="fa-flask"></i> Discriminating tests

**Measure Km and kcat for both enantiomers on the same enzyme preparation.** A saturation curve from roughly 10 µM to 10 mM for G3P and for G1P, using B. subtilis PlsY with a chemically synthesised acyl-phosphate donor held at saturation, removes the FakA/FakB coupling the authors identified as the obstacle. This single experiment yields `r` directly and converts the unresolved verdict into a quantitative answer. It is the highest-value experiment by a wide margin.

**Competition assay at physiological concentrations.** Supply 24 µM G3P and 6 µM G1P simultaneously and measure the ratio of the two lysophosphatidic acid products by chiral chromatography or mass spectrometry. This measures in vivo partitioning directly, without needing either Km, and most closely reproduces the cellular condition.

**Confirm the pool measurement independently.** Absolute quantification of both glycerol-phosphate enantiomers in B. subtilis with cell-volume normalisation and an internal standard, reported explicitly as intracellular concentration. This closes gap 3 and is a prerequisite for interpreting any saturation figure in this report.

**Isotope labelling in vivo.** Feed labelled glycerol, or label G1P through the AraM route, and follow incorporation into the heterochiral phosphatidylglycerol fraction. A positive result establishes the in vivo reaction directly, which is what a GO annotation would need, and does so without any kinetic argument.

**Test the stereochemical prediction structurally.** Mutate Ser141 and His175 in B. subtilis PlsY, the two residues that contact the glycerol 2-OH, and test whether the enantiomer preference shifts. A shift confirms that these contacts carry the discrimination. No shift means the pocket reads the stereocentre some other way, which would weaken the weak-discrimination prediction.

### <i class="fa-arrow-right"></i> Curation leads

**Lead 1. Do not propose a GO term for the glycerol-1-phosphate reaction.** No such term exists, creating one needs a new Rhea reaction, and the evidence is an in vitro assay run at 88-99 % of saturation and 1667-fold above the cellular pool. The substrate-availability analysis neither supports nor refutes the reaction in vivo.

**Lead 2. Consider upgrading GO:0043772 from IEA to an experimental evidence code.** The protein is at UniProt existence level 1 and three ECO:0000269 references support the FUNCTION statement, yet the molecular function term rests on InterPro IPR003811 alone. Candidate reference and exact snippet to verify, [PMID: 19282621](https://pubmed.ncbi.nlm.nih.gov/19282621/): "Membrane fractions from B. subtilis cells catalyzed palmitoylphosphate-dependent acylation of [14C]-labeled G3P to synthesize [14C]-labeled LPA, whereas those from DeltaplsY cells did not. The results indicate unequivocally that PlsY is an acyl-phosphate dependent GPAT."

**Lead 3. Record in the review that no Km exists for either enantiomer for B. subtilis PlsY.** This is the specific fact that blocks the hypothesis from resolving, and it should be visible to the next curator who meets this gap. Candidate snippet to verify, [PMID: 42286214](https://pubmed.ncbi.nlm.nih.gov/42286214/): "to verify this assumed enhanced affinity ... proper kinetic analysis is required. The current in vitro system is, however, unsuitable for such analysis, due to the coupling of enzymes."

**Lead 4. Correct the liposome statement in the seed context.** PlsY alone was not reconstituted into liposomes. The G3P preference in liposomes came from the coupled PlsY-PlsC reaction. Candidate snippet to verify, [PMID: 42286214](https://pubmed.ncbi.nlm.nih.gov/42286214/): "we cannot rule out this result is partially impacted by the lower availability of (S)-LPA."

**Lead 5. Flag [PMID: 35767906](https://pubmed.ncbi.nlm.nih.gov/35767906/) as unverified.** The pool figure behind the whole calculation could not be read: paywalled, not in PMC, repository PDF returned HTTP 403. A curator with institutional access should confirm whether "around 30 µM" is intracellular or extract concentration, and under what growth conditions.

**Suggested question for the review:** if `r` were measured and turned out to be near 1, the pool asymmetry alone would still cap G1P acylation at about 25 % of the G3P flux. Is a reaction at that level, if confirmed in vivo, a function of the gene product for annotation purposes, or a side activity? The answer determines what a future kinetic measurement would actually license.

---

## Computed provenance

Every figure and table in `provenance/` was produced by executed code, not drawn by hand. No figure in this report implies an analysis that was not run.

| Artifact | Content |
|---|---|
| `plot_1.png` | Michaelis-Menten saturation curves with the measured pools marked |
| `plot_2.png` | All three published Km values against the pools and the 10 mM assay |
| `plot_3.png` | Break-even analysis: fold pool rise required for 50 / 80 / 90 % saturation |
| `plot_4.png` | Flux ratio versus the unmeasured specificity ratio r; assay versus cell saturation |
| `plot_5.png` | Master comparison, pools and Km values on a log axis with saturation labels |
| `table_plsY_Km_values.csv` | Every published PlsY Km, with the unreported cases marked as such |
| `table_fraction_of_saturation.csv` | Saturation of each pool under each Km |
| `table_linear_regime_check.csv` | Accuracy of the first-order approximation for each substrate |
| `table_flux_ratio_vs_specificity.csv` | Exact and linear flux ratios across r |
| `table_assay_vs_cell_saturation.csv` | In vitro versus in vivo saturation |
| `table_master_comparison.csv` | Consolidated table behind this report |
| `table_evidence_matrix.csv` | Machine-readable form of the evidence matrix |
| `table_GO_decision.csv` | Machine-readable form of the GO decision table |

Resources that could not be accessed programmatically, reported as such rather than guessed: the full text of [PMID: 35767906](https://pubmed.ncbi.nlm.nih.gov/35767906/) (ScienceDirect HTTP 403, Cardiff ORCA repository HTTP 403, Europe PMC isOpenAccess=N, Semantic Scholar API HTTP 429), and direct PubMed page fetches (browser verification interstitial). Sequence retrieval from rest.uniprot.org, annotation retrieval from ebi.ac.uk/QuickGO/services, and literature retrieval through the PubMed search tool all succeeded.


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
- [OpenScientist table GO decision](openscientist_artifacts/provenance_table_GO_decision.csv)
- [OpenScientist table assay vs cell saturation](openscientist_artifacts/provenance_table_assay_vs_cell_saturation.csv)
- [OpenScientist table evidence matrix](openscientist_artifacts/provenance_table_evidence_matrix.csv)
- [OpenScientist table flux ratio vs specificity](openscientist_artifacts/provenance_table_flux_ratio_vs_specificity.csv)
- [OpenScientist table fraction of saturation](openscientist_artifacts/provenance_table_fraction_of_saturation.csv)
- [OpenScientist table linear regime check](openscientist_artifacts/provenance_table_linear_regime_check.csv)
- [OpenScientist table master comparison](openscientist_artifacts/provenance_table_master_comparison.csv)
- [OpenScientist table plsY Km values](openscientist_artifacts/provenance_table_plsY_Km_values.csv)

## Reference Validation

Checked with `linkml-reference-validator` 0.9.1.

| Outcome | Count |
| --- | --- |
| References checked | 13 |
| Resolved | 13 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 10 |
| Quoted claims found in source | 9 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 13 |
| On topic | 3 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:31403336` *(abstract only)*: "PlsY showed Michaelis-Menten kinetics behavior in micelles with a Vmax of 57.5 μmol min-1 mg-1, and Km of 1.14 mM G3P and 6.2 μM acyl phosphate"
  - closest text in source: "PlsY showed Michaelis-Menten kinetics behavior in micelles with a Vmax of 57.5 μmol min-1 mg-1, and Kmof 1.14 mM G3P and 6.2 μM acyl phosphate"