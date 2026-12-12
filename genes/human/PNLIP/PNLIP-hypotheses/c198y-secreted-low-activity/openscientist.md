---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-11-28T23:51:19.755513'
end_time: '2026-11-29T00:51:45.265294'
duration_seconds: 3625.51
template_file: templates/gene_hypothesis_deep_research.md
template_variables:
  organism: human
  gene: PNLIP
  gene_symbol: PNLIP
  uniprot_accession: P16233
  taxon_id: NCBITaxon:9606
  taxon_label: Homo sapiens
  focus_type: free_text
  hypothesis_slug: c198y-secreted-low-activity
  hypothesis_text: 'The human PNLIP missense variant p.Cys198Tyr (precursor numbering;
    Cys181 in the classical numbering) is secreted normally but retains only about
    10 percent of wild-type specific activity on triolein, although tyrosine is the
    native residue at this position in rat and mouse pancreatic triglyceride lipase.
    Hypothesis: in the human sequence context the tyrosine side chain sterically perturbs
    the acyl-binding groove near the catalytic Ser169, an effect compensated in rodent
    PNLIP by covarying neighbouring residues. Test this with one decisive structural
    analysis: compare the residue environment of position 198 in human PNLIP structures
    (PDB 1LPB open, 1N8S closed) against rodent PNLIP sequences and models, and identify
    covarying contact residues.'
  term_context: No specific term context supplied.
  reference_context: '- PMID:30789418

    - PMID:40840699'
  source_file: genes/human/PNLIP/PNLIP-ai-review.yaml
  source_selector: free-text
  source_context_yaml: "hypothesis: 'The human PNLIP missense variant p.Cys198Tyr\
    \ (precursor numbering; Cys181 in the classical\n  numbering) is secreted normally\
    \ but retains only about 10 percent of wild-type specific activity on\n  triolein,\
    \ although tyrosine is the native residue at this position in rat and mouse pancreatic\
    \ triglyceride\n  lipase. Hypothesis: in the human sequence context the tyrosine\
    \ side chain sterically perturbs the acyl-binding\n  groove near the catalytic\
    \ Ser169, an effect compensated in rodent PNLIP by covarying neighbouring residues.\n\
    \  Test this with one decisive structural analysis: compare the residue environment\
    \ of position 198 in\n  human PNLIP structures (PDB 1LPB open, 1N8S closed) against\
    \ rodent PNLIP sequences and models, and identify\n  covarying contact residues.'\n\
    focus_type: free_text\ncontext: []\nreference_id:\n- PMID:30789418\n- PMID:40840699"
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
provider_job_id: 4954e21d-8696-4da4-9a11-c4e8444a0e3d
provider_job_url: https://www.openscientist.io/job/4954e21d-8696-4da4-9a11-c4e8444a0e3d
run_metadata:
  job_id: 4954e21d-8696-4da4-9a11-c4e8444a0e3d
citation_count: 17
reference_validation:
  total_references: 20
  verified: 19
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.05
  relevance_assessed: 19
  on_topic: 1
  off_topic: 1
  off_topic_references:
  - PMID:10380115
  unresolved_references:
  - PMID:9631512
  needs_review: true
  validator_version: 0.3.1rc1
artifact_count: 25
artifact_sources:
  openscientist_artifacts_zip: 25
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
- filename: provenance_results_01_structural_distances.csv
  path: openscientist_artifacts/provenance_results_01_structural_distances.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist results 01 structural distances
- filename: provenance_results_02_conservation_and_covariation.csv
  path: openscientist_artifacts/provenance_results_02_conservation_and_covariation.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist results 02 conservation and covariation
- filename: provenance_results_03_tyr_transplant_clash_test.csv
  path: openscientist_artifacts/provenance_results_03_tyr_transplant_clash_test.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist results 03 tyr transplant clash test
- filename: provenance_results_04_go_annotations_P16233.csv
  path: openscientist_artifacts/provenance_results_04_go_annotations_P16233.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist results 04 go annotations P16233
- filename: provenance_results_05_acyl_channel_lining_1LPB.csv
  path: openscientist_artifacts/provenance_results_05_acyl_channel_lining_1LPB.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist results 05 acyl channel lining 1LPB
- filename: provenance_results_06_lid_proximity_181.csv
  path: openscientist_artifacts/provenance_results_06_lid_proximity_181.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist results 06 lid proximity 181
- filename: provenance_results_07_corrected_variant_distances.csv
  path: openscientist_artifacts/provenance_results_07_corrected_variant_distances.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist results 07 corrected variant distances
- filename: provenance_results_08_lid_contact_test.csv
  path: openscientist_artifacts/provenance_results_08_lid_contact_test.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist results 08 lid contact test
- filename: provenance_results_09_catalytic_face_orientation.csv
  path: openscientist_artifacts/provenance_results_09_catalytic_face_orientation.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist results 09 catalytic face orientation
- filename: provenance_results_10_sidechain_vector_181.csv
  path: openscientist_artifacts/provenance_results_10_sidechain_vector_181.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist results 10 sidechain vector 181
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
- **Gene directory:** PNLIP
- **Gene symbol:** PNLIP
- **UniProt accession:** P16233

## Focus

- **Focus type:** free_text
- **Hypothesis slug:** c198y-secreted-low-activity
- **Source file:** genes/human/PNLIP/PNLIP-ai-review.yaml
- **Source selector:** free-text

## Seed Hypothesis

The human PNLIP missense variant p.Cys198Tyr (precursor numbering; Cys181 in the classical numbering) is secreted normally but retains only about 10 percent of wild-type specific activity on triolein, although tyrosine is the native residue at this position in rat and mouse pancreatic triglyceride lipase. Hypothesis: in the human sequence context the tyrosine side chain sterically perturbs the acyl-binding groove near the catalytic Ser169, an effect compensated in rodent PNLIP by covarying neighbouring residues. Test this with one decisive structural analysis: compare the residue environment of position 198 in human PNLIP structures (PDB 1LPB open, 1N8S closed) against rodent PNLIP sequences and models, and identify covarying contact residues.

## Term and Decision Context

No specific term context supplied.

## Reference Context

- PMID:30789418
- PMID:40840699

## Source Context YAML

