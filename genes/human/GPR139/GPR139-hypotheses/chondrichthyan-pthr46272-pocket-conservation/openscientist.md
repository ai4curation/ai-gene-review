---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-24T08:08:08.520590'
end_time: '2026-12-24T08:08:09.838648'
duration_seconds: 1.32
template_file: templates/gene_hypothesis_deep_research.md
template_variables:
  organism: human
  gene: GPR139
  gene_symbol: GPR139
  uniprot_accession: Q6DWJ6
  taxon_id: NCBITaxon:9606
  taxon_label: Homo sapiens
  focus_type: free_text
  hypothesis_slug: chondrichthyan-pthr46272-pocket-conservation
  hypothesis_text: The orthosteric ligand-binding pocket of human GPR139 (Q6DWJ6),
    including the arginine at position 6x51 that is unusual among class A GPCRs, is
    conserved in the chondrichthyan (shark, ray and chimaera) members of PANTHER family
    PTHR46272 / InterPro IPR052477.
  term_context: '- Human GPR139 is activated by the free aromatic L-amino acids L-tryptophan
    and L-phenylalanine at EC50 values of 30-300 micromolar, and cryo-EM structures
    of the agonist-bound receptor in complex with heterotrimeric G protein are available.

    - PANTHER family PTHR46272, integrated as InterPro IPR052477, contains GPR139
    and its paralogue GPR142. UniProt currently holds 69 chondrichthyan members of
    the family, all of them unreviewed TrEMBL entries from three proteomes (Callorhinchus
    milii, Scyliorhinus torazame, Chiloscyllium punctatum).

    - Scope the analysis to this single question. Retrieve the chondrichthyan family
    members, align them to human GPR139, and report position-by-position conservation
    of the orthosteric pocket residues, contrasting it with the mammalian members.
    State whether the pocket is conserved, degenerate, or diversified, and what that
    implies about the ligands these receptors bind. Do not attempt a broader characterisation
    of the family.'
  reference_context: '- PMID:34916631

    - PMID:26349500'
  source_file: genes/human/GPR139/GPR139-ai-review.yaml
  source_selector: free-text
  source_context_yaml: "hypothesis: The orthosteric ligand-binding pocket of human\
    \ GPR139 (Q6DWJ6), including the arginine at\n  position 6x51 that is unusual\
    \ among class A GPCRs, is conserved in the chondrichthyan (shark, ray and\n  chimaera)\
    \ members of PANTHER family PTHR46272 / InterPro IPR052477.\nfocus_type: free_text\n\
    context:\n- Human GPR139 is activated by the free aromatic L-amino acids L-tryptophan\
    \ and L-phenylalanine at EC50\n  values of 30-300 micromolar, and cryo-EM structures\
    \ of the agonist-bound receptor in complex with heterotrimeric\n  G protein are\
    \ available.\n- PANTHER family PTHR46272, integrated as InterPro IPR052477, contains\
    \ GPR139 and its paralogue GPR142.\n  UniProt currently holds 69 chondrichthyan\
    \ members of the family, all of them unreviewed TrEMBL entries\n  from three proteomes\
    \ (Callorhinchus milii, Scyliorhinus torazame, Chiloscyllium punctatum).\n- Scope\
    \ the analysis to this single question. Retrieve the chondrichthyan family members,\
    \ align them to\n  human GPR139, and report position-by-position conservation\
    \ of the orthosteric pocket residues, contrasting\n  it with the mammalian members.\
    \ State whether the pocket is conserved, degenerate, or diversified, and\n  what\
    \ that implies about the ligands these receptors bind. Do not attempt a broader\
    \ characterisation\n  of the family.\nreference_id:\n- PMID:34916631\n- PMID:26349500"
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
provider_job_id: 7fb4ae70-c2a1-4428-b09d-1894c5ae8ee4
provider_job_url: https://www.openscientist.io/job/7fb4ae70-c2a1-4428-b09d-1894c5ae8ee4
run_metadata:
  job_id: 7fb4ae70-c2a1-4428-b09d-1894c5ae8ee4
citation_count: 15
reference_validation:
  total_references: 15
  verified: 15
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 15
  on_topic: 6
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
- filename: provenance_ann.tsv
  path: openscientist_artifacts/provenance_ann.tsv
  media_type: text/tab-separated-values
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist ann
- filename: provenance_c.tsv
  path: openscientist_artifacts/provenance_c.tsv
  media_type: text/tab-separated-values
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist c
- filename: provenance_all_sequences_annotated.csv
  path: openscientist_artifacts/provenance_all_sequences_annotated.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist all sequences annotated
- filename: provenance_chondrichthyan_annotation_merged.csv
  path: openscientist_artifacts/provenance_chondrichthyan_annotation_merged.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist chondrichthyan annotation merged
- filename: provenance_class_a_6x51_distribution.csv
  path: openscientist_artifacts/provenance_class_a_6x51_distribution.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist class a 6x51 distribution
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
- filename: provenance_gpr139_data.json
  path: openscientist_artifacts/provenance_gpr139_data.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gpr139 data
- filename: provenance_ncbi_chondrichthyan_gpr139_pocket.csv
  path: openscientist_artifacts/provenance_ncbi_chondrichthyan_gpr139_pocket.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist ncbi chondrichthyan gpr139 pocket
- filename: provenance_ncbi_chondrichthyan_pocket_per_position.csv
  path: openscientist_artifacts/provenance_ncbi_chondrichthyan_pocket_per_position.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist ncbi chondrichthyan pocket per position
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
- filename: provenance_pocket_consensus_residues.csv
  path: openscientist_artifacts/provenance_pocket_consensus_residues.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist pocket consensus residues
- filename: provenance_pocket_conservation_by_group.csv
  path: openscientist_artifacts/provenance_pocket_conservation_by_group.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist pocket conservation by group
- filename: provenance_pocket_residues_per_sequence.csv
  path: openscientist_artifacts/provenance_pocket_residues_per_sequence.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist pocket residues per sequence
- filename: provenance_vertebrate_outgroup_3x36.csv
  path: openscientist_artifacts/provenance_vertebrate_outgroup_3x36.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist vertebrate outgroup 3x36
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
- **Gene directory:** GPR139
- **Gene symbol:** GPR139
- **UniProt accession:** Q6DWJ6

## Focus

- **Focus type:** free_text
- **Hypothesis slug:** chondrichthyan-pthr46272-pocket-conservation
- **Source file:** genes/human/GPR139/GPR139-ai-review.yaml
- **Source selector:** free-text

## Seed Hypothesis

The orthosteric ligand-binding pocket of human GPR139 (Q6DWJ6), including the arginine at position 6x51 that is unusual among class A GPCRs, is conserved in the chondrichthyan (shark, ray and chimaera) members of PANTHER family PTHR46272 / InterPro IPR052477.

## Term and Decision Context

- Human GPR139 is activated by the free aromatic L-amino acids L-tryptophan and L-phenylalanine at EC50 values of 30-300 micromolar, and cryo-EM structures of the agonist-bound receptor in complex with heterotrimeric G protein are available.
- PANTHER family PTHR46272, integrated as InterPro IPR052477, contains GPR139 and its paralogue GPR142. UniProt currently holds 69 chondrichthyan members of the family, all of them unreviewed TrEMBL entries from three proteomes (Callorhinchus milii, Scyliorhinus torazame, Chiloscyllium punctatum).
- Scope the analysis to this single question. Retrieve the chondrichthyan family members, align them to human GPR139, and report position-by-position conservation of the orthosteric pocket residues, contrasting it with the mammalian members. State whether the pocket is conserved, degenerate, or diversified, and what that implies about the ligands these receptors bind. Do not attempt a broader characterisation of the family.

## Reference Context

- PMID:34916631
- PMID:26349500

## Source Context YAML

