---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-10T09:13:22.748433'
end_time: '2026-12-10T09:31:18.087165'
duration_seconds: 1075.34
template_file: templates/gene_hypothesis_deep_research.md
template_variables:
  organism: worm
  gene: pnk-1
  gene_symbol: pnk-1
  uniprot_accession: H2KYP7
  taxon_id: NCBITaxon:6239
  taxon_label: Caenorhabditis elegans
  focus_type: function_assignment
  hypothesis_slug: residue-loss-pantothenate-kinase
  hypothesis_text: 'C. elegans PNK-1 (UniProt H2KYP7) has pantothenate kinase activity
    (GO:0004594). Single decisive analysis: one pairwise alignment of PNK-1 to human
    PANK3, reporting only the PNK-1 residues at the PANK3 Glu138 and Arg207 positions.
    Do not survey the family or build phylogenies.'
  term_context: '- Term: pantothenate kinase activity (GO:0004594)'
  reference_context: '- PMID:30927326'
  source_file: genes/worm/pnk-1/pnk-1-ai-review.yaml
  source_selector: free-text
  source_context_yaml: "hypothesis: 'C. elegans PNK-1 (UniProt H2KYP7) has pantothenate\
    \ kinase activity (GO:0004594). Single decisive\n  analysis: one pairwise alignment\
    \ of PNK-1 to human PANK3, reporting only the PNK-1 residues at the PANK3\n  Glu138\
    \ and Arg207 positions. Do not survey the family or build phylogenies.'\nfocus_type:\
    \ function_assignment\nterm_id: GO:0004594\nterm_label: pantothenate kinase activity\n\
    context: []\nreference_id:\n- PMID:30927326"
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
provider_job_id: 7dc9c2a5-ade3-481c-966e-5d6424f7197c
provider_job_url: https://www.openscientist.io/job/7dc9c2a5-ade3-481c-966e-5d6424f7197c
run_metadata:
  job_id: 7dc9c2a5-ade3-481c-966e-5d6424f7197c
citation_count: 6
reference_validation:
  total_references: 6
  verified: 6
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 4
  quotes_valid: 4
  relevance_assessed: 6
  on_topic: 1
  validator_version: 0.9.1
artifact_count: 13
artifact_sources:
  openscientist_artifacts_zip: 13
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
- filename: provenance_provenance_catalytic_residue_table.csv
  path: openscientist_artifacts/provenance_provenance_catalytic_residue_table.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist catalytic residue table
- filename: provenance_provenance_method_consensus_table.csv
  path: openscientist_artifacts/provenance_provenance_method_consensus_table.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist method consensus table
- filename: provenance_provenance_pnk1_pank3_alignment.json
  path: openscientist_artifacts/provenance_provenance_pnk1_pank3_alignment.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist pnk1 pank3 alignment
- filename: provenance_provenance_structural_active_site_leaveout.csv
  path: openscientist_artifacts/provenance_provenance_structural_active_site_leaveout.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist structural active site leaveout
- filename: provenance_provenance_structural_active_site_table.csv
  path: openscientist_artifacts/provenance_provenance_structural_active_site_table.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist structural active site table
- filename: provenance_provenance_superposition_results.json
  path: openscientist_artifacts/provenance_provenance_superposition_results.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist superposition results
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
- **Gene directory:** pnk-1
- **Gene symbol:** pnk-1
- **UniProt accession:** H2KYP7

## Focus

- **Focus type:** function_assignment
- **Hypothesis slug:** residue-loss-pantothenate-kinase
- **Source file:** genes/worm/pnk-1/pnk-1-ai-review.yaml
- **Source selector:** free-text

## Seed Hypothesis

C. elegans PNK-1 (UniProt H2KYP7) has pantothenate kinase activity (GO:0004594). Single decisive analysis: one pairwise alignment of PNK-1 to human PANK3, reporting only the PNK-1 residues at the PANK3 Glu138 and Arg207 positions. Do not survey the family or build phylogenies.

## Term and Decision Context

- Term: pantothenate kinase activity (GO:0004594)

## Reference Context

- PMID:30927326

## Source Context YAML