```yaml
hypothesis: 'The human PNLIP missense variant p.Cys198Tyr (precursor numbering; Cys181 in the classical
  numbering) is secreted normally but retains only about 10 percent of wild-type specific activity on
  triolein, although tyrosine is the native residue at this position in rat and mouse pancreatic triglyceride
  lipase. Hypothesis: in the human sequence context the tyrosine side chain sterically perturbs the acyl-binding
  groove near the catalytic Ser169, an effect compensated in rodent PNLIP by covarying neighbouring residues.
  Test this with one decisive structural analysis: compare the residue environment of position 198 in
  human PNLIP structures (PDB 1LPB open, 1N8S closed) against rodent PNLIP sequences and models, and identify
  covarying contact residues.'
focus_type: free_text
context: []
reference_id:
- PMID:30789418
- PMID:40840699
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

# PNLIP p.Cys198Tyr: hypothesis assessment for AI Gene Review

**Gene:** human PNLIP (UniProt P16233, NCBITaxon:9606)
**Hypothesis slug:** `c198y-secreted-low-activity`
**Source file:** `genes/human/PNLIP/PNLIP-ai-review.yaml`, free-text selector
**Reference context:** [PMID: 30789418](https://pubmed.ncbi.nlm.nih.gov/30789418/), [PMID: 40840699](https://pubmed.ncbi.nlm.nih.gov/40840699/)
**Date:** 2026-11-29

### Numbering note

Two numbering systems are in use and mixing them produces wrong residues. UniProt P16233 numbers the 465-residue precursor (signal peptide 1-16, catalytic triad Ser169, Asp193, His280). The crystal structures and the older literature number the mature chain (catalytic triad Ser152, Asp176, His263). The offset is piecewise, not constant: PDB + 16 up to PDB 29, PDB + 17 from 30 to 404, PDB + 16 above that. The map was fitted by brute force against the P16233 sequence and verified at 448 of 448 observed residues (100 percent). The variant site is **precursor Cys198 = PDB Cys181**. All distances below are quoted in precursor numbering unless a PDB number is given explicitly.

---

## Summary

The seed hypothesis has three separable claims. Its factual premise about rodents is correct, its quantitative premise is partly wrong, and its proposed mechanism is refuted by direct measurement on the two structures the hypothesis itself nominates.

Tyrosine is indeed the native residue at position 198 in rat and mouse pancreatic triglyceride lipase. It is also native in 15 further mammals out of 77 surveyed, spanning Rodentia, Lagomorpha, Artiodactyla and Sirenia plus the platypus. A residue that has independently settled on tyrosine in that many lineages is a tolerated alternative at a tolerant site, not an oddity requiring compensation.

The mechanism fails on geometry. The acyl-binding channel of human pancreatic lipase is defined experimentally in PDB 1LPB by a C11 methoxyundecyl phosphonate covalently bound to Ser169, which occupies the groove. Seventeen residues lie within 4.5 Å of that ligand and twenty-six within 6.0 Å. Cys198 is 7.81 Å away and ranks 49th of 449 residues by proximity, so 48 residues are closer to the acyl chain than the variant site. It is 10.06 Å from Ser169 by nearest heavy atom and 11.41 Å from the Ser169 hydroxyl. Extrapolating the bound chain axis outward by up to 10 Å, to approximate the extra length of an oleoyl chain, moves the chain further away from position 198 (11.14 Å to 19.42 Å) while Leu230 stays within 8 Å. The groove runs away from 198. The closed conformation gives no rescue: no lid residue lies within 8 Å of position 198 in the open form, and in the closed form a transplanted rodent tyrosine reaches only 5.35 to 5.50 Å from Ile265, which is not a contact. The side chain at 198 points into solvent at 90.2 degrees to the direction of the catalytic serine.

The covariation claim fails on three independent tests, and the quantitative premise needs correction. The ~10 percent figure is the triolein value alone: [PMID: 30789418](https://pubmed.ncbi.nlm.nih.gov/30789418/) reports that p.C198Y hydrolysed tributyrin (C4) and trioctanoin (C8) readily and was diminished only against triolein (C18:1). The ~90 percent secretion / ~10 percent activity pair quoted in the hypothesis comes from a summary table in [PMID: 40840699](https://pubmed.ncbi.nlm.nih.gov/40840699/) that collapses a three-substrate result into one number. The variant was found in 0 of 632 chronic pancreatitis cases and 1 of 957 controls, is absent from gnomAD v4 and from ClinVar, and the source paper's own conclusion is that loss of PNLIP activity does not alter pancreatitis risk. The acyl-site rationale that the hypothesis builds on is a single untested sentence in that paper's Discussion.

**<i class="fa-solid fa-circle-xmark"></i> Verdict: refuted as to mechanism, partially supported as to the underlying observation.** The curation action is preventative. No existing GO annotation on P16233 depends on this variant, so nothing needs to be removed because of it, but the structural rationale should not be written into the review and p.C198Y should not carry a loss-of-function variant note.

---

## Key findings

### <i class="fa-solid fa-circle-xmark"></i> F1. Position 198 sits 7.8 to 12.9 Å from the acyl groove and the catalytic serine

Direct measurement on PDB 1LPB (human pancreatic lipase-procolipase, open lid, 2.46 Å, C11 methoxyundecyl phosphonate covalently bound to Ser152 OG) and PDB 1N8S (human lipase-colipase, closed lid, 3.04 Å) places the variant site well outside the catalytic machinery. In the open form, Cys181 SG is 11.41 Å from Ser152 OG, with a minimum heavy-atom separation of 10.06 Å; the corresponding distances to Asp176 and His263 are 11.65 Å and 12.35 Å. The minimum distance to the bound alkyl phosphonate is 7.81 Å. In the closed form the SG to OG distance grows to 12.97 Å.

The extrapolation test addresses the obvious objection that the crystallographic ligand is C11 while triolein carries C18:1 chains. Taking the terminal carbon of the inhibitor chain and the unit direction defined by its last five carbons, I stepped outward from 0 to 10 Å in 0.5 Å increments and measured the minimum heavy-atom distance to candidate residues at each step. The distance to Cys181 increases monotonically from 11.14 Å to 19.42 Å, and the distance to Asp264 increases from 13.58 Å to 20.15 Å, while Leu213 (precursor Leu230) stays in contact throughout, moving only from 4.49 Å to 8.05 Å. A longer acyl chain projects away from position 198, not toward it.

Relative solvent accessibility, computed by Shrake-Rupley with Tien 2013 reference maxima, is 21.2 percent in the open form and 11.2 percent in the closed form. For comparison, the other free cysteine, Cys120 (PDB Cys103), is fully buried at 0.0 percent, and the catalytic Ser169 sits at 8.1 percent. Position 198 is a partially exposed surface residue.

{{figure:plot_1.png|caption=Provenance figure from iteration 1. Panel A: minimum heavy-atom distance from the extrapolated acyl-chain axis to Cys181, Asp264 and Leu213 as the chain is extended 0 to 10 Å beyond the C11 terminus of the bound inhibitor in 1LPB. The profile for Cys181 rises monotonically, so a longer acyl chain moves away from the variant site. Panel B: Shannon entropy across 11 functionally annotated PNLIP positions in 77 mammalian orthologues, with position 198 in red. Panel C: residual secretion against triolein specific activity for 22 variants from Table 2 of PMID:30789418, with C198Y, H92N and D264Y marked.}}

### <i class="fa-solid fa-circle-xmark"></i> F2. The acyl channel, defined by its own ligand, does not include position 198

Rather than inferring groove membership from a prediction, I measured the minimum heavy-atom distance from every one of the 449 modelled lipase residues in 1LPB chain B to the covalently bound alkyl phosphonate, using all 30 ligand heavy atoms across both alternate conformers. Seventeen residues lie within 4.5 Å: Ser169 (1.60 Å), Phe94 (2.76), Leu170 (2.97), His280 (3.07), Gly93 (3.08), Ala195 (3.39), His168 (3.49), Phe232 (3.50), Tyr131 (3.74), Ala276 (3.77), Pro197 (3.82), Asp96 (3.87), Arg273 (3.97), Leu230 (4.06), Ile95 (4.30), Leu281 (4.33) and Ile226 (4.34). Twenty-six residues lie within 6.0 Å.

Cys198 is in neither set. At 7.81 Å it ranks 49th of 449, so 48 residues are closer to the acyl chain than the site the hypothesis names. Its own covalent neighbours bracket the boundary: Pro197 is 3.82 Å from the ligand and Phe199 is 7.42 Å. The channel passes the 197 backbone and turns away at 198. A substitution at 198 can reach the channel only through backbone propagation, not through direct side-chain contact.

{{figure:plot_2.png|caption=Which residues line the acyl channel of human pancreatic lipase (PDB 1LPB, open lid). Upper panel: minimum heavy-atom distance from each residue to the covalently bound C11 alkyl phosphonate, plotted along the sequence, with the mature lid 237-261 shaded and four variant positions marked. Lower panel: distribution of the same distances across all 449 residues, showing that Cys181 (precursor Cys198) ranks 49th at 7.81 Å while 48 residues sit closer.}}

This analysis also corrected two comparator distances that had been computed in the wrong numbering frame. Reading precursor positions as PDB numbers gave Asn109 in place of His92 and Leu281 in place of Asp264. The corrected values change the interpretation of one comparator: **Asp264 is a lid residue** (PDB 247, inside the mature lid 237-261) sitting 14.10 Å from the ligand, and His92 sits 5.28 Å away. Since the lid is a recognised acyl chain binding element ([PMID: 24046870](https://pubmed.ncbi.nlm.nih.gov/24046870/)), the acyl-site speculation in [PMID: 30789418](https://pubmed.ncbi.nlm.nih.gov/30789418/) has a structural basis for p.D264Y. For p.C198Y it does not.

{{figure:plot_4.png|caption=Distance of nine PNLIP variant positions from the acyl-binding channel in 1LPB, measured to the bound C11 alkyl phosphonate using both alternate ligand conformers. Green marks residues within 4.5 Å of the acyl chain, orange marks lid residues, red marks the variant site 198. Asp264 and Ile265 are lid residues at 14.10 Å and 16.42 Å; Phe300 is 25.08 Å away.}}

{{figure:plot_3.png|caption=Intermediate version of the comparator distance panel, computed with a single alternate conformer of the ligand before the altloc handling was corrected. Retained as provenance for the correction: the ranking of positions is unchanged, but the absolute distances for Asp264 (18.67 Å here versus 14.10 Å with both conformers) and His92 (5.62 versus 5.28 Å) differ.}}

### <i class="fa-solid fa-circle-xmark"></i> F3. Tyrosine at position 198 is a common mammalian state with no covarying contact shell

Across 77 mammalian PNLIP orthologues retrieved from UniProt (gene:PNLIP, Mammalia, length 440-480) and mapped to human P16233 by a window-anchored comparison that is robust to indels elsewhere in the chain, position 198 is Cys in 58, Tyr in 17 and Ser in 2. That is 75.3 percent for the human allele, with a Shannon entropy of 0.93 bits. The same pipeline scores eight control positions at 100 percent invariance and zero entropy: Ser169, Asp193 and His280 (the catalytic triad), Cys120 (the buried free cysteine), Cys254 and Cys278 (the lid-anchoring disulfide), Thr221 (the CPLD variant site) and Ser290. Phe300, the protease-sensitivity variant site, scores 92.0 percent at 0.40 bits. Position 198 is the least conserved of the functionally annotated sites tested.

Tyr198 species include *Rattus norvegicus*, *Mus musculus*, *Phodopus roborovskii*, *Cavia porcellus*, *Oryctolagus cuniculus*, *Capra hircus*, *Ovis aries*, *Catagonus wagneri*, *Trichechus manatus* and *Ornithorhynchus anatinus*.

The covariation claim was tested three ways.

**First shell.** The 13 residues within 5 Å of position 198 (precursor 38, 39, 40, 41, 131, 132, 135, 196, 197, 199, 200, 202, 206) are identical in human, rat and mouse at 11 of 13. Only Glu38 to Asp and Ser135 to Thr differ, and both changes make the rodent neighbour equal or larger, so neither can relieve steric strain.

**Shell divergence against background.** The 30-residue shell within 8 Å of Cys181 differs between human and rodents at 4 of 30 positions (13.3 percent), against a background human-rat divergence of 21.9 percent over the 465-residue precursor. That is depletion, not enrichment (binomial enrichment p = 0.921).

**Orthologue association with a within-family control.** Fisher exact tests on shell composition versus residue-198 identity across 58 orthologues, with Benjamini-Hochberg correction, give significant association only at positions 38, 41, 135 and 200. None supports compensation. Human already carries the Tyr-group majority allele at position 41 (Leu, 6 of 10 Tyr-species) and at position 200 (Gln, 10 of 10 Tyr-species), and the Ser135 to Thr change makes the rodent neighbour larger. Because Fisher tests across orthologues violate phylogenetic independence, the controlling comparison is within Bovidae: *Capra hircus* and *Ovis aries* carry Tyr198 while *Bos taurus*, *Bos grunniens* and *Bison bison* carry Cys198, yet their 13-residue contact shells are identical at 12 of 13 positions. The single difference is position 200 (Glu in the Cys-bovids, Gln in the Tyr-bovids), and human already carries Gln.

| Conservation comparison | Human residue | n | Percent human allele | Entropy (bits) | Distribution |
|---|---|---|---|---|---|
| Ser169 (catalytic nucleophile) | S | 77 | 100.0 | 0.00 | S:77 |
| Asp193 (triad) | D | 77 | 100.0 | 0.00 | D:77 |
| His280 (triad) | H | 75 | 100.0 | 0.00 | H:75 |
| Cys120 (buried free Cys) | C | 75 | 100.0 | 0.00 | C:75 |
| Cys254, Cys278 (lid disulfide) | C | 75 | 100.0 | 0.00 | C:75 each |
| Thr221 (CPLD variant) | T | 77 | 100.0 | 0.00 | T:77 |
| Ser290 (CPLD variant) | S | 75 | 100.0 | 0.00 | S:75 |
| Phe300 (CP risk variant) | F | 75 | 92.0 | 0.40 | F:69 Y:6 |
| Asn183 (N-glycosylation) | N | 70 | 77.1 | 1.07 | N:54 S:8 F:7 K:1 |
| **Cys198 (the variant site)** | **C** | **77** | **75.3** | **0.93** | **C:58 Y:17 S:2** |

### <i class="fa-solid fa-circle-xmark"></i> F4. A rodent tyrosine transplants onto the human backbone without a hard clash

AlphaFold models place Tyr198 at pLDDT 96.7 (rat P27657) and 95.9 (mouse Q6P8U6), and Cys198 at 96.9 in human P16233, so the local models are reliable. Local backbone superposition over the 13-residue contact shell plus residue 198 (56 N, CA, C, O atoms) gives RMSD 0.21 to 0.22 Å onto the human AlphaFold model, 0.45 to 0.46 Å onto 1LPB and 0.49 to 0.50 Å onto 1N8S. The backbone is effectively identical across species and conformations.

Transplanting the donor tyrosine side chain into the human frames and counting contacts with all other human heavy atoms gives: zero contacts below 3.0 Å and zero below 2.6 Å for both rat and mouse donors into 1LPB (open); 1 to 2 contacts below 3.0 Å and at worst a 2.45 Å approach into the human AlphaFold model; and 1 to 2 hard contacts at 2.57 to 2.58 Å into 1N8S (closed). Every sub-2.6 Å contact is with the same partner, **Thr132 CG2**, and Thr132 is invariant in human, rat and mouse and is present as Thr in 42 of 46 Cys-species and 8 of 10 Tyr-species. A 2.45 to 2.58 Å approach to a single invariant threonine methyl, in a rigid transplant without rotamer search, is resolvable by a chi rotation. There is no steric barrier in the human sequence context for rodents to compensate.

### <i class="fa-solid fa-circle-xmark"></i> F5. The lid alternative also fails

The one structural route left after the acyl groove was ruled out was the lid, since the lid is a genuine acyl chain binding element and a lid effect would explain a chain-length-selective phenotype. It does not survive measurement. In 1LPB (open), 0 of the 27 residues within 8 Å of Cys181 belong to the mature lid 237-261, and the nearest lid atom is 17.12 Å from the Cys SG. In 1N8S (closed), 2 of 29 residues within 8 Å are lid residues, Ile248 at 6.30 Å and Asp249 at 7.95 Å (precursor Ile265 and Asp266).

Transplanting the rodent tyrosine into the closed human frame (backbone RMSD 0.34 Å rat, 0.35 Å mouse, AlphaFold v6 models) brings the nearest side-chain atom to 5.50 Å (rat) and 5.35 Å (mouse) from Ile248, against 6.30 Å for the native Cys SG. In the open frame the same transplant sits 16.92 Å and 16.75 Å from the lid. Van der Waals contact between a tyrosine ring carbon and an isoleucine methyl requires about 3.6 to 4.0 Å. A gain of 0.8 to 0.95 Å of reach that ends 5.4 Å short is not a contact.

### <i class="fa-solid fa-circle-question"></i> F6. Position 198 is a solvent-facing rim residue on the active-site face

After four negative tests it is worth stating where the residue actually is. Using the centroid-to-Ser169-OG axis of 1LPB chain B as a proxy for the catalytic face normal, position 198 lies 22.2 degrees from that axis, rank 26 of 448 residues (6th percentile), which matches the 22.0 degree median of the 17 channel-lining residues. Along the same axis it sits 6.8 Å outside Ser169, on the outer rim of that face. Its side-chain vector points into solvent and away from the active site in both conformations: 37.4 degrees from the outward normal and 90.2 degrees from the direction of Ser169 in 1LPB, and 31.9 and 82.2 degrees in 1N8S.

| Position | Angle from catalytic face axis | Rank of 448 | Depth vs Ser169 along axis |
|---|---|---|---|
| Ser169 (catalytic) | 9.3° | 4 | -1.1 Å |
| **Cys198 (variant site)** | **22.2°** | **26** | **+6.8 Å** |
| Acyl-channel lining set (n = 17) | 22.0° median | - | +1.7 Å median |
| His92 | 31.6° | 55 | +0.7 Å |
| Thr221 | 47.6° | 111 | -9.1 Å |
| Open lid tip (PDB 244-254) | 67.3° median | - | -6.5 Å median |
| Asp264 (lid) | 78.5° | 217 | -10.0 Å |
| Procolipase centroid | 111.2° | - | - |
| Phe300 | 138.3° | 368 | -24.4 Å |

{{figure:plot_5.png|caption=Orientation of position 198 relative to the catalytic face of human pancreatic lipase (1LPB). Panel A: distribution of the angle between the centroid-to-Ser169 axis and each residue, with the 17 acyl-channel-lining residues in green and Cys198 marked in red at 22.2 degrees. Panel B: angle against depth along the same axis. Position 198 sits on the catalytic face at the same angular range as the channel residues but 6.8 Å outside Ser169, on the solvent-exposed rim. Caveat: the axis is a proxy for the interface normal, not a fitted interfacial plane, which is why the open lid tip falls at 67 degrees.}}

Nothing about this geometry supports the seed hypothesis, which requires the side chain to project into the acyl groove. It does identify the one class of mechanism that structure cannot exclude: replacing cysteine with tyrosine adds roughly 60 Å² of exposed aromatic surface on the face that adsorbs to the lipid interface. That class predicts a substrate-presentation-dependent effect, which fits normal activity on tributyrin and trioctanoin with reduced activity on a triolein emulsion. It remains untested, and the orthologue data argue against a large cost.

### <i class="fa-solid fa-scale-balanced"></i> F7. The published premises need two corrections

The primary source text of [PMID: 30789418](https://pubmed.ncbi.nlm.nih.gov/30789418/) (PMC6624845, NIHMS1037248) states: "Variants p.C198Y (no rs#) and p.D264Y (rs755039876) readily hydrolyzed tributyrin and trioctanoin but showed diminished activity against triolein." The ~10 percent is the triolein value alone. The assay was pH-stat, 5 min, room temperature, 2 µg (2.6 nM) lipase purified from HEK 293T conditioned medium plus a 5-fold molar excess of colipase, against emulsions of tributyrin 114 mM, trioctanoin 27 mM and triolein 6.9 mM with 4 mM taurodeoxycholate, n = 3. Secretion: 19 of 23 variants were secreted at over 75 percent of wild type, p.C198Y among them, while only A174P, G233E, C254R and V454F fell below 20 percent.

The genetic premise is weaker than the hypothesis implies. In the French replication cohort, c.593G>A p.C198Y was found in 0 of 632 (0 percent) cases and 1 of 957 (0.1 percent) controls. The paper states that "only three PNLIP variants showed impaired catalytic activity and these were all found in control subjects" and that "Considering the three variants with low activity, all three were found once in French controls, indicating that loss of PNLIP activity does not alter pancreatitis risk." gnomAD v4 returns 2819 PNLIP variants for GRCh38 and contains no record of c.593G>A; codon 198 carries only c.593G>C p.Cys198Ser at AC 1 of AN 1,461,850 (allele frequency 6.8e-07). ClinVar holds 264 PNLIP SNV records and none corresponds to p.Cys198Tyr; the codon appears only as c.592T>G p.Cys198Gly, uncertain significance. The variant has no dbSNP rs number.

The ~90 percent / ~10 percent pair quoted in the hypothesis comes from Table 2 of [PMID: 40840699](https://pubmed.ncbi.nlm.nih.gov/40840699/), a summary compilation citing PMID:30789418 as its reference 32. The same table lists p.H92N at ~95 percent / ~10 percent and p.D264Y at ~75 percent / ~5 percent, so the profile is not unique to C198Y.

### <i class="fa-solid fa-lightbulb"></i> F8. A separate curation lead: five IBA terms propagated from lipase paralogues

QuickGO returns 31 annotations for UniProtKB:P16233 (14 MF, 11 BP, 6 CC). Five of them are IBA calls from PANTHER family PTN000906454, whose donor set includes LPL (P06858) and LIPG (P11150): GO:0004465 lipoprotein lipase activity, GO:0008970 glycerophospholipid phospholipase A1 activity, GO:0034375 high-density lipoprotein particle remodeling, GO:0042632 cholesterol homeostasis and GO:0006633 fatty acid biosynthetic process.

Direct assays separate PNLIP from PLRP2 on exactly the property that GO:0008970 asserts. [PMID: 8656075](https://pubmed.ncbi.nlm.nih.gov/8656075/) reports that recombinant rat PLRP2 "could hydrolyze phospholipids, a substrate poorly hydrolyzed by PL", and that colipase increased rPLRP2 activity only 2- to 5-fold "compared to the absolute requirement for colipase that rPL had under these conditions". [PMID: 9822688](https://pubmed.ncbi.nlm.nih.gov/9822688/) adds that although "PTL and rPLRP2 have similar active sites, rPLRP2 has a broader substrate specificity that we confirmed using a monolayer technique", with a preference for phosphatidylglycerol and ethanolamine over phosphatidylcholine. Active-site similarity does not justify transferring phospholipase terms to PNLIP.

GO:0006633 fatty acid biosynthetic process contradicts the direction of the reaction: a hydrolase that releases free fatty acids from triacylglycerol is performing ester catabolism.

---

## Mechanistic model and interpretation

The immediate molecular function under test is the catalytic activity of a secreted, colipase-dependent, sn-1,3-specific triacylglycerol lipase acting at a lipid-water interface. The hypothesis proposes a direct steric mechanism at the active site. The measurements place the variant site outside every structural element that could deliver such a mechanism.

```dot
digraph model {
  rankdir=LR;
  "p.C198Y\nsubstitution" -> "Secreted normally\n(>75% of WT)";
  "p.C198Y\nsubstitution" -> "Triolein activity\nreduced (~10%)";
  "p.C198Y\nsubstitution" -> "Tributyrin, trioctanoin\nhydrolysed readily";

  "Triolein activity\nreduced (~10%)" -> "Proposed: steric block\nof acyl groove" [style=dashed];
  "Proposed: steric block\nof acyl groove" -> "REFUTED\n7.81 A from acyl ligand\nrank 49 of 449";

  "Triolein activity\nreduced (~10%)" -> "Alternative: lid /\ninterfacial activation" [style=dashed];
  "Alternative: lid /\ninterfacial activation" -> "REFUTED\nTyr198 reaches 5.4 A\nfrom Ile265, no contact";

  "Triolein activity\nreduced (~10%)" -> "Open: interfacial\nadsorption surface" [style=dashed];
  "Open: interfacial\nadsorption surface" -> "UNTESTED\nsolvent-facing rim,\n+60 A2 aromatic surface";

  "Triolein activity\nreduced (~10%)" -> "Open: emulsion\nassay variance" [style=dashed];
  "Open: emulsion\nassay variance" -> "UNTESTED\nn=3, no CI,\nvalue read from bar chart";

  "Tyr198 native in\n17 of 77 mammals" -> "Proposed: rodent\ncovarying compensation" [style=dashed];
  "Proposed: rodent\ncovarying compensation" -> "REFUTED\nshell identical 11/13;\n13.3% vs 21.9% background;\nBovidae 12/13";
}
```

Three levels must be kept apart in the review.

**Direct gene-product activity.** PNLIP hydrolyses dietary triacylglycerol at an interface, with colipase, in the duodenal lumen. The acyl channel is defined by the residues listed in F2. Position 198 is not one of them, and its side chain points into solvent, perpendicular to the direction of the catalytic serine.

**Assay-level phenotype.** Reduced hydrolysis of a triolein emulsion by recombinant p.C198Y, with C4 and C8 substrates hydrolysed readily. This is a property of the purified protein in one defined assay and is the only direct measurement attached to the variant.

**Downstream phenotype.** None established. There is no reported carrier phenotype, no segregation and no case enrichment. Congenital pancreatic lipase deficiency in humans is caused by variants such as p.T221M and p.S290N, which sit at 100 percent invariant positions across the 77 mammals surveyed, while position 198 is 75.3 percent conserved with tyrosine as an accepted alternative. The hypothesis conflates an assay-level observation on one substrate with a specific structural mechanism.

---

## Evidence matrix

| Citation | Evidence type | Stance | Claim tested | Key finding | Context | Confidence and limitations |
|---|---|---|---|---|---|---|
| [PMID: 30789418](https://pubmed.ncbi.nlm.nih.gov/30789418/) | Direct assay (pH-stat, purified recombinant protein) | Qualifies | p.C198Y retains ~10 percent specific activity | Hydrolyses tributyrin and trioctanoin readily; diminished only against triolein. The ~10 percent is the triolein value alone | HEK 293T conditioned medium, 2.6 nM enzyme, 5-fold colipase excess, 4 mM taurodeoxycholate, 5 min, n = 3 | High for the substrate dependence; medium for the number, read from a bar chart with no CI |
| [PMID: 30789418](https://pubmed.ncbi.nlm.nih.gov/30789418/) | Mutant phenotype (secretion) | Supports | p.C198Y is secreted normally | 19 of 23 variants including C198Y secreted at over 75 percent of wild type; only A174P, G233E, C254R, V454F below 20 percent | HEK 293T, 48 h, TCA precipitation, Coomassie densitometry | High; heterologous cells, semi-quantitative densitometry |
| [PMID: 30789418](https://pubmed.ncbi.nlm.nih.gov/30789418/) | Genetic association | Competing | p.C198Y is disease-relevant | 0 of 632 cases, 1 of 957 controls. The paper concludes loss of PNLIP activity does not alter pancreatitis risk | French case-control replication cohort | High for counts; one control observation cannot prove benignity |
| [PMID: 30789418](https://pubmed.ncbi.nlm.nih.gov/30789418/) | Author speculation (not a reported analysis) | Competing | Tyr198 perturbs the acyl chain binding site | Discussion only, no model, calculation or figure for position 198 | Discussion section | Low as evidence; this is the origin of the seed hypothesis |
| [PMID: 40840699](https://pubmed.ncbi.nlm.nih.gov/40840699/) | Review / database compilation | Qualifies | ~90 percent secretion, ~10 percent activity | Table 2 tabulates these values citing reference 32 = PMID:30789418; also lists H92N at ~95/~10 and D264Y at ~75/~5 | Summary table of characterised variants | Medium; no new data for C198Y, activity column collapses three substrates |
| PDB 1LPB ([DOI:10.1021/bi00007a024](https://doi.org/10.1021/bi00007a024)) | Structural | Refutes | Position 198 lines the acyl groove near Ser169 | Cys198 is 7.81 Å from the bound C11 alkyl phosphonate, rank 49 of 449, and 10.06 Å from Ser169. Chain-axis extrapolation increases the distance to 19.42 Å | Lipase-procolipase, open lid, 2.46 Å | High; one crystal form, C11 rather than C18 chain |
| This work: ligand-anchored channel map | Structural | Refutes | Position 198 is an acyl-channel residue | 17 residues within 4.5 Å of the ligand, 26 within 6.0 Å; 198 is in neither set. Pro197 is 3.82 Å, so the channel passes the 197 backbone and turns away | 1LPB chain B, both alternate ligand conformers | High |
| PDB 1N8S | Structural | Qualifies | Position 198 is remote from all functional elements | Closed form: 10.46 Å from Ser152, 6.30 Å from lid Ile265; relative SASA falls 21.2 to 11.2 percent | Lipase-colipase, closed lid, 3.04 Å | Medium-high; 3.04 Å limits side-chain placement |
| This work: lid contact test | Computational | Refutes | Position 198 acts through the lid | Transplanted Tyr198 reaches 5.50 Å (rat) and 5.35 Å (mouse) from Ile265 closed, against 6.30 Å for the native Cys SG, and 16.9 Å open. Not a contact | AlphaFold v6 AF-P27657 and AF-Q6P8U6 superposed over precursor 191-205, backbone RMSD 0.24-0.35 Å | Medium-high; rigid transplant, but under 1 Å of gain cannot bridge 5.4 Å |
| This work: 77 mammalian orthologues | Structural / evolutionary | Refutes | Tyr198 is rodent-specific and needs compensation | Position 198 is Cys 58, Tyr 17, Ser 2 (entropy 0.93 bits). Tyr in rat, mouse, hamster, guinea pig, rabbit, goat, sheep, peccary, manatee, platypus. Ser169, Asp193, His280, Cys120, Cys254, Cys278, Thr221, Ser290 all 100 percent invariant | UniProt reviewed and unreviewed, Mammalia, length 440-480, window-anchored | High for counts; unreviewed entries are gene predictions |
| This work: covariation test | Structural / evolutionary | Refutes | Rodents compensate Tyr198 with covarying neighbours | 11 of 13 first-shell residues identical in human, rat, mouse. 8 Å shell diverges at 13.3 vs 21.9 percent background (binomial p = 0.921). Four shell positions BH-significant across 58 orthologues, but human already carries the Tyr-group allele at 41 and 200, and Ser135 to Thr makes the neighbour larger. Bovidae control: 12 of 13 shared | Comparative analysis anchored on 1LPB, 1N8S and AlphaFold models | Medium-high; Fisher tests violate phylogenetic independence, hence the Bovidae control |
| This work: Tyr198 transplant | Computational | Refutes | The human context cannot accommodate Tyr198 | Zero contacts below 3.0 Å in 1LPB open. Worst approach 2.45-2.58 Å to Thr132, invariant in human, rat and mouse | AlphaFold plus 1LPB and 1N8S, local backbone RMSD 0.21-0.50 Å | Medium; rigid transplant, no minimisation or rotamer search |
| This work: catalytic-face orientation | Structural | Qualifies | Where position 198 is, rather than what it is far from | 22.2 degrees off the centroid-to-Ser169 axis, rank 26 of 448, matching the 22.0 degree channel-lining median; 6.8 Å outside Ser169. Side chain points into solvent, 37.4 degrees from the outward normal and 90.2 degrees from the Ser169 direction | 1LPB chain B and 1N8S chain A | Medium-high; the axis is a proxy for the interface normal, not a fitted interfacial plane |
| [PMID: 24046870](https://pubmed.ncbi.nlm.nih.gov/24046870/) | Direct assay (paralogue deletion mutant) | Qualifies | A chain-length-selective loss marks an acyl-chain-binding element | Deleting 7 residues of the beta9 loop of guinea pig PLRP2 reduces activity more as chain length increases, and slows alkyl phosphonate inhibition. The lid and beta loop are defined as acyl chain binding sites by their contact with the alkyl phosphonate inhibitor | GPLRP2 and GPLRP2-deltabeta9 on tri-, mono-, galacto- and phospholipids of short, medium and long chain | High for the paralogue; guinea pig PLRP2 naturally lacks a lid, so it is not a direct model for human PNLIP |
| [PMID: 8656075](https://pubmed.ncbi.nlm.nih.gov/8656075/) | Direct assay (paralogue) | Competing | PNLIP has phospholipase A1 activity (GO:0008970) | rPLRP2 hydrolyses phospholipids, "a substrate poorly hydrolyzed by PL", and shows only a 2- to 5-fold colipase effect against PL's absolute requirement | Baculovirus-expressed rat PLRP2 versus rat PL, pH 7.5 | High for the paralogue contrast; rat rather than human |
| [PMID: 9822688](https://pubmed.ncbi.nlm.nih.gov/9822688/) | Structural and direct assay (paralogue) | Competing | Active-site similarity justifies transferring MF terms | "Although PTL and rPLRP2 have similar active sites, rPLRP2 has a broader substrate specificity", with a monolayer preference for phosphatidylglycerol and ethanolamine over phosphatidylcholine | 1.8 Å crystal structure of rat PLRP2 plus monolayer kinetics | High; rat PLRP2 versus human PTL comparison |
| gnomAD v4 (accessed 2026-11-29) | Database | Qualifies | p.C198Y segregates in human populations | Of 2819 PNLIP variants, none is c.593G>A p.Cys198Tyr. Codon 198 carries only c.593G>C p.Cys198Ser, AC 1 of AN 1,461,850 | GRCh38 | High for absence from the database |
| ClinVar (accessed 2026-11-29) | Database | Qualifies | p.C198Y is a recognised clinical variant | None of 264 PNLIP SNV records corresponds to p.Cys198Tyr. Codon 198 appears only as c.592T>G p.Cys198Gly, uncertain significance. No dbSNP rs number | NCBI E-utilities | High for absence; absence reflects reporting practice |
| UniProt P16233 feature table | Database | Qualifies | Cys198 forms a structural disulfide | It does not. Six disulfides (20-26, 107-118, 254-278, 302-313, 316-321, 449-465) and two free cysteines, Cys120 and Cys198 | Knowledgebase | High; explains why p.C198Y is secreted normally unlike p.C254R |
| QuickGO / GOA P16233 (accessed 2026-11-29) | Database | Qualifies | GO annotation depends on this variant | 31 annotations (14 MF, 11 BP, 6 CC). None cites PMID:30789418 or any position-198 variant | Human gene product annotation set | High |
| [PMID: 34373204](https://pubmed.ncbi.nlm.nih.gov/34373204/) | Mutant phenotype | Competing | Low activity and secretion failure share a mechanism | A174P, G233E, C254R and V454F accumulate as intracellular aggregates and induce XBP1 splicing and BiP. C198Y is in a different class | HEK 293T and AR42J acinar cells | High for the comparators |
| [PMID: 25862608](https://pubmed.ncbi.nlm.nih.gov/25862608/) | Mutant phenotype and localization | Competing | A low-activity variant is the CPLD mechanism | p.T221M is not secreted, accumulates in the insoluble fraction and induces ER stress; wild-type PNLIP is readily secreted and detectable by lipase activity assay in the medium | HEK 293A and dexamethasone-differentiated AR42J cells | High; defines the established CPLD mechanism as misfolding, not reduced specific activity |
| [PMID: 37270400](https://pubmed.ncbi.nlm.nih.gov/37270400/) | Genetic association | Competing | Activity loss is the pathogenic axis | Protease-sensitive variants p.F300L and p.I265R, not misfolding or low-activity variants, segregate with pancreatitis in 5 of 373 probands, including one classical autosomal dominant family | Familial and hereditary pancreatitis cohort, 373 probands | High |
| [PMID: 38485544](https://pubmed.ncbi.nlm.nih.gov/38485544/) | Genetic association and mutant phenotype | Competing | Rare PNLIP missense variants carry CP risk generally | In 1082 Chinese CP patients and 1196 controls, carrier frequency of 12 rare PNLIP variants did not differ between groups; only p.A433T was considered pathologically relevant, and it was protease-sensitive and misfolding-prone | Targeted NGS, Chinese cohort | High; reinforces that most rare PNLIP missense variants are not risk alleles |

---

## GO curation implications

These are **leads requiring curator verification**, not decided calls. The machine-readable version is `provenance/go_decision_table.csv` (18 rows).

The hypothesis touches no existing annotation. No GO annotation on P16233 cites PMID:30789418 or any variant at position 198, so refuting the hypothesis removes nothing. The action it calls for is preventative.

**<i class="fa-solid fa-triangle-exclamation"></i> Do not propagate the mechanism.** The acyl-chain-binding-site rationale is Discussion-level speculation in the source paper and is refuted by direct measurement: 7.81 Å from the acyl ligand, rank 49 of 449, 10.06 Å from Ser169, no lid contact in either conformation, side chain in solvent at 90.2 degrees to the catalytic direction.

**<i class="fa-solid fa-triangle-exclamation"></i> Do not add a loss-of-function variant note** for p.C198Y of the kind UniProt attaches to p.T221M. The variant was found in 1 of 957 controls and 0 of 632 cases, is absent from gnomAD v4 and ClinVar, and the source paper concludes that loss of PNLIP activity does not alter pancreatitis risk.

| GO ID | Term | Aspect | Current evidence on P16233 | Recommended action |
|---|---|---|---|---|
| GO:0004806 | triacylglycerol lipase activity | MF | EXP [PMID: 10769148](https://pubmed.ncbi.nlm.nih.gov/10769148/); TAS [PMID: 1783385](https://pubmed.ncbi.nlm.nih.gov/1783385/); ISS; IEA | <i class="fa-solid fa-circle-check"></i> Retain as core |
| GO:0005576 | extracellular region | CC | IDA [PMID: 25862608](https://pubmed.ncbi.nlm.nih.gov/25862608/); IBA; 3× Reactome TAS; IEA | Retain; consider the extracellular space child |
| GO:0044241 | lipid digestion | BP | TAS Reactome:R-HSA-192456 | Retain as core |
| GO:0019433 | triglyceride catabolic process | BP | IBA GO_REF:0000033 | <i class="fa-solid fa-arrow-right"></i> Promote to core; an EXP upgrade is available |
| GO:0006629 | lipid metabolic process | BP | IMP [PMID: 24262094](https://pubmed.ncbi.nlm.nih.gov/24262094/); IEA | Make more specific (GO:0019433) |
| GO:0047376 | all-trans-retinyl-palmitate hydrolase activity | MF | EXP [PMID: 10769148](https://pubmed.ncbi.nlm.nih.gov/10769148/); IEA | Retain |
| GO:0050253 | retinyl-palmitate esterase activity | MF | IEA Ensembl; TAS Reactome | Retain as parent of GO:0047376 |
| GO:0120516 | diacylglycerol lipase activity | MF | IEA RHEA | Retain |
| GO:0016298 | lipase activity | MF | IDA [PMID: 25862608](https://pubmed.ncbi.nlm.nih.gov/25862608/) | Redundant parent of GO:0004806; prefer the child |
| GO:0001523 / GO:0042572 | retinoid / retinol metabolic process | BP | IEA, TAS Reactome | Retain |
| GO:0008970 | glycerophospholipid phospholipase A1 activity | MF | IBA GO_REF:0000033 | <i class="fa-solid fa-circle-xmark"></i> Remove or mark non-core (PLRP2 property) |
| GO:0004465 | lipoprotein lipase activity | MF | IBA GO_REF:0000033 | <i class="fa-solid fa-circle-xmark"></i> Remove or mark non-core (LPL propagation) |
| GO:0034375 | high-density lipoprotein particle remodeling | BP | IBA GO_REF:0000033 | <i class="fa-solid fa-circle-xmark"></i> Remove or mark non-core |
| GO:0042632 | cholesterol homeostasis | BP | IBA GO_REF:0000033 | <i class="fa-solid fa-circle-xmark"></i> Remove or mark non-core |
| GO:0006633 | fatty acid biosynthetic process | BP | IBA GO_REF:0000033 | <i class="fa-solid fa-circle-xmark"></i> Remove; contradicts the reaction direction |
| GO:0061365 | positive regulation of triglyceride lipase activity | BP | IDA [PMID: 9631512](https://pubmed.ncbi.nlm.nih.gov/9631512/), CACAO | <i class="fa-solid fa-circle-question"></i> Verify and probably remove; inverts the colipase-to-PNLIP direction |

No recommendation here is "protein binding".

---

## Conflicts and alternatives

**Number conflation.** The hypothesis states a single "~10 percent specific activity on triolein". The same assay measured tributyrin and trioctanoin, where activity is near normal. A mechanism must explain a chain-length-selective effect, which a general active-site perturbation does not.

**Numbering confusion.** Mixing precursor and mature numbering produces wrong residues. In my own first pass, a constant +17 offset made PDB 16 come out as Trp when it is Pro, and reading comparator positions in the wrong frame returned Asn109 for His92 and Leu281 for Asp264. The corrected distances change the comparator interpretation: p.D264Y is a lid residue at 14.10 Å from the acyl ligand, not a 5.4 Å channel residue, so the source paper's speculation has a structural basis there and not at 198.

**Ligand alternate conformers.** The MUP ligand in 1LPB has two altloc conformers (A and B, 15 heavy atoms each). Filtering to conformer A alone inflates the measured distance to Asp264 from 14.10 Å to 18.67 Å and to His92 from 5.28 Å to 5.62 Å. All reported values use both conformers. This is recorded because it is the kind of detail that silently changes a conclusion.

**Paralog confusion.** PNLIP, PNLIPRP1, PNLIPRP2, LIPF, LPL and LIPG share the family fold and one PANTHER family. Five GO IBA terms on PNLIP appear to come from this. Phospholipase activity in particular belongs to PLRP2 ([PMID: 8656075](https://pubmed.ncbi.nlm.nih.gov/8656075/), [PMID: 9822688](https://pubmed.ncbi.nlm.nih.gov/9822688/)).

**Organism-specific difference, inverted.** The hypothesis treats rodent Tyr198 as the special case needing compensation. The survey shows tyrosine in 17 of 77 mammals across four orders plus monotremes. A residue independently fixed in that many lineages is a tolerated alternative.

**Alternative mechanism tested and rejected.** The lid route was the one remaining structural explanation for a chain-length-selective effect, and measurement kills it (F5). It is recorded as tested so it is not later mistaken for an untested possibility.

**Assay artefact remains open.** Triolein emulsion assays have higher between-run variance than short-chain substrates, the reported value has no confidence interval and was read from a bar chart, and n = 3. A chain-length-selective result with no structural correlate is consistent with a modest assay effect.

**Database carry-over risk.** The ~90 / ~10 pair in Table 2 of [PMID: 40840699](https://pubmed.ncbi.nlm.nih.gov/40840699/) is the form in which this variant is most likely to enter downstream resources. It is a compilation of PMID:30789418, not independent evidence.

---

## Limitations and knowledge gaps

**<i class="fa-solid fa-triangle-exclamation"></i> Limitations of the computational work.** Distances come from two crystal structures at 2.46 Å and 3.04 Å with a C11 rather than a C18 ligand, and the extrapolation of the chain axis is a linear simplification of a trajectory that is not observed. Side-chain transplants are rigid, without rotamer search or energy minimisation, so they establish the absence of a hard clash and not the absence of a subtle energetic penalty. The orthologue survey includes unreviewed UniProt entries, which are gene predictions, although the 58:17:2 Cys:Tyr:Ser split is far too large to be an annotation artefact. Fisher tests across orthologues violate phylogenetic independence, which is why the within-Bovidae comparison is the controlling test. No deep coevolution analysis (DCA or MSA-transformer) and no molecular dynamics were run. The catalytic-face axis in F6 is a proxy for the interfacial normal, not a fitted interfacial plane, which is visible in the open lid tip falling at 67 degrees. The AlphaFold models used in the final lid test are version 6; version 4, used in the earlier transplant run, is no longer served at its URL, so those two runs are not byte-identical inputs.

**<i class="fa-solid fa-circle-question"></i> Whether rodent PNLIP with native Tyr198 has normal triolein activity.** This is the direct cross-species control for the hypothesis. PubMed searches for rat pancreatic lipase triolein specific activity returned inhibitor screens ([PMID: 10380115](https://pubmed.ncbi.nlm.nih.gov/10380115/), [PMID: 7086649](https://pubmed.ncbi.nlm.nih.gov/7086649/)), a lingual lipase comparison ([PMID: 6496677](https://pubmed.ncbi.nlm.nih.gov/6496677/)) and interspecies colipase work ([PMID: 7225466](https://pubmed.ncbi.nlm.nih.gov/7225466/)), with no side-by-side specific-activity comparison of purified rat and human enzyme under matched conditions. [PMID: 7086649](https://pubmed.ncbi.nlm.nih.gov/7086649/) reports apparent Km on triolein of 6.5 mM for rat and 3.5 mM for human, which is a two-fold difference in Km rather than a tenfold difference in specific activity, but the preparations were only partially purified and the comparison was incidental to an inhibitor study. Resolution: assay recombinant rat and human PNLIP in the same pH-stat run.

**<i class="fa-solid fa-circle-question"></i> Whether the triolein result for p.C198Y replicates.** Resolution: an independent assay with a reported confidence interval and n greater than 3, with a C18:1 and a C8 substrate in the same session.

**<i class="fa-solid fa-circle-question"></i> Whether the reverse substitution in a rodent enzyme changes activity.** p.Tyr198Cys in rat PNLIP has not been reported. If tyrosine were costly only in the human context, the rodent reverse mutation should be neutral.

**<i class="fa-solid fa-circle-question"></i> Whether residue 198 affects interfacial adsorption rather than catalysis.** This is the only structural class of explanation left, and it rests on position rather than on any measurement of the effect. The side chain is solvent-facing (21.2 percent relative accessibility open), sits on the active-site face at 22.2 degrees off the catalytic axis, and points outward. Replacing cysteine with tyrosine adds roughly 60 Å² of exposed aromatic surface on the adsorbing face. Resolution: compare wild type and p.C198Y for interfacial binding to a monomolecular film at controlled surface pressure, or assay the same triacylglycerol as an emulsion and as a film at matched interfacial area. The orthologue data argue against a large cost.

**<i class="fa-solid fa-circle-question"></i> Whether [PMID: 9631512](https://pubmed.ncbi.nlm.nih.gov/9631512/) supports GO:0061365 as annotated.** Not re-read in this run.

---

## Discriminating tests

Ordered by how decisively each separates the hypothesis from its alternatives.

1. <i class="fa-solid fa-flask"></i> **Cross-species control.** Purified rat PNLIP (native Tyr198) against human wild type on triolein in one pH-stat session with matched colipase. If rat specific activity is comparable, tyrosine at 198 is not intrinsically costly and the hypothesis loses its last support. If rat is tenfold lower, the compensation idea would need a structural locus other than the contact shell, which is already ruled out.
2. <i class="fa-solid fa-flask"></i> **Reciprocal swap.** Human p.C198Y and rat p.Y198C assayed side by side on C4, C8 and C18:1. A context-dependent effect predicts asymmetry; a context-independent effect predicts symmetry. This single experiment settles the hypothesis.
3. <i class="fa-solid fa-vial"></i> **Emulsion versus monolayer.** Replicate the human p.C198Y triolein assay with a reported confidence interval, and repeat with a monomolecular film at controlled surface pressure. This separates a catalytic defect from an interfacial or emulsion effect.
4. <i class="fa-solid fa-dna"></i> **Combinatorial rescue.** Build the human mutant carrying the rodent alleles at the BH-significant shell positions (Ser135Thr together with Cys198Tyr). If covariation operated in any form, the combination should rescue. The prediction from this work is that it will not, since human already carries the Tyr-group allele at 41 and 200.
5. <i class="fa-solid fa-microscope"></i> **Structure with a long-chain inhibitor.** Co-crystallise or model p.C198Y with a C18-length alkyl phosphonate. The prediction is an unchanged channel, since 48 residues lie closer to the acyl chain than position 198.
6. <i class="fa-solid fa-vial"></i> **Paralogue specificity control for GO.** Test whether human PNLIP has measurable phospholipase A1 activity under the conditions used for PLRP2 in [PMID: 9822688](https://pubmed.ncbi.nlm.nih.gov/9822688/). Absence supports removing GO:0008970.

---

## Curation leads

All of the following are **leads requiring curator verification**.

### Candidate references with snippets to verify

| Reference | Snippet to verify | Suggested use |
|---|---|---|
| [PMID: 30789418](https://pubmed.ncbi.nlm.nih.gov/30789418/) | "Variants p.C198Y (no rs#) and p.D264Y (rs755039876) readily hydrolyzed tributyrin and trioctanoin but showed diminished activity against triolein." | Cite for the substrate-selective phenotype, not for a general activity loss |
| [PMID: 30789418](https://pubmed.ncbi.nlm.nih.gov/30789418/) | "Considering the three variants with low activity, all three were found once in French controls, indicating that loss of PNLIP activity does not alter pancreatitis risk." | Cite against any disease association for p.C198Y |
| [PMID: 30789418](https://pubmed.ncbi.nlm.nih.gov/30789418/) | Discussion statement that these variants "likely alter the structure of predicted acyl chain binding sites" | Confirm it appears in the Discussion with no supporting analysis; do not propagate as mechanism |
| [PMID: 40840699](https://pubmed.ncbi.nlm.nih.gov/40840699/) | Table 2 row for c.593G>A p.C198Y at ~90 percent secretion and ~10 percent activity, citing reference 32 | Label as review-level compilation, not independent evidence |
| [PMID: 24046870](https://pubmed.ncbi.nlm.nih.gov/24046870/) | "Two of them, the lid and beta loop, expose a large hydrophobic surface and are considered as acyl chain binding sites based on their interaction with an alkyl phosphonate inhibitor." | Cite as the operational definition of an acyl chain binding site |
| [PMID: 24046870](https://pubmed.ncbi.nlm.nih.gov/24046870/) | "Whatever the substrate tested, GPLRP2-deltabeta9 activity is drastically reduced compared to that of wild-type GPLRP2 and this effect is more pronounced as the length of substrate acyl chain increases." | Cite as the paralogue precedent for a chain-length-selective defect arising from a genuine acyl-binding loop |
| [PMID: 8656075](https://pubmed.ncbi.nlm.nih.gov/8656075/) | "Finally, rPLRP2 could hydrolyze phospholipids, a substrate poorly hydrolyzed by PL." | Cite in support of removing GO:0008970 from PNLIP |
| [PMID: 9822688](https://pubmed.ncbi.nlm.nih.gov/9822688/) | "Although PTL and rPLRP2 have similar active sites, rPLRP2 has a broader substrate specificity that we confirmed using a monolayer technique." | Cite against transferring MF terms across this family on active-site similarity |
| [PMID: 25862608](https://pubmed.ncbi.nlm.nih.gov/25862608/) | "In contrast, mutant p.T221M was not secreted into the medium, but it was present in cell lysates where it accumulated in the insoluble fraction." | Cite as the established CPLD mechanism, which p.C198Y does not share |
| [PMID: 37270400](https://pubmed.ncbi.nlm.nih.gov/37270400/) | "we identified protease-sensitive PNLIP variants in 5 of 373 probands (1.3%) with a positive family history of pancreatitis" | Cite as the established disease axis, outside which p.C198Y sits |
| [PMID: 38485544](https://pubmed.ncbi.nlm.nih.gov/38485544/) | "The variant carrier frequency did not differ between the groups." | Cite against a general risk interpretation of rare PNLIP missense variants |
| [PMID: 9631512](https://pubmed.ncbi.nlm.nih.gov/9631512/) | Not retrieved in this run | Re-read to decide the fate of GO:0061365 |

### Candidate action changes

Retain as core: GO:0004806, GO:0005576, GO:0044241, GO:0047376. Promote from IBA to core: GO:0019433. Make more specific: GO:0006629 to GO:0019433. Scrutinise for removal or non-core status: GO:0004465, GO:0008970, GO:0034375, GO:0042632, GO:0006633, GO:0061365. Add nothing on the basis of p.C198Y.

### Questions for the curator

- Should the review record a variant whose only published observation is a single control chromosome, absent from gnomAD v4 and ClinVar?
- If the triolein result is recorded, should it be stated as substrate-selective rather than as a single activity figure?
- Does the AI review template distinguish an author's Discussion speculation from a reported result? If not, the ~10 percent figure and the acyl-site rationale will travel together into the review.

### Suggested experiments

The reciprocal rat and human swap at position 198 across three chain lengths (test 2 above) settles the hypothesis in one experiment. The emulsion-versus-monolayer comparison (test 3) is the only way to test the one mechanism class that structure leaves open.

---

## Provenance

Every analysis in this report was executed. Code and outputs are saved under `provenance/`. No figure in this report implies an analysis that was not run.

| File | Contents |
|---|---|
| `analysis_01_structure_evolution.py` | Executable script for the structural and evolutionary analyses: the fitted piecewise numbering map, Shrake-Rupley SASA with Tien 2013 maxima, Kabsch superposition, side-chain transplantation and the window-anchored orthologue position mapper |
| `results_01_structural_distances.csv` | Distances in 1LPB and 1N8S, SASA values, acyl-axis extrapolation. Two rows corrected during the run, with the superseded values retained and labelled |
| `results_02_conservation_and_covariation.csv` | Per-position conservation across 77 orthologues, the full covariation table with BH-adjusted p-values, the shell divergence test and the Bovidae control |
| `results_03_tyr_transplant_clash_test.csv` | Side-chain transplant clash counts for six donor-target pairs |
| `results_04_go_annotations_P16233.csv` | Current GO annotation set from QuickGO, 31 rows |
| `results_05_acyl_channel_lining_1LPB.csv` | Minimum distance from each of 449 residues to the bound alkyl phosphonate, with ranks |
| `results_06_lid_proximity_181.csv` | Residues within 8 Å of position 198 in both conformations, lid members counted |
| `results_07_corrected_variant_distances.csv` | Corrected distances from nine variant positions to the acyl channel, with lid membership |
| `results_08_lid_contact_test.csv` | Transplanted Tyr198 to lid distances in open and closed frames |
| `results_09_catalytic_face_orientation.csv` | Angle and depth of all 448 residues relative to the centroid-to-Ser169 catalytic face axis |
| `results_10_sidechain_vector_181.csv` | Direction of the position-198 side chain relative to the outward normal and the catalytic serine, both conformations |
| `evidence_matrix.csv` | Machine-readable evidence matrix |
| `go_decision_table.csv` | 18-row GO decision table with per-term rationale |
| `plot_1.png` to `plot_5.png` | The five figures embedded above |

Data sources accessed programmatically: RCSB `files.rcsb.org` and `data.rcsb.org`, UniProt REST, AlphaFold DB, NCBI E-utilities (pubmed, clinvar, pmc), Europe PMC, gnomAD v4 GraphQL, EBI QuickGO. Europe PMC `fullTextXML` returned HTTP 500 for PMC6624845 and PMC11164637; the full text of PMID:30789418 was retrieved instead through NCBI efetch `db=pmc&id=6624845&retmode=xml`. [PMID: 9631512](https://pubmed.ncbi.nlm.nih.gov/9631512/) and [PMID: 10769148](https://pubmed.ncbi.nlm.nih.gov/10769148/) were identified through QuickGO but not retrieved as full text in this run, so claims about them are limited to their role in the annotation record.


## Artifacts

- [OpenScientist final report](openscientist_artifacts/final_report.html)
- [OpenScientist final report](openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](openscientist_artifacts/provenance.json)
- [OpenScientist evidence matrix](openscientist_artifacts/provenance_evidence_matrix.csv)
- [OpenScientist go decision table](openscientist_artifacts/provenance_go_decision_table.csv)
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
- [OpenScientist results 01 structural distances](openscientist_artifacts/provenance_results_01_structural_distances.csv)
- [OpenScientist results 02 conservation and covariation](openscientist_artifacts/provenance_results_02_conservation_and_covariation.csv)
- [OpenScientist results 03 tyr transplant clash test](openscientist_artifacts/provenance_results_03_tyr_transplant_clash_test.csv)
- [OpenScientist results 04 go annotations P16233](openscientist_artifacts/provenance_results_04_go_annotations_P16233.csv)
- [OpenScientist results 05 acyl channel lining 1LPB](openscientist_artifacts/provenance_results_05_acyl_channel_lining_1LPB.csv)
- [OpenScientist results 06 lid proximity 181](openscientist_artifacts/provenance_results_06_lid_proximity_181.csv)
- [OpenScientist results 07 corrected variant distances](openscientist_artifacts/provenance_results_07_corrected_variant_distances.csv)
- [OpenScientist results 08 lid contact test](openscientist_artifacts/provenance_results_08_lid_contact_test.csv)
- [OpenScientist results 09 catalytic face orientation](openscientist_artifacts/provenance_results_09_catalytic_face_orientation.csv)
- [OpenScientist results 10 sidechain vector 181](openscientist_artifacts/provenance_results_10_sidechain_vector_181.csv)

## Reference Validation

Checked with `linkml-reference-validator` 0.3.1rc1.

| Outcome | Count |
| --- | --- |
| References checked | 20 |
| Resolved | 19 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| References weighed for topical relevance | 19 |
| On topic | 1 |
| Off topic | 1 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:9631512` (9 mentions) - Identifier did not resolve to a record

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:10380115` (3 mentions) - Screening of lipase inhibitors from marine algae.
  - shared terms: triolein

Weighed against this report's own most characteristic terms: `chain`, `residue`, `variant`, `class`, `pnlip`, `activity`, `position`, `human`, `lid`, `fa-solid`, `percent`, `acyl`, `hypothesis`, `c198y`, `catalytic`, `triolein`, `open`, `site`, `control`, `test`.