```yaml
hypothesis: The orthosteric ligand-binding pocket of human GPR139 (Q6DWJ6), including the arginine at
  position 6x51 that is unusual among class A GPCRs, is conserved in the chondrichthyan (shark, ray and
  chimaera) members of PANTHER family PTHR46272 / InterPro IPR052477.
focus_type: free_text
context:
- Human GPR139 is activated by the free aromatic L-amino acids L-tryptophan and L-phenylalanine at EC50
  values of 30-300 micromolar, and cryo-EM structures of the agonist-bound receptor in complex with heterotrimeric
  G protein are available.
- PANTHER family PTHR46272, integrated as InterPro IPR052477, contains GPR139 and its paralogue GPR142.
  UniProt currently holds 69 chondrichthyan members of the family, all of them unreviewed TrEMBL entries
  from three proteomes (Callorhinchus milii, Scyliorhinus torazame, Chiloscyllium punctatum).
- Scope the analysis to this single question. Retrieve the chondrichthyan family members, align them to
  human GPR139, and report position-by-position conservation of the orthosteric pocket residues, contrasting
  it with the mammalian members. State whether the pocket is conserved, degenerate, or diversified, and
  what that implies about the ligands these receptors bind. Do not attempt a broader characterisation
  of the family.
reference_id:
- PMID:34916631
- PMID:26349500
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

# Chondrichthyan conservation of the GPR139 orthosteric pocket

**Gene:** human GPR139, UniProt Q6DWJ6, NCBITaxon:9606
**Hypothesis slug:** `chondrichthyan-pthr46272-pocket-conservation`
**Source:** `genes/human/GPR139/GPR139-ai-review.yaml`, selector `free-text`
**Focus type:** free_text
**Reference context:** [PMID: 34916631](https://pubmed.ncbi.nlm.nih.gov/34916631/), [PMID: 26349500](https://pubmed.ncbi.nlm.nih.gov/26349500/)

**Seed hypothesis as written:** "The orthosteric ligand-binding pocket of human GPR139 (Q6DWJ6), including the arginine at position 6x51 that is unusual among class A GPCRs, is conserved in the chondrichthyan (shark, ray and chimaera) members of PANTHER family PTHR46272 / InterPro IPR052477."

---

## Summary

The biological claim in the hypothesis holds, and the sequence set it names does not. Those two statements together give the verdict: **partially supported**.

The orthosteric pocket of GPR139 was defined directly from the cryo-EM structure 7VUH ([PMID: 34916631](https://pubmed.ncbi.nlm.nih.gov/34916631/)) as the 15 receptor residues within 4.5 Å of the bound agonist, plus two mutagenesis-validated residues just outside that shell, giving 17 positions. R244 at generic position 6.51x51 is the closest contact at 2.61 Å. Across 31 GPR139 orthologs retrieved from NCBI for 25 cartilaginous fish species, covering all three chondrichthyan lineages (2 Holocephali, 17 Selachii, 11 Batoidea), 14 of those 17 positions are invariant with human GPR139 and R6.51 is present in 31 of 31. The pocket is more conserved than the protein that carries it: mean identity 90.7% at the 17 positions against 82.3% over the full 353 residues, a paired difference of +8.5 percentage points (bootstrap 95% CI 7.5 to 9.5), one-sided Wilcoxon signed-rank p = 1.8e-06, Cohen dz = 3.09, n = 28 sequences with greater than 95% coverage. That is the signature of continued purifying selection on a ligand site, held across roughly 450 million years. The pocket is **conserved**, and it is neither degenerate nor diversified.

Two things qualify the result. First, the 69 chondrichthyan UniProt entries in PTHR46272 named in the seed context are not 69 GPR139-like receptors. PANTHER subfamily assignment splits them into SF3 (GPR139) n=2, SF1 (GPR142) n=3, SF4 n=2, SF5 n=4 and SF6 n=58. The 58 SF6 entries average 16.1% identity across the 17 pocket positions, carry R6.51 in 3.9%, and retain only W6.48 (90.2%), which is the universal class A toggle-switch tryptophan and carries no family information. None of the 69 falls in UniRef50_Q6DWJ6 or UniRef50_Q7Z601, and when five long SF6 representatives were searched against 773 human reviewed class A GPCRs their best hits were olfactory receptors, MRGPRE, taste 2 receptors and MC2R, with GPR139 ranking 50th, 115th, 140th and 206th. Read literally over the 69 entries the hypothesis is false; read over genuine chondrichthyan GPR139 orthologs it is true. Second, R6x51 is a PTHR46272 family signature. It is genuinely rare in class A (3 of 288 human receptors at 1.0%, where 6x51 is Tyr in 36.1% and Phe in 29.9%), but the three arginine receptors are GPR139, GPR142 and NPY6R, so R6.51 marks the family and does not resolve GPR139 from its paralog.

The ligand implication is that chondrichthyan GPR139 orthologs bind free aromatic L-amino acids. All four residues whose mutation abolishes human GPR139 activation (F3.33, H5.43, W6.48, N7.38; [PMID: 28442765](https://pubmed.ncbi.nlm.nih.gov/28442765/)) are invariant across the 30 full-coverage orthologs. The one systematic difference, I3.36 to N in 30 of 30 chondrichthyans, is the residue carried natively by GPR142, which is itself activated by L-Trp and L-Phe and by no other proteinogenic amino acid ([PMID: 27322810](https://pubmed.ncbi.nlm.nih.gov/27322810/)). That substitution therefore does not argue against aromatic amino acid recognition. The prediction has never been tested in any cartilaginous fish, so it remains inference built on a direct sequence result.

---

## Executive judgment

<i class="fa-scale-balanced"></i> **Verdict: partially supported.**

| Component of the hypothesis | Verdict | Basis |
|---|---|---|
| The pocket is conserved in chondrichthyan GPR139 orthologs | <i class="fa-solid fa-circle-check"></i> Supported | 14/17 positions invariant across 25 species; pocket 90.7% vs backbone 82.3%, paired Wilcoxon p = 1.8e-06 |
| R6x51 is unusual among class A GPCRs | <i class="fa-solid fa-circle-check"></i> Supported | 3 of 288 human class A receptors (1.0%); 6x51 is normally Tyr or Phe (66.0%) |
| R6x51 is conserved in chondrichthyans | <i class="fa-solid fa-circle-check"></i> Supported | Arginine in 31 of 31 orthologs across chimaeras, sharks and rays |
| The pocket is conserved in "the chondrichthyan members of PTHR46272" | <i class="fa-solid fa-circle-xmark"></i> Refuted as worded | 58 of 69 are SF4/5/6 with 16.1% mean pocket identity and R6.51 in 3.9% |
| R6x51 conservation identifies GPR139 specifically | <i class="fa-solid fa-circle-xmark"></i> Refuted | Shared with GPR142 (R6.51 in 98.8% of 169 mammalian SF1 sequences) |
| The pocket is degenerate or diversified in true orthologs | <i class="fa-solid fa-circle-xmark"></i> Refuted | Pocket more conserved than the scaffold, with a positive paired difference in essentially every species |
| Chondrichthyan GPR139 binds aromatic L-amino acids | <i class="fa-solid fa-circle-question"></i> Inference, untested | Four mutagenesis-validated residues invariant; the one systematic substitution (N3.36) is the GPR142 residue, and GPR142 binds L-Trp and L-Phe |

The most important caveats are three. The pocket was defined from a receptor bound to the synthetic surrogate agonist JNJ-63533054, not to L-Trp, so the 17 positions are a surrogate-defined approximation of the natural ligand site. No chondrichthyan GPR139 ortholog has ever been expressed or assayed, so the ligand claim is a prediction. Most of the 31 NCBI sequences are genome-derived predictions rather than cDNA-validated proteins, although consistency across 25 species makes systematic exon-boundary error unlikely.

---

## Key findings

### 1. The pocket, defined directly from cryo-EM, places R6.51 as the closest agonist contact

PDB 7VUH (human GPR139 chimera chain R in complex with heterotrimeric G protein, [PMID: 34916631](https://pubmed.ncbi.nlm.nih.gov/34916631/)) was downloaded and parsed, and minimum heavy-atom distances were computed from the bound agonist 7ZQ to every receptor residue. Fifteen residues lie within 4.5 Å: R244 at 2.61 Å, W166 2.89, H251 3.05, S267 3.29, N271 3.40, F109 3.42, W241 3.43, I80 3.48, I169 3.52, M247 3.63, L275 3.77, A274 3.79, I112 4.01, I248 4.09 and F85 4.21. Two residues sit just outside the shell but are required for activation in the mutagenesis study of [PMID: 28442765](https://pubmed.ncbi.nlm.nih.gov/28442765/): E108 at 4.73 Å and H187 at 4.94 Å. Including them gives the 17-position pocket used throughout. Chain R author numbering matches Q6DWJ6 numbering exactly at 281 of 282 modelled residues, the single mismatch arising from the xylanase fusion junction, so positions can be transferred between structure and UniProt without an offset.

GPCRdb generic numbers were retrieved for entry `gp139_human` and assigned: I80 2.57x57, F85 2.62x62, E108 3.32x32, F109 3.33x33, I112 3.36x36, W166 and I169 in ECL2 (no generic number), H187 5.42x43, W241 6.48x48, R244 6.51x51, M247 6.54x54, I248 6.55x55, H251 6.58x58, S267 7.35x34, N271 7.39x38, A274 7.42x41, L275 7.43x42.

<i class="fa-triangle-exclamation"></i> The ligand in 7VUH is 7ZQ, that is JNJ-63533054, the selective small-molecule agonist identified in the deorphanisation paper ([PMID: 26349500](https://pubmed.ncbi.nlm.nih.gov/26349500/): "a high-throughput screening campaign led to the identification of a selective small-molecule agonist [JNJ-63533054, (S)-3-chloro-N-(2-oxo-2-((1-phenylethyl)amino)ethyl) benzamide]"). No structure of GPR139 bound to L-Trp or L-Phe exists in any species. The functional link between the surrogate site and the natural ligand site comes from mutagenesis, which showed that the reference agonists and the amino acids share a common binding site ([PMID: 28442765](https://pubmed.ncbi.nlm.nih.gov/28442765/)).

### 2. PANTHER PTHR46272 is over-inclusive in Chondrichthyes

All 69 chondrichthyan UniProt entries in PTHR46272 were retrieved (48 *Callorhinchus milii*, 11 *Scyliorhinus torazame*, 10 *Chiloscyllium punctatum*, all unreviewed TrEMBL) and aligned to Q6DWJ6 with a hand-implemented Needleman-Wunsch global aligner (BLOSUM62, gap open 11, gap extend 1), validated by self-alignment and by reproducing a GPR139 to GPR142 identity of 42.2%.

| PANTHER subfamily | n | Median full-length identity to Q6DWJ6 | Mean identity across the 17 pocket positions | R6.51 present |
|---|---|---|---|---|
| SF3 (GPR139) | 2 | 63.3% (43.6-83.0) | 94.1% | 2/2 |
| SF1 (GPR142) | 3 | 45.6% (40.8-45.9) | 74.5% | 3/3 |
| SF4 + SF5 + SF6 | 64 (51 passing coverage filter) | SF6 23.2% (13.6-27.2), SF5 7.9% | 16.1% | 3.9% |

The only well-conserved pocket position among the SF4/5/6 entries is W241 (6.48x48) at 90.2%, which is the universal class A toggle-switch tryptophan and so is uninformative about family membership. A reciprocal test aligned five long SF6 representatives against 773 human reviewed class A GPCRs of 250 to 600 residues. Their best human hits were olfactory receptors, MRGPRE, taste 2 receptors and MC2R at 25.7 to 27.3% identity, while Q6DWJ6 ranked 50th, 115th, 140th and 206th at 21.5 to 24.1%. None of the 69 entries is a member of UniRef50_Q6DWJ6 (174 members) or UniRef50_Q7Z601 (36 members). The one credible full-length ortholog, A0A4W3I4V1, sits instead in UniRef50_Q80UC8, the mouse Gpr139 cluster.

The statement in the seed context that UniProt holds 69 chondrichthyan members of PTHR46272 is true as a database fact and misleading as a biological one. Any conservation statistic computed over all 69 entries would report the pocket as degenerate, which is an artifact of automatic family assignment on unreviewed predictions.

{{figure:plot_1.png|caption=Pocket conservation across the five PTHR46272 groups. The chondrichthyan and mammalian GPR139 (SF3) and GPR142 (SF1) groups conserve the pocket at 63.8 to 94.1% mean identity, while the 51 chondrichthyan SF4/SF5/SF6 entries retain only W6.48, the universal class A toggle-switch tryptophan.}}

### 3. The pocket is conserved across 25 cartilaginous fish species, with R6.51 invariant

Because the three UniProt proteomes contain only one full-length GPR139 ortholog, the test was extended through NCBI Protein. The query `GPR139 AND Chondrichthyes[Organism]` returned 31 proteins from 25 species: 2 Holocephali (*Callorhinchus milii*, *Hydrolagus colliei*), 17 Selachii (including *Carcharodon carcharias*, *Rhincodon typus*, *Cetorhinus maximus*, *Heptranchias perlo*, *Heterodontus francisci*, *Pristiophorus japonicus*, *Somniosus microcephalus*, *Scyliorhinus canicula* and *S. torazame*, *Mustelus asterias*, *Chiloscyllium* spp., *Hemiscyllium ocellatum*, *Carcharhinus amblyrhynchos*) and 11 Batoidea (*Amblyraja radiata*, *Leucoraja erinaceus*, *Raja brachyura*, *Rhinoraja longicauda*, *Pristis pectinata*, *Hypanus sabinus*, *Hemitrygon akajei*, *Mobula birostris*, *Mobula hypostoma*).

Full-length identity to Q6DWJ6 is 77.9 to 84.4% (mean 82.0%) for the 30 sequences with at least 89% coverage. Mean identity across the 17 pocket positions is 91.0%. Fourteen positions are invariant at 100%: I2.57, F2.62, E3.32, F3.33, W(ECL2 166), I(ECL2 169), H5.43, W6.48, R6.51, M6.54, I6.55, S7.35, N7.38 and A7.42. R244 (6.51x51) is arginine in 30 of 30 full-coverage sequences and in the single partial isoform, that is 31 of 31. Three positions vary: 3.36 is asparagine in 30 of 30 against human isoleucine, 6.58 is His in 25 and Tyr in 5, and 7.43 is Leu in 19 and Phe in 11. Mean pocket identity by clade is 94.1% in Holocephali, 92.4% in Selachii and 88.2% in Batoidea, so the conservation is not driven by one well-assembled genome.

{{figure:plot_3.png|caption=Pocket residue matrix for 30 chondrichthyan GPR139 orthologs across chimaeras, sharks and rays. Fourteen of 17 positions are invariant with human GPR139; 3.36 is asparagine in all 30, 6.58 is His in 25 and Tyr in 5, and 7.43 is Leu in 19 and Phe in 11.}}

### 4. The pocket is under stronger purifying selection than the rest of the receptor

Raw identity percentages do not distinguish a conserved pocket from a conserved protein. The comparison that does is paired, within each sequence. For the 28 orthologs with greater than 95% coverage of Q6DWJ6, mean identity is 82.3% over the full 353 residues and 90.7% over the 17 pocket positions. The paired difference is +8.5 percentage points with a bootstrap 95% CI of 7.5 to 9.5, one-sided Wilcoxon signed-rank W = 406, p = 1.8e-06, Cohen dz = 3.09. A non-parametric test was used because the differences are small, bounded and skewed, and the sign is positive in essentially every species, so the conclusion does not rest on a normality assumption.

The 17 positions were chosen from the structure before any comparison was made, so the test is not circular. The contrast with the 58 SF4/5/6 entries, whose pocket identity (16.1%) falls below their already low full-length identity, shows that the direction of the effect is specific to true orthologs.

{{figure:plot_5.png|caption=Left, per-position identity to human GPR139 for the 30 chondrichthyan GPR139 orthologs against the 58 chondrichthyan PTHR46272:SF4/5/6 UniProt entries. Right, paired comparison of pocket identity against full-length identity for the 28 orthologs with greater than 95% coverage: the pocket is 8.5 percentage points more conserved than the receptor as a whole, one-sided Wilcoxon p = 1.8e-06.}}

### 5. R6x51 is rare in class A, and it is a family signature rather than a GPR139 marker

The GPCRdb class A TM6 alignment for *Homo sapiens* was retrieved for 288 receptors. The 6x51 column was located by mapping GPR139 residue 244 through its ungapped TM6 segment (residues 220-254, `GYSTGKTTAILFTITSIFATLWAPRIIMILYHLYG`, column 38). The residue distribution at 6x51 is Tyr 104 (36.1%), Phe 86 (29.9%), Leu 30 (10.4%), Ile 15 (5.2%), Val 11 (3.8%), His 9 (3.1%), Ser 8 (2.8%), Asn 7 (2.4%), Glu 4 (1.4%), Arg 3 (1.0%), Gly 3, Met 3, Cys 3, Thr 1, Ala 1, with no gaps. The three arginine receptors are GPR139, GPR142 and NPY6R.

{{figure:plot_4.png|caption=Residue distribution at generic position 6x51 across 288 human class A GPCRs from the GPCRdb TM6 alignment. Position 6x51 is aromatic in 66.0% of receptors; arginine occurs in 3, that is GPR139, GPR142 and NPY6R.}}

The seed hypothesis is quantitatively correct to call R6x51 unusual. Two of the three arginine receptors are the PTHR46272 pair, so R6x51 is effectively family-restricted in the human receptorome. Human GPR142 (Q7Z601) is 42.2% identical to GPR139 over the GPR139 length yet matches the human residue at 13 of 17 pocket positions, including R244 (6.51x51), W241 (6.48x48), N271 (7.39x38), H187 (5.42x43), E108 (3.32x32), F109 (3.33x33), W166 (ECL2), H251 (6.58x58) and A274 (7.42x41). Across 169 mammalian SF1 sequences R6.51 is conserved in 98.8%. The branch-discriminating positions are 3.36 (Asn in 96% of SF1 against Ile in 93% of SF3), 6.54 (Val 98% against Met 82%), 7.35x34 (Leu 97% against Ser 80%) and 7.43x42 (Met 98% against Leu 98%), with ECL2 position 169 Val in 92% of SF1 against Ile in 84% of SF3. The three chondrichthyan SF1 entries reproduce the GPR142 signature exactly at 3.36, 6.54 and 7.35. R6.51 conservation therefore supports a shared aromatic amino acid binding mode across the family and cannot be used on its own to assign a sequence as a GPR139 ortholog.

### 6. N3.36 is the GPR142 residue and is compatible with aromatic amino acid binding

Position 3.36 (human I112, 4.01 Å from the agonist in 7VUH) is asparagine in 30 of 30 full-coverage chondrichthyan orthologs and in 96% of 169 mammalian SF1 (GPR142) sequences, and isoleucine in 93% of 172 mammalian SF3 (GPR139) sequences. An outgroup check across 12 further vertebrate GPR139 orthologs found I3.36 in all 11 Osteichthyes sampled (*Latimeria chalumnae*, *Danio rerio*, *Lepisosteus oculatus*, *Erpetoichthys calabaricus*, *Oryzias latipes*, *Xenopus tropicalis*, *Gallus gallus*, *Anolis carolinensis*, *Monodelphis domestica*, *Ornithorhynchus anatinus*, *Mus musculus*) and N3.36 in the hagfish *Eptatretus burgeri* (43.1% identity to Q6DWJ6). R6.51 is present in all 12. That places the I3.36 substitution on the Osteichthyes stem and identifies N3.36 as the likely ancestral state.

The interpretive point is that N3.36 does not predict a change of ligand class. Human GPR142 carries N3.36 natively and is a selective aromatic amino acid receptor: [PMID: 27322810](https://pubmed.ncbi.nlm.nih.gov/27322810/) reports "we show that in addition to L-Tryptophan, GPR142 signaling is also activated by L-Phenylalanine but not by other naturally occurring amino acids", and Gpr142-null mice lose Trp-stimulated insulin and incretin secretion. In native human tissue, [PMID: 39441374](https://pubmed.ncbi.nlm.nih.gov/39441374/) found that in duodenal organoid K cells "tryptophan and phenylalanine stimulated secretion by 2.8- and 2.1-fold, respectively", with a CASR/GPR142 double knockout needed to blunt the response. Position 3.36 was also not among the residues whose mutation abolished GPR139 activation: [PMID: 28442765](https://pubmed.ncbi.nlm.nih.gov/28442765/) reports that "residues F1093×33, H1875×43, W2416×48 and N2717×38, but not E1083×32, are highly important for the activation of GPR139", and all four of those are invariant across the 30 chondrichthyan orthologs.

### 7. The AlphaFold superposition is uninformative and is reported so it is not mistaken for an untested avenue

<i class="fa-solid fa-circle-xmark"></i> AF-A0A4W3I4V1-F1 (mean pLDDT 71.7, mean pLDDT at the 17 pocket residues 78.4) was superposed on 7VUH chain R. `phenix.superpose_pdbs` over 405 matched backbone atoms gives RMSD 3.04 Å at 85.8% sequence identity over the aligned region. A Kabsch fit on 245 C-alpha pairs (residues 55-299) gives 3.81 Å, and a local fit on the 17 pocket C-alphas gives 3.54 Å. The deviation is concentrated in ECL2 and TM5: I169 C-alpha 10.2 Å at pLDDT 50.4, H187 5.9 Å at pLDDT 71.2, W166 4.5 Å at pLDDT 58.9. Excluding those three, the remaining 14 pocket residues agree to 0.88 to 2.66 Å at C-alpha and 1.18 to 4.57 Å at the side-chain tip, with R244 at 2.55 Å C-alpha and 2.69 Å at CZ.

7VUH is an agonist- and G-protein-bound active state while the AlphaFold model is a single unconstrained prediction, and the largest deviations fall on loop residues with pLDDT below 60. The comparison adds nothing beyond the sequence alignment and should not be cited as support or as refutation. Conservation of the pocket in the elephant shark ortholog rests on sequence evidence alone.

{{figure:plot_2.png|caption=Kabsch superposition of the Callorhinchus milii GPR139 AlphaFold model onto human GPR139 from 7VUH. Pocket backbone deviations are concentrated at ECL2 residues W166 and I169 and at H187, all of which have low model confidence, so the 3.0 to 3.9 Å spread reflects activation state and prediction uncertainty.}}

---

## Mechanistic model

The chain of reasoning runs from a measured structure to a prediction, and the status of each link differs.

```dot
digraph model {
  rankdir=TB;
  "Cryo-EM 7VUH\nagonist 7ZQ bound" -> "17-residue\northosteric pocket\nR6.51 at 2.61 A";
  "Mutagenesis\nF3.33 H5.43 W6.48 N7.38" -> "17-residue\northosteric pocket\nR6.51 at 2.61 A";
  "17-residue\northosteric pocket\nR6.51 at 2.61 A" -> "31 chondrichthyan\northologs aligned\n25 species";
  "31 chondrichthyan\northologs aligned\n25 species" -> "14/17 invariant\nR6.51 31/31";
  "31 chondrichthyan\northologs aligned\n25 species" -> "Pocket 90.7% vs\nbackbone 82.3%\np = 1.8e-06";
  "14/17 invariant\nR6.51 31/31" -> "Purifying selection\non the ligand site";
  "Pocket 90.7% vs\nbackbone 82.3%\np = 1.8e-06" -> "Purifying selection\non the ligand site";
  "Purifying selection\non the ligand site" -> "Chondrichthyan GPR139\nbinds aromatic\nL-amino acids" [style=dashed];
  "I3.36N\nin 30/30" -> "GPR142 carries N3.36\nand binds L-Trp/L-Phe";
  "GPR142 carries N3.36\nand binds L-Trp/L-Phe" -> "Chondrichthyan GPR139\nbinds aromatic\nL-amino acids" [style=dashed];
  "58 of 69 UniProt\nentries are SF4/5/6" -> "Pocket 16.1%\nR6.51 3.9%";
  "Pocket 16.1%\nR6.51 3.9%" -> "Hypothesis false\nover the named set";
  "R6.51 in GPR142\n98.8% of SF1" -> "R6x51 is a family\nsignature, not\nGPR139-diagnostic";
}
```

Solid arrows are direct results. The two dashed arrows are the inference step: pocket conservation to maintained ligand site to maintained ligand. The strongest part of that step is the invariance of all four experimentally required residues. The weakest is that a pocket can in principle be held constant by selection for a chemically different but sterically similar ligand, which sequence data cannot exclude.

### Mechanistic scope

The immediate molecular function under test is small-molecule agonist binding at the orthosteric site of a class A GPCR, followed by G protein coupling. The scope of what this analysis establishes should be stated at its actual size.

Established directly: the amino acid identities at 17 structurally defined positions in 31 predicted protein sequences, their distribution across chondrichthyan clades, and their statistical relationship to whole-protein identity. These are alignment results, reproducible from the files listed under provenance.

Inferred: that these receptors bind L-Trp and L-Phe. No chondrichthyan sequence has been expressed or assayed.

Outside scope and not addressed: expression pattern, tissue localisation, transducer coupling (Gq against Gi), the physiological role of the receptor in any cartilaginous fish, and receptor behaviour at any ligand concentration. The instruction in the seed context excluded a broader family characterisation and that exclusion was respected.

Downstream phenotypes reported in mammals are separate from the molecular claim. GPR139 loss alters sleep architecture in mice, with knockouts spending less time in REM sleep during the dark phase and showing a blunted response to citalopram- or fluoxetine-induced REM suppression ([PMID: 32531213](https://pubmed.ncbi.nlm.nih.gov/32531213/)). A selective agonist produced only weak and inconsistent behavioural effects in rats, with no change in c-fos in the medial habenula and no change in monoamine levels ([PMID: 30949055](https://pubmed.ncbi.nlm.nih.gov/30949055/)). These bear on what the receptor does in a mammalian brain, and they neither support nor weaken a claim about pocket conservation in sharks.

---

## Evidence matrix

| # | Citation / source | Evidence type | Stance | Claim tested | Key finding | Context | Confidence and limitations |
|---|---|---|---|---|---|---|---|
| 1 | [PMID: 34916631](https://pubmed.ncbi.nlm.nih.gov/34916631/) (PDB 7VUH) | Structural, cryo-EM | <i class="fa-solid fa-circle-check"></i> Supports | The pocket can be defined residue by residue | 15 residues within 4.5 Å of agonist 7ZQ; R244 (6.51x51) closest at 2.61 Å; E108 (4.73 Å) and H187 (4.94 Å) added on mutagenesis grounds, giving 17 positions; chain R numbering matches Q6DWJ6 at 281/282 modelled residues | Human GPR139, agonist-bound, heterotrimeric G protein complex | High for the geometry. The ligand is the synthetic surrogate JNJ-63533054, so the pocket is a surrogate-defined approximation of the natural ligand site |
| 2 | [PMID: 28442765](https://pubmed.ncbi.nlm.nih.gov/28442765/) | Mutant phenotype, Ca²⁺ functional assay | <i class="fa-solid fa-circle-check"></i> Supports | Which pocket residues are functionally required | "residues F1093×33, H1875×43, W2416×48 and N2717×38, but not E1083×32, are highly important for the activation of GPR139" | Human GPR139 in cells | High. Defines the subset of pocket residues whose conservation carries functional weight, and links the surrogate site to the amino acid site |
| 3 | [PMID: 26349500](https://pubmed.ncbi.nlm.nih.gov/26349500/) | Direct assay, deorphanisation | <i class="fa-solid fa-circle-check"></i> Supports | The natural ligand class of GPR139 | "Amino acids L-tryptophan (L-Trp) and L-phenylalanine (L-Phe) activated GPR139, with EC50 values in the 30- to 300-μM range"; also "Sequence alignment revealed that GPR139 is highly conserved across species" | Human GPR139, recombinant assay | High for ligand identity. The high EC50 leaves open whether these are the physiological agonists in vivo |
| 4 | [PMID: 24826842](https://pubmed.ncbi.nlm.nih.gov/24826842/) | Direct assay, full amino acid panel | <i class="fa-solid fa-circle-check"></i> Supports | Selectivity within the proteinogenic amino acids | "in testing all 20 proteinogenic l-α-amino acids, L-tryptophan and l-phenylalanine were found to have EC50 values of 220 and 320 μM" | Human GPR139, Gq pathway | High. Independent confirmation that the pocket selects aromatic side chains |
| 5 | [PMID: 27322810](https://pubmed.ncbi.nlm.nih.gov/27322810/) | Receptor pharmacology plus Gpr142-null mouse | <i class="fa-scale-balanced"></i> Qualifies, then supports | Whether N3.36 is compatible with aromatic amino acid binding | "in addition to L-Tryptophan, GPR142 signaling is also activated by L-Phenylalanine but not by other naturally occurring amino acids" | Human and mouse GPR142 | High. Makes the single systematic chondrichthyan substitution uninformative against the hypothesis |
| 6 | [PMID: 39441374](https://pubmed.ncbi.nlm.nih.gov/39441374/) | Direct assay, CRISPR knockout in human organoids | <i class="fa-solid fa-circle-check"></i> Supports (context) | GPR142 aromatic amino acid response in native human tissue | "tryptophan and phenylalanine stimulated secretion by 2.8- and 2.1-fold, respectively"; a CASR/GPR142 double knockout was needed to reduce the response | Human duodenal K cells | Moderate for this hypothesis. Concerns the paralog, included because it anchors the N3.36 interpretation in native tissue |
| 7 | [PMID: 30774960](https://pubmed.ncbi.nlm.nih.gov/30774960/) | Mutant phenotype, random and site-directed mutagenesis | <i class="fa-scale-balanced"></i> Qualifies | Whether the orthosteric site is the locus of agonist sensitivity | "many of the gain-of-function mutations are either in or immediately adjacent to the purported orthosteric ligand binding site, whereas the loss-of-function mutations were largely in the intracellular G-protein binding area" | Human GPR139, calcium mobilization and radioligand binding | Moderate. Supports the functional importance of the site that was scored, through a homology model rather than a structure |
| 8 | NCBI Protein, 31 accessions, 25 species (this analysis) | Computational, global alignment | <i class="fa-solid fa-circle-check"></i> Supports | Pocket conservation in chondrichthyan GPR139 orthologs | Full-length identity 77.9-84.4% (mean 82.0%); pocket mean 91.0%; 14/17 invariant; R6.51 in 31/31; 6.58 H:25 Y:5; 7.43 L:19 F:11; 3.36 N:30/30. Clade means Holocephali 94.1%, Selachii 92.4%, Batoidea 88.2% | 2 chimaeras, 17 sharks, 11 rays; sequence only | High for the alignment, a direct result. Sequences are genome predictions, mostly not cDNA-validated. No functional assay in any of them |
| 9 | This analysis, paired test on 28 of those sequences | Computational, paired Wilcoxon signed-rank | <i class="fa-solid fa-circle-check"></i> Supports | Whether the pocket is more conserved than the scaffold | Pocket 90.7% vs full length 82.3%, difference +8.5 pp (bootstrap 95% CI 7.5 to 9.5), p = 1.8e-06, dz = 3.09 | As row 8 | High. Non-parametric, and the 17 positions were chosen from structure before the comparison, so the test is not circular |
| 10 | UniProt, 69 chondrichthyan PTHR46272 entries (this analysis) | Database audit | <i class="fa-solid fa-circle-xmark"></i> Refutes the framing | Whether the 69 named entries are GPR139-like | SF3 n=2, SF1 n=3, SF4 n=2, SF5 n=4, SF6 n=58. SF4/5/6 mean pocket identity 16.1%, R6.51 in 3.9%, only W6.48 conserved at 90.2%. None in UniRef50_Q6DWJ6 or UniRef50_Q7Z601; best human class A hits are olfactory receptors | All three chondrichthyan reference proteomes | High and directly reproducible. All 69 are unreviewed TrEMBL, so the subfamily calls are themselves automatic |
| 11 | GPCRdb TM6 alignment, 288 human class A receptors (this analysis) | Comparative sequence | <i class="fa-solid fa-circle-check"></i> Supports | That R6x51 is unusual among class A GPCRs | 6x51 is Tyr 104 (36.1%), Phe 86 (29.9%), Arg 3 (1.0%); the three Arg receptors are GPR139, GPR142 and NPY6R | Human receptors only | High. Restricted to human; rarity not checked across other vertebrate class A repertoires |
| 12 | UniProt Q7Z601 vs Q6DWJ6 plus 169 mammalian SF1 (this analysis) | Comparative sequence | <i class="fa-scale-balanced"></i> Qualifies | Whether R6.51 identifies GPR139 specifically | GPR142 shares 13/17 pocket residues including R6.51, W6.48, N7.38, H5.43, E3.32, F3.33, W(ECL2) and H6.58; R6.51 in 98.8% of mammalian SF1. Discriminating positions are 3.36, 6.54, 7.35 and 7.43 | Human paralog pair plus mammalian family | High. Means R6.51 conservation supports family membership, not GPR139 identity |
| 13 | Vertebrate outgroup, 12 GPR139 orthologs (this analysis) | Comparative sequence | <i class="fa-scale-balanced"></i> Qualifies | Whether N3.36 is chondrichthyan-specific | I3.36 in all 11 Osteichthyes sampled; N3.36 in hagfish *Eptatretus burgeri*; R6.51 in all 12 | Bony fishes, tetrapods, one cyclostome | Moderate. One cyclostome only, so the polarity of the I/N change at the gnathostome base is suggested rather than established |
| 14 | AlphaFold AF-A0A4W3I4V1-F1 vs 7VUH (this analysis) | Structure prediction, superposition | <i class="fa-triangle-exclamation"></i> Uninformative | Whether the predicted shark pocket superposes on the human active state | phenix global RMSD 3.043 Å; pocket-only 3.54-3.86 Å; deviation at I169 10.2 Å (pLDDT 50.4), W166 4.5 Å (pLDDT 58.9), H187 5.9 Å. Model mean pLDDT 71.7 | *Callorhinchus milii* prediction vs human active-state cryo-EM | Low. Active state against unconstrained prediction, low-confidence loops. Cannot be cited either way |

No competing evidence was found. No published work reports functional characterisation, expression or ligand binding for any chondrichthyan PTHR46272 receptor, so nothing experimental contradicts the sequence-based conclusion and nothing independently confirms it.

---

## GO curation implications

These are **leads requiring curator verification**. Nothing below should be entered on the strength of this analysis alone. The machine-readable version is `provenance/go_decision_table.csv`.

### For genuine chondrichthyan GPR139 orthologs

The reference candidate is UniProt A0A4W3I4V1 (*Callorhinchus milii*), PTHR46272:SF3, UniRef50_Q80UC8, 353 aa, 83.0% identical to Q6DWJ6 over the full length with 16 of 17 pocket residues matching.

| GO term | Aspect | Recommended evidence | Status | Basis | Caveat |
|---|---|---|---|---|---|
| GO:0004930 G protein-coupled receptor activity | MF | ISS with Q6DWJ6 as reference | Lead, verify | 77.9-84.4% full-length identity across 25 species; seven recoverable TM helices; DRY and NPxxY motifs present in the global alignment | No functional assay in any cartilaginous fish |
| GO:0016597 amino acid binding, or an aromatic amino acid child if the curator judges it warranted | MF | ISS from Q6DWJ6, restricted to the pocket alignment | Lead, verify | 16/17 pocket positions invariant; all four mutagenesis-validated residues invariant; R6.51 in 31/31 | Pocket defined from a synthetic surrogate agonist, so the inference runs through a structural proxy |
| GO:0007186 G protein-coupled receptor signaling pathway | BP | ISS from Q6DWJ6 | Lead, verify | Same orthology evidence as GO:0004930 | Transducer coupling (Gq against Gi) undetermined in any chondrichthyan |

<i class="fa-triangle-exclamation"></i> Do not recommend GO:0005515 protein binding for any of these entries. Nothing in this evidence concerns a protein partner, and the term would discard the specific information the alignment provides.

### For the 58 chondrichthyan PTHR46272:SF4/5/6 entries

<i class="fa-solid fa-circle-xmark"></i> Do not propagate GPR139-specific or GPR142-specific annotation. Mean pocket identity to Q6DWJ6 is 16.1%, R6.51 is present in 3.9%, no shared UniRef50 cluster exists with either human receptor, and the closest human class A matches are olfactory receptors. PANTHER family membership alone is insufficient evidence for these entries. Generic class A GPCR annotation may still be defensible on other grounds, which this analysis did not assess.

### Annotation hygiene for the family

Because R6.51 is shared between GPR139 and GPR142, any automatic rule that treats R6.51 as a GPR139 marker will misassign GPR142 orthologs. The discriminating quartet is 3.36 (Ile in GPR139, Asn in GPR142), 6.54 (Met against Val), 7.35 (Ser against Leu) and 7.43 (Leu against Met). Position 3.36 alone misassigns chondrichthyan GPR139, which carries the GPR142 residue; 6.54 and 7.35 remain GPR139-type (Met, Ser) in all 30 chondrichthyan orthologs and are the safer discriminators.

### Relevance to the human GPR139 review

The evolutionary result supports treating aromatic L-amino acid binding and Gq-coupled GPCR signalling as the core function of human GPR139 rather than a context-specific activity, because the site that performs it has been held under purifying selection since before the gnathostome split. It does not by itself add or remove a human annotation.

---

## Conflicts and alternatives

**The hypothesis conflicts with the database it cites.** The seed refers to "the chondrichthyan members of PTHR46272". Of 69 such members, 58 have no recognisable GPR139 pocket. Both readings are defensible in isolation and they give opposite answers, which is why the verdict is partially supported rather than supported.

**Alternative 1: the pocket is conserved for a different ligand.** A binding site can be held constant by selection for a chemically distinct molecule of similar size and shape. Sequence data cannot exclude this. The counter is that the four residues required for L-Trp-type activation in human GPR139 are exactly the ones held invariant, which is what ligand-specific conservation looks like. Resolving it requires an assay.

**Alternative 2: the conservation is generic structural constraint.** W6.48 is the class A toggle switch and would be conserved in any functional class A receptor, as its 90.2% retention in the SF4/5/6 set shows. The other 16 positions are not conserved in that set, so general fold constraint does not account for the pattern in true orthologs.

**Alternative 3: I3.36N indicates a shift toward GPR142-like pharmacology.** Possible and not excluded, and it does not threaten the hypothesis, because GPR142 binds the same two aromatic amino acids ([PMID: 27322810](https://pubmed.ncbi.nlm.nih.gov/27322810/)). The chondrichthyan receptors sit at the GPR142 state at 3.36 while retaining GPR139 identity at 6.54 and 7.35.

**Alternative 4, tested and rejected: SF4/5/6 entries are divergent chondrichthyan GPR139 paralogs.** Their best human class A matches are olfactory receptors, MRGPRE, T2R50 and MC2R, with GPR139 ranking 50th at best, and none shares a UniRef50 cluster with GPR139 or GPR142. They are not members of this orthology group.

**A peptide-ligand conflict exists in the human literature and does not affect this hypothesis.** [PMID: 27916541](https://pubmed.ncbi.nlm.nih.gov/27916541/) reported that ACTH, α-MSH, β-MSH and the core motif HFRW activate GPR139 in the low micromolar range. [PMID: 29599718](https://pubmed.ncbi.nlm.nih.gov/29599718/) re-tested this across GTPγS binding, calcium mobilization in three host cell lines and [3H]JNJ-63533054 radioligand binding and concluded the opposite, finding instead an in vitro interaction between GPR139 and melanocortin receptors that explains the original signal. Both studies concern human receptor pharmacology and neither changes the pocket conservation result, but a curator should be aware that the melanocortin peptide claim was not reproduced.

**One result carries no weight either way.** The AlphaFold to 7VUH superposition (evidence row 14). It is reported so it is not later mistaken for an untested avenue.

---

## Limitations and knowledge gaps

<i class="fa-triangle-exclamation"></i> **No functional assay of any chondrichthyan GPR139 ortholog.** Checked: PubMed searches for chondrichthyan, shark, elephant shark and *Callorhinchus* GPR139 pharmacology returned nothing. This matters because the ligand statement is the part of the conclusion a curator would propagate, and it is the one part that is inference. Resolved by expressing one ortholog and running a concentration-response series.

<i class="fa-triangle-exclamation"></i> **The pocket is defined from a surrogate agonist.** Checked: no PDB entry of GPR139 with L-Trp or L-Phe exists. The 17 positions come from JNJ-63533054 contacts plus four mutagenesis-validated residues. If the natural ligand contacts a partly different set, the conservation statistic would be computed over the wrong positions. The mutagenesis result that the reference agonists and the amino acids share a common binding site ([PMID: 28442765](https://pubmed.ncbi.nlm.nih.gov/28442765/)) limits but does not eliminate this risk.

<i class="fa-triangle-exclamation"></i> **Most sequences are genome predictions.** Checked: of the 31 NCBI entries, most are RefSeq models rather than cDNA-validated proteins. Exon-boundary errors inside TM regions would corrupt pocket calls for individual species. Consistency across 25 species argues against systematic error, and a single misannotated species would not move a 14-of-17 invariance count.

<i class="fa-solid fa-circle-question"></i> **No expression data for any chondrichthyan ortholog.** Whether these receptors are expressed in the nervous system, as GPR139 is in the mammalian habenula and septum ([PMID: 26349500](https://pubmed.ncbi.nlm.nih.gov/26349500/)), or in gut, as GPR142 is in human duodenal K cells ([PMID: 39441374](https://pubmed.ncbi.nlm.nih.gov/39441374/)), is unknown. This matters for whether an orthology-based functional transfer is to the GPR139 role or the GPR142 role.

<i class="fa-solid fa-circle-question"></i> **The function of position 3.36 is uncharacterised.** It was not tested in [PMID: 28442765](https://pubmed.ncbi.nlm.nih.gov/28442765/), and no I112N mutant of human GPR139 has been reported. It is the one pocket position where chondrichthyan ligand preference could plausibly differ from human.

<i class="fa-solid fa-circle-question"></i> **The identity of the 58 SF4/5/6 receptors is unresolved.** This analysis showed what they are not. What they are was outside the scope set by the seed context.

<i class="fa-solid fa-circle-question"></i> **Outgroup polarity rests on one cyclostome.** N3.36 in *Eptatretus burgeri* against I3.36 in all 11 Osteichthyes sampled suggests N is ancestral, but a single hagfish sequence at 43.1% identity is thin support for rooting the change.

**Tools that could not be used, stated plainly.** Biopython is not importable in this executor despite being listed, so the Needleman-Wunsch aligner was hand-implemented in numpy and validated by self-alignment and by reproducing the GPR139 to GPR142 identity of 42.2%. The `urllib` and `io` modules are blocked, so all retrieval went through `requests` with intermediate files. UniProt's TSV endpoint rejects the `uniref_cluster_50` and `uniref_cluster_90` field names with HTTP 400, so cluster membership was queried through the UniRef REST API instead. A sweep of five SF6 representatives against 773 human class A sequences hit the 60 second execution limit after four of five completed; the partial result was used and is reported as four rankings rather than five. Local `*-bioinformatics` analyses were withheld by the task and were not consulted.

---

## Discriminating tests

Ordered by how directly each would change the verdict.

1. <i class="fa-flask"></i> **Express a chondrichthyan GPR139 ortholog and measure the L-Trp and L-Phe concentration-response.** A0A4W3I4V1 (*Callorhinchus milii*) is the construct to use: PTHR46272:SF3, 83.0% identity, 16 of 17 pocket residues. Run a Ca²⁺ or cAMP assay against L-Trp, L-Phe, the other 18 proteinogenic amino acids and JNJ-63533054, following the panel design of [PMID: 24826842](https://pubmed.ncbi.nlm.nih.gov/24826842/). Prediction if the hypothesis holds: EC50 for L-Trp and L-Phe within an order of magnitude of 30-300 µM and no response to non-aromatic amino acids. A null result across all amino acids would refute the ligand inference and leave the sequence conservation unexplained.

2. <i class="fa-flask"></i> **Make the human I112N (3.36) mutant and test it.** Directly tests whether the single systematic chondrichthyan substitution shifts potency or selectivity. Prediction: a modest potency change with no loss of aromatic amino acid selectivity, given that GPR142 carries N3.36 natively.

3. <i class="fa-flask"></i> **Make the reciprocal human mutants at the discriminating positions** (M247V, S267L, L275M) singly and in combination, to establish whether 6.54 and 7.35 carry the GPR139 against GPR142 selectivity the alignment attributes to them. This also validates the annotation hygiene recommendation above.

4. <i class="fa-dna"></i> **Place the 58 SF4/5/6 entries phylogenetically**, by reciprocal best hit or by a tree against a full chondrichthyan and human class A repertoire, to determine their actual family and close the PANTHER over-inclusion properly.

5. <i class="fa-microscope"></i> **Survey GPR139 expression in *Callorhinchus milii* or *Scyliorhinus canicula* tissues** by RT-PCR or RNA-seq. Brain-enriched expression would parallel the mammalian GPR139 pattern; gut-enriched expression would suggest the GPR142-like role and complicate orthology-based functional transfer.

6. <i class="fa-magnifying-glass"></i> **Determine a GPR139 structure with L-Trp bound**, in any species. It would confirm whether the 17 surrogate-defined positions are the ones contacting the natural ligand. Docking alone is weak evidence here: [PMID: 41365886](https://pubmed.ncbi.nlm.nih.gov/41365886/) docked 235 million compounds against the GPR139 site and found five full agonists among 68 tested, and the same study reported "a limited capability of artificial intelligence to model receptor-ligand interactions for understudied GPCRs", so computational pocket work on this receptor needs experimental confirmation.

---

## Curation leads

All items below are leads requiring curator verification.

- **Amend the hypothesis wording in `genes/human/GPR139/GPR139-ai-review.yaml`** so it refers to chondrichthyan **GPR139 orthologs** rather than to chondrichthyan members of PTHR46272. As written it is contradicted by 58 of the 69 entries it points at. Suggested replacement: "The orthosteric ligand-binding pocket of human GPR139, including the arginine at 6x51 that occurs in only 3 of 288 human class A GPCRs, is conserved in chondrichthyan GPR139 orthologs, with 14 of 17 pocket positions invariant across 25 species and R6.51 present in 31 of 31."

- **Flag the 58 chondrichthyan PTHR46272:SF4/5/6 UniProt entries to the PANTHER and InterPro curators** as probable over-inclusion. Supporting data: `provenance/all_sequences_annotated.csv` and `provenance/pocket_conservation_by_group.csv`.

- **Propose A0A4W3I4V1 (*Callorhinchus milii*) as the reference chondrichthyan GPR139 ortholog** for the family, with the three ISS leads in the GO section attached.

- **Record R6x51 as a PTHR46272 family signature rather than a GPR139 diagnostic marker**, citing the 3-of-288 figure in `provenance/class_a_6x51_distribution.csv`.

- **Add the 3.36 / 6.54 / 7.35 / 7.43 quartet to any GPR139 against GPR142 disambiguation rule**, with the caveat that 3.36 alone misassigns chondrichthyan sequences.

### Candidate references with exact snippets to verify

| PMID | Snippet to verify against the abstract | Use |
|---|---|---|
| [26349500](https://pubmed.ncbi.nlm.nih.gov/26349500/) | "Amino acids L-tryptophan (L-Trp) and L-phenylalanine (L-Phe) activated GPR139, with EC50 values in the 30- to 300-μM range" | Human ligand pharmacology that the conserved pocket is predicted to support |
| [26349500](https://pubmed.ncbi.nlm.nih.gov/26349500/) | "Sequence alignment revealed that GPR139 is highly conserved across species" | Prior qualitative statement that this analysis quantifies for the pocket and extends to Chondrichthyes |
| [26349500](https://pubmed.ncbi.nlm.nih.gov/26349500/) | "a high-throughput screening campaign led to the identification of a selective small-molecule agonist [JNJ-63533054, (S)-3-chloro-N-(2-oxo-2-((1-phenylethyl)amino)ethyl) benzamide]" | Identifies ligand 7ZQ in 7VUH as a surrogate agonist, the main caveat on the pocket definition |
| [28442765](https://pubmed.ncbi.nlm.nih.gov/28442765/) | "residues F1093×33, H1875×43, W2416×48 and N2717×38, but not E1083×32, are highly important for the activation of GPR139" | Defines which pocket residues carry functional weight; all four are invariant in chondrichthyans |
| [27322810](https://pubmed.ncbi.nlm.nih.gov/27322810/) | "we show that in addition to L-Tryptophan, GPR142 signaling is also activated by L-Phenylalanine but not by other naturally occurring amino acids" | N3.36 is compatible with aromatic amino acid recognition |
| [24826842](https://pubmed.ncbi.nlm.nih.gov/24826842/) | "in testing all 20 proteinogenic l-α-amino acids, L-tryptophan and l-phenylalanine were found to have EC50 values of 220 and 320 μM" | Independent selectivity panel across all 20 amino acids |
| [39441374](https://pubmed.ncbi.nlm.nih.gov/39441374/) | "tryptophan and phenylalanine stimulated secretion by 2.8- and 2.1-fold, respectively" | GPR142 aromatic amino acid response in native human tissue |
| [30774960](https://pubmed.ncbi.nlm.nih.gov/30774960/) | "many of the gain-of-function mutations are either in or immediately adjacent to the purported orthosteric ligand binding site" | Independent support that the scored site governs agonist sensitivity |
| [29599718](https://pubmed.ncbi.nlm.nih.gov/29599718/) | "our findings do not support that GPR139 is activated by ACTH, α-MSH, and β-MSH at physiologically relevant concentration" | Flags the unreproduced melanocortin peptide claim of PMID:27916541 |

### Suggested questions for the curator

- Should the amino acid binding lead be entered at GO:0016597 or at a more specific aromatic amino acid child, given that the supporting pocket was defined from a synthetic agonist?
- Does the project treat ISS propagation to unreviewed TrEMBL entries as in scope at all, and if so does the PANTHER over-inclusion here change the default?
- Should the unreproduced melanocortin peptide activation ([PMID: 27916541](https://pubmed.ncbi.nlm.nih.gov/27916541/) against [PMID: 29599718](https://pubmed.ncbi.nlm.nih.gov/29599718/)) be noted on the human GPR139 record as a conflict?

---

## Evidence base

The 14 papers reviewed fall into four groups.

**Ligand identity and pharmacology.** [PMID: 24826842](https://pubmed.ncbi.nlm.nih.gov/24826842/) built a pharmacophore model from surrogate agonists, predicted aromatic-containing dipeptides, and on testing all 20 proteinogenic L-α-amino acids found L-Trp and L-Phe at EC50 220 and 320 µM, the first putative endogenous agonists. [PMID: 26349500](https://pubmed.ncbi.nlm.nih.gov/26349500/) independently reported EC50 values in the 30-300 µM range, identified JNJ-63533054, and noted broad cross-species conservation. Together these fix the ligand class that the conserved pocket is predicted to bind.

**Pocket mapping.** [PMID: 28442765](https://pubmed.ncbi.nlm.nih.gov/28442765/) established that the reference agonists and the two amino acids share a common binding site and identified F3.33, H5.43, W6.48 and N7.38 as required for activation while E3.32 is not. [PMID: 30774960](https://pubmed.ncbi.nlm.nih.gov/30774960/) screened random and site-directed mutants and found gain-of-function mutations clustered in or next to the orthosteric site while loss-of-function mutations fell largely in the intracellular G protein interface or disrupted helix integrity, which supports the functional separation between the ligand site scored here and the transducer interface. [PMID: 34916631](https://pubmed.ncbi.nlm.nih.gov/34916631/) provided PDB 7VUH, the structure from which the 17 positions were measured.

**The paralog.** [PMID: 27322810](https://pubmed.ncbi.nlm.nih.gov/27322810/) showed GPR142 is activated by L-Trp and L-Phe and by no other naturally occurring amino acid, and that Gpr142 controls Trp-induced insulin and incretin secretion. [PMID: 39441374](https://pubmed.ncbi.nlm.nih.gov/39441374/) confirmed the response in human duodenal K cells, where a CASR/GPR142 double knockout was needed to reduce GIP secretion to aromatic amino acids. These two make the chondrichthyan N3.36 substitution interpretable rather than threatening. [PMID: 41590637](https://pubmed.ncbi.nlm.nih.gov/41590637/), a review of metabolite-activated GPCRs in teleosts, names the aromatic amino acid to GPR142 axis and notes that metabolite-sensing GPCRs are relatively conserved across species, which is review-level orientation consistent with the conservation measured here.

**Human receptor conflicts and physiology, which bear on interpretation but not on the pocket result.** [PMID: 27916541](https://pubmed.ncbi.nlm.nih.gov/27916541/) reported melanocortin peptide activation of GPR139; [PMID: 29599718](https://pubmed.ncbi.nlm.nih.gov/29599718/) failed to reproduce it across three assay formats and attributed the signal to a GPR139 to melanocortin receptor interaction. [PMID: 30971885](https://pubmed.ncbi.nlm.nih.gov/30971885/) showed GPR139 and DRD2 mRNA co-express in the same cells of dopaminergic pathways and interact functionally in co-transfected cells. [PMID: 32531213](https://pubmed.ncbi.nlm.nih.gov/32531213/) and [PMID: 30949055](https://pubmed.ncbi.nlm.nih.gov/30949055/) characterise sleep and behavioural effects of GPR139 manipulation in rodents, with the agonist producing little signal in habenular c-fos or monoamine release. [PMID: 41365886](https://pubmed.ncbi.nlm.nih.gov/41365886/) docked 235 million compounds against the GPR139 site, found five full agonists among 68 tested, confirmed one binding mode by cryo-EM, and reported limited AlphaFold3 capability for modelling receptor-ligand interactions in understudied GPCRs. [PMID: 42173424](https://pubmed.ncbi.nlm.nih.gov/42173424/) is a CNS GPCR review that includes GPR139 and is orientation only.

---

## Provenance

All derived files are under `provenance/` in the job directory. Every number in this report traces to one of them. No figure in this report implies an analysis that was not run; the AlphaFold superposition figure is included precisely because the analysis was run and returned an uninformative result.

| File | Contents |
|---|---|
| `nw_align.py` | Needleman-Wunsch aligner, BLOSUM62, affine gaps 11/1, numpy row-vectorised with a prefix-max trick for the horizontal gap state. Validated by self-alignment and by GPR139 vs GPR142 at 42.2% identity |
| `7VUH_chainR.pdb` | Receptor chain R plus ligand 7ZQ extracted from RCSB, the source of the pocket definition |
| `gpr139_data.json` | Q6DWJ6 and Q7Z601 sequences, the GPCRdb numbering map, the 17 pocket positions with ligand distances, and the 69 chondrichthyan plus 348 mammalian UniProt sequences |
| `ncbi_chond_gpr139.fasta`, `ncbi_chondrichthyan_gpr139_pocket.csv`, `ncbi_chondrichthyan_pocket_per_position.csv` | The 31 orthologs and the main evidence tables |
| `all_sequences_annotated.csv`, `pocket_residues_per_sequence.csv`, `pocket_conservation_by_group.csv`, `pocket_consensus_residues.csv` | The UniProt set with PANTHER subfamily calls and the five-group comparison |
| `vertebrate_outgroup_3x36.csv` | 12 outgroup GPR139 orthologs with the 3.36 and 6.51 calls |
| `class_a_6x51_distribution.csv` | Residue counts at 6x51 across 288 human class A GPCRs from the GPCRdb TM6 alignment |
| `AF_A0A4W3I4V1.pdb` and three further AlphaFold models | Models used in the superposition reported as uninformative |
| `evidence_matrix.csv`, `go_decision_table.csv` | Machine-readable versions of the evidence matrix and the GO curation section |
| `plot_1.png` to `plot_5.png` | The five figures embedded above, each written by the code that produced the numbers it displays |


## Artifacts

- [OpenScientist final report](openscientist_artifacts/final_report.html)
- [OpenScientist final report](openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](openscientist_artifacts/provenance.json)
- [OpenScientist ann](openscientist_artifacts/provenance_ann.tsv)
- [OpenScientist c](openscientist_artifacts/provenance_c.tsv)
- [OpenScientist all sequences annotated](openscientist_artifacts/provenance_all_sequences_annotated.csv)
- [OpenScientist chondrichthyan annotation merged](openscientist_artifacts/provenance_chondrichthyan_annotation_merged.csv)
- [OpenScientist class a 6x51 distribution](openscientist_artifacts/provenance_class_a_6x51_distribution.csv)
- [OpenScientist evidence matrix](openscientist_artifacts/provenance_evidence_matrix.csv)
- [OpenScientist go decision table](openscientist_artifacts/provenance_go_decision_table.csv)
- [OpenScientist gpr139 data](openscientist_artifacts/provenance_gpr139_data.json)
- [OpenScientist ncbi chondrichthyan gpr139 pocket](openscientist_artifacts/provenance_ncbi_chondrichthyan_gpr139_pocket.csv)
- [OpenScientist ncbi chondrichthyan pocket per position](openscientist_artifacts/provenance_ncbi_chondrichthyan_pocket_per_position.csv)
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
- [OpenScientist pocket consensus residues](openscientist_artifacts/provenance_pocket_consensus_residues.csv)
- [OpenScientist pocket conservation by group](openscientist_artifacts/provenance_pocket_conservation_by_group.csv)
- [OpenScientist pocket residues per sequence](openscientist_artifacts/provenance_pocket_residues_per_sequence.csv)
- [OpenScientist vertebrate outgroup 3x36](openscientist_artifacts/provenance_vertebrate_outgroup_3x36.csv)

## Reference Validation

Checked with `linkml-reference-validator` 0.9.1.

| Outcome | Count |
| --- | --- |
| References checked | 15 |
| Resolved | 15 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 15 |
| On topic | 6 |
| Off topic | 0 |

All extracted references resolved successfully.