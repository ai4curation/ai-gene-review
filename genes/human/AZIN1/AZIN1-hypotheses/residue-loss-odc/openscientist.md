---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-14T08:02:55.196595'
end_time: '2026-12-14T09:20:22.391023'
duration_seconds: 4647.19
template_file: templates/gene_hypothesis_deep_research.md
template_variables:
  organism: human
  gene: AZIN1
  gene_symbol: AZIN1
  uniprot_accession: O14977
  taxon_id: NCBITaxon:9606
  taxon_label: Homo sapiens
  focus_type: function_assignment
  hypothesis_slug: residue-loss-odc
  hypothesis_text: 'Human antizyme inhibitor 1 (AZIN1, UniProt O14977) has ornithine
    decarboxylase activity (GO:0004586), inherited by PAINT from the ODC family. Single
    decisive analysis: align AZIN1 with human ODC1 (P11926) and report only the AZIN1
    residues at the ODC1 positions Lys69 (PLP Schiff base lysine) and Cys360 (catalytic
    cysteine). Do not survey the whole family.'
  term_context: '- Term: ornithine decarboxylase activity (GO:0004586)'
  reference_context: No specific reference context supplied.
  source_file: genes/human/AZIN1/AZIN1-ai-review.yaml
  source_selector: free-text
  source_context_yaml: "hypothesis: 'Human antizyme inhibitor 1 (AZIN1, UniProt O14977)\
    \ has ornithine decarboxylase activity (GO:0004586),\n  inherited by PAINT from\
    \ the ODC family. Single decisive analysis: align AZIN1 with human ODC1 (P11926)\n\
    \  and report only the AZIN1 residues at the ODC1 positions Lys69 (PLP Schiff\
    \ base lysine) and Cys360 (catalytic\n  cysteine). Do not survey the whole family.'\n\
    focus_type: function_assignment\nterm_id: GO:0004586\nterm_label: ornithine decarboxylase\
    \ activity\ncontext: []\nreference_id: []"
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
provider_job_id: a5bc2442-4be7-4e21-81c8-b097cc50fe12
provider_job_url: https://www.openscientist.io/job/a5bc2442-4be7-4e21-81c8-b097cc50fe12
run_metadata:
  job_id: a5bc2442-4be7-4e21-81c8-b097cc50fe12
citation_count: 12
reference_validation:
  total_references: 13
  verified: 11
  not_found: 2
  unverifiable: 0
  confabulation_rate: 0.154
  quotes_checked: 8
  quotes_valid: 8
  quotes_not_checkable: 1
  relevance_assessed: 11
  on_topic: 10
  unresolved_references:
  - PMID:10698696
  - PMID:16916800
  needs_review: true
  validator_version: 0.9.1
artifact_count: 14
artifact_sources:
  openscientist_artifacts_zip: 14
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
- filename: provenance_GO_decision_table_AZIN1.csv
  path: openscientist_artifacts/provenance_GO_decision_table_AZIN1.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist GO decision table AZIN1
- filename: provenance_evidence_matrix.csv
  path: openscientist_artifacts/provenance_evidence_matrix.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist evidence matrix
- filename: provenance_out_azin1_odc1_catalytic_residues.json
  path: openscientist_artifacts/provenance_out_azin1_odc1_catalytic_residues.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist azin1 odc1 catalytic residues
- filename: provenance_out_odc1_functional_residues_in_azin1.csv
  path: openscientist_artifacts/provenance_out_odc1_functional_residues_in_azin1.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist out odc1 functional residues in azin1
- filename: provenance_pdb_ligand_chain_summary.csv
  path: openscientist_artifacts/provenance_pdb_ligand_chain_summary.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist pdb ligand chain summary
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
- filename: provenance_quickgo_annotations_AZIN1_AZIN2_ODC1.csv
  path: openscientist_artifacts/provenance_quickgo_annotations_AZIN1_AZIN2_ODC1.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist quickgo annotations AZIN1 AZIN2 ODC1
- filename: provenance_superposition_active_site_distances.csv
  path: openscientist_artifacts/provenance_superposition_active_site_distances.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist superposition active site distances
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
- **Gene directory:** AZIN1
- **Gene symbol:** AZIN1
- **UniProt accession:** O14977

## Focus

- **Focus type:** function_assignment
- **Hypothesis slug:** residue-loss-odc
- **Source file:** genes/human/AZIN1/AZIN1-ai-review.yaml
- **Source selector:** free-text

## Seed Hypothesis

Human antizyme inhibitor 1 (AZIN1, UniProt O14977) has ornithine decarboxylase activity (GO:0004586), inherited by PAINT from the ODC family. Single decisive analysis: align AZIN1 with human ODC1 (P11926) and report only the AZIN1 residues at the ODC1 positions Lys69 (PLP Schiff base lysine) and Cys360 (catalytic cysteine). Do not survey the whole family.

## Term and Decision Context

- Term: ornithine decarboxylase activity (GO:0004586)

## Reference Context

No specific reference context supplied.

## Source Context YAML

```yaml
hypothesis: 'Human antizyme inhibitor 1 (AZIN1, UniProt O14977) has ornithine decarboxylase activity (GO:0004586),
  inherited by PAINT from the ODC family. Single decisive analysis: align AZIN1 with human ODC1 (P11926)
  and report only the AZIN1 residues at the ODC1 positions Lys69 (PLP Schiff base lysine) and Cys360 (catalytic
  cysteine). Do not survey the whole family.'
focus_type: function_assignment
term_id: GO:0004586
term_label: ornithine decarboxylase activity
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

# AZIN1 and GO:0004586: the annotation is over-annotated, but the seed's reason is wrong

**Target:** human AZIN1, UniProt O14977, NCBITaxon:9606
**Focus type:** function_assignment, hypothesis slug `residue-loss-odc`
**Term under review:** GO:0004586 ornithine decarboxylase activity
**Source:** `genes/human/AZIN1/AZIN1-ai-review.yaml`, selector `free-text`

---

## Executive judgment

<i class="fa-solid fa-circle-xmark"></i> **Verdict on the GO annotation: over-annotated.** GO:0004586 reaches human AZIN1 as `enables`, IBA, GO_Central, GO_REF:0000033, which is PAINT propagation from the ODC family exactly as the seed states. Three primary studies measured no ornithine decarboxylase activity in AZIN1 orthologs ([PMID: 8631929](https://pubmed.ncbi.nlm.nih.gov/8631929/), [PMID: 10698696](https://pubmed.ncbi.nlm.nih.gov/10698696/), [PMID: 18369191](https://pubmed.ncbi.nlm.nih.gov/18369191/)). The annotation should become `NOT|enables` or be removed.

<i class="fa-solid fa-circle-xmark"></i> **Verdict on the seed's premise: refuted.** The seed predicted that the single decisive alignment would show AZIN1 has lost ODC1 Lys69 and Cys360. It has not. AZIN1 retains **Lys69** at ODC1 Lys69 and **Cys358** at ODC1 Cys360, both identical, in an alignment of 50.9% identity that is invariant across six gap-penalty settings. The human AZIN1 crystal structure 4ZGZ independently models residue 69 as Lys and 358 as Cys. A free-text curation note claiming catalytic residue loss would be factually wrong, and would be contradicted by Murakami et al., who wrote in 1996 that antizyme inhibitor "contains amino acid residues required for formation of active sites of ODC, but it completely lacks ODC activity" ([PMID: 8631929](https://pubmed.ncbi.nlm.nih.gov/8631929/)).

| ODC1 (P11926) | Role in UniProt | AZIN1 (O14977) | Identical | Confirmed in PDB 4ZGZ |
|---|---|---|---|---|
| Lys69 | PLP Schiff-base lysine (LLP) | **Lys69** | yes | residue 69 modelled as Lys |
| Cys360 | Active site, proton donor, shared with dimeric partner | **Cys358** | yes | residue 358 modelled as Cys |

```
ODC1   62 VTPFYAVKCNDSKAI 76        ODC1  353 SSIWGPTCDGLDRIV 367
AZIN1  62 IKPFYTVKCNSAPAV 76        AZIN1 351 SSLWGPSCDELDQIV 365
                 ^K69                            ^C358
