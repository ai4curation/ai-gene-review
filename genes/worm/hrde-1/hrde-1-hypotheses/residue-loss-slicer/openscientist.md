---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-10T09:07:05.509419'
end_time: '2026-12-10T09:12:43.016957'
duration_seconds: 337.51
template_file: templates/gene_hypothesis_deep_research.md
template_variables:
  organism: worm
  gene: hrde-1
  gene_symbol: hrde-1
  uniprot_accession: Q09249
  taxon_id: NCBITaxon:6239
  taxon_label: Caenorhabditis elegans
  focus_type: function_assignment
  hypothesis_slug: residue-loss-slicer
  hypothesis_text: 'C. elegans HRDE-1 (a WAGO-clade Argonaute) has RNA endonuclease
    (slicer) activity (GO:0004521). Single decisive analysis: align the HRDE-1 PIWI
    domain with slicer-competent human AGO2 and report only whether the four catalytic
    tetrad residues (AGO2 D597, E637, D669, H807) are conserved in HRDE-1. Do not
    survey the whole family.'
  term_context: '- Term: RNA endonuclease activity (GO:0004521)'
  reference_context: No specific reference context supplied.
  source_file: genes/worm/hrde-1/hrde-1-ai-review.yaml
  source_selector: free-text
  source_context_yaml: "hypothesis: 'C. elegans HRDE-1 (a WAGO-clade Argonaute) has\
    \ RNA endonuclease (slicer) activity (GO:0004521).\n  Single decisive analysis:\
    \ align the HRDE-1 PIWI domain with slicer-competent human AGO2 and report only\n\
    \  whether the four catalytic tetrad residues (AGO2 D597, E637, D669, H807) are\
    \ conserved in HRDE-1. Do\n  not survey the whole family.'\nfocus_type: function_assignment\n\
    term_id: GO:0004521\nterm_label: RNA endonuclease activity\ncontext: []\nreference_id:\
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
    max_iterations: 2
    use_hypotheses: false
    investigation_mode: autonomous
    poll_interval: 30
    timeout: 7200
provider_instance_url: https://www.openscientist.io
provider_job_id: 1ee4a323-91d1-4a74-8be2-edfd150a68e1
provider_job_url: https://www.openscientist.io/job/1ee4a323-91d1-4a74-8be2-edfd150a68e1
run_metadata:
  job_id: 1ee4a323-91d1-4a74-8be2-edfd150a68e1
citation_count: 13
reference_validation:
  total_references: 13
  verified: 13
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 3
  quotes_valid: 3
  relevance_assessed: 13
  on_topic: 5
  validator_version: 0.9.1
artifact_count: 18
artifact_sources:
  openscientist_artifacts_zip: 18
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
- filename: provenance_hrde1_current_GO_annotations.csv
  path: openscientist_artifacts/provenance_hrde1_current_GO_annotations.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist hrde1 current GO annotations
- filename: provenance_hrde1_tetrad_geometry.csv
  path: openscientist_artifacts/provenance_hrde1_tetrad_geometry.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist hrde1 tetrad geometry
- filename: provenance_hrde1_tetrad_mapping.csv
  path: openscientist_artifacts/provenance_hrde1_tetrad_mapping.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist hrde1 tetrad mapping
- filename: provenance_hrde1_tetrad_vs_IBA_sources.csv
  path: openscientist_artifacts/provenance_hrde1_tetrad_vs_IBA_sources.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist hrde1 tetrad vs IBA sources
- filename: provenance_iba_source_tetrad_batch1.csv
  path: openscientist_artifacts/provenance_iba_source_tetrad_batch1.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist iba source tetrad batch1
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

- **Organism code:** worm
- **Taxon:** Caenorhabditis elegans (NCBITaxon:6239)
- **Gene directory:** hrde-1
- **Gene symbol:** hrde-1
- **UniProt accession:** Q09249

## Focus

- **Focus type:** function_assignment
- **Hypothesis slug:** residue-loss-slicer
- **Source file:** genes/worm/hrde-1/hrde-1-ai-review.yaml
- **Source selector:** free-text

## Seed Hypothesis

C. elegans HRDE-1 (a WAGO-clade Argonaute) has RNA endonuclease (slicer) activity (GO:0004521). Single decisive analysis: align the HRDE-1 PIWI domain with slicer-competent human AGO2 and report only whether the four catalytic tetrad residues (AGO2 D597, E637, D669, H807) are conserved in HRDE-1. Do not survey the whole family.

## Term and Decision Context

- Term: RNA endonuclease activity (GO:0004521)

## Reference Context

No specific reference context supplied.

## Source Context YAML