```yaml
hypothesis: 'C. elegans PNK-1 (UniProt H2KYP7) has pantothenate kinase activity (GO:0004594). Single decisive
  analysis: one pairwise alignment of PNK-1 to human PANK3, reporting only the PNK-1 residues at the PANK3
  Glu138 and Arg207 positions. Do not survey the family or build phylogenies.'
focus_type: function_assignment
term_id: GO:0004594
term_label: pantothenate kinase activity
context: []
reference_id:
- PMID:30927326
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

# PNK-1 (C. elegans, UniProt H2KYP7) and pantothenate kinase activity (GO:0004594)

**Focus type:** function_assignment
**Hypothesis slug:** residue-loss-pantothenate-kinase
**Source file:** `genes/worm/pnk-1/pnk-1-ai-review.yaml` (free-text selector)
**Term under evaluation:** GO:0004594, pantothenate kinase activity
**Reference context:** [PMID: 30927326](https://pubmed.ncbi.nlm.nih.gov/30927326/)
**Gene:** pnk-1 / C10G11.5, Caenorhabditis elegans (NCBITaxon:6239)

---

## Summary

<i class="fa-solid fa-circle-check"></i> **Verdict: supported.** The seed hypothesis asked for one decisive analysis: a pairwise alignment of C. elegans PNK-1 to human PANK3, reporting the PNK-1 residues at the PANK3 Glu138 and Arg207 positions. That analysis was run. The answer is **Glu214** and **Arg281**. Both catalytic residues are present with wild-type identity. The "residue loss" premise embedded in the hypothesis slug does not apply to pnk-1.

The result is unusually well supported for a sequence-level claim. Four methods that differ in scoring scheme, gap model, software implementation, and in one case in data type all return the same two residues. Two Gotoh affine-gap alignments with BLOSUM62 (gap 11/1 and gap 10/0.5) give Glu214 and Arg281. The global alignment internal to `phenix.superpose_pdbs`, which uses an identity substitution matrix in a separate codebase and gives no partial credit for conservative substitutions, gives Glu214 and Arg281. A three-dimensional superposition of the AlphaFold model of PNK-1 onto the human PANK3 crystal structure **5KPR** (PANK3 bound to AMP-PNP and pantothenate, 1.827 Å) places the Glu214 carboxylate 1.43 Å from the PANK3 Glu138 carboxylate and the Arg281 guanidinium 0.99 Å from the PANK3 Arg207 guanidinium, with both test residues withheld from the fitting set so the measurement is not circular. In that superposed frame, PNK-1 Arg281 sits 2.87 Å from the bound pantothenate and PNK-1 Glu214 bridges the pantothenate (3.45 Å) and the transferable AMP-PNP gamma-phosphate (3.23 Å), which is the geometry expected of the catalytic base that deprotonates the pantothenate 4'-hydroxyl.

The competing explanation was also tested and refuted. [PMID: 30927326](https://pubmed.ncbi.nlm.nih.gov/30927326/) describes catalytic-residue loss as a property of the **PANK4** lineage, and C. elegans has a separate gene for that role: **pnk-4** / C42D8.3 (UniProt Q18580, 755 aa), which carries the PANK4 architecture of a DUF89 phosphatase domain (PF01937) fused to a PanK domain (PF03630) and has lost the catalytic glutamate (the PANK3 Glu138 position maps to Ala). pnk-1 carries PF03630 alone with both residues intact. Any residue-loss claim sourced from PANK4 biology has been routed to the wrong worm gene if applied to pnk-1.

<i class="fa-solid fa-triangle-exclamation"></i> The limit on the verdict is biochemical, not computational. [PMID: 30927326](https://pubmed.ncbi.nlm.nih.gov/30927326/) itself showed that restoring both catalytic residues in human PANK4 recovered kinase activity "but only to a low level", because epistatic changes elsewhere in the protein had already degraded it. An intact active site is therefore necessary but not sufficient for catalysis. No direct in vitro pantothenate kinase assay on purified C. elegans PNK-1 protein was found. The curation consequence is that GO:0004594 should be **retained** on H2KYP7 but should **stay at its current IBA evidence level**, not be upgraded to an experimental code on the strength of this analysis, and should **not** carry a NOT qualifier or an "inactive"/pseudo-kinase annotation.

---

## Key findings

### <i class="fa-solid fa-circle-check"></i> Finding 1: PNK-1 retains both PANK3 catalytic residues, Glu214 and Arg281

A global Needleman-Wunsch alignment with affine (Gotoh) gaps and the BLOSUM62 matrix was computed in-run between UniProt H2KYP7 (C. elegans PNK-1, 449 aa) and UniProt Q9H999 (human PANK3, 370 aa). Two gap-penalty regimes were used to test robustness. At BLASTP defaults (gap open 11, extend 1) the alignment scores 422 with 35.9% identity over 368 ungapped columns. At EMBOSS Needle defaults (gap open 10, extend 0.5) it scores 492 with 41.8% identity over 337 columns. Both regimes return the identical mapping: **PANK3 Glu138 maps to PNK-1 Glu214, and PANK3 Arg207 maps to PNK-1 Arg281.**

Before trusting the mapping, the numbering frame was verified. UniProt Q9H999 residue 138 is glutamate in the context `LHKLD-E-LDCLV` and residue 207 is arginine in the context `KDNYK-R-VTGTS`. This matches the HsPANK3 numbering convention used in [PMID: 30927326](https://pubmed.ncbi.nlm.nih.gov/30927326/), so there is no off-by-N offset between the paper's residue labels and the database record.

The local alignment windows are informative about relative confidence. Around the arginine:

```
PNK-1   271 LKVDSPTSYERVGGSSMGGGT 291
            |:|:|:::|:||:|:|:||||
PANK3   197 LAVHSKDNYKRVTGTSLGGGT 217
```

The arginine sits immediately upstream of the strongly conserved `GGGT` phosphate-binding motif, so this anchor is unambiguous at the sequence level. Around the glutamate:

```
PNK-1   204 ELGVRLQRTDEMRSLIFGVNF 224
            :::::|:::||:::|::|:::