```

<i class="fa-solid fa-triangle-exclamation"></i> **Verdict on the seed's chosen test: it cannot decide the question.** Measured on PLP-bound human ODC1 (PDB 4ZGY chain A, 2.63 Å), Lys69 NZ sits 1.31 Å from its own PLP, a covalent internal aldimine, while **Cys360 SG sits 30.90 Å from that same PLP**. The two residues the seed named are 31 Å apart within one chain and never belong to the same active site in a monomer. Each ODC active site is assembled across the homodimer interface. Residue presence is uninformative about catalysis in this family unless oligomeric state and cofactor binding are established too, which is precisely the pair of defects Albeck et al. measured: AzI is monomeric in solution and does not bind PLP ([PMID: 18369191](https://pubmed.ncbi.nlm.nih.gov/18369191/)).

<i class="fa-solid fa-lightbulb"></i> **The cleanest curation argument is a database-internal one.** QuickGO shows that the paralog AZIN2 (Q96A70) already carries **`NOT|enables` GO:0004586, IBA, GO_Central, GO_REF:0000033**, the same term, same evidence code, same assigner and same reference as the AZIN1 `enables` annotation. The experimental basis for negating AZIN2 ([PMID: 16916800](https://pubmed.ncbi.nlm.nih.gov/16916800/), [PMID: 17900240](https://pubmed.ncbi.nlm.nih.gov/17900240/)) is no stronger than the basis for negating AZIN1. The asymmetry is an annotation inconsistency, and mirroring the AZIN2 treatment is the straightforward fix. AZIN1 already has the informative replacement term, GO:0042978 ornithine decarboxylase activator activity, with **IDA** evidence from [PMID: 17900240](https://pubmed.ncbi.nlm.nih.gov/17900240/), so removing GO:0004586 loses no information.

**Main caveat for the curator:** every decisive enzymatic assay is on a rat or mouse ortholog. I found no primary measurement of ornithine decarboxylase activity performed on purified human AZIN1 protein. The negation on the human entry is an orthology-supported inference, which is normal practice for this term but should be stated as such.

---

## Summary

The seed hypothesis asked for one analysis: align human AZIN1 (O14977) with human ODC1 (P11926) and report what AZIN1 has at ODC1 Lys69 (the PLP Schiff-base lysine) and Cys360 (the catalytic cysteine). I ran that alignment with a hand-implemented Needleman-Wunsch using BLOSUM62 and affine gaps, because Biopython is not available in the execution environment. The result contradicts the premise. AZIN1 has lysine at the Lys69 position and cysteine at the Cys360 position (numbered Cys358 in AZIN1). Both assignments held across gap-open penalties of -6, -8, -10, -11, -12 and -14 with extension penalties of -1 and -2. The conclusion the seed wanted, that AZIN1 should not carry GO:0004586, survives. The stated reason does not.

Mapping all 14 UniProt-annotated functional positions of ODC1 through the same alignment showed where AZIN1 actually diverges. Ten of 14 are conserved, including both covalent catalytic residues. The four substitutions are **R277→S274** (PLP binding), **Y331→S329** (L-ornithine binding, contributed in trans from the partner chain, and putrescine binding), **D332→E330** (L-ornithine and putrescine binding) and **Y389→D387** (L-ornithine, putrescine and PLP binding). Every lost residue is a cofactor or substrate contact. This maps onto the biochemistry: Albeck et al. reported that "the absence of residues and interactions required for pyridoxal 5'-phosphate (PLP) binding suggests that AzI does not bind PLP", and that the findings "that AzI exists as a monomer and is unable to bind PLP provide two independent explanations for its lack of enzymatic activity" ([PMID: 18369191](https://pubmed.ncbi.nlm.nih.gov/18369191/)).

Two further checks closed the remaining gaps. A QuickGO REST query over AZIN1, AZIN2 and ODC1 (114 annotation rows) confirmed the PAINT provenance of the AZIN1 annotation and surfaced the AZIN2 `NOT|enables` inconsistency described above. A structural check used the human AZIN1 structure PDB 4ZGZ (AZIN1 with a C-terminal fragment of antizyme 1, 5.81 Å, [PMID: 26305948](https://pubmed.ncbi.nlm.nih.gov/26305948/)), superposed onto PLP-bound human ODC1 4ZGY with `phenix.superpose_pdbs` (RMSD 1.669 Å over 233 matching backbone atoms, 55.9% identity). It confirmed the alignment-derived residue identities from experimental density, quantified the 30.90 Å separation between ODC1 Cys360 and its own chain's PLP, and showed that AZIN1 loses 6 of the 19 residues lining the ODC1 PLP pocket.

---

## Evidence matrix

| Citation | Evidence type | Stance | Claim tested | Key finding | Context | Confidence and limitations |
|---|---|---|---|---|---|---|
| This run (UniProt O14977 vs P11926, global NW, BLOSUM62) | Structural/evolutionary, computational | <i class="fa-solid fa-circle-xmark"></i> Refutes seed premise | AZIN1 lacks ODC1 Lys69 and Cys360 | AZIN1 Lys69 aligns to ODC1 Lys69 (identical); AZIN1 Cys358 aligns to ODC1 Cys360 (identical). 227/446 ungapped pairs identical, 50.9%. Invariant across 6 gap-penalty settings. | Human reference sequences, pairwise global alignment | High for residue identity. Alignment inference only; silent on site competence. |
| This run (UniProt P11926 feature mapping) | Structural/evolutionary, computational | <i class="fa-solid fa-scale-balanced"></i> Qualifies | Which ODC1 functional residues AZIN1 lost | 10 of 14 conserved. Lost: R277→S274 (PLP), Y331→S329 (L-Orn in trans, putrescine), D332→E330, Y389→D387 (L-Orn, putrescine, PLP). | Human; UniProt active site, binding site and site annotations | High. Depends on UniProt annotation completeness, itself derived from ODC crystal structures. |
| This run (PDB 4ZGY chain A, direct measurement) | Structural | <i class="fa-solid fa-circle-xmark"></i> Refutes the seed's test design | Do Lys69 and Cys360 share one active site within a single chain? | Lys69 NZ to own PLP 1.31 Å (covalent aldimine); **Cys360 SG to same PLP 30.90 Å**; Asp361 OD1 25.35 Å; Tyr331 OH 10.74 Å. | Human ODC1 with Az1 fragment, 2.63 Å, PLP and Mg bound | High. Measured on a 2.63 Å structure. Shows the ODC site is composite across the dimer interface. |
| This run (Phenix superpose_pdbs, 4ZGZ chain A onto 4ZGY chain A) | Structural, computational | <i class="fa-solid fa-circle-check"></i> Supports, confirms the alignment | Does the experimental human AZIN1 structure agree with the alignment? | 55.9% identity, RMSD 1.669 Å over 233 backbone atoms. 4ZGZ models K69, C358, S274, D387 in direct UniProt numbering (99.7% agreement over 389 residues). | Human AZIN1 + Az1 fragment vs human ODC1 + Az1 fragment | High for Cα-level and identity statements. 4ZGZ is 5.81 Å, so side-chain rotamers are restrained, not observed. |
| This run (PLP pocket lining, 5 Å cutoff) | Structural, computational | <i class="fa-solid fa-circle-check"></i> Supports, supplies mechanism | Can AZIN1 build the PLP pocket? | ODC1 contributes 19 residues within 5 Å of PLP; superposed AZIN1 contributes 15, losing Lys69 side chain, Asp88→Ala, Arg154→His, Arg277→Ser274, Tyr278→Ser, Tyr389→Asp387. | Superposition frame | Medium-high. Pocket composition from a 5.81 Å model; residue identities firm, geometry soft. |
| QuickGO REST API, 114 annotation rows | Review/database | <i class="fa-solid fa-circle-check"></i> Supports, decisive for curation | How does GO:0004586 reach AZIN1, and how is the paralog treated? | AZIN1 `enables` IBA GO_Central GO_REF:0000033; **AZIN2 `NOT\|enables` IBA GO_Central GO_REF:0000033**; ODC1 `enables` with EXP, IDA, TAS. AZIN1 has no NOT-qualified annotation of any kind. | EBI QuickGO, live query | High. Database state at query time; a curator should re-verify before editing. |
| QuickGO, AZIN1 GO:0042978 | Review/database | <i class="fa-solid fa-circle-check"></i> Supports the replacement term | Does AZIN1 already have the correct MF? | GO:0042978 ornithine decarboxylase activator activity, **IDA**, PMID:17900240, plus IBA and IEA. | EBI QuickGO | High. Means removing GO:0004586 loses no information. |
| QuickGO, AZIN1 GO:0003824 | Review/database | <i class="fa-solid fa-triangle-exclamation"></i> Qualifies | Is there a second homology artefact? | GO:0003824 catalytic activity as IEA from InterPro, GO_REF:0000002. | EBI QuickGO | High. Same homology carry-over one level up the MF hierarchy. |
| [PMID: 8631929](https://pubmed.ncbi.nlm.nih.gov/8631929/) | Direct assay plus sequence | <i class="fa-solid fa-circle-xmark"></i> Refutes seed premise, supports the no-activity conclusion | Does antizyme inhibitor have ODC activity, and does it keep the active-site residues? | "Antizyme inhibitor contains amino acid residues required for formation of active sites of ODC, but it completely lacks ODC activity." | Rat heart AZI cDNA, cloned and expressed | High for the activity claim. Rat ortholog; 1996 assay detail limited in the abstract. |
| [PMID: 18369191](https://pubmed.ncbi.nlm.nih.gov/18369191/) | Structural (crystal structure) plus biochemical | <i class="fa-solid fa-circle-check"></i> Supports, supplies mechanism | Why is AzI catalytically inactive? | "Biochemical studies confirmed the lack of PLP binding and revealed that AzI exists as a monomer in solution while ODC is dimeric." "AzI is highly homologous to ODC but is not enzymatically active." | Mouse AzI (AZIN1), recombinant protein and crystal structure | High. Mouse ortholog; the human AZIN1 structure was not solved in that work. |
| [PMID: 10698696](https://pubmed.ncbi.nlm.nih.gov/10698696/) | Direct assay plus functional reconstitution | <i class="fa-solid fa-circle-check"></i> Supports the replacement function | Does AZI act by decarboxylation or by sequestering antizyme? | "AZI (which has no ODC activity) can release enzymically active ODC from antizyme suppression in vitro." | Mouse AZI, purified recombinant protein and mouse fibroblasts | High for mechanism. Mouse ortholog. |
| [PMID: 26305948](https://pubmed.ncbi.nlm.nih.gov/26305948/) | Structural | <i class="fa-solid fa-circle-check"></i> Supports, constrains interpretation | Does ODC catalysis require the assembled homodimer? | "Az1 suppresses polyamine production by inhibiting the assembly of the functional ODC homodimer." "Structural analysis revealed that Az1 sterically blocks ODC homodimerization." | Human ODC1 and AZIN1 structures with an Az1 fragment | High. Also the reason 4ZGZ cannot test AZIN1 self-association. |
| [PMID: 16916800](https://pubmed.ncbi.nlm.nih.gov/16916800/) | Direct assay | <i class="fa-solid fa-circle-check"></i> Supports (paralog precedent) | Does the ODC paralog AZIN2 decarboxylate ornithine or arginine? | "We conclude that mouse ODCp has no intrinsic decarboxylase activity, but it acts as a novel antizyme inhibitory protein (AZI2)." | Mouse Odcp transfected into HEK293T | High for AZIN2. Paralog, not AZIN1. Underlies the existing AZIN2 negation. |
| [PMID: 17900240](https://pubmed.ncbi.nlm.nih.gov/17900240/) | Direct assay | <i class="fa-solid fa-circle-check"></i> Supports (paralog, and the AZIN1 IDA reference) | Is human ODCp an arginine decarboxylase or an antizyme inhibitor? | "Measurements of the ODC activity and ODC degradation assay reveal that ODCp inhibits AZ1 function as efficiently as AZI both in vitro and in vivo." | Human ODCp/AZIN2 in vitro and in cells | High. Assays antizyme inhibition, not decarboxylation, which is why GO:0042978 is the right MF. |
| [PMID: 31509528](https://pubmed.ncbi.nlm.nih.gov/31509528/) | Direct assay | <i class="fa-solid fa-scale-balanced"></i> Competing | Can a residue-retaining ODC paralog still be a real decarboxylase? | "xlAZIN2 did not behave as an antizyme inhibitor, but it rather acts as an authentic decarboxylase forming cadaverine." | Xenopus laevis genes transfected into HEK293T | High. Family membership does not settle activity, so sequence conservation is a weak discriminator in either direction. |
| [PMID: 29108956](https://pubmed.ncbi.nlm.nih.gov/29108956/) | Direct assay | <i class="fa-solid fa-scale-balanced"></i> Competing | Do ODC-family paralogs have unexpected decarboxylase activities? | Mouse GM853 has leucine decarboxylase activity (Km 7.03 × 10⁻³ M for L-leucine) and cannot decarboxylate L-ornithine or L-lysine. | Mouse Gm853 transfected into HEK293T | High. Reinforces that PAINT propagation of GO:0004586 across this family is unsafe. |
| [PMID: 21318879](https://pubmed.ncbi.nlm.nih.gov/21318879/) | Review/database | <i class="fa-solid fa-circle-check"></i> Supports | Family-level statement of AZIN function | "AzI is highly homologous to ODC, but it lacks ornithine decarboxylating activity." | Review of the antizyme inhibitor family | Review-level orientation only. |

---

## Key findings

### F001: AZIN1 retains both ODC1 catalytic residues

<i class="fa-solid fa-circle-xmark"></i> The seed's premise is false at the sequence level.

Global Needleman-Wunsch alignment of human AZIN1 (448 aa) against human ODC1 (461 aa), BLOSUM62 with affine gaps, scored 1104 with 227 of 446 ungapped pairs identical (50.9%). ODC1 **Lys69**, annotated in UniProt as the N6-pyridoxal-phosphate Schiff-base lysine, aligns to AZIN1 **Lys69**. The local context is ODC1 `VTPFYAVKCNDSKAI` against AZIN1 `IKPFYTVKCNSAPAV`. ODC1 **Cys360**, annotated as an active site, "Proton donor; shared with dimeric partner", aligns to AZIN1 **Cys358**, in ODC1 `SSIWGPTCDGLDRIV` against AZIN1 `SSLWGPSCDELDQIV`.

Both assignments are robust to alignment parameters. I swept gap-open penalties of -6, -8, -10, -11, -12 and -14 against gap-extension penalties of -1 and -2. In all six settings the mapping was K69→K69 and C360→C358, with no shift. At 50.9% identity the alignment is well above the zone where ambiguity would be a concern for conserved core residues.

This has a direct consequence for the gene review. The free-text claim under scrutiny asserts residue loss as the reason to reject GO:0004586. That claim is contradicted by the sequence itself and by Murakami et al., who reported the same observation in 1996: antizyme inhibitor "contains amino acid residues required for formation of active sites of ODC, but it completely lacks ODC activity" ([PMID: 8631929](https://pubmed.ncbi.nlm.nih.gov/8631929/)). The curation conclusion is correct. The supporting sentence has to be rewritten.

### F002: the residues AZIN1 did lose are cofactor and substrate contacts

<i class="fa-solid fa-scale-balanced"></i> Ten of 14 conserved, four substituted, and all four substitutions are PLP or ornithine contacts.

Mapping all 14 UniProt-annotated functional positions of ODC1 through the alignment gives the full picture.

| ODC1 position | UniProt annotation | AZIN1 residue | Status |
|---|---|---|---|
| Lys69 | Active site, PLP Schiff base (LLP) | Lys69 | <i class="fa-solid fa-circle-check"></i> conserved |
| His197 | Stacks against the PLP ring | His197 | <i class="fa-solid fa-circle-check"></i> conserved |
| Ser200 | PLP binding | Ser | <i class="fa-solid fa-circle-check"></i> conserved |
| Gly237 | PLP binding | Gly | <i class="fa-solid fa-circle-check"></i> conserved |
| Glu274 | PLP binding | Glu | <i class="fa-solid fa-circle-check"></i> conserved |
| Pro275 | PLP binding | Pro | <i class="fa-solid fa-circle-check"></i> conserved |
| Gly276 | PLP binding | Gly | <i class="fa-solid fa-circle-check"></i> conserved |
| **Arg277** | **PLP binding** | **Ser274** | <i class="fa-solid fa-circle-xmark"></i> substituted |
| Ser303 | CK2 phosphosite | Ser | <i class="fa-solid fa-circle-check"></i> conserved |
| **Tyr331** | **L-ornithine binding, in trans from the partner chain; putrescine** | **Ser329** | <i class="fa-solid fa-circle-xmark"></i> substituted |
| **Asp332** | **L-ornithine and putrescine binding** | **Glu330** | <i class="fa-solid fa-circle-xmark"></i> substituted |
| Cys360 | Active site, proton donor, shared with dimeric partner | Cys358 | <i class="fa-solid fa-circle-check"></i> conserved |
| Asp361 | L-ornithine and putrescine binding | Asp | <i class="fa-solid fa-circle-check"></i> conserved |
| **Tyr389** | **L-ornithine, putrescine and PLP binding** | **Asp387** | <i class="fa-solid fa-circle-xmark"></i> substituted |

The substitutions at Arg277 and Tyr389 are invariant across all six gap-penalty settings. Both are annotated PLP contacts, and their loss is the sequence correlate of the biochemistry: Albeck et al. found "the absence of residues and interactions required for pyridoxal 5'-phosphate (PLP) binding suggests that AzI does not bind PLP" ([PMID: 18369191](https://pubmed.ncbi.nlm.nih.gov/18369191/)). Tyr331 is supplied in trans from the partner subunit, so losing it compounds the second defect, the monomeric state.

{{figure:plot_1.png|caption=ODC1 functional residues mapped onto AZIN1 through the global alignment, with the gap-penalty robustness sweep. The two covalent catalytic residues, Lys69 and Cys360, are retained in AZIN1 (as Lys69 and Cys358) under every gap setting tested. The PLP- and ornithine-binding residues Arg277, Tyr331, Asp332 and Tyr389 are substituted.}}

### F003: the PAINT annotation is over-annotated, with a different justification

<i class="fa-solid fa-circle-xmark"></i> Three independent primary studies report no ODC activity for AZIN1 orthologs.

Rat AZI, cloned and expressed, "completely lacks ODC activity" ([PMID: 8631929](https://pubmed.ncbi.nlm.nih.gov/8631929/)). Purified recombinant mouse AZI has no ODC activity and instead "can release enzymically active ODC from antizyme suppression in vitro" ([PMID: 10698696](https://pubmed.ncbi.nlm.nih.gov/10698696/)). Mouse AzI, by crystallography plus biochemistry, "is highly homologous to ODC but is not enzymatically active", with the monomeric state and absent PLP binding giving "two independent explanations for its lack of enzymatic activity" ([PMID: 18369191](https://pubmed.ncbi.nlm.nih.gov/18369191/)). The family review states the same ([PMID: 21318879](https://pubmed.ncbi.nlm.nih.gov/21318879/)), though as review-level orientation only.

The informative replacement MF is **GO:0042978 ornithine decarboxylase activator activity**, which describes what AZIN1 does: it binds antizyme with higher affinity than ODC does, freeing ODC from degradation. That is what the Nilsson reconstitution assay measured directly.

Family evidence argues against writing "catalytically dead" as an absolute family rule. Xenopus xlAZIN2/xlODC2 "did not behave as an antizyme inhibitor, but it rather acts as an authentic decarboxylase forming cadaverine" ([PMID: 31509528](https://pubmed.ncbi.nlm.nih.gov/31509528/)), and mouse GM853 is a leucine decarboxylase with Km 7.03 × 10⁻³ M that cannot decarboxylate L-ornithine or L-lysine ([PMID: 29108956](https://pubmed.ncbi.nlm.nih.gov/29108956/)). Family membership does not settle activity in either direction, which is why homology-driven PAINT propagation of GO:0004586 across this family is unsafe.

### F004: GO already negates the same term on the paralog AZIN2, from the same reference

<i class="fa-solid fa-lightbulb"></i> The decisive curation fact is an internal database inconsistency.

A QuickGO REST query over three accessions returned 114 annotation rows. For GO:0004586:

| Gene | Accession | Qualifier | Evidence | Assigner | Reference |
|---|---|---|---|---|---|
| AZIN1 | O14977 | `enables` | IBA | GO_Central | GO_REF:0000033 |
| **AZIN2** | **Q96A70** | **`NOT\|enables`** | **IBA** | **GO_Central** | **GO_REF:0000033** |
| ODC1 | P11926 | `enables` | EXP, IDA, TAS, ISS, IBA, IEA | multiple | PMID:17407445, PMID:17900240, PMID:2317811 |

This confirms the seed's claim about provenance directly: GO:0004586 does reach AZIN1 by PAINT. It also shows that the two AZIN paralogs were treated oppositely at the same family node from the same reference. The experimental basis for the AZIN2 negation ([PMID: 16916800](https://pubmed.ncbi.nlm.nih.gov/16916800/), [PMID: 17900240](https://pubmed.ncbi.nlm.nih.gov/17900240/)) is no stronger than the basis for negating AZIN1 ([PMID: 8631929](https://pubmed.ncbi.nlm.nih.gov/8631929/), [PMID: 10698696](https://pubmed.ncbi.nlm.nih.gov/10698696/), [PMID: 18369191](https://pubmed.ncbi.nlm.nih.gov/18369191/)). The asymmetry is an annotation inconsistency, not a biological distinction.

AZIN1 carries no NOT-qualified annotation of any kind at present. It already has GO:0042978 with IDA from [PMID: 17900240](https://pubmed.ncbi.nlm.nih.gov/17900240/), so the replacement term is in place. It also carries GO:0003824 catalytic activity as IEA from InterPro (GO_REF:0000002), which is the same homology artefact one level up the MF hierarchy.

### F005 and F006: the structure shows why the seed's test cannot work

<i class="fa-solid fa-microscope"></i> ODC1 Cys360 is 30.90 Å from the PLP of its own subunit.

PDB 4ZGZ is human AZIN1 bound to a C-terminal fragment of antizyme 1, X-ray, 5.81 Å ([PMID: 26305948](https://pubmed.ncbi.nlm.nih.gov/26305948/)). It uses direct UniProt numbering (99.7% agreement with O14977 over 389 modelled residues) and models residue 69 as Lys, 358 as Cys, 274 as Ser and 387 as Asp. That confirms the alignment-derived mapping from experimental density rather than from a scoring matrix.

`phenix.superpose_pdbs` fitted 4ZGZ chain A onto 4ZGY chain A (human ODC1 with the same Az1 fragment, 2.63 Å, PLP and Mg bound): 55.9% identity over the aligned region, RMSD 1.669 Å over 233 matching backbone atoms. Distances to the ODC1 PLP in that frame:

| Residue | ODC1 distance to PLP (Å) | AZIN1 equivalent | AZIN1 distance (Å) | Cα deviation (Å) |
|---|---|---|---|---|
| Lys69 NZ | **1.31** (covalent internal aldimine) | Lys69 NZ | 8.79 | 1.04 |
| Tyr389 OH | 2.52 | Asp387 OD1 | 5.56 | 0.50 |
| Tyr331 OH | 10.74 | Ser329 | not measured | not measured |
| Asp361 OD1 | 25.35 | Asp | not measured | not measured |
| **Cys360 SG** | **30.90** | Cys358 SG | 32.29 | 1.30 |

The 30.90 Å figure is the heart of the matter. The catalytic cysteine is supplied **in trans** by the partner subunit. The two residues the seed asked about are at opposite ends of the protein with respect to any one PLP site. A monomer cannot assemble an active site no matter how perfectly it conserves both. That is the AZIN1 situation: Albeck et al. measured AzI as a monomer in solution while ODC is dimeric ([PMID: 18369191](https://pubmed.ncbi.nlm.nih.gov/18369191/)), and Wu et al. showed that "Az1 suppresses polyamine production by inhibiting the assembly of the functional ODC homodimer" ([PMID: 26305948](https://pubmed.ncbi.nlm.nih.gov/26305948/)), confirming the assembled dimer is required for catalysis.

The pocket comparison gives the structural correlate of the PLP-binding failure. Nineteen ODC1 residues lie within 5 Å of its PLP; superposed AZIN1 contributes 15, losing Lys69 (side chain), Asp88 (Ala in AZIN1), Arg154 (His), Arg277 (Ser274), Tyr278 (Ser) and Tyr389 (Asp387). Both arginines that would anchor the cofactor phosphate and ring are gone.

{{figure:plot_2.png|caption=Phenix superposition of human AZIN1 (PDB 4ZGZ chain A) onto PLP-bound human ODC1 (PDB 4ZGY chain A), RMSD 1.669 A over 233 backbone atoms. ODC1 Lys69 NZ sits 1.31 A from its own PLP as a covalent aldimine, while ODC1 Cys360 SG sits 30.90 A from that same PLP, because the catalytic cysteine comes from the partner subunit. AZIN1 substitutes at the PLP phosphate- and ring-anchoring positions Arg277 and Tyr389.}}

<i class="fa-solid fa-triangle-exclamation"></i> Three caveats on the structural work. 4ZGZ is 5.81 Å, so AZIN1 side-chain rotamers are restrained during refinement rather than observed, which makes the 8.79 Å Lys69 figure unreliable at the rotamer level; the 1.04 Å Cα agreement and the residue identities are firm. The absence of PLP in 4ZGZ is uninformative on its own, since no ligand could be modelled at that resolution, so the PLP evidence rests on the solution biochemistry in [PMID: 18369191](https://pubmed.ncbi.nlm.nih.gov/18369191/). 4ZGZ cannot test AZIN1 oligomeric state, because antizyme is bound and antizyme sterically blocks ODC-family homodimerization.

---

## Mechanistic model

```dot
digraph azin1 {
  rankdir=TB;
  "ODC active site is composite,\nbuilt across the dimer interface" -> "ODC1 Cys360 is 30.9 A\nfrom its own PLP";
  "ODC1 Cys360 is 30.9 A\nfrom its own PLP" -> "Residue-presence test\nis uninformative";
  "AZIN1 retains\nLys69 and Cys358" -> "Residue-presence test\nis uninformative";
  "AZIN1 loses R277, Y331,\nD332, Y389" -> "No PLP binding";
  "AZIN1 is monomeric\nin solution" -> "No composite active site";
  "No PLP binding" -> "No ornithine\ndecarboxylase activity";
  "No composite active site" -> "No ornithine\ndecarboxylase activity";
  "No ornithine\ndecarboxylase activity" -> "GO:0004586 is\nover-annotated";
  "PAINT propagation\nGO_REF:0000033" -> "GO:0004586 is\nover-annotated";
  "GO:0004586 is\nover-annotated" -> "Change to NOT|enables,\nmirroring AZIN2";
  "AZIN1 binds antizyme 1 with\nhigher affinity than ODC" -> "GO:0042978 ODC activator\nactivity, IDA, already present";
}
```

The polyamine circuit explains why a catalytically dead ODC paralog is useful. ODC1 is the first enzyme of polyamine biosynthesis and is degraded by the 26S proteasome in a ubiquitin-independent way after antizyme 1 binds it. Antizyme both inactivates ODC and blocks its homodimerization ([PMID: 26305948](https://pubmed.ncbi.nlm.nih.gov/26305948/)). AZIN1 binds antizyme with higher affinity than ODC does, which releases ODC from antizyme suppression and restores catalysis ([PMID: 10698696](https://pubmed.ncbi.nlm.nih.gov/10698696/)). The molecular function is competitive sequestration of a degradation adaptor. AZIN1 retains the ODC fold and much of the ODC surface, which is how it binds antizyme, and it has lost the cofactor pocket and the self-association that would make it an enzyme.

That split is why the seed's test fails. Antizyme binding uses the ODC-like surface, so the fold and most residues are conserved for a reason unconnected to catalysis. Selection has preserved Lys69 and Cys358 as part of a conserved scaffold while removing the four contacts that would bind PLP and ornithine. A residue-presence argument reads the conserved scaffold and misses the functional divergence.

| | ODC1 (P11926) | AZIN1 (O14977) |
|---|---|---|
| Fold | PLP-dependent decarboxylase, class III | same fold, 50.9% identity |
| Lys69 (Schiff base) | present, covalent to PLP at 1.31 Å | present, no PLP |
| Cys360 equivalent | present, acts in trans | present as Cys358, no partner subunit |
| PLP binding | yes | no ([PMID: 18369191](https://pubmed.ncbi.nlm.nih.gov/18369191/)) |
| Oligomeric state | homodimer | monomer ([PMID: 18369191](https://pubmed.ncbi.nlm.nih.gov/18369191/)) |
| Ornithine decarboxylase activity | yes, EXP/IDA | no, three primary studies |
| Antizyme binding | yes, leads to its own degradation | yes, higher affinity, sequesters antizyme |
| Correct MF term | GO:0004586 | GO:0042978 |

---

## GO curation implications

All entries below are **leads requiring curator verification**. The QuickGO state was read live during this investigation and should be re-checked before any edit.

| Term | Current state | Proposed action | Confidence | Basis |
|---|---|---|---|---|
| GO:0004586 ornithine decarboxylase activity (MF) | `enables`, IBA, GO_Central, GO_REF:0000033 | <i class="fa-solid fa-circle-xmark"></i> Change to `NOT\|enables`, or remove. `NOT` is preferable because it blocks future PAINT re-propagation and mirrors AZIN2. | High | PMID 8631929, 10698696, 18369191; AZIN2 precedent |
| GO:0042978 ornithine decarboxylase activator activity (MF) | `enables`, IDA (PMID:17900240), IBA, IEA | <i class="fa-solid fa-circle-check"></i> Retain as the core molecular function | High | PMID 10698696, 17900240 |
| GO:0003824 catalytic activity (MF) | IEA, InterPro, GO_REF:0000002 | <i class="fa-solid fa-triangle-exclamation"></i> Remove or flag as the same homology artefact one level up | Medium | Follows from the GO:0004586 assessment |
| GO:0009446 putrescine biosynthetic process (BP) | present | <i class="fa-solid fa-circle-question"></i> Review. AZIN1 regulates the pathway and does not catalyse a step in it. A regulation-of term is more accurate. | Medium | Mechanism is sequestration of antizyme |
| GO:0042177 negative regulation of protein catabolic process (BP) | present | <i class="fa-solid fa-circle-check"></i> Retain. This is what AZIN1 does to ODC. | High | PMID 10698696 |
| GO:1902269 positive regulation of polyamine transmembrane transport (BP) | IBA | <i class="fa-solid fa-scale-balanced"></i> Retain as IBA. Antizyme inhibits polyamine uptake, so relieving antizyme raises transport, but I did not verify a direct human AZIN1 transport assay. | Medium | Pathway inference |
| GO:0005737 cytoplasm (CC) | present | Not assessed in this investigation | not assessed | not assessed |

The MF question is the one the seed raised, and the answer is that AZIN1 does not directly have GO:0004586. Because the informative replacement term GO:0042978 is already annotated with IDA, there is no information loss in negating or removing GO:0004586. I am not recommending "protein binding" anywhere; GO:0042978 is the more informative term and it is supported by a direct functional assay.

The free-text claim that prompted this review should be corrected. A correct replacement sentence would read along these lines: AZIN1 retains the ODC catalytic residues Lys69 and Cys358 but has lost the PLP-binding residues Arg277 and Tyr389 and the trans-acting ornithine contact Tyr331, and it is monomeric in solution, so it cannot assemble the composite active site that ODC builds at its homodimer interface.

---

## Mechanistic scope

The molecular activity being tested is decarboxylation of L-ornithine to putrescine with PLP as cofactor, requiring the Schiff-base lysine from one subunit and the proton-donor cysteine from the partner. That is the direct gene-product activity in question.

What AZIN1 directly does instead is bind antizyme 1 with higher affinity than ODC does, releasing enzymically active ODC from antizyme suppression. This is a direct protein activity measured with purified recombinant protein in vitro ([PMID: 10698696](https://pubmed.ncbi.nlm.nih.gov/10698696/)) and with ODC activity and degradation assays in vitro and in vivo ([PMID: 17900240](https://pubmed.ncbi.nlm.nih.gov/17900240/)).

Downstream of that activity sit rising intracellular polyamine levels, increased polyamine uptake, cellular proliferation, and the tumour phenotypes reported for AZIN1 in gastric, breast, hepatocellular and oesophageal contexts ([PMID: 27870265](https://pubmed.ncbi.nlm.nih.gov/27870265/), review-level). None of those is a molecular function of AZIN1 and none bears on GO:0004586. A curator should keep them out of the MF assessment. The frequent reporting of elevated polyamines in AZIN1-overexpressing cells is a pathway consequence of relieving ODC degradation, not evidence that AZIN1 itself decarboxylates anything.

---

## Conflicts and alternatives

**The strongest conflict is with the seed's own premise, not with its conclusion.** The alignment it requested disproves the mechanism it assumed. Anyone editing the review on the basis of "AZIN1 lost the catalytic residues" would introduce an error that a reviewer could falsify in one alignment.

**Family-level activity is genuinely heterogeneous.** Xenopus xlAZIN2/xlODC2 is an authentic lysine/ornithine decarboxylase forming cadaverine ([PMID: 31509528](https://pubmed.ncbi.nlm.nih.gov/31509528/)) and mouse GM853 is a leucine decarboxylase ([PMID: 29108956](https://pubmed.ncbi.nlm.nih.gov/29108956/)). This cuts both ways. It argues against a blanket family rule that AZIN proteins are dead, and it argues strongly against PAINT propagating GO:0004586 across the family by homology. The right level for the fix may be the PAINT node, not AZIN1 alone.

**Paralog confusion is a real hazard here.** AZIN2 is also called ODCp and ODC-like. Several assays in the literature were done on AZIN2, not AZIN1, and the two have been conflated. The GO:0042978 IDA on AZIN1 cites PMID:17900240, a paper whose primary subject is human ODCp/AZIN2. A curator should verify that the AZIN1 IDA is correctly attributed.

**Organism mismatch.** The decisive no-activity assays are rat ([PMID: 8631929](https://pubmed.ncbi.nlm.nih.gov/8631929/)) and mouse ([PMID: 10698696](https://pubmed.ncbi.nlm.nih.gov/10698696/), [PMID: 18369191](https://pubmed.ncbi.nlm.nih.gov/18369191/)). The human AZIN1 structure 4ZGZ exists but carries no enzymology. The negation on the human entry is an inference from orthologs, reasonable given the conservation pattern, and it should be labelled as inference.

**Isoform question.** AZIN1 undergoes A-to-I RNA editing that changes its conformation, reported in the cancer literature ([PMID: 27870265](https://pubmed.ncbi.nlm.nih.gov/27870265/), review-level). I did not test whether any edited isoform recovers catalytic properties. Nothing suggests it does, since the edit does not restore the lost PLP contacts, but this was not checked.

**Database carry-over.** GO:0003824 arrives by IEA from InterPro and GO:0004586 by IBA from PAINT. Both originate from the same fact: AZIN1 looks like ODC. Fixing one without the other leaves half the artefact in place.

---

## Limitations and knowledge gaps

1. **No primary assay on human AZIN1 protein.** Checked: PubMed across six query formulations, plus the UniProt and QuickGO records. Why it matters: a `NOT|enables` on the human entry would rest on orthologs. How to resolve: a decarboxylase assay on purified recombinant human AZIN1, or a citation to one I did not find.

2. **AZIN1 side-chain geometry is not experimentally determined.** Checked: 4ZGZ is 5.81 Å and is the only human AZIN1 structure I located. Why it matters: the 8.79 Å Lys69-to-PLP distance is a restrained model value, not an observation. How to resolve: a higher-resolution human AZIN1 structure, or use the mouse AzI coordinates from [PMID: 18369191](https://pubmed.ncbi.nlm.nih.gov/18369191/) for rotamer-level claims.

3. **No PLP-binding measurement on the human protein.** Checked: 4ZGZ has no non-water heteroatoms, which at 5.81 Å is uninformative. Why it matters: the PLP argument is the strongest mechanistic one and it comes from mouse. How to resolve: isothermal titration calorimetry or a spectroscopic PLP-binding assay on human AZIN1.

4. **Human AZIN1 oligomeric state is unverified directly.** Checked: 4ZGZ has antizyme bound, and antizyme blocks ODC-family homodimerization ([PMID: 26305948](https://pubmed.ncbi.nlm.nih.gov/26305948/)), so the structure cannot report on self-association. Why it matters: monomeric state is one of the two mechanistic pillars. How to resolve: SEC-MALS or analytical ultracentrifugation on human AZIN1 alone.

5. **The AlphaFold model could not be fetched.** The EBI files endpoint returned HTTP 404 for `AF-O14977-F1-model_v4.pdb`. No predicted-model comparison was run and none is claimed anywhere in this report.

6. **Why AZIN1 and AZIN2 diverged at the same PAINT node.** Checked: QuickGO shows the asymmetry but not the curator reasoning. Why it matters: the fix may belong at the family node rather than at AZIN1 alone. How to resolve: inspect the PAINT family tree annotation for GO_REF:0000033 and see which other ODC-family members inherit GO:0004586. The seed instructed against surveying the whole family, so I did not do this.

7. **Alignment method.** Biopython is not in the executor's allowed imports, so the alignment used a hand-implemented Needleman-Wunsch with affine gaps. The gap-penalty sweep and the independent structural confirmation from 4ZGZ are the controls against implementation error, and both agree.

---

## Proposed follow-up experiments and actions

<i class="fa-solid fa-flask"></i> **Decarboxylase assay on purified recombinant human AZIN1.** Measure ¹⁴CO₂ release from L-[1-¹⁴C]ornithine, with human ODC1 as a positive control and PLP supplied in excess. This single assay converts the ortholog-based negation into a direct one. A null result with ODC1 active in the same experiment settles GO:0004586 on the human entry.

<i class="fa-solid fa-vial"></i> **PLP binding on human AZIN1.** Isothermal titration calorimetry, or the characteristic 420 nm absorbance of the internal aldimine, comparing AZIN1 against ODC1. Predicted result from the residue mapping: no detectable binding.

<i class="fa-solid fa-vial"></i> **Oligomeric state by SEC-MALS.** Human AZIN1 alone, without antizyme, against human ODC1. Predicted result: AZIN1 monomeric at concentrations where ODC1 is dimeric, matching the mouse result in [PMID: 18369191](https://pubmed.ncbi.nlm.nih.gov/18369191/).

<i class="fa-solid fa-dna"></i> **Gain-of-function rescue.** Introduce S274R and D387Y into AZIN1 and test for PLP binding and decarboxylation, alone and combined with a dimer-interface repair. If restoring the PLP contacts alone does not restore activity, that confirms the monomer requirement is independent and not a downstream consequence of losing the cofactor.

<i class="fa-solid fa-microscope"></i> **Higher-resolution structure.** A human AZIN1 structure better than 5.81 Å, or re-analysis of the mouse AzI coordinates from [PMID: 18369191](https://pubmed.ncbi.nlm.nih.gov/18369191/), would give observed rotamers for the PLP pocket in place of the restrained values used here.

<i class="fa-solid fa-magnifying-glass"></i> **PAINT node audit.** Retrieve the GO_REF:0000033 family tree for the ODC/AZIN family and list every member inheriting GO:0004586. If the node propagates the term broadly across AZINs, a node-level correction fixes AZIN1 and its orthologs at once and prevents recurrence. This requires explicit scope expansion, since the seed said not to survey the family.

---

## Curation leads

All items below require curator verification.

### Candidate action changes

- Change AZIN1 GO:0004586 from `enables` to `NOT|enables`, citing PMID:8631929, PMID:10698696 and PMID:18369191, and note the AZIN2 precedent (Q96A70, `NOT|enables`, GO_REF:0000033). Alternative: remove the annotation. `NOT` is preferred because it blocks PAINT re-propagation.
- Flag AZIN1 GO:0003824 (IEA, InterPro, GO_REF:0000002) as the same homology artefact.
- Retain GO:0042978 as the core molecular function, with the IDA from PMID:17900240.
- Correct the free-text claim of catalytic residue loss, replacing it with the PLP-binding plus monomer mechanism.
- Review GO:0009446 as regulation of putrescine biosynthesis rather than participation in it.

### Candidate reference snippets to verify

| PMID | Snippet to verify |
|---|---|
| 8631929 | "Antizyme inhibitor contains amino acid residues required for formation of active sites of ODC, but it completely lacks ODC activity." |
| 10698696 | "AZI (which has no ODC activity) can release enzymically active ODC from antizyme suppression in vitro" |
| 18369191 | "AzI is highly homologous to ODC but is not enzymatically active." |
| 18369191 | "the absence of residues and interactions required for pyridoxal 5'-phosphate (PLP) binding suggests that AzI does not bind PLP" |
| 18369191 | "Our findings that AzI exists as a monomer and is unable to bind PLP provide two independent explanations for its lack of enzymatic activity" |
| 18369191 | "Biochemical studies confirmed the lack of PLP binding and revealed that AzI exists as a monomer in solution while ODC is dimeric." |
| 26305948 | "Structural analysis revealed that Az1 sterically blocks ODC homodimerization." |
| 26305948 | "Az1 suppresses polyamine production by inhibiting the assembly of the functional ODC homodimer" |
| 16916800 | "We conclude that mouse ODCp has no intrinsic decarboxylase activity, but it acts as a novel antizyme inhibitory protein (AZI2)." |
| 17900240 | "Measurements of the ODC activity and ODC degradation assay reveal that ODCp inhibits AZ1 function as efficiently as AZI both in vitro and in vivo." |
| 31509528 | "xlAZIN2 did not behave as an antizyme inhibitor, but it rather acts as an authentic decarboxylase forming cadaverine" |
| 21318879 | "AzI is highly homologous to ODC, but it lacks ornithine decarboxylating activity." |

### Suggested questions for the curator

Should the fix be applied at the PAINT family node rather than at AZIN1 alone, given the heterogeneity of the ODC/AZIN family (Xenopus xlAZIN2 is a real decarboxylase, mouse GM853 is a leucine decarboxylase)? Is the GO:0042978 IDA on AZIN1 correctly attributed, given that PMID:17900240 primarily assays human ODCp/AZIN2? Does the review need a statement that the negation on human AZIN1 is an ortholog-based inference, since no human AZIN1 decarboxylase assay was found?

---

## Evidence base

| PMID | Paper | Role in this report |
|---|---|---|
| [8631929](https://pubmed.ncbi.nlm.nih.gov/8631929/) | *Cloning of antizyme inhibitor, a highly homologous protein to ornithine decarboxylase* | The original observation that AZI keeps the ODC active-site residues and has no ODC activity. Refutes the seed premise and supports the curation conclusion at once. |
| [18369191](https://pubmed.ncbi.nlm.nih.gov/18369191/) | *Crystallographic and biochemical studies revealing the structural basis for antizyme inhibitor function* | Supplies the mechanism: no PLP binding, monomeric in solution, two independent reasons for inactivity. The single most informative paper for this curation decision. |
| [10698696](https://pubmed.ncbi.nlm.nih.gov/10698696/) | *Antizyme inhibitor is rapidly induced in growth-stimulated mouse fibroblasts and releases ornithine decarboxylase from antizyme suppression* | Direct assay with purified recombinant protein establishing both the absence of ODC activity and the replacement function. |
| [26305948](https://pubmed.ncbi.nlm.nih.gov/26305948/) | *Structural basis of antizyme-mediated regulation of polyamine homeostasis* | Source of PDB 4ZGZ and 4ZGY, used for all structural measurements here. Establishes that ODC catalysis requires the assembled homodimer, and that Az1 blocks that assembly. |
| [16916800](https://pubmed.ncbi.nlm.nih.gov/16916800/) | *Mouse ornithine decarboxylase-like gene encodes an antizyme inhibitor devoid of ornithine and arginine decarboxylating activity* | Underlies the existing `NOT|enables` on AZIN2, the precedent for negating the same term on AZIN1. |
| [17900240](https://pubmed.ncbi.nlm.nih.gov/17900240/) | *Human ornithine decarboxylase paralogue (ODCp) is an antizyme inhibitor but not an arginine decarboxylase* | The reference carried by the GO:0042978 IDA on AZIN1. Assays antizyme inhibition, not decarboxylation. |
| [31509528](https://pubmed.ncbi.nlm.nih.gov/31509528/) | *Polyamine biosynthesis in Xenopus laevis: the xlAZIN2/xlODC2 gene encodes a lysine/ornithine decarboxylase* | Competing evidence: an AZIN-family protein that is a genuine decarboxylase. Argues against blanket family rules in either direction. |
| [29108956](https://pubmed.ncbi.nlm.nih.gov/29108956/) | *The mouse Gm853 gene encodes a novel enzyme: Leucine decarboxylase* | Competing evidence: an ODC-family paralog with a different substrate, Km 7.03 × 10⁻³ M for L-leucine. Shows PAINT propagation across this family is unsafe. |
| [21318879](https://pubmed.ncbi.nlm.nih.gov/21318879/) | *Identification, assay, and functional analysis of the antizyme inhibitor family* | Review-level confirmation of the family consensus. Orientation only. |
| [20095969](https://pubmed.ncbi.nlm.nih.gov/20095969/) | *Regulation of cellular polyamine levels and cellular proliferation by antizyme and antizyme inhibitor* | Review-level description of the ODC/antizyme/AZIN circuit used for the mechanistic framing. |
| [27870265](https://pubmed.ncbi.nlm.nih.gov/27870265/) | *Antizyme inhibitor 1: a potential carcinogenic molecule* | Review-level source for the downstream cancer phenotypes kept out of the MF assessment, and for the A-to-I editing of AZIN1. |

---

## Provenance

Every number in this report comes from code that was executed, not from inference. Artefacts written to `provenance/`:

| File | Contents |
|---|---|
| `evidence_matrix.csv` | Literature and computational evidence rows |
| `GO_decision_table_AZIN1.csv` | The 7-row GO decision table |
| `quickgo_annotations_AZIN1_AZIN2_ODC1.csv` | 114 QuickGO annotation rows for O14977, Q96A70, P11926 |
| `out/azin1_odc1_catalytic_residues.json` | Alignment result for Lys69 and Cys360 across six gap settings |
| `out_odc1_functional_residues_in_azin1.csv` | All 14 ODC1 functional positions mapped onto AZIN1 |
| `superposition_active_site_distances.csv` | Distances to PLP in the Phenix superposition frame |
| `pdb_ligand_chain_summary.csv` | Ligand and chain inventory for 4ZGZ, 4ZGY, 1D7K |
| `4ZGZ.pdb`, `4ZGY.pdb`, `1D7K.pdb` | Downloaded coordinates |
| `AZIN1_4ZGZ_chainA.pdb`, `ODC1_4ZGY_chainA.pdb`, `ODC1_1D7K_chainA.pdb` | Extracted single chains |
| `AZIN1_fitted_on_ODC1.pdb` | Phenix superposition output |
| `plot_1.png`, `plot_2.png` | The two figures embedded above |

**Methods note.** The pairwise alignment used a hand-implemented Needleman-Wunsch with affine gaps (Gotoh) and an embedded BLOSUM62 matrix, because Biopython is not in the executor's allowed imports. Sequences came from the UniProt REST API. Annotations came from the EBI QuickGO REST API. Structures came from the RCSB search and data REST APIs. The superposition used `phenix.superpose_pdbs` with its default backbone selection and internal sequence alignment.

**Attempted and failed, reported rather than worked around.** The AlphaFold model fetch for `AF-O14977-F1-model_v4.pdb` returned HTTP 404, so no predicted-model comparison was performed or claimed. The first `phenix.superpose_pdbs` call, with explicit `selection_fixed` and `selection_moving` chain arguments, failed with "Moving and fixed selections must select same number of atoms"; it was rerun on pre-extracted single-chain files with no selection arguments, which is the result reported here. Six PubMed queries returned zero results before reformulation with author names and distinctive abstract phrasing.


## Artifacts

- [OpenScientist final report](openscientist_artifacts/final_report.html)
- [OpenScientist final report](openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](openscientist_artifacts/provenance.json)
- [OpenScientist GO decision table AZIN1](openscientist_artifacts/provenance_GO_decision_table_AZIN1.csv)
- [OpenScientist evidence matrix](openscientist_artifacts/provenance_evidence_matrix.csv)
- [OpenScientist azin1 odc1 catalytic residues](openscientist_artifacts/provenance_out_azin1_odc1_catalytic_residues.json)
- [OpenScientist out odc1 functional residues in azin1](openscientist_artifacts/provenance_out_odc1_functional_residues_in_azin1.csv)
- [OpenScientist pdb ligand chain summary](openscientist_artifacts/provenance_pdb_ligand_chain_summary.csv)
- [OpenScientist plot 1](openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist quickgo annotations AZIN1 AZIN2 ODC1](openscientist_artifacts/provenance_quickgo_annotations_AZIN1_AZIN2_ODC1.csv)
- [OpenScientist superposition active site distances](openscientist_artifacts/provenance_superposition_active_site_distances.csv)

## Reference Validation

Checked with `linkml-reference-validator` 0.9.1.

| Outcome | Count |
| --- | --- |
| References checked | 13 |
| Resolved | 11 |
| Unresolved (possible confabulation) | 2 |
| Unverifiable | 0 |
| Quoted claims checked | 8 |
| Quoted claims found in source | 8 |
| Quoted claims **not** found in source | 0 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 11 |
| On topic | 10 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:10698696` (19 mentions) - Identifier did not resolve to a record
- `PMID:16916800` (8 mentions) - Identifier did not resolve to a record

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMID:10698696`: "can release enzymically active ODC from antizyme suppression in vitro"
  - Reference did not resolve, so the quote could not be checked