```yaml
hypothesis: 'C. elegans HRDE-1 (a WAGO-clade Argonaute) has RNA endonuclease (slicer) activity (GO:0004521).
  Single decisive analysis: align the HRDE-1 PIWI domain with slicer-competent human AGO2 and report only
  whether the four catalytic tetrad residues (AGO2 D597, E637, D669, H807) are conserved in HRDE-1. Do
  not survey the whole family.'
focus_type: function_assignment
term_id: GO:0004521
term_label: RNA endonuclease activity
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

# HRDE-1 (Q09249) and RNA endonuclease activity (GO:0004521)

Hypothesis slug: `residue-loss-slicer`. Focus type: function_assignment.
Gene: *C. elegans* hrde-1 / wago-9, UniProt Q09249, NCBITaxon:6239. Term under evaluation: GO:0004521, RNA endonuclease activity.

## Summary

<i class="fa-solid fa-circle-xmark"></i> **Verdict: refuted.** HRDE-1 conserves **0 of the 4** residues of the Argonaute DEDH catalytic tetrad. The seed hypothesis asked for exactly one decisive test, the test was run, and it returns a clean negative. Mapping the human AGO2 tetrad onto HRDE-1 through a BLOSUM62 affine-gap global alignment of the PIWI regions gives D597 to E749, E637 to Y797, D669 to V829, and H807 to E966. None of the four positions holds a residue capable of coordinating a catalytic metal.

The alignment register is not in doubt. In the AlphaFold model AF-Q09249-F1 those same four residues reproduce the three-dimensional arrangement of the AGO2 tetrad in PDB 4W5O to within 0.73 Å mean deviation over six pairwise CB-CB distances (Pearson r = 0.985), at mean pLDDT 91.5 across the four positions. HRDE-1 has the active-site cleft and none of the catalytic chemistry. Method controls run identically recover 4 of 4 tetrad residues in *C. elegans* ALG-1 (77.2 % identity to the AGO2 PIWI region) and 4 of 4 in CSR-1 at 27.1 % identity, which is the same identity band as HRDE-1 at 26.6 %. Both of those worm Argonautes have published cleavage activity. WAGO-1 and WAGO-4 score 0 of 4 alongside HRDE-1.

The investigation then went one step past the seed question and found why the annotation exists at all. QuickGO shows GO:0004521 already attached to Q09249 with the `enables` qualifier, evidence code **IBA** (ECO:0000318), reference GO_REF:0000033, assigned by GO_Central, with 19 `withFrom` sources. Running the same tetrad pipeline over the retrievable sources gives 4/4 for human AGO2 and AGO3, *Arabidopsis* AGO1 and AGO4, *S. pombe* Ago1, *Drosophila* AGO2 and *C. elegans* ALG-1, 3/4 for PRG-1, and 2/4 for the prokaryotic *Aquifex aeolicus* Argonaute, which uses a DEDD-type site. No WAGO-clade protein appears among the sources. The annotation is phylogenetic propagation from a tetrad-complete ancestral node into a branch that lost the active site, and the propagation step never tested residue conservation. Q09249 carries no experimental evidence code for any catalytic function. The curation lead is to remove GO:0004521 or retain it with a NOT qualifier, and to add siRNA binding (GO:0035197) and regulatory ncRNA-mediated heterochromatin formation (GO:0031048) as the supported replacements.

## Executive judgment

Three caveats, in order of weight.

1. The test is sequence and model based. No published in vitro cleavage assay on HRDE-1 was retrieved, in either direction, so this is strong structural inference and not a direct negative assay.
2. The direction of inference matters. An intact tetrad is necessary but not sufficient for slicing: human AGO3 has a complete tetrad and still needs an N-domain swap to cleave ([PMID: 23746446](https://pubmed.ncbi.nlm.nih.gov/23746446/)), and human AGO1 needs cS7 loop changes P670S and P675Q beyond the R805H tetrad restoration ([PMID: 23809764](https://pubmed.ncbi.nlm.nih.gov/23809764/)). Tetrad presence would have been weak positive evidence. Tetrad absence is close to decisive, because every characterised slicer requires those four side chains to coordinate the two catalytic metals, and there is no reported Argonaute that cleaves with all four substituted by non-coordinating residues.
3. The one position with any ambiguity is the glutamate finger. E637 maps to Y797, and there is a glutamate at HRDE-1 position 796, one column away in a poorly aligned loop. Even granting that single residue, the remaining three positions are unambiguous, and a glutamate finger alone cannot assemble an active site.

## Key findings

### F001 <i class="fa-solid fa-circle-xmark"></i> HRDE-1 lacks all four residues of the Argonaute DEDH catalytic tetrad

The decisive analysis is a Gotoh affine-gap global alignment (BLOSUM62, gap open 11, gap extend 1) of the HRDE-1 PIWI region (Q09249, residues 620-1032; UniProt Piwi domain 650-977) against the human AGO2 PIWI region (Q9UKV8, residues 491-859; UniProt Piwi domain 517-818). The alignment scored 188 with 26.6 % identity over aligned columns. No external aligner (Clustal, MAFFT, Biopython) was available in the execution environment, so the Gotoh algorithm was implemented directly in numpy for this run. That is a methodological limitation, stated plainly, and it is the reason the positive and negative controls below were run rather than assumed.

Mapping the four AGO2 catalytic positions through the alignment gives 0 of 4 conserved:

| AGO2 residue | HRDE-1 residue | AGO2 context | HRDE-1 context | Conserved |
|---|---|---|---|---|
| D597 | E749 | `PVIFLGADVTHPPAG` | `-VQFIGFEISHGASR` | <i class="fa-solid fa-circle-xmark"></i> no |
| E637 | Y797 | `RVQQHRQEIIQDLAA` | `YLQTQKEYKLQKLDE` | <i class="fa-solid fa-circle-xmark"></i> no |
| D669 | V829 | `TRIIFYRDGVSEGQF` | `TRIVIYRVGAGEGNF` | <i class="fa-solid fa-circle-xmark"></i> no |
| H807 | E966 | `PAPAYYAHLVAFRAR` | `PDVLYAAENLAKRGR` | <i class="fa-solid fa-circle-xmark"></i> no |

The D669 column is the most interpretable position and deserves separate comment. Its flanks are near-identical between the two proteins (AGO2 `RIIFYRDGVSEGQ` against HRDE-1 `RIVIYRVGAGEGN`), which anchors the register independently of any gap-placement decision elsewhere in the alignment. The D669V assignment therefore holds regardless of alignment method or parameter choice. The E637 column is the weakest, as expected from the biology: the glutamate finger sits in a flexible plugged-in loop that aligns poorly across distant homologs.

A robustness scan of ±6 residues around each mapped HRDE-1 position looked for the expected AGO2 residue. It found no aspartate near the D597 or D669 columns and no histidine near the H807 column. The only hit anywhere in the scan is the glutamate one position from the E637 column. The conclusion does not depend on exact alignment register.

Method controls, run with identical code and parameters:

| Protein | UniProt | Identity to AGO2 PIWI | Tetrad conserved | Published slicer status |
|---|---|---|---|---|
| ALG-1 | G5EES3 | 77.2 % | 4/4 | slicing, [PMID: 38477356](https://pubmed.ncbi.nlm.nih.gov/38477356/) |
| CSR-1 | H2KZD5 | 27.1 % | 4/4 | catalytically active, [PMID: 33664268](https://pubmed.ncbi.nlm.nih.gov/33664268/) |
| PRG-1 | P90786 | — | 3/4 (glutamate finger absent) | PIWI clade |
| WAGO-1 | Q21770 | — | 0/4 | no published cleavage |
| WAGO-4 | O62275 | — | 0/4 | no published cleavage |
| **HRDE-1** | **Q09249** | **26.6 %** | **0/4** | **no published cleavage** |

CSR-1 is the control that carries the most weight. At 27.1 % identity to AGO2, essentially the same as HRDE-1's 26.6 %, the pipeline still recovers all four catalytic residues. Low identity does not by itself destroy the tetrad signal in this analysis, so HRDE-1's 0/4 is a property of HRDE-1 and not of the method. The identical 0/4 result for WAGO-1 and WAGO-4 places HRDE-1 inside a tetrad-degenerate WAGO group.

{{figure:plot_1.png|caption=Catalytic tetrad mapping across C. elegans Argonautes. Each protein's PIWI region was aligned to human AGO2 (Q9UKV8) with a Gotoh affine-gap BLOSUM62 alignment, and the four AGO2 catalytic positions D597, E637, D669 and H807 were read out through the alignment. ALG-1 and CSR-1 score 4/4, PRG-1 scores 3/4, and HRDE-1, WAGO-1 and WAGO-4 score 0/4.}}

{{figure:plot_2.png|caption=Register robustness check. For each mapped HRDE-1 position, a window of plus or minus 6 residues was scanned for the expected AGO2 tetrad residue. No aspartate occurs near the D597 or D669 columns and no histidine near the H807 column. The only hit is a glutamate one position from the E637 column, inside a poorly aligned loop.}}

### F002 <i class="fa-solid fa-lightbulb"></i> Tetrad-degenerate Argonautes work as RNA-binding platforms, which matches HRDE-1's published mechanism

Tetrad loss in an Argonaute is a recognised evolutionary state with a documented functional consequence. *Drosophila* Piwi carries a non-canonical DVDK tetrad and "lacks the RNA-guided RNA cleaving slicer activity"; restoring the canonical DEDH tetrad confers slicer activity in vitro ([PMID: 32051406](https://pubmed.ncbi.nlm.nih.gov/32051406/)). The authors of that structure argue the loss was adaptive: "We thus propose that Piwi lost the slicer activity during evolution to serve as an RNA-guided RNA-binding platform, thereby ensuring faithful co-transcriptional silencing of transposons." Human AGO1 shows the same direction of travel, inactivated by a tetrad substitution together with a proline-induced kink in the cS7 loop ([PMID: 23809764](https://pubmed.ncbi.nlm.nih.gov/23809764/)).

HRDE-1's documented molecular output fits that platform model and requires no catalysis. It associates with 22G siRNAs in germ cell nuclei and directs histone modification through the nuclear RNAi pathway: "In the nuclei of these germ cells, HRDE-1 engages the nuclear RNAi defective pathway to direct the trimethylation of histone H3 at Lys 9 (H3K9me3) at RNAi-targeted genomic loci and promote RNAi inheritance" ([PMID: 22810588](https://pubmed.ncbi.nlm.nih.gov/22810588/)). It acts on nascent transcripts and dampens transcription without abolishing it: "The first loop, dependent on the nuclear Argonaute HRDE-1, targets nascent transcripts and reduces but does not eliminate productive transcription at the locus" ([PMID: 35739318](https://pubmed.ncbi.nlm.nih.gov/35739318/)). It reaches those nascent transcripts through a protein partner: "Aquarius physically interacts with the germline Argonaute HRDE-1" ([PMID: 28787591](https://pubmed.ncbi.nlm.nih.gov/28787591/)). Every step of that chain is guide-directed binding plus effector recruitment. None of it is phosphodiester hydrolysis performed by HRDE-1.

The partial transcription reduction in [PMID: 35739318](https://pubmed.ncbi.nlm.nih.gov/35739318/) is a mechanistic detail worth weighing. A catalytic endonuclease acting on nascent transcripts would be expected to destroy targets. What is observed is dampening of productive transcription through chromatin marks.

No published assay of HRDE-1 target-RNA cleavage was retrieved in this investigation.

### F003 <i class="fa-solid fa-circle-check"></i> AlphaFold confirms the alignment register: the pocket is intact, the chemistry is gone

The obvious objection to a 26.6 %-identity alignment is register error. That objection was tested directly. AlphaFold DB model AF-Q09249-F1 (version 6, 1032 residues, retrieved through the AlphaFold API rather than a guessed URL) was compared with human AGO2 crystal structure PDB 4W5O chain A. The six pairwise CB-CB distances among the four alignment-mapped HRDE-1 residues reproduce the corresponding distances among the AGO2 DEDH tetrad:

| Pair | HRDE-1 (Å) | AGO2 (Å) | Δ (Å) |
|---|---|---|---|
| 1 | 4.99 | 4.40 | 0.59 |
| 2 | 4.51 | 5.30 | 0.79 |
| 3 | 7.20 | 7.03 | 0.17 |
| 4 | 10.64 | 10.61 | 0.03 |
| 5 | 11.83 | 10.07 | 1.76 |
| 6 | 15.63 | 14.61 | 1.02 |

Pearson r = 0.985 over the six pairs, mean absolute deviation 0.73 Å, maximum 1.76 Å. Mean pLDDT of the four HRDE-1 residues is 91.5 (range 86.8-94.1), so the local model is high confidence and the comparison is not being made on disordered coordinates.

The interpretation is specific. HRDE-1 retains the three-dimensional architecture of the PIWI active-site cleft while all four catalytic side chains have been replaced by residues that cannot coordinate the two divalent metals an RNase H-type hydrolysis requires. Glutamate at the D597 position is the only chemically similar substitution, and it sits alongside tyrosine, valine and glutamate at the other three positions. The site is vestigial: a preserved pocket with no chemistry in it.

{{figure:plot_3.png|caption=Active-site pocket geometry, AlphaFold AF-Q09249-F1 against AGO2 crystal structure 4W5O chain A. Six pairwise CB-CB distances among the four alignment-mapped HRDE-1 residues (E749, Y797, V829, E966) track the corresponding AGO2 DEDH distances with Pearson r = 0.985 and mean absolute deviation 0.73 angstrom, confirming the alignment hit the real catalytic pocket.}}

### F004 <i class="fa-solid fa-database"></i> GO:0004521 on HRDE-1 is an IBA propagated from 19 tetrad-complete sources

QuickGO returns 17 annotations for Q09249. The only catalytic molecular function term among them is GO:0004521 (RNA endonuclease activity, `enables`), evidence code **IBA** (ECO:0000318), reference GO_REF:0000033, assigned by GO_Central. Its `withFrom` field lists 19 sources: AT1G48410, AT2G27040, FBgn0000146, FBgn0004872, FBgn0087035, FBgn0250816, FBgn0262739, MGI:1928897, MGI:1930036, MGI:2446632, PANTHER PTN008584027, PomBase SPCC736.11, UniProtKB O67434, Q9H9G7, Q9UKV8, and WormBase WBGene00000105, WBGene00000106, WBGene00004323, WBGene00017641.

Running the tetrad-mapping pipeline on the retrievable sources:

| IBA source | Accession | Tetrad |
|---|---|---|
| Human AGO2 | Q9UKV8 | 4/4 |
| Human AGO3 | Q9H9G7 | 4/4 |
| *Arabidopsis* AGO1 | O04379 | 4/4 |
| *Arabidopsis* AGO4 | Q9ZVD5 | 4/4 |
| *S. pombe* Ago1 | O74957 | 4/4 |
| *Drosophila* AGO2 | Q9VUQ5 | 4/4 |
| *C. elegans* ALG-1 | G5EES3 | 4/4 |
| *C. elegans* PRG-1 | P90786 | 3/4 |
| *Aquifex aeolicus* Ago | O67434 | 2/4 (DEDD-type site) |
| **HRDE-1 (recipient)** | **Q09249** | **0/4** |

Every retrievable eukaryotic source is tetrad-complete. The recipient has nothing. No WAGO-clade protein appears among the sources, so the clade's shared loss was never represented at the node that donated the annotation.

The experimental evidence on Q09249 points elsewhere entirely: IMP for GO:0007281 and GO:0035194 ([PMID: 22810588](https://pubmed.ncbi.nlm.nih.gov/22810588/)), IDA for GO:0031332 (same paper), and IDA/EXP for GO:0005634 ([PMID: 22738725](https://pubmed.ncbi.nlm.nih.gov/22738725/), [PMID: 22810588](https://pubmed.ncbi.nlm.nih.gov/22810588/)). Nothing experimental supports catalysis.

This is the standard paralog over-annotation failure mode. The IBA inference assumed functional continuity across a PANTHER family node without testing whether the catalytic residues survived in the receiving branch. In HRDE-1 none of the four survived.

{{figure:plot_4.png|caption=Tetrad status of the retrievable IBA source proteins behind GO:0004521 on Q09249, compared with HRDE-1 and the WAGO-clade comparators. Every retrievable eukaryotic source scores 4/4 (Aquifex 2/4 with a DEDD-type site, PRG-1 3/4), while the annotation recipient HRDE-1 scores 0/4 alongside WAGO-1 and WAGO-4.}}

## Evidence matrix

Machine-readable version: `provenance/evidence_matrix.csv`.

| Citation | Evidence type | Stance | Claim tested | Key finding | Context | Confidence and limitations |
|---|---|---|---|---|---|---|
| This analysis (Q09249 vs Q9UKV8, Gotoh/BLOSUM62) | Computational, structural/evolutionary | <i class="fa-solid fa-circle-xmark"></i> Refutes | HRDE-1 conserves the AGO2 DEDH tetrad | 0/4: D597→E749, E637→Y797, D669→V829, H807→E966; 26.6 % identity over the PIWI region; alignment score 188 | In silico, full-length UniProt sequences | High for the D597, D669 and H807 columns. The E637 column sits in a flexible loop and carries lower confidence. Hand-written aligner, validated by controls |
| This analysis (±6 residue window scan) | Computational | Refutes | The 0/4 call is an alignment-register artifact | No D near the D597 or D669 columns, no H near the H807 column; one E at offset 1 from the E637 column | Same alignment | High. Removes the main alternative explanation for the negative result |
| This analysis (AF-Q09249-F1 v6 vs PDB 4W5O chain A) | Computational, structural | Refutes | The four mapped residues occupy the PIWI active-site pocket | Six CB-CB pair distances match the AGO2 tetrad: r = 0.985, mean \|Δ\| 0.73 Å, max 1.76 Å; mean pLDDT 91.5 | AlphaFold model vs human AGO2 crystal structure | High for register. AlphaFold is a prediction and no experimental HRDE-1 structure exists |
| This analysis (QuickGO API, retrieved 2026-12-10) | Review/database | Qualifies | What supports the existing GO:0004521 on HRDE-1 | IBA only, GO_REF:0000033, GO_Central, 19 `withFrom` sources; Q09249 has no experimental catalytic annotation | GO annotation database | High. Database state can change, so the curator should re-pull |
| This analysis (tetrad pipeline on IBA sources) | Computational | Refutes | The IBA donors share HRDE-1's residue state | 7 eukaryotic sources 4/4, PRG-1 3/4, *Aquifex* 2/4, recipient HRDE-1 0/4; no WAGO among the sources | Cross-species Argonautes | High for retrievable sources. Four WormBase gene IDs could not be resolved (see limitations) |
| [PMID: 23746446](https://pubmed.ncbi.nlm.nih.gov/23746446/) | Direct assay, structural | Refutes (supplies the test's logic) | Is the DEDH tetrad required for slicing | "A conserved catalytic tetrad within the PIWI domain of hAgo2 is required for its slicing activity"; hAGO3 has an intact tetrad and still needs an N-domain swap | Human AGO1/AGO2/AGO3, crystal structures and cleavage assays | High. Necessary but not sufficient, which is exactly what makes the negative call strong and a positive call weak |
| [PMID: 23809764](https://pubmed.ncbi.nlm.nih.gov/23809764/) | Direct assay, structural | Qualifies | Does tetrad status alone predict slicer activity | R805H alone gives only low-level hAGO1 cleavage; adding P670S and P675Q substantially increases activity | Human AGO1 crystal structure and cleavage assay | High. Confirms the one-directional nature of the test |
| [PMID: 32051406](https://pubmed.ncbi.nlm.nih.gov/32051406/) | Direct assay, structural | Refutes (precedent) | Can a tetrad-degenerate Argonaute cleave RNA | *Drosophila* Piwi "has a non-canonical DVDK tetrad and lacks the RNA-guided RNA cleaving slicer activity"; restoring DEDH restores cleavage | *Drosophila* Piwi structure plus biochemistry | High. Direct precedent for a nuclear co-transcriptional silencing Argonaute without slicer activity |
| [PMID: 32051406](https://pubmed.ncbi.nlm.nih.gov/32051406/) | Structural, authors' proposal | Competing model | What a tetrad-dead Argonaute does instead | Piwi "lost the slicer activity during evolution to serve as an RNA-guided RNA-binding platform, thereby ensuring faithful co-transcriptional silencing of transposons" | Same | Moderate as applied to HRDE-1: the mechanism is analogous, not demonstrated in worm |
| [PMID: 33664268](https://pubmed.ncbi.nlm.nih.gov/33664268/) | Direct assay, mutant phenotype | Positive control | Can a low-identity worm Argonaute be tetrad-complete and active | CSR-1 is "catalytically-active" and cleaves complementary maternal mRNAs; scores 4/4 at 27.1 % identity | *C. elegans* embryo | High. The control that rules out a low-identity artifact |
| [PMID: 38477356](https://pubmed.ncbi.nlm.nih.gov/38477356/) | Mutant phenotype | Positive control | Are worm slicing Argonautes identifiable by this method | ALG-1 and ALG-2 are "the only two slicing Argonautes essential for the miRNA pathway in this animal model"; ALG-1 scores 4/4 | *C. elegans*, endogenous slicer-residue mutants | High |
| [PMID: 22810588](https://pubmed.ncbi.nlm.nih.gov/22810588/) | Mutant phenotype, localization | Qualifies | Is HRDE-1's molecular output catalytic | HRDE-1 "engages the nuclear RNAi defective pathway to direct the trimethylation of histone H3 at Lys 9 (H3K9me3) at RNAi-targeted genomic loci" | *C. elegans* germ cell nuclei | High. Defines the real output as chromatin modification through partners |
| [PMID: 35739318](https://pubmed.ncbi.nlm.nih.gov/35739318/) | Mutant phenotype | Qualifies | Does HRDE-1 destroy its targets | HRDE-1 "targets nascent transcripts and reduces but does not eliminate productive transcription at the locus" | *C. elegans* germline | Moderate-high. Partial transcriptional reduction fits binding, not cleavage |
| [PMID: 28787591](https://pubmed.ncbi.nlm.nih.gov/28787591/) | Interaction | Qualifies | Does HRDE-1 act alone on its targets | "Aquarius physically interacts with the germline Argonaute HRDE-1" | *C. elegans* germline, nuclear RNAi | High for the interaction. Non-catalytic mode of target access |
| [PMID: 25811365](https://pubmed.ncbi.nlm.nih.gov/25811365/) | Mutant phenotype | Qualifies | HRDE-1's position in the siRNA cascade | Nuclear import of secondary siRNAs by HRDE-1 leads to production of tertiary siRNAs mapping throughout the transcript | *C. elegans* germline, paramutation | Moderate. Consistent with a guide-carrying platform; does not test cleavage directly |
| [PMID: 25534009](https://pubmed.ncbi.nlm.nih.gov/25534009/) | Mutant phenotype, genomics | Qualifies | HRDE-1 target set and output | *hrde-1* mutants show increased transcription and decreased H3K9me at a distinct set of native targets, enriched for LTR retrotransposons | *C. elegans* germline, genome-wide | High for the target set. The phenotype is transcriptional and chromatin-level |
| [PMID: 32804637](https://pubmed.ncbi.nlm.nih.gov/32804637/) | Mutant phenotype | Qualifies | Is histone modification an HRDE-1 output | *hrde-1* is required for nuclear RNAi-induced H3K23me3 in vivo, alongside SET-32 | *C. elegans* | High. Adds a second chromatin mark to the HRDE-1 output |
| [PMID: 30463021](https://pubmed.ncbi.nlm.nih.gov/30463021/) | Mutant phenotype | Qualifies | HRDE-1 in silencing establishment vs maintenance | SET-32, MET-2 and SET-25 contribute to transcriptional repression in mutants lacking HRDE-1 | *C. elegans* | Moderate. Genetic architecture, not biochemistry |
| InterPro record, Q09249 | Review/database | Qualifies | Does domain annotation imply catalysis | IPR003100 PAZ, IPR003165 Piwi, IPR012337 and IPR036397 RNase H-like superfamily (fold level only), IPR036085 PAZ superfamily, IPR056992 N-terminal domain, IPR057272 "Piwi domain, nematodes" | Database record | Moderate. RNase H-like is a fold assignment and carries no catalytic claim |

## Mechanistic model and interpretation

The direct molecular activity under test is two-metal-ion phosphodiester hydrolysis of a guide-paired target RNA by the PIWI domain. That reaction needs four side chains positioned to coordinate the catalytic magnesium ions. HRDE-1 has none of them while retaining the cleft that would hold them.

What HRDE-1 does instead is a chain of binding and recruitment events, each with published experimental support in worm:

```dot
digraph hrde1 {
  rankdir=LR;
  "22G siRNA\nfrom RdRP" -> "HRDE-1\nloading";
  "HRDE-1\nloading" -> "Nuclear import";
  "Nuclear import" -> "Guide-directed binding\nof nascent transcript";
  "EMB-4 / Aquarius\nhelicase" -> "Guide-directed binding\nof nascent transcript";
  "Guide-directed binding\nof nascent transcript" -> "NRDE pathway\nrecruitment";
  "NRDE pathway\nrecruitment" -> "H3K9me3\n(SET-25, MET-2)";
  "NRDE pathway\nrecruitment" -> "H3K23me3\n(SET-32)";
  "H3K9me3\n(SET-25, MET-2)" -> "Reduced productive\ntranscription";
  "H3K23me3\n(SET-32)" -> "Reduced productive\ntranscription";
  "Guide-directed binding\nof nascent transcript" -> "Tertiary siRNA\namplification";
  "Tertiary siRNA\namplification" -> "Transgenerational\ninheritance";
  "Reduced productive\ntranscription" -> "Transgenerational\ninheritance";
  "Guide-directed binding\nof nascent transcript" -> "Target RNA cleavage\nby HRDE-1" [style=dashed, label="no tetrad,\nno evidence"];
}
```

Separating levels of evidence matters for curation here, because a GO `enables` annotation is a claim about the first row of this table and nothing below it:

| Level | Statement | Evidence |
|---|---|---|
| Direct gene-product activity | Binds 22G siRNA guides; binds single-stranded RNA | IDA-level association with 22G siRNAs, [PMID: 22810588](https://pubmed.ncbi.nlm.nih.gov/22810588/) |
| Direct gene-product activity | Hydrolyses target RNA | <i class="fa-solid fa-circle-xmark"></i> No assay published; 0/4 tetrad; no metal-coordinating side chain in the pocket |
| Complex membership | Part of an RNAi effector complex; nuclear | IDA GO:0031332, IDA/EXP GO:0005634 |
| Pathway consequence | H3K9me3 and H3K23me3 deposition at target loci | [PMID: 22810588](https://pubmed.ncbi.nlm.nih.gov/22810588/), [PMID: 32804637](https://pubmed.ncbi.nlm.nih.gov/32804637/) |
| Pathway consequence | Reduced but not eliminated transcription at targets | [PMID: 35739318](https://pubmed.ncbi.nlm.nih.gov/35739318/), [PMID: 25534009](https://pubmed.ncbi.nlm.nih.gov/25534009/) |
| Downstream phenotype | Transgenerational silencing, germline immortality, fertility | IMP GO:0007281, [PMID: 22810588](https://pubmed.ncbi.nlm.nih.gov/22810588/) |

### Mechanistic scope

The immediate molecular function being tested is endonucleolytic cleavage of a target RNA by HRDE-1 itself. Everything else attributed to *hrde-1* in the literature sits downstream. The H3K9me3 and H3K23me3 marks are deposited by SET-25, MET-2 and SET-32, with HRDE-1 required for their placement at RNAi targets but not performing the methylation. The transcriptional reduction at target loci is a consequence of the chromatin state. Germline immortality and the Mortal Germline phenotype are organismal outcomes of losing that silencing over generations. Tertiary siRNA amplification downstream of HRDE-1 requires an RdRP acting on the target template, which is a separate enzyme. None of these downstream observations provides evidence for HRDE-1 endonuclease activity, and a curator should not let the strength of the loss-of-function phenotypes substitute for direct biochemical evidence of catalysis.

## GO curation implications

All items below are **leads requiring curator verification**, not applied decisions. Machine-readable version: `provenance/go_decision_table.csv`.

| Term | Aspect | Current state | Lead | Rationale |
|---|---|---|---|---|
| GO:0004521 RNA endonuclease activity | MF | IBA, `enables`, GO_REF:0000033 | <i class="fa-solid fa-circle-xmark"></i> **Remove, or retain with a NOT qualifier** | 0/4 tetrad, structurally confirmed register, no experimental support. NOT is preferred because it blocks re-propagation from the same PANTHER node |
| GO:0004518 nuclease activity | MF | not applicable | <i class="fa-solid fa-triangle-exclamation"></i> **Do not generalise to this** | Generalising implies residual catalysis. The objection is to catalysis itself, so a broader catalytic parent is not a safe fallback |
| GO:0035197 siRNA binding | MF | absent | <i class="fa-solid fa-circle-check"></i> **Add**, IDA, [PMID: 22810588](https://pubmed.ncbi.nlm.nih.gov/22810588/) | HRDE-1 associates with 22G siRNAs in germ cell nuclei. This is the supported molecular function replacement |
| GO:0003727 single-stranded RNA binding | MF | present | **Retain** | Consistent with guide binding and target-strand engagement |
| GO:0035198 miRNA binding | MF | present | <i class="fa-solid fa-circle-question"></i> **Review, likely remove** | HRDE-1 is a 22G siRNA Argonaute. Check whether this term entered through the same IBA route |
| GO:0031048 regulatory ncRNA-mediated heterochromatin formation | BP | absent | <i class="fa-solid fa-circle-check"></i> **Add** | Directly supported by the H3K9me3 result ([PMID: 22810588](https://pubmed.ncbi.nlm.nih.gov/22810588/)) and the H3K23me3 result ([PMID: 32804637](https://pubmed.ncbi.nlm.nih.gov/32804637/)) |
| GO:0035194 post-transcriptional gene silencing by RNA | BP | IMP, [PMID: 22810588](https://pubmed.ncbi.nlm.nih.gov/22810588/) | <i class="fa-solid fa-circle-question"></i> **Review** | HRDE-1's documented action is co-transcriptional and chromatin-level. A transcriptional silencing term may fit the evidence better |
| GO:0005634 nucleus | CC | IDA/EXP | **Retain as core** | Germ cell nuclear localization is directly observed |
| GO:0031332 RNAi effector complex | CC | IDA, [PMID: 22810588](https://pubmed.ncbi.nlm.nih.gov/22810588/) | **Retain as core** | Direct assay evidence |
| GO:0007281 germ cell development | BP | IMP | **Retain as non-core** | Downstream organismal phenotype of losing silencing |

Two notes on the mechanics of the correction. The NOT qualifier is the stronger action precisely because the IBA will otherwise be regenerated on the next GO_Central phylogenetic refresh: deleting the annotation without recording the negative leaves no trace of why it was wrong. And the same `withFrom` source set feeds other WAGO-clade proteins, so WAGO-1 (Q21770) and WAGO-4 (O62275), which also score 0/4 in this analysis, are likely to carry the same misassignment and are worth checking in the same curation pass.

## Conflicts and alternatives

The strongest counterargument to the seed test is its asymmetry, and it should be stated plainly rather than buried. The tetrad is necessary but not sufficient. Human AGO3 has all four residues and still cannot cleave without an N-domain swap ([PMID: 23746446](https://pubmed.ncbi.nlm.nih.gov/23746446/)); human AGO1 needs cS7 loop changes beyond the tetrad restoration ([PMID: 23809764](https://pubmed.ncbi.nlm.nih.gov/23809764/)). That asymmetry works in favour of the refutation. A 4/4 result would have been weak evidence for slicing, whereas 0/4 is strong evidence against it, and no Argonaute is reported to cleave with all four catalytic residues substituted by non-coordinating side chains.

Three escape routes were examined and none holds. Alignment register error was tested twice, by the ±6 window scan and by the AlphaFold-to-4W5O geometry comparison, both negative. Low sequence identity as a confounder was tested by CSR-1, which scores 4/4 at 27.1 % identity, lower than ALG-1 and comparable to HRDE-1. A non-canonical catalytic site of different composition, as in the *Aquifex* DEDD arrangement, remains formally possible but is unsupported: no aspartate, glutamate or histidine cluster capable of forming an alternative metal-binding set was found at the HRDE-1 positions, and the AlphaFold pocket contains tyrosine and valine where catalytic residues would sit.

A separate class of conflict is database carry-over. The InterPro record on Q09249 lists IPR012337 and IPR036397, "RNase H-like superfamily". That is a fold-level assignment and carries no catalytic claim. An automated pipeline reading "RNase H-like" as evidence for endonuclease activity would make exactly the error the IBA made. The nematode-specific signature IPR057272, "Piwi domain, nematodes", is consistent with the clade having diverged far enough to warrant its own profile.

Paralog confusion is a live risk in this family. The *C. elegans* genome encodes roughly two dozen Argonautes, and the slicer-competent ones (ALG-1, ALG-2, CSR-1) are genuinely catalytic, which makes "worm Argonaute therefore slicer" a tempting and wrong generalisation. HRDE-1 is also named WAGO-9, so literature and database searches under either name have to be reconciled before a curator concludes that no cleavage assay exists.

## Limitations and knowledge gaps

<i class="fa-solid fa-circle-question"></i> **No direct cleavage assay for HRDE-1.** What was checked: PubMed searches for HRDE-1 and WAGO-9 combined with cleavage, slicer and endonuclease terms returned no in vitro cleavage assay. This matters because the refutation rests on sequence, structure and the absence of positive evidence. A published in vitro assay with a loaded 22G guide and a perfectly complementary target would settle it directly.

<i class="fa-solid fa-triangle-exclamation"></i> **Four WormBase `withFrom` IDs were not resolved.** What was checked: a WormBase REST lookup for WBGene00000105, WBGene00000106, WBGene00004323 and WBGene00017641 was attempted inside the executor and did not complete; the request hung and was dropped so the rest of the analysis could finish. This is reported as a failure rather than filled with a guess. It matters because if any of those four is itself a WAGO-clade protein, the propagation story changes: the donating node would then already contain a tetrad-dead member. WBGene00000105 and WBGene00000106 are consistent with *alg-1* and *alg-2* by ID adjacency, but that is inference from numbering, it was not verified, and it is not stated here as a result.

<i class="fa-solid fa-triangle-exclamation"></i> **No external multiple-sequence aligner was available.** What was checked: Clustal, MAFFT and Biopython are absent from the execution environment, and the allowed import list does not include them. A Gotoh affine-gap aligner was implemented in numpy for this run instead. The risk is method-specific register error. It is mitigated by the ±6 scan, by the structural comparison, and by positive controls returning 4/4 at both high and low identity. A curator reproducing this with MAFFT or with a structure-based alignment would close the gap.

<i class="fa-solid fa-circle-question"></i> **AlphaFold is a prediction, not a structure.** The pLDDT values at the four positions (86.8-94.1) are high and the geometry match is tight, but no experimental structure of HRDE-1 exists. A crystal or cryo-EM structure of guide-loaded HRDE-1 would confirm the dead-pocket conclusion and show what occupies the space.

<i class="fa-solid fa-circle-question"></i> **Whether tetrad loss is shared across the whole WAGO clade.** Only WAGO-1 and WAGO-4 were tested as comparators, both 0/4. The seed hypothesis explicitly excluded a family survey ("Do not survey the whole family"), so the full clade was not examined. A clade-wide audit would tell the curator how many other GO records carry the same propagated term.

<i class="fa-solid fa-circle-question"></i> **Whether HRDE-1's bound target RNA is cleaved by a partner.** Tertiary siRNA production downstream of HRDE-1 ([PMID: 25811365](https://pubmed.ncbi.nlm.nih.gov/25811365/)) requires template access. If another factor performs cleavage, pathway-level endonuclease activity would be real but would belong to that factor. A GO `enables` annotation has to get exactly this distinction right.

## Discriminating tests and proposed follow-up

<i class="fa-solid fa-flask"></i> **In vitro cleavage assay with recombinant HRDE-1.** Immunopurify HRDE-1 from worm germline extract, or express it with a defined synthetic 22G guide, then incubate with a perfectly complementary 5'-labelled target RNA in the presence of Mg²⁺. Include ALG-1 or CSR-1 as the positive control and a tetrad-mutant version of that control as the negative. A clean absence of the 10-11 nt cleavage product opposite guide positions 10 and 11 would convert the structural inference into a direct result and would justify a confident NOT annotation.

<i class="fa-solid fa-dna"></i> **Gain-of-function tetrad restoration.** Introduce E749D, Y797E, V829D and E966H into endogenous *hrde-1* by CRISPR and test for acquired cleavage in vitro. The *Drosophila* Piwi precedent ([PMID: 32051406](https://pubmed.ncbi.nlm.nih.gov/32051406/)) shows this works when the pocket is otherwise intact, and the AlphaFold geometry result predicts the HRDE-1 pocket could accommodate the restored residues. A positive result would prove the pocket is competent and the residues are the only thing missing. A negative result would indicate additional structural barriers, as in human AGO1.

<i class="fa-solid fa-microscope"></i> **Structure-based alignment instead of sequence alignment.** Superpose AF-Q09249-F1 onto 4W5O with DALI, FATCAT or `phenix.superpose_pdbs` and read the tetrad correspondence directly from the structural superposition. This removes the sequence aligner from the chain of inference entirely and is cheap to run.

<i class="fa-solid fa-dna"></i> **Clade-wide tetrad audit.** Run the same pipeline over all *C. elegans* Argonautes and cross-reference each protein's current GO:0004521 status. This produces a list of candidate over-annotations in one pass and tells the curator whether the problem is specific to HRDE-1 or spans the clade. The seed hypothesis excluded this deliberately, so it is offered as follow-up rather than as part of the present result.

<i class="fa-solid fa-magnifying-glass"></i> **Raise the issue at the PANTHER node.** The annotation originates at PANTHER family node PTN008584027. Correcting it at the node, rather than only on Q09249, would stop the same propagation reaching WAGO-1, WAGO-4 and the rest of the clade on the next refresh.

<i class="fa-solid fa-vial"></i> **Target RNA fate after HRDE-1 binding.** Use degradome or 5'-RACE sequencing in wild type against *hrde-1* mutants to ask whether HRDE-1-bound nascent transcripts carry guide-centred cleavage ends. Absence of a cleavage signature at HRDE-1 target loci, combined with the retained H3K9me3 phenotype, would separate catalysis from chromatin recruitment in vivo.

## Curation leads

Each item is a **lead requiring curator verification**.

**Action change on the existing annotation.** GO:0004521 on Q09249 should be removed or carry a NOT qualifier. The observation to verify first: QuickGO reports this term with evidence IBA (ECO:0000318), GO_REF:0000033, GO_Central, and Q09249 carries no experimental evidence code for catalysis.

**Candidate references with exact snippets to verify.**

- [PMID: 23746446](https://pubmed.ncbi.nlm.nih.gov/23746446/): "A conserved catalytic tetrad within the PIWI domain of hAgo2 is required for its slicing activity." Verifies that tetrad loss removes slicing.
- [PMID: 32051406](https://pubmed.ncbi.nlm.nih.gov/32051406/): "unlike other Argonautes including silkworm Siwi, Piwi has a non-canonical DVDK tetrad and lacks the RNA-guided RNA cleaving slicer activity". Verifies the precedent of a tetrad-degenerate Argonaute without slicer activity.
- [PMID: 32051406](https://pubmed.ncbi.nlm.nih.gov/32051406/): "We thus propose that Piwi lost the slicer activity during evolution to serve as an RNA-guided RNA-binding platform, thereby ensuring faithful co-transcriptional silencing of transposons." Verifies the functional alternative to propose for HRDE-1.
- [PMID: 22810588](https://pubmed.ncbi.nlm.nih.gov/22810588/): "In the nuclei of these germ cells, HRDE-1 engages the nuclear RNAi defective pathway to direct the trimethylation of histone H3 at Lys 9 (H3K9me3) at RNAi-targeted genomic loci and promote RNAi inheritance." Supports the GO:0031048 addition and the siRNA binding addition.
- [PMID: 35739318](https://pubmed.ncbi.nlm.nih.gov/35739318/): "The first loop, dependent on the nuclear Argonaute HRDE-1, targets nascent transcripts and reduces but does not eliminate productive transcription at the locus." Supports co-transcriptional binding over target destruction.
- [PMID: 28787591](https://pubmed.ncbi.nlm.nih.gov/28787591/): "Aquarius physically interacts with the germline Argonaute HRDE-1." Supports partner-dependent target access.
- [PMID: 33664268](https://pubmed.ncbi.nlm.nih.gov/33664268/): "These antisense small RNAs are loaded into the maternal catalytically-active Argonaute CSR-1 and cleave complementary mRNAs no longer engaged in translation in somatic blastomeres." Verifies the CSR-1 positive control.
- [PMID: 38477356](https://pubmed.ncbi.nlm.nih.gov/38477356/): "we created Caenorhabditis elegans strains with mutated slicer residues in the endogenous ALG-1 and ALG-2, the only two slicing Argonautes essential for the miRNA pathway in this animal model". Verifies the ALG-1 positive control.

**Candidate new or replacement terms.** GO:0035197 siRNA binding (MF, IDA, [PMID: 22810588](https://pubmed.ncbi.nlm.nih.gov/22810588/)) replacing the catalytic MF. GO:0031048 regulatory ncRNA-mediated heterochromatin formation (BP) for the chromatin output. Retain GO:0003727, GO:0005634 and GO:0031332. Review GO:0035198 and GO:0035194.

**Suggested questions for the curator.** Does the review file already record a decision on GO:0004521, and does it match the removal or NOT lead? Do WAGO-1 (Q21770) and WAGO-4 (O62275) carry the same IBA, given both score 0/4 here? Which of the four WormBase `withFrom` IDs correspond to WAGO-clade genes, since that determines whether the donating PANTHER node is internally inconsistent? Should the correction be filed against PANTHER node PTN008584027 rather than only against Q09249?

**Suggested experiments.** The in vitro cleavage assay and the CRISPR tetrad restoration described above are the two that would convert this structural argument into direct evidence.

## Provenance

All analyses were run in the job executor and their code together with their outputs is saved under `provenance/`:

| Artifact | Contents |
|---|---|
| `hrde1_tetrad_mapping.csv` | Per-residue tetrad mapping with 15-residue aligned contexts |
| `hrde1_tetrad_geometry.csv` | Six CB-CB distance comparisons, AF-Q09249-F1 against 4W5O |
| `hrde1_current_GO_annotations.csv` | The 17 QuickGO annotations retrieved for Q09249 |
| `iba_source_tetrad_batch1.csv`, `hrde1_tetrad_vs_IBA_sources.csv` | Tetrad status of the retrievable IBA source proteins |
| `evidence_matrix.csv`, `go_decision_table.csv` | Tabulated evidence matrix and GO decision leads |
| `plot_1.png` | Tetrad conservation across *C. elegans* Argonautes |
| `plot_2.png` | Tetrad columns with ±6 residue context scan |
| `plot_3.png` | Active-site pocket geometry, AlphaFold against 4W5O |
| `plot_4.png` | IBA source set compared with HRDE-1 |

Resources accessed programmatically: UniProt REST (sequences and domain boundaries; the `/search` endpoint was needed to resolve correct *C. elegans* accessions after two hardcoded accessions proved obsolete or wrong), AlphaFold DB API (AF-Q09249-F1 v6), RCSB (4W5O), EBI QuickGO (annotation records), EBI InterPro (domain assignments), and PubMed through literature search.

Two accesses failed and are reported as failures rather than filled in: the WormBase REST lookup for four `withFrom` gene IDs, and any external multiple-sequence aligner, which is absent from the environment. No result in this report was produced by an analysis that was not actually run, and no figure in this report depicts an analysis that was not executed.


## Artifacts

- [OpenScientist final report](openscientist_artifacts/final_report.html)
- [OpenScientist final report](openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](openscientist_artifacts/provenance.json)
- [OpenScientist evidence matrix](openscientist_artifacts/provenance_evidence_matrix.csv)
- [OpenScientist go decision table](openscientist_artifacts/provenance_go_decision_table.csv)
- [OpenScientist hrde1 current GO annotations](openscientist_artifacts/provenance_hrde1_current_GO_annotations.csv)
- [OpenScientist hrde1 tetrad geometry](openscientist_artifacts/provenance_hrde1_tetrad_geometry.csv)
- [OpenScientist hrde1 tetrad mapping](openscientist_artifacts/provenance_hrde1_tetrad_mapping.csv)
- [OpenScientist hrde1 tetrad vs IBA sources](openscientist_artifacts/provenance_hrde1_tetrad_vs_IBA_sources.csv)
- [OpenScientist iba source tetrad batch1](openscientist_artifacts/provenance_iba_source_tetrad_batch1.csv)
- [OpenScientist plot 1](openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](openscientist_artifacts/provenance_plot_4.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.9.1.

| Outcome | Count |
| --- | --- |
| References checked | 13 |
| Resolved | 13 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 3 |
| Quoted claims found in source | 3 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 13 |
| On topic | 5 |
| Off topic | 0 |

All extracted references resolved successfully.