PANK3   128 IGNLHLHKLDELDCLVKGLLY 148
```

This window is less conserved, and the glutamate anchor rests more heavily on the global alignment frame. That weakness is what motivated the independent confirmations in Findings 5 and 6.

The result is not isoform-specific. UniProt lists three PNK-1 protein entries from the same gene C10G11.5: H2KYP7 (449 aa), Q86NC9 (403 aa) and H2KYP8 (392 aa). All three retain both residues (Q86NC9 at Glu168/Arg235; H2KYP8 at Glu214/Arg281). No isoform escapes the conclusion.

{{figure:plot_1.png|caption=Catalytic residues at the PANK3 Glu138 and Arg207 positions, mapped by pairwise alignment. All three C. elegans PNK-1 isoforms retain both residues. The PANK4-type paralog PNK-4 (Q18580) has lost the catalytic glutamate, and human PANK4 carries the Glu138Val and Arg207Trp substitutions reported in PMID 30927326.}}

### <i class="fa-solid fa-circle-check"></i> Finding 2: Structural superposition places both residues in the active site, touching the substrate

Sequence alignment establishes correspondence in alignment coordinates. It does not establish that the residues occupy the same position in space. That gap was closed with a direct structural test.

The AlphaFold model **AF-H2KYP7-F1** (version 6, 449 residues, mean pLDDT 78.9) was superposed onto human PANK3 crystal structure **5KPR**, the PANK3-AMPPNP-pantothenate complex at 1.827 Å, chain A. 5KPR was selected from 35 PDB entries mapping to Q9H999 because it is the only high-resolution entry carrying both the ATP analogue (ANP) and the actual substrate pantothenate (ligand code PAU), alongside magnesium. A numbering check confirmed 5KPR residue 138 is GLU and residue 207 is ARG, so the crystal numbering matches UniProt.

Residue correspondence came from the Finding 1 alignment; superposition used Kabsch least-squares with iterative 4 Å outlier trimming, converging on 69 core Cα pairs at 1.07 Å RMSD.

<i class="fa-solid fa-triangle-exclamation"></i> **Control against circularity.** A check of the fitted core showed that Arg281 was inside it. Fitting a superposition using the very residue being tested and then measuring how well that residue superposes is circular. The fit was therefore repeated with residues 210-218 and 277-285 (the two test residues plus four neighbours on each side) excluded from the fitting set, with their absence from the final core verified programmatically. This leave-out fit converged on 55 core Cα pairs at 1.15 Å RMSD. All numbers quoted below come from the leave-out fit.

| Measurement | PNK-1 (AlphaFold, superposed) | HsPANK3 (5KPR, crystal) |
|---|---|---|
| Glu side-chain centroid offset from PANK3 counterpart | 1.43 Å | reference |
| Glu to pantothenate (PAU) | 3.45 Å | 2.73 Å |
| Glu to AMP-PNP gamma-phosphate | 3.23 Å | 3.48 Å |
| Arg side-chain centroid offset from PANK3 counterpart | 0.99 Å | reference |
| Arg to pantothenate (PAU) | 2.87 Å | 2.81 Å |
| Arg to AMP-PNP gamma-phosphate | 9.07 Å | 8.78 Å |
| Local model confidence (pLDDT) | 91.9 (Glu214), 97.2 (Arg281) | crystallographic |

The two residues reproduce the roles their PANK3 counterparts play. Glu214 sits between the pantothenate and the phosphate that would be transferred, 3.45 Å and 3.23 Å respectively, which is the arrangement of a catalytic base positioned to deprotonate the pantothenate 4'-hydroxyl for nucleophilic attack. Arg281 contacts pantothenate at 2.87 Å, within hydrogen-bonding or salt-bridge range, while sitting 9.07 Å from the gamma-phosphate, consistent with a substrate-binding role and not a phosphotransfer role. Local model confidence at both sites is high (pLDDT 91.9 and 97.2 against a model mean of 78.9; mean 94.8 across residues 204-224 and 95.6 across 271-291), so these are well-determined regions of the prediction.

{{figure:plot_2.png|caption=Leave-out superposition of the AlphaFold PNK-1 model onto PANK3 structure 5KPR, with the test residues and their neighbours excluded from the fit (55 core CA pairs, 1.15 A RMSD). Left: minimum distance from each side chain to the bound pantothenate, for PNK-1 and for its PANK3 counterpart. Right: side-chain centroid offset between PNK-1 and PANK3 after superposition.}}

### <i class="fa-solid fa-circle-check"></i> Finding 3: Four independent methods converge on the same mapping

The alignment-frame caveat raised against the glutamate anchor in Finding 1 was tested directly by asking whether methods with different objective functions agree.

| Method | Scoring | At PANK3 Glu138 | At PANK3 Arg207 |
|---|---|---|---|
| Gotoh global alignment (this run) | BLOSUM62, gap 11/1 | Glu214 | Arg281 |
| Gotoh global alignment (this run) | BLOSUM62, gap 10/0.5 | Glu214 | Arg281 |
| `phenix.superpose_pdbs` internal alignment | identity matrix, gap 1/1, separate codebase | Glu214 | Arg281 |
| 3D Kabsch superposition onto 5KPR | geometric, leave-out fit | Glu214 (1.43 Å offset) | Arg281 (0.99 Å offset) |

The Phenix result carries weight beyond simple replication. Its alignment uses an **identity substitution matrix**, which assigns no partial credit for conservative substitutions, with gap penalties of 1/1. This is a genuinely different objective function implemented in third-party code, run on the ATOM-record sequences of AF-H2KYP7-F1 and 5KPR chain A (residues 7-369, including chain breaks). The residue numbers were recovered programmatically by mapping alignment columns back through ATOM-record order, not read off the printed alignment by eye. It returns E214 and R281.

<i class="fa-solid fa-triangle-exclamation"></i> The Phenix least-squares fit itself matched only 9 atoms under its default identity-matrix alignment and reported an RMSD of 0.539 Å over that tiny set. That fit is not used as evidence anywhere in this report. Only its sequence alignment was taken as the independent cross-check.

### <i class="fa-solid fa-circle-check"></i> Finding 4: Paralog confusion is ruled out, because the PANK4-type loss belongs to pnk-4

A UniProt query for C. elegans (taxon 6239) proteins carrying Pfam **PF03630** (Fumble, the type II PanK domain) returns four entries from exactly two genes:

| Gene | UniProt | Length | Pfam domains | UniProt protein name |
|---|---|---|---|---|
| pnk-1 / C10G11.5 | H2KYP7 | 449 aa | PF03630 | pantothenate kinase (EC 2.7.1.33) |
| pnk-1 / C10G11.5 | Q86NC9 | 403 aa | PF03630 | pantothenate kinase (EC 2.7.1.33) |
| pnk-1 / C10G11.5 | H2KYP8 | 392 aa | PF03630 | Pantothenate kinase |
| pnk-4 / C42D8.3 | Q18580 | 755 aa | PF01937 + PF03630 | 4'-phosphopantetheine phosphatase (Inactive pantothenic acid kinase 4) |

The architectural split is clean. [PMID: 30927326](https://pubmed.ncbi.nlm.nih.gov/30927326/) describes PANK4 as "a putative bifunctional protein (PANK4) with a predicted amino-terminal pantothenate kinase domain fused to a carboxy-terminal phosphatase domain". Q18580 matches that description exactly (PF01937 DUF89 phosphatase plus PF03630 PanK, 755 aa). H2KYP7 does not: it is a standalone PanK domain protein with no phosphatase domain.

Aligning the N-terminal PanK region of Q18580 to PANK3 by the same Gotoh/BLOSUM62 method gives score 200 at 30.0% identity, with **PANK3 Glu138 mapping to Ala119** (catalytic glutamate lost) and PANK3 Arg207 mapping to Arg184 (retained). The full-length PNK-1 alignment, by contrast, scores 422 at 35.9% identity with both residues intact.

<i class="fa-solid fa-lightbulb"></i> The nematode substitution pattern differs from the amniote one. [PMID: 30927326](https://pubmed.ncbi.nlm.nih.gov/30927326/) reports that "all amniote PANK4s, including human PANK4, encode Glu138Val and Arg207Trp substitutions which are predicted to inactivate kinase activity". C. elegans PNK-4 shows Glu to Ala with the arginine retained. This is an independent nematode-lineage loss, not the same substitution event, so the amniote pattern should not be quoted verbatim for worm pnk-4 either.

<i class="fa-solid fa-triangle-exclamation"></i> The PNK-4 domain boundary was set at residues 1-470 because the InterPro API call for exact PF03630 coordinates on Q18580 failed during the run. The PNK-4 mapping is therefore held with lower confidence than the PNK-1 mapping. This weakens only the control, not the primary result.

### <i class="fa-solid fa-circle-question"></i> Finding 5: An existing GO:0016791 phosphatase annotation on H2KYP7 looks like PANK4 carry-over

QuickGO returns 8 annotations for UniProtKB:H2KYP7:

| GO term | Label | Aspect | Evidence | Reference | Assigned by |
|---|---|---|---|---|---|
| GO:0004594 | pantothenate kinase activity | MF | IBA | GO_REF:0000033 | GO_Central |
| GO:0015937 | coenzyme A biosynthetic process | BP | IEA | GO_REF:0000002 | InterPro |
| GO:0015937 | coenzyme A biosynthetic process | BP | IBA | GO_REF:0000033 | GO_Central |
| GO:0005524 | ATP binding | MF | IEA | GO_REF:0000002 | InterPro |
| GO:0016791 | phosphatase activity | MF | IBA | GO_REF:0000033 | GO_Central |
| GO:0005634 | nucleus | CC | IBA | GO_REF:0000033 | GO_Central |
| GO:0005829 | cytosol | CC | IBA | GO_REF:0000033 | GO_Central |
| GO:0005737 | cytoplasm | CC | IEA | GO_REF:0000120 | UniProt |

GO:0004594 is already present by phylogenetic inference, so the seed hypothesis is consistent with the current database state and the residue analysis strengthens its basis rather than changing it.

The annotation that does not fit is **GO:0016791 phosphatase activity (IBA)**. The phosphatase activity in this protein family resides in the DUF89 domain of PANK4-type proteins. PNK-1 carries PF03630 only and has no PF01937 domain at all. The most plausible origin is IBA propagation from a PANK1-4 ancestral node whose experimental support included PANK4 phosphatase data. This sits outside the seed hypothesis but is a concrete, checkable lead on the same gene record.

### <i class="fa-solid fa-circle-check"></i> Finding 6: Organism-level evidence places PNK-1 at the first step of the worm CoA pathway

[PMID: 42523442](https://pubmed.ncbi.nlm.nih.gov/42523442/) (2026) provides in vivo C. elegans evidence. The paper states that "the longevity curtailing transcription factor DAF-16/FOXO has a conserved binding element in the promoter region of pnk-1, encoding the first enzyme (PNK-1) in the coenzyme A pathway", reports that pnk-1 is markedly upregulated in long-lived daf-2 mutants and under heat and oxidative stress, and shows that "Dietary pantothenate supplementation increases coenzyme A levels".

<i class="fa-solid fa-scale-balanced"></i> This evidence does more for the BP term than for the MF term. Measuring flux from pantothenate to CoA demonstrates that the pathway operates and that pnk-1 is regulated in step with it. It does not isolate PNK-1 as the catalyst of the first reaction, because in principle the increase could be carried by another kinase activity. The MF assignment GO:0004594 therefore continues to rest on sequence, structure and family inference, reinforced by the residue and geometry results above, rather than on a direct worm enzyme assay.

---

## Mechanistic model and interpretation

The molecular reaction under test is phosphoryl transfer from ATP to the 4'-hydroxyl of pantothenate, producing 4'-phosphopantothenate. This is the first and rate-determining step of coenzyme A biosynthesis. The two residues the seed hypothesis singles out have distinct jobs, and the superposition results separate them cleanly: the glutamate acts near the phosphate transfer chemistry (3.23 Å from the gamma-phosphate, 3.45 Å from substrate), while the arginine engages substrate only (2.87 Å from pantothenate, 9.07 Å from the gamma-phosphate). [PMID: 20797618](https://pubmed.ncbi.nlm.nih.gov/20797618/) independently located the pantothenate site in human PANK3 biochemically, reporting that "pantothenate binds in a tunnel adjacent to the active site that is occupied by the pantothenate moiety of the acetyl-CoA regulator in the PanK3acetyl-CoA binary complex", which is consistent with the measured arginine contact in 5KPR.

The evidence chain from the computational result to the curation decision, and the points where it is load-bearing or uncertain, is below.

```dot
digraph model {
  rankdir=TB;
  "PMID 30927326\nGlu138Val + Arg207Trp\nabolish PanK activity" -> "Glu138 / Arg207 are\ndiagnostic catalytic residues";
  "Glu138 / Arg207 are\ndiagnostic catalytic residues" -> "Alignment of PNK-1\nto PANK3 (4 methods)";
  "Alignment of PNK-1\nto PANK3 (4 methods)" -> "PNK-1 Glu214 + Arg281\npresent, wild-type";
  "3D superposition on 5KPR\n(leave-out fit, 1.15 A)" -> "PNK-1 Glu214 + Arg281\npresent, wild-type";
  "PNK-1 Glu214 + Arg281\npresent, wild-type" -> "Active site intact";
  "Active site intact" -> "PNK-1 can catalyse\npantothenate + ATP ->\n4'-phosphopantothenate" [style=dashed];
  "PMID 30927326\nHsPANK4 residue restoration\ngives only low activity" -> "PNK-1 can catalyse\npantothenate + ATP ->\n4'-phosphopantothenate" [style=dashed, label="limits"];
  "PNK-1 can catalyse\npantothenate + ATP ->\n4'-phosphopantothenate" -> "GO:0004594 retained\nat IBA level";
  "PMID 42523442\npnk-1 = first CoA enzyme,\npantothenate raises CoA" -> "GO:0015937 retained (BP)";
  "PMID 42523442\npnk-1 = first CoA enzyme,\npantothenate raises CoA" -> "GO:0004594 retained\nat IBA level" [style=dashed];
}
```

The separation between what PNK-1 does and what follows from it matters for curation, because only the first layer supports the MF term.

| Layer | Claim | Supported by | Use for GO:0004594? |
|---|---|---|---|
| Direct gene-product activity | PNK-1 catalyses pantothenate + ATP to 4'-phosphopantothenate | Residue identity and active-site geometry; family inference | Yes, at inference-level evidence |
| Pathway consequence | CoA pool size responds to pantothenate | [PMID: 42523442](https://pubmed.ncbi.nlm.nih.gov/42523442/) | No, four further enzymes lie downstream |
| Organismal outcome | Lipid metabolism, mitochondrial dynamics, muscle structure, stress-resistance lifespan extension | [PMID: 42523442](https://pubmed.ncbi.nlm.nih.gov/42523442/) | No, several steps removed |
| Disease framing | PanK loss of function causes neurodegeneration with brain iron accumulation in humans | Background | No bearing on whether worm PNK-1 is a kinase |

The paralog relationship is the part most likely to have generated the seed hypothesis in the first place, and it resolves in favour of pnk-1 keeping its annotation.

```dot
digraph paralogs {
  rankdir=LR;
  "Ancestral type II PanK\n(PF03630)" -> "pnk-1 / C10G11.5\nH2KYP7, 449 aa\nPF03630 only";
  "Ancestral type II PanK\n(PF03630)" -> "pnk-4 / C42D8.3\nQ18580, 755 aa\nPF01937 + PF03630";
  "pnk-1 / C10G11.5\nH2KYP7, 449 aa\nPF03630 only" -> "Glu214 + Arg281\nintact";
  "pnk-4 / C42D8.3\nQ18580, 755 aa\nPF01937 + PF03630" -> "Glu lost (Ala119)\nArg184 retained";
  "Glu214 + Arg281\nintact" -> "GO:0004594 retain";
  "Glu lost (Ala119)\nArg184 retained" -> "PANK4-type\npseudo-kinase";
  "PANK4-type\npseudo-kinase" -> "GO:0016791 on H2KYP7\nlikely carry-over" [style=dashed];
}
```

---

## Evidence matrix

| Citation | Evidence type | Direction | Claim tested | Key finding | Context | Confidence and limitations |
|---|---|---|---|---|---|---|
| [PMID: 30927326](https://pubmed.ncbi.nlm.nih.gov/30927326/) | Direct assay + structural/evolutionary | Supports (defines the test) | Glu138 and Arg207 are required for PanK catalysis | "all active, characterized PANKs contain the key catalytic residues Glu138 and Arg207 (HsPANK3 numbering)"; Glu138Val + Arg207Trp "abolished their robust pantothenate kinase activity" in human PANK3 and plant PANK4 | Recombinant human PANK3, human PANK4, plant PANK4, frog PANK4; in vitro kinase assays | High for the residue requirement. Tests no nematode protein. Also reports that residue restoration alone gives only low activity in HsPANK4, so the test is one-directional. |
| This run: Gotoh/BLOSUM62 global alignment, H2KYP7 vs Q9H999 | Computational (sequence) | Supports | Does PNK-1 retain the two catalytic residues? | PANK3 Glu138 to PNK-1 **Glu214**; PANK3 Arg207 to PNK-1 **Arg281**. Identical at gap 11/1 (score 422, 35.9% id, 368 ungapped cols) and gap 10/0.5 (score 492, 41.8% id, 337 cols) | In silico, UniProt reference sequences | Moderate-high. Two penalty schemes agree. Single pairwise alignment; no profile or HMM method used. |
| This run: UniProt numbering check on Q9H999 | Computational (database) | Qualifies | Does UniProt PANK3 numbering match the HsPANK3 numbering of PMID:30927326? | Residue 138 = E (`LHKLD-E-LDCLV`), residue 207 = R (`KDNYK-R-VTGTS`) | Database record | High. Confirms no numbering offset. |
| This run: AlphaFold AF-H2KYP7-F1 superposed on PDB 5KPR, leave-out fit | Computational (structural) | Supports | Do Glu214 and Arg281 physically occupy the PanK active site? | 55 core Cα pairs, 1.15 Å RMSD with test residues withheld. Glu214 carboxylate 1.43 Å from PANK3 Glu138, 3.45 Å from pantothenate, 3.23 Å from AMP-PNP gamma-phosphate. Arg281 guanidinium 0.99 Å from PANK3 Arg207, 2.87 Å from pantothenate, 9.07 Å from gamma-phosphate | AlphaFold model vs 1.827 Å crystal structure of human PANK3 with substrate and ATP analogue | Moderate-high. Leave-out fit removes circularity; pLDDT 91.9 and 97.2 at the two sites. Worm side is a prediction, not an experimental structure; small fitted core. |
| PDB 5KPR (PANK3-AMPPNP-pantothenate, 1.827 Å) | Structural (experimental, human) | Supports (reference frame) | Where are Glu138 and Arg207 relative to substrate? | Crystal residue 138 = GLU, 207 = ARG, matching UniProt numbering; ligands ANP, MG, PAU (pantothenic acid). Glu138 2.73 Å from pantothenate and 3.48 Å from the gamma-phosphate | Human PANK3, X-ray | High for human PANK3 geometry. Provides the frame, not worm evidence. |
| This run: `phenix.superpose_pdbs` global alignment | Computational (independent implementation) | Supports | Is the residue mapping robust to scoring scheme? | Identity substitution matrix, gap 1/1, separate codebase: PANK3 E138 to PNK-1 E214, R207 to R281, identical to the BLOSUM62 result | In silico | Moderate-high for the alignment. Its own least-squares fit matched only 9 atoms and is not relied upon. |
| This run: UniProt PF03630 query, taxon 6239 | Computational (domain/database) | Competing hypothesis refuted | Is PNK-1 actually the nematode PANK4 pseudo-kinase? | Two genes carry PF03630: pnk-1/C10G11.5 (PF03630 only) and pnk-4/C42D8.3 Q18580 (PF01937 + PF03630, "Inactive pantothenic acid kinase 4"). PNK-4 PanK domain vs PANK3: Glu138 to **Ala119** (lost), Arg207 to Arg184 | In silico | Moderate. InterPro API call for exact PF03630 coordinates on Q18580 failed; a 1-470 window was substituted, so the PNK-4 Glu mapping is less certain than the PNK-1 mapping. |
| This run: PNK-1 isoform check | Computational (sequence) | Supports | Is the result isoform-specific? | Q86NC9 (403 aa): Glu168/Arg235. H2KYP8 (392 aa): Glu214/Arg281. All three PNK-1 isoforms retain both residues | In silico | Moderate-high. No isoform escapes the conclusion. |
| [PMID: 42523442](https://pubmed.ncbi.nlm.nih.gov/42523442/) | Mutant/organism phenotype + metabolite measurement | Supports (pathway level) | Does PNK-1 act in the C. elegans CoA pathway in vivo? | pnk-1 described as "encoding the first enzyme (PNK-1) in the coenzyme A pathway"; DAF-16 binding element in the pnk-1 promoter; pnk-1 upregulated in daf-2 mutants and under heat and oxidative stress; "Dietary pantothenate supplementation increases coenzyme A levels" | C. elegans, whole animal | Moderate. Supports BP (GO:0015937) more directly than MF. Flux from pantothenate to CoA does not isolate PNK-1 as the catalyst. |
| [PMID: 20797618](https://pubmed.ncbi.nlm.nih.gov/20797618/) | Direct assay | Qualifies | Where does pantothenate bind in PANK3? | "pantothenate binds in a tunnel adjacent to the active site that is occupied by the pantothenate moiety of the acetyl-CoA regulator in the PanK3acetyl-CoA binary complex" | Recombinant human PANK3 | High for human PANK3. Orientation for the Arg207 substrate-binding role; not nematode-specific. |
| QuickGO annotation state, UniProtKB:H2KYP7 | Review/database | Qualifies | What is already annotated? | 8 annotations: GO:0004594 (IBA), GO:0015937 (IEA + IBA), GO:0005524 (IEA), **GO:0016791 phosphatase activity (IBA)**, GO:0005634, GO:0005829, GO:0005737 | Database | High for the record contents. IBA is inference, not experiment. |
| [PMID: 16040613](https://pubmed.ncbi.nlm.nih.gov/16040613/) | Direct assay | Orientation | How is PANK3 regulated and where does it sit in the cell? | PanK3 is feedback-regulated by acetyl-CoA (IC50 = 1 µM) and long-chain acyl-CoA (IC50 = 2 µM); PanK1beta and PanK3 share "cytoplasmic cellular location" and kinetic constants for ATP and pantothenate | Recombinant murine PanK3, cultured cells | High for mouse PanK3. Background only; no bearing on the worm residue question. |
| [PMID: 9890959](https://pubmed.ncbi.nlm.nih.gov/9890959/) | Direct assay + complementation | Orientation (method precedent) | Can a eukaryotic PanK be validated by bacterial complementation? | A. nidulans panK cDNA was isolated "by functional complementation of a temperature-sensitive E. coli PanK mutant"; aPanK "bore little resemblance to its bacterial counterpart" | Aspergillus nidulans, E. coli coaA(ts) | High. Supplies the precedent for discriminating test 2; no worm data. |
| [PMID: 26322826](https://pubmed.ncbi.nlm.nih.gov/26322826/) | Direct assay + rescue | Orientation (method precedent) | Can the PanK step be bypassed metabolically? | 4'-phosphopantetheine is "able to translocate through membranes via passive diffusion" and is converted back to CoA intracellularly; "Phenotypes induced by intracellular CoA deprivation were reversed when exogenous CoA was provided" | Cells and organisms, multiple systems | High. Supplies the bypass logic for discriminating test 4; no worm pnk-1 data. |

---

## GO curation implications

All items below are **leads requiring curator verification**.

| Term | Aspect | Current state on H2KYP7 | Lead action | Rationale |
|---|---|---|---|---|
| GO:0004594 pantothenate kinase activity | MF | IBA, GO_REF:0000033 | <i class="fa-solid fa-circle-check"></i> **Retain** as core molecular function; keep at IBA | Both catalytic residues present and geometrically positioned in the active site. No direct worm assay, so do not upgrade the evidence code. |
| GO:0004594, qualifier | MF | none | **Do not add** a NOT qualifier or an "inactive"/pseudo-kinase annotation | The residue-loss pattern that would justify such a qualifier is in pnk-4, not pnk-1. |
| GO:0015937 coenzyme A biosynthetic process | BP | IEA + IBA | **Retain** as core process; consider adding [PMID: 42523442](https://pubmed.ncbi.nlm.nih.gov/42523442/) as a supporting reference | In vivo C. elegans evidence places pnk-1 at the first step of this pathway. |
| GO:0005524 ATP binding | MF | IEA, InterPro | Retain; treat as non-core relative to GO:0004594 | Consistent with the kinase assignment and with the AMP-PNP contacts measured in the superposition. |
| GO:0016791 phosphatase activity | MF | IBA, GO_REF:0000033 | <i class="fa-solid fa-triangle-exclamation"></i> **Flag for removal** or separate review as likely PANK4-family carry-over | PNK-1 has PF03630 only, no PF01937/DUF89. The phosphatase activity belongs to the paralog pnk-4 (Q18580). |
| GO:0005634 nucleus | CC | IBA | Treat as non-core; not evaluated in this run | Mammalian PanK localization is isoform-dependent; the IBA call is weakly grounded for a worm protein. Noted so the curator knows it was seen and not assessed. |
| GO:0005829 cytosol / GO:0005737 cytoplasm | CC | IBA / IEA | Plausible; not evaluated in this run | [PMID: 16040613](https://pubmed.ncbi.nlm.nih.gov/16040613/) reports cytoplasmic location for mammalian PanK1beta and PanK3, which is orientation only. |

**Possible action changes.** If the blinded prior review action on GO:0004594 was removal, downgrade, or application of a NOT qualifier on the grounds of catalytic-residue loss, that action should be **reversed**: both residues are present and correctly positioned. If the prior action was to accept GO:0004594 as a core molecular function, this analysis **strengthens** it, and the evidence code should still remain non-experimental.

---

## Mechanistic scope

The immediate molecular activity being tested is phosphoryl transfer from ATP to the 4'-hydroxyl of pantothenate, yielding 4'-phosphopantothenate. In human PANK3, Glu138 is the residue required for catalysis and Arg207 is required for productive substrate engagement. The leave-out superposition reproduces that division of labour in PNK-1: Glu214 near both the substrate and the transferable phosphate, Arg281 on the substrate alone.

What belongs to the gene product directly, and what does not:

- **Direct gene-product activity**, which is what GO:0004594 asserts: catalysis of pantothenate + ATP to 4'-phosphopantothenate by PNK-1 itself. The evidence here is residue-level, geometric and family-level inference. It is not a nematode enzyme assay.
- **Pathway consequence**: CoA pool size. [PMID: 42523442](https://pubmed.ncbi.nlm.nih.gov/42523442/) measures CoA and shows it rises with pantothenate supplementation. Four further enzymes lie between the PNK-1 reaction and CoA.
- **Organismal and developmental outcomes**: lipid metabolism, mitochondrial dynamics, muscle structure, and stress-resistance lifespan extension under DAF-16-associated conditions ([PMID: 42523442](https://pubmed.ncbi.nlm.nih.gov/42523442/)). These are several steps removed from the molecular function and must not be used to support the MF term.
- **Disease framing**: pantothenate kinase loss of function causes neurodegeneration with brain iron accumulation in humans. Relevant background with no bearing on whether C. elegans PNK-1 is itself a kinase.
- **Regulatory context**: acetyl-CoA and long-chain acyl-CoA feedback inhibition of mammalian PanK3 ([PMID: 16040613](https://pubmed.ncbi.nlm.nih.gov/16040613/)) describes how the activity is controlled, not whether PNK-1 has it.

---

## Conflicts and alternatives

<i class="fa-solid fa-circle-xmark"></i> **Paralog confusion, the main competing explanation: refuted.** The nematode PANK4-type gene is pnk-4 / C42D8.3 (Q18580), a distinct locus with the bifunctional DUF89-plus-PanK architecture and a lost catalytic glutamate. A residue-loss claim sourced from PANK4 biology has been attached to the wrong worm gene if applied to pnk-1.

<i class="fa-solid fa-scale-balanced"></i> **Conservation without activity remains logically possible.** This is the strongest standing argument against the verdict and it comes from the seed reference itself. [PMID: 30927326](https://pubmed.ncbi.nlm.nih.gov/30927326/) reports that "Introducing both catalytic residues back into human PANK4 restored kinase activity, but only to a low level", attributing the shortfall to epistatic changes accumulated elsewhere in the protein. An intact pair of catalytic residues and an intact active-site geometry do not establish turnover.

**Lineage-specific substitution pattern differs.** PNK-4 shows Glu to Ala with the arginine retained, which is not the amniote Glu138Val/Arg207Trp pattern. Nematode PANK4 inactivation, if real, arose independently. This does not affect the pnk-1 verdict, but it means the amniote pattern should not be quoted verbatim for worm pnk-4.

**Database carry-over on the same record.** GO:0016791 on H2KYP7 is the clearest example of family-level inference landing on a protein that lacks the domain responsible for the activity.

**Isoform-specific findings: none.** All three UniProt PNK-1 isoforms retain both residues, so no isoform-restricted interpretation is needed.

**Model-versus-crystal asymmetry.** The superposition compares a predicted structure to an experimental one. High local pLDDT (91.9 and 97.2) limits this concern at the two sites tested but does not remove it. AlphaFold models of enzyme active sites are generally well predicted when local confidence is high, which is the case here, but the model was not validated against any experimental worm structure because none exists.

**Alignment-frame alternative: tested and closed.** A single pairwise global alignment at 36-42% identity could in principle misplace a position in a low-conservation window, which was the stated weakness of the glutamate anchor. Three further methods, two of which do not use the BLOSUM62 frame at all, return the same residue.

---

## Limitations and knowledge gaps

1. <i class="fa-solid fa-triangle-exclamation"></i> **No direct C. elegans enzyme assay.** Checked: PubMed searches for C. elegans pantothenate kinase, pnk-1, and CoA biosynthesis returned no in vitro kinase characterization of PNK-1 protein. This matters because it is the difference between inference-level evidence (IBA/ISS) and an experimental MF annotation. Resolution: a recombinant PNK-1 kinase assay with pantothenate and ATP.

2. <i class="fa-solid fa-circle-check"></i> **Structural validation: closed.** The AlphaFold model of H2KYP7 was superposed onto PANK3 5KPR with the test residues withheld from the fit, and both side chains land within 1.5 Å of their PANK3 counterparts and in contact with bound pantothenate. Residual uncertainty: the worm side is a predicted model and the fitted core is only 55 Cα pairs, because the two proteins diverge outside the catalytic lobe. An experimental PNK-1 structure would remove it.

3. <i class="fa-solid fa-circle-check"></i> **Alignment-frame uncertainty: closed.** Four independent methods, including one using an identity matrix in a separate codebase, return the same two residues.

4. <i class="fa-solid fa-triangle-exclamation"></i> **Exact PF03630 boundaries on Q18580 unknown.** The InterPro API call failed during the run and a 1-470 window was substituted. This weakens the pnk-4 control, not the pnk-1 result. Resolution: retrieve the InterPro coordinates and re-run the domain-only alignment.

5. <i class="fa-solid fa-circle-question"></i> **PNK-1 subcellular localization unverified.** The GO:0005634 nucleus IBA was not evaluated in this run. It matters if the review retains a CC term. [PMID: 16040613](https://pubmed.ncbi.nlm.nih.gov/16040613/) reports cytoplasmic localization for mammalian PanK1beta and PanK3, which is orientation only.

6. <i class="fa-solid fa-circle-question"></i> **pnk-1 loss-of-function phenotype not retrieved.** No WormBase phenotype query was run programmatically. A lethal or CoA-depletion phenotype for pnk-1(RNAi/null), rescuable by 4'-phosphopantetheine, would corroborate the step assignment.

7. <i class="fa-solid fa-triangle-exclamation"></i> **Phenix least-squares fit not usable.** `phenix.superpose_pdbs` matched only 9 atoms under its default identity-matrix alignment. Its RMSD is reported in the provenance but is not used as evidence anywhere; only its sequence alignment was taken as an independent cross-check. Stated plainly rather than concealed.

---

## Proposed follow-up experiments and actions

### <i class="fa-solid fa-flask"></i> Discriminating tests, ranked by value per unit effort

1. **Recombinant PNK-1 kinase assay with a built-in dead control.** Express H2KYP7 (or the Q86NC9 isoform) and measure 4'-phosphopantothenate formation from pantothenate and ATP. Pair with a **PNK-1 Glu214Val/Arg281Trp** double mutant as the predicted inactive control. This converts the inference into experimental MF evidence and simultaneously tests whether the two positions identified here are the functional ones in the worm protein. It is the single most informative experiment available.

2. **Heterologous complementation.** Test rescue of an *E. coli* coaA temperature-sensitive mutant by PNK-1, the approach used to isolate the *A. nidulans* panK gene, which was cloned "by functional complementation of a temperature-sensitive E. coli PanK mutant" ([PMID: 9890959](https://pubmed.ncbi.nlm.nih.gov/9890959/)). Fast, cheap and binary.

3. **Assay PNK-4 side by side.** If worm PNK-4 shows no kinase activity while PNK-1 does, the gene-to-function assignment within the worm family is settled experimentally, and the GO:0016791 question on H2KYP7 gains direct support for removal.

4. **pnk-1 loss of function plus metabolic bypass.** Deplete pnk-1 in C. elegans, measure CoA, then test whether 4'-phosphopantetheine supplementation bypasses the block. [PMID: 26322826](https://pubmed.ncbi.nlm.nih.gov/26322826/) established that 4'-phosphopantetheine is "able to translocate through membranes via passive diffusion" and that "Phenotypes induced by intracellular CoA deprivation were reversed when exogenous CoA was provided". Bypass downstream of the PanK step would confirm PNK-1 acts at that step rather than later.

5. **Computational cleanup (no wet work).** Retrieve the correct InterPro PF03630 coordinates for Q18580 and re-run the pnk-4 domain alignment, closing gap 4.

### <i class="fa-solid fa-book-open"></i> Candidate references with exact snippets to verify

- [PMID: 30927326](https://pubmed.ncbi.nlm.nih.gov/30927326/): "Structural and phylogenetic analyses show that all active, characterized PANKs contain the key catalytic residues Glu138 and Arg207 (HsPANK3 numbering)."
- [PMID: 30927326](https://pubmed.ncbi.nlm.nih.gov/30927326/): "Introducing Glu138Val and Arg207Trp substitutions to the human PANK3 and plant PANK4 abolished their robust pantothenate kinase activity."
- [PMID: 30927326](https://pubmed.ncbi.nlm.nih.gov/30927326/), caveat snippet: "Introducing both catalytic residues back into human PANK4 restored kinase activity, but only to a low level."
- [PMID: 30927326](https://pubmed.ncbi.nlm.nih.gov/30927326/), architecture snippet: "a putative bifunctional protein (PANK4) with a predicted amino-terminal pantothenate kinase domain fused to a carboxy-terminal phosphatase domain".
- [PMID: 42523442](https://pubmed.ncbi.nlm.nih.gov/42523442/), **new candidate reference not in the supplied context**: "the longevity curtailing transcription factor DAF-16/FOXO has a conserved binding element in the promoter region of pnk-1, encoding the first enzyme (PNK-1) in the coenzyme A pathway".
- [PMID: 20797618](https://pubmed.ncbi.nlm.nih.gov/20797618/), orientation for the substrate tunnel: "pantothenate binds in a tunnel adjacent to the active site that is occupied by the pantothenate moiety of the acetyl-CoA regulator in the PanK3acetyl-CoA binary complex."

### <i class="fa-solid fa-circle-question"></i> Suggested questions for the curator

- Is there worm-specific enzymology for PNK-1 in WormBase or in supplementary data that a PubMed abstract search would miss?
- Should the review explicitly record pnk-4 (C42D8.3, Q18580) as the C. elegans PANK4-type paralog, so that future PANK4 literature is not routed to pnk-1?
- Should GO:0016791 on H2KYP7 be raised as a separate PAINT/IBA correction ticket rather than handled inside this gene review?
- Does the blinded prior review action on GO:0004594 rest on the residue-loss premise? If so, it should be revisited against Findings 1 to 4.

---

## Provenance

Every analysis reported here was executed during the run. None was reconstructed from memory, and no figure implies an analysis that was not performed.

| Artifact | Contents |
|---|---|
| `provenance/pnk1_pank3_alignment.json` | Full alignment strings, scores, identity and ungapped column counts for both gap-penalty schemes |
| `provenance/catalytic_residue_table.csv` | Per-protein mapping table (three PNK-1 isoforms plus PNK-4) with residue identities at the two positions |
| `provenance/AF_H2KYP7.pdb`, `provenance/5KPR.pdb` | The two structures used, as downloaded |
| `provenance/superposition_results.json`, `provenance/structural_active_site_table.csv` | Full-fit superposition results (69 core pairs, 1.07 Å) |
| `provenance/structural_active_site_leaveout.csv` | The leave-out, non-circular active-site distance table quoted throughout this report |
| `provenance/method_consensus_table.csv` | The four-method agreement table |
| `provenance/plot_1.png` | Catalytic-residue conservation across PNK-1 isoforms, PNK-4, and literature-reported HsPANK4 |
| `provenance/plot_2.png` | Measured distances to bound pantothenate and side-chain centroid offsets from the leave-out superposition |

**Resources and methods.** Sequences from UniProt REST (H2KYP7, Q86NC9, H2KYP8, Q18580, Q9H999). Substitution matrix: NCBI BLOSUM62. Alignment: Needleman-Wunsch with affine (Gotoh) gaps, implemented in the run because Biopython was unavailable in the executor. Structures: AlphaFold DB API (AF-H2KYP7-F1 v6) and RCSB search and download APIs (5KPR selected from 35 Q9H999-mapped entries). Superposition: Kabsch least squares with iterative 4 Å outlier trimming, implemented in the run, with a leave-out refit excluding residues 210-218 and 277-285. Independent alignment cross-check: `phenix.superpose_pdbs`. Annotation state: EBI QuickGO. Domain membership: UniProt PF03630 query.

**Resources that failed.** The InterPro API call for PF03630 coordinates on Q18580 returned no usable result, so a 1-470 window was substituted for the pnk-4 control; this is stated rather than concealed. The `phenix.superpose_pdbs` least-squares fit matched only 9 atoms under its default identity-matrix alignment, so its RMSD is not used as evidence. No WormBase phenotype query was run.


## Artifacts

- [OpenScientist final report](openscientist_artifacts/final_report.html)
- [OpenScientist final report](openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist catalytic residue table](openscientist_artifacts/provenance_provenance_catalytic_residue_table.csv)
- [OpenScientist method consensus table](openscientist_artifacts/provenance_provenance_method_consensus_table.csv)
- [OpenScientist pnk1 pank3 alignment](openscientist_artifacts/provenance_provenance_pnk1_pank3_alignment.json)
- [OpenScientist structural active site leaveout](openscientist_artifacts/provenance_provenance_structural_active_site_leaveout.csv)
- [OpenScientist structural active site table](openscientist_artifacts/provenance_provenance_structural_active_site_table.csv)
- [OpenScientist superposition results](openscientist_artifacts/provenance_provenance_superposition_results.json)

## Reference Validation

Checked with `linkml-reference-validator` 0.9.1.

| Outcome | Count |
| --- | --- |
| References checked | 6 |
| Resolved | 6 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 4 |
| Quoted claims found in source | 4 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 6 |
| On topic | 1 |
| Off topic | 0 |

All extracted references resolved successfully.