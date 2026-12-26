---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-20T03:18:35.126049'
end_time: '2026-12-20T03:26:42.418339'
duration_seconds: 487.29
template_file: templates/gene_hypothesis_deep_research.md
template_variables:
  organism: human
  gene: GPR139
  gene_symbol: GPR139
  uniprot_accession: Q6DWJ6
  taxon_id: NCBITaxon:9606
  taxon_label: Homo sapiens
  focus_type: function_assignment
  hypothesis_slug: function-hypothesis-go-0004985
  hypothesis_text: GPR139 has G protein-coupled opioid receptor activity (GO:0004985).
  term_context: '- Term: G protein-coupled opioid receptor activity (GO:0004985)

    - Evidence type: IDA

    - Original reference: PMID:40701991'
  reference_context: '- PMID:40701991'
  source_file: genes/human/GPR139/GPR139-ai-review.yaml
  source_selector: existing_annotations[10].function_hypothesis
  source_context_yaml: "term:\n  id: GO:0004985\n  label: G protein-coupled opioid\
    \ receptor activity\nevidence_type: IDA\noriginal_reference_id: PMID:40701991"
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
provider_job_id: 1fc65cd2-d109-464f-80c8-5c96b739c78a
provider_job_url: https://www.openscientist.io/job/1fc65cd2-d109-464f-80c8-5c96b739c78a
run_metadata:
  job_id: 1fc65cd2-d109-464f-80c8-5c96b739c78a
citation_count: 17
reference_validation:
  total_references: 18
  verified: 18
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 18
  on_topic: 9
  validator_version: 0.9.1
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
- filename: provenance_final_report_iter1.md
  path: openscientist_artifacts/provenance_final_report_iter1.md
  media_type: text/markdown
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report iter1
- filename: provenance_out_GPR139_GO0004985_evidence_matrix.csv
  path: openscientist_artifacts/provenance_out_GPR139_GO0004985_evidence_matrix.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist GPR139 GO0004985 evidence matrix
- filename: provenance_out_GPR139_GO_decision_table.csv
  path: openscientist_artifacts/provenance_out_GPR139_GO_decision_table.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist GPR139 GO decision table
- filename: provenance_out_dynorphin_into_GPR139_clashes.csv
  path: openscientist_artifacts/provenance_out_dynorphin_into_GPR139_clashes.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist dynorphin into GPR139 clashes
- filename: provenance_out_dynorphin_transfer_clash_panel.csv
  path: openscientist_artifacts/provenance_out_dynorphin_transfer_clash_panel.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist dynorphin transfer clash panel
- filename: provenance_out_gpr139_pairwise_identity.csv
  path: openscientist_artifacts/provenance_out_gpr139_pairwise_identity.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gpr139 pairwise identity
- filename: provenance_out_superposition_stats.json
  path: openscientist_artifacts/provenance_out_superposition_stats.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist superposition stats
- filename: provenance_out_vestibule_electrostatics.csv
  path: openscientist_artifacts/provenance_out_vestibule_electrostatics.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist vestibule electrostatics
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

- **Focus type:** function_assignment
- **Hypothesis slug:** function-hypothesis-go-0004985
- **Source file:** genes/human/GPR139/GPR139-ai-review.yaml
- **Source selector:** existing_annotations[10].function_hypothesis

## Seed Hypothesis

GPR139 has G protein-coupled opioid receptor activity (GO:0004985).

## Term and Decision Context

- Term: G protein-coupled opioid receptor activity (GO:0004985)
- Evidence type: IDA
- Original reference: PMID:40701991

## Reference Context

- PMID:40701991

## Source Context YAML

```yaml
term:
  id: GO:0004985
  label: G protein-coupled opioid receptor activity
evidence_type: IDA
original_reference_id: PMID:40701991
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

# GPR139 and GO:0004985 (G protein-coupled opioid receptor activity)

AIGR gene hypothesis deep research. Organism: human (NCBITaxon:9606). Gene: GPR139. UniProt: Q6DWJ6.
Focus type: function_assignment. Hypothesis slug: `function-hypothesis-go-0004985`.
Source: `genes/human/GPR139/GPR139-ai-review.yaml`, selector `existing_annotations[10].function_hypothesis`.
Term context: GO:0004985, evidence IDA, original reference PMID:40701991.

**Seed hypothesis:** GPR139 has G protein-coupled opioid receptor activity (GO:0004985).

---

## Summary

<i class="fa-scale-balanced"></i> **Verdict: partially supported. The ligand claim holds, the term as stated is one ontology level too broad, and the recognition mechanism the term implies is contradicted by structure.**

The underlying experiment is sound. Li et al. 2025 ([PMID: 40701991](https://pubmed.ncbi.nlm.nih.gov/40701991/)) show that prodynorphin-derived peptides bind human GPR139 with Ki 12-85 nM in competition against [3H]-JNJ-63533054 (Kd about 20 nM), that they activate Gq/11 without recruiting beta-arrestin, and that the resulting calcium and firing responses in mouse medial habenula are abolished in Gpr139 knockout tissue and blocked by the selective antagonist JNJ-3792165. That combination, ligand binding plus ligand-dependent G protein activation with genetic validation, is exactly what a molecular function term in this branch of GO asks for. IDA is the right evidence code, and the annotation is not a database carry-over.

The term choice is where the annotation overreaches. GO:0004985 is defined by ligand class ("Combining with an opioid ... and transmitting the signal across the membrane by activating an associated G-protein"), with no constraint on G protein class or receptor family, so Gq/11 coupling and naloxone insensitivity do not disqualify GPR139, and GO already applies the term outside the OPR family (MRGPRX2 IDA PMID:28288109, NPBWR1/NPBWR2 TAS PMID:7590751). What the term does imply by its sibling set is responsiveness to opioids generally. Every demonstrated GPR139 ligand is prodynorphin-derived. Leu-enkephalin gave no competition. Beta-endorphin, morphine and nociceptin were never tested. The direct `is_a` child **GO:0038048 (dynorphin receptor activity)** matches the measured ligand set exactly and still carries the opioid-receptor assertion through the ontology.

Two structural analyses run for this report add a mechanistic constraint that the literature alone does not supply. A canonical dynorphin pose, taken from the KOR complex 8F7W and transferred onto GPR139 after generic-numbered TM superposition, clashes with 66.7% (7VUH) and 73.9% (7VUG) of its heavy atoms, against 2.9-29.0% in four human opioid peptide receptors and 40.6-58.0% in two small-molecule receptors. GPR139 also has zero acidic residues in its orthosteric shell, where all six comparators carry the position 3.32 carboxylate that salt-bridges the protonated amine of the opioid message residue, while having the panel's most electronegative extracellular vestibule (7 acidic against 2 basic, net -5). GPR139 therefore cannot recognise dynorphin the way OPRM1, OPRD1, OPRK1 and OPRL1 do. The parsimonious reading is electrostatic capture of a +5 peptide at an acidic outer surface, which also explains the 100-1000 fold gap between nanomolar binding and micromolar function in the source paper.

**Recommended lead:** replace `GO:0004985 / IDA / PMID:40701991` with `GO:0038048 (dynorphin receptor activity) / enables / IDA / PMID:40701991`, kept species-specific and blocked from ISS and IBA propagation in either direction.

---

## Executive judgment

| Dimension | Assessment |
|---|---|
| Is the activity directly demonstrated? | <i class="fa-circle-check"></i> Yes. Binding plus Gq/11 activation plus knockout validation, all in PMID:40701991 |
| Is the evidence code correct? | <i class="fa-circle-check"></i> Yes. IDA |
| Is the term at the right granularity? | <i class="fa-circle-xmark"></i> No. One level too broad. GO:0038048 fits the data |
| Does the term's implied mechanism hold? | <i class="fa-circle-xmark"></i> No. GPR139 lacks the 3.32 message anchor and cannot host the canonical peptide pose |
| Can the annotation propagate by homology? | <i class="fa-circle-xmark"></i> No. 19-22% identity to the OPR family is class A background |
| Is it a core function? | <i class="fa-triangle-exclamation"></i> Non-core pending replication. One lab, one 2025 paper |

The most important caveats, in order of weight for a curator:

1. <i class="fa-triangle-exclamation"></i> Single source. No second laboratory has reported dynorphin at GPR139. The entire MF annotation rests on one 2025 paper.
2. <i class="fa-triangle-exclamation"></i> A 100-1000 fold discrepancy between Ki (12-85 nM) and functional potency (micromolar). The transducer assays used 40 uM Dyn A13/A17 and the calcium imaging used a 160 uM puff. The one experiment near a plausible concentration is the 500 nM slice firing experiment (WT n=8 cells/4 mice, KO n=11 cells/5 mice).
3. <i class="fa-triangle-exclamation"></i> [3H]-JNJ-63533054 binding was reduced but "not completely abolished" in Gpr139 knockout brain membranes, and JNJ-63533054 "could activate KOR with low potency". The tool compound that defines the site carries a non-GPR139 component.
4. <i class="fa-circle-question"></i> L-Trp and L-Phe, the prior leading endogenous agonists, were explicitly not tested against dynorphin in this study.

---

## Evidence matrix

| Citation | Evidence type | Stance | Claim tested | Key finding | Context | Confidence and limitations |
|---|---|---|---|---|---|---|
| [PMID: 40701991](https://pubmed.ncbi.nlm.nih.gov/40701991/) | Direct assay (radioligand competition) | <i class="fa-circle-check"></i> Supports | Dynorphin peptides bind GPR139 | Dyn A peptides displace [3H]-JNJ-63533054 (Kd about 20 nM) with Ki 12-85 nM, against about 66 nM for the reference agonist JNJ-63533054. Leu-enkephalin does not compete | Recombinant human GPR139 membranes | High for binding. Displacement of a small-molecule radioligand by a 13-17mer does not establish orthosteric competition |
| [PMID: 40701991](https://pubmed.ncbi.nlm.nih.gov/40701991/) | Direct assay (15-transducer BRET, NanoBiT arrestin) | <i class="fa-circle-check"></i> Supports, qualifies | Dynorphin activates GPR139 G protein signalling | Gq/11 coupling, no beta-arrestin1/2 recruitment, no internalisation. Assays run at 40 uM Dyn A13/A17 | Heterologous cells | High for coupling class. Peptide concentration far above Ki |
| [PMID: 40701991](https://pubmed.ncbi.nlm.nih.gov/40701991/) | Direct assay (calcium imaging) plus mutant phenotype | <i class="fa-circle-check"></i> Supports | The response is GPR139-dependent in native tissue | 160 uM Dyn A17 puff evokes a calcium response in medial habenula (n=6 cells/4 mice); absent in Gpr139 KO (n=6/4) and blocked by JNJ-3792165 (n=7/4) | Mouse medial habenula slices | High for GPR139 dependence. Mouse, and a very high peptide concentration |
| [PMID: 40701991](https://pubmed.ncbi.nlm.nih.gov/40701991/) | Direct assay (slice electrophysiology) plus mutant phenotype | <i class="fa-circle-check"></i> Supports | A near-physiological concentration suffices in tissue | 500 nM Dyn A alters firing in WT (n=8 cells/4 mice) and not in Gpr139 KO (n=11 cells/5 mice) | Mouse medial habenula | Moderate. The only experiment near a plausible concentration, small n |
| [PMID: 40701991](https://pubmed.ncbi.nlm.nih.gov/40701991/) | Direct assay (pharmacology) | <i class="fa-triangle-exclamation"></i> Qualifies | Potency of dynorphin at GPR139 | Dyn A peptides reach about 70% efficacy relative to JNJ-63533054 with micromolar potency. The authors write "Despite the high binding affinity of dynorphin to GPR139, it exhibits modest signaling potency" | Heterologous cells | Caps confidence. 100-1000 fold binding to function gap |
| [PMID: 40701991](https://pubmed.ncbi.nlm.nih.gov/40701991/) | Direct assay (KO membranes) | <i class="fa-triangle-exclamation"></i> Qualifies | Radioligand specificity | [3H]-JNJ-63533054 binding reduced but "not completely abolished" in Gpr139 KO brain; JNJ-63533054 "could activate KOR with low potency" | Mouse brain membranes | An off-target component sits inside the tool compound that defines the site |
| This report (7VUH, 7VUG, 8F7W, 8F7Q, 8F7R, 8F7S, 8F7X, 3SN6, 6VMS) | Structural, computed | <i class="fa-circle-xmark"></i> Refutes shared mechanism, qualifies the term | Can GPR139 host a canonical opioid peptide pose? | Dyn A(1-8) transferred from KOR after generic-numbered TM superposition: 2.9-29.0% heavy-atom clash (< 2.5 A) in four opioid receptors, 40.6-58.0% in two small-molecule receptors, 66.7% in 7VUH and 73.9% in 7VUG, the worst in the panel | Public cryo-EM and crystal structures | Direct computed result. Rigid-body transfer onto agonist-occupied closed states, does not model an ECL2 rearrangement |
| This report (same panel) | Structural, computed | <i class="fa-circle-xmark"></i> Refutes shared mechanism, <i class="fa-lightbulb"></i> supports an alternative site | Does GPR139 have the opioid message anchor, and could a cationic peptide bind elsewhere? | GPR139 orthosteric shell: 0 acidic residues in both structures, against exactly 1 (position 3.32) in all six comparators. GPR139 vestibule shell: 7 acidic vs 2 basic, net -5, against -2 to 0 for the four opioid receptors | Public structures, GPCRdb numbering, PDBe SIFTS mapping | Direct computed result for composition. The vestibule-capture model is inference, not a solved complex |
| [PMID: 34916631](https://pubmed.ncbi.nlm.nih.gov/34916631/) | Structural | <i class="fa-triangle-exclamation"></i> Qualifies | Nature of the GPR139 orthosteric site | A small deeply buried hydrophobic pocket (I80 2x57, F85 2x62, F109 3x33, I112 3x36, L275 7x42) that also accommodates docked L-Trp and L-Phe, with an acidic wall of seven negatively charged residues at the entrance on TM2/TM3/TM7 | Human GPR139 cryo-EM | High. A 17mer cannot enter this pocket |
| [PMID: 41365886](https://pubmed.ncbi.nlm.nih.gov/41365886/) | Direct assay plus computational | <i class="fa-triangle-exclamation"></i> Qualifies | Chemical character of the GPR139 site | 235 million compounds docked into the GPR139 site; 5 of 68 tested are full agonists at 160 nM to 3.6 uM, and a cryo-EM structure confirms the predicted binding mode | Human GPR139 | High. Independent confirmation that the pocket is small-molecule sized and well defined |
| [PMID: 29599718](https://pubmed.ncbi.nlm.nih.gov/29599718/) | Direct assay | <i class="fa-circle-xmark"></i> Competing claim, refuted | Are POMC peptides GPR139 agonists? | alpha-MSH, alpha-MSH1-9/1-10 and beta-MSH gave no [35S]GTPgammaS response up to 30 uM and no calcium mobilisation in three stable lines; only 40% (ACTH) and 30% (beta-MSH) radioligand displacement at 30 uM | Recombinant human GPR139 | High. Removes the main prior peptide-agonist hypothesis |
| [PMID: 31132229](https://pubmed.ncbi.nlm.nih.gov/31132229/) | Review | <i class="fa-circle-question"></i> Competing claim, unresolved | Are L-Trp and L-Phe the endogenous agonists? | L-Trp and L-Phe act "within the physiological concentration ranges"; Li et al. state they "did not explore in this study" | Review | Review-level. Never tested head to head against dynorphin |
| [PMID: 31416932](https://pubmed.ncbi.nlm.nih.gov/31416932/) | Interaction, direct assay | <i class="fa-scale-balanced"></i> Competing, separate function | Is the GPR139-opioid link receptor-receptor allostery? | GPR139 "is coexpressed with MOR in opioid-sensitive brain circuits, binds to MOR, and inhibits signaling to heterotrimeric guanine nucleotide-binding proteins (G proteins)" | C. elegans screen, mouse and heterologous systems | High. A different molecular function needing its own terms |
| [PMID: 41513185](https://pubmed.ncbi.nlm.nih.gov/41513185/) | Review, modelling, mutagenesis | <i class="fa-scale-balanced"></i> Competing, separate function | Same as above | GPR88 and GPR139 allosterically inhibit opioid activity through direct muOR interaction | Striatal primary cultures, MD simulation | Mainly about GPR88. Orientation for the GPR139 case |
| [PMID: 32576659](https://pubmed.ncbi.nlm.nih.gov/32576659/) | Direct assay | <i class="fa-triangle-exclamation"></i> Qualifies | Transducer profile of GPR139 | "GPR139 activates multiple heterotrimeric G proteins, including members of the Gq/11 and Gi/o families" | Heterologous cells | Independent confirmation of Gq/11-dominant coupling, opposite in polarity to the OPR family |
| This report, sequence analysis | Evolutionary, computed | <i class="fa-triangle-exclamation"></i> Qualifies | Is GPR139 an OPR family member? | Needleman-Wunsch global identity to OPRL1 21.5%, OPRK1 21.4%, OPRM1 20.1%, OPRD1 19.1%. Nearest human relative GPR142 at 30.7% | Q6DWJ6 vs UniProt reference sequences | Direct computed result. Forbids ISS or IBA transfer of opioid receptor terms |
| QuickGO term records; MRGPRX2 IDA PMID:28288109; NPBWR1/2 TAS PMID:7590751 | Database | <i class="fa-circle-check"></i> Supports term applicability | Does GO:0004985 require OPR family membership? | No. The definition is ligand-class based and the term is already used outside the OPR family | GO database, accessed 2026-12-20 | Database-level. Settles the ontology question, not the biology |

Artifact tables saved under `provenance/out/`: `GPR139_GO0004985_evidence_matrix.csv`, `GPR139_GO_decision_table.csv`, `gpr139_pairwise_identity.csv`, `dynorphin_transfer_clash_panel.csv`, `dynorphin_into_GPR139_clashes.csv`, `vestibule_electrostatics.csv`.

---

## Main findings

### F1. The term definition permits the annotation, but GO:0038048 is the supported granularity

<i class="fa-circle-check"></i> QuickGO (accessed 2026-12-20) gives GO:0004985 the definition "Combining with an opioid (any narcotic derived from or resembling opium), and transmitting the signal across the membrane by activating an associated G-protein", with `is_a` ancestry GO:0004930 > GO:0004888 > GO:0038023 > GO:0060089 > GO:0003674. Nothing in that chain constrains G protein class, naloxone sensitivity, or receptor family. The five children are GO:0038048 (dynorphin), GO:0038046 (enkephalin), GO:0004979 (beta-endorphin), GO:0038047 (morphine) and GO:0001626 (nociceptin).

Li et al. state their result as *"In this study we report the identification of a receptor for the opioid peptide dynorphin"* and *"By conducting a screen of a custom library of neuropeptides, we found that orphan receptor GPR139 binds to and is activated by a series of dynorphin peptides"* ([PMID: 40701991](https://pubmed.ncbi.nlm.nih.gov/40701991/)). The paper's own framing is a dynorphin receptor. Of the five sibling ligand classes, one was demonstrated, one was tested and failed (Leu-enkephalin, no competition), and three were never tested. Annotating to the parent asserts four untested things to get one demonstrated thing. GO:0038048 `is_a` GO:0004985, so the child preserves the opioid-receptor assertion through the ontology while matching the data.

Term-usage precedent matters here and cuts in favour of keeping an opioid term at all. GO:0004985 already appears on MRGPRX2 (IDA, PMID:28288109) and NPBWR1/NPBWR2 (TAS, PMID:7590751), neither of which is an OPR family member. GO:0038048 currently has only OPRK1 as an experimentally annotated human gene product (IDA PMID:8755601, IMP PMID:7624359), so adding GPR139 there is a substantive, checkable curation act.

### F2. GPR139 is not a sequence relative of the opioid receptors, so nothing may propagate

<i class="fa-dna"></i> Global pairwise alignment (Needleman-Wunsch, BLOSUM62, gap open -11, extend -1) of UniProt canonical human sequences against GPR139 (Q6DWJ6, 353 aa) gives OPRL1 21.5% (85/395), OPRK1 21.4% (90/421), OPRM1 20.1% (84/417) and OPRD1 19.1% (75/393). The nearest human relative is the paralog GPR142 (Q7Z601) at 30.7% (149/486). For calibration, three receptors that already carry GO:0004985 without being OPR members score identically against GPR139: NPBWR1 18.8%, NPBWR2 18.8%, MRGPRX2 18.8%.

Pharmacology diverges in the same direction. GPR139 couples to Gq/11 and avoids beta-arrestin ([PMID: 40701991](https://pubmed.ncbi.nlm.nih.gov/40701991/): *"Unlike other opioid receptors, GPR139 couples to Gq/11 and avoids β-arrestin, providing excitatory signaling that homeostatically scales the inhibitory response of neurons to dynorphin"*), independently confirmed by Wang et al. ([PMID: 32576659](https://pubmed.ncbi.nlm.nih.gov/32576659/): *"GPR139 activates multiple heterotrimeric G proteins, including members of the Gq/11 and Gi/o families"*). Dynorphin binding and activation at GPR139 are naloxone insensitive.

Two curation consequences follow directly. GPR139 must not receive GO:0004985 or GO:0038048 by IBA or ISS from the opioid receptor PANTHER family, and the GPR139 annotation must not seed IBA propagation to GPR142, which has different ligand pharmacology and tissue distribution.

{{figure:plot_1.png|caption=Left: global Needleman-Wunsch identity of human proteins to GPR139 (Q6DWJ6). The four opioid receptors sit at 19-22%, within the class A background marked by the dashed line, and the nearest relative is the paralog GPR142 at 30.7%. Right: the concentrations at which dynorphin effects were reported at GPR139, on a log scale. Binding constants (Ki 12-85 nM) sit two to three orders of magnitude below the peptide concentrations used in the G protein, arrestin and calcium assays (40-160 uM).}}

### F3. Nanomolar binding and micromolar function do not describe a simple orthosteric agonist

<i class="fa-triangle-exclamation"></i> In the source paper, dynorphin A peptides displace [3H]-JNJ-63533054 with Ki 12-85 nM, yet *"Dose response studies showed that dynorphin A peptides were the most efficacious, exhibiting ~70% efficacy relative to reference agonist JNJ-63533054 and had potency in the micromolar range"*, and the authors concede *"Despite the high binding affinity of dynorphin to GPR139, it exhibits modest signaling potency"* ([PMID: 40701991](https://pubmed.ncbi.nlm.nih.gov/40701991/)).

The assay concentrations make the gap concrete. The 15-transducer BRET fingerprint, the NanoBiT beta-arrestin1/2 assays and the internalisation assay were run at 40 uM Dyn A13/Dyn A17. The medial habenula calcium imaging used a puff of 160 uM Dyn A17 (WT n=6 cells/4 mice, WT plus JNJ-3792165 n=7/4, Gpr139 KO n=6/4). Only the slice firing experiment used 500 nM Dyn A (WT n=8 cells/4 mice, Gpr139 KO n=11 cells/5 mice).

Zhou et al. supply the structural reason this is hard to read as orthosteric competition ([PMID: 34916631](https://pubmed.ncbi.nlm.nih.gov/34916631/)): the JNJ-63533054 site is a small deeply buried hydrophobic pocket lined by I80 (2x57), F85 (2x62), F109 (3x33), I112 (3x36) and L275 (7x42) that also accommodates docked L-Trp and L-Phe, with an acidic wall of seven negatively charged residues on TM2, TM3 and TM7 at its entrance. A pocket sized for a 350 Da agonist and a single amino acid cannot hold a 17mer.

This does not refute the GO term, which requires combining with the ligand and activating a G protein, both of which the knockout-validated habenula data support. It sets the confidence ceiling, and it argues against adding any orthosteric-agonist qualifier or treating GPR139 and dynorphin as a high-potency signalling pair.

### F4. The competing ligand claims sort into one refuted, one open, and one that is a different function

<i class="fa-circle-xmark"></i> The ACTH/alpha-MSH deorphanisation of GPR139 is refuted. Nepomuceno et al. found that alpha-MSH, alpha-MSH1-9/1-10 and beta-MSH produced no [35S]GTPgammaS incorporation up to 30 uM, that *"In three different host cell lines stably expressing GPR139, α-MSH, and β-MSH did not stimulate calcium mobilization in contrast to L-Trp, JNJ-63533054, and TC-09311"*, and that only ACTH (40%) and beta-MSH (30%) displaced [3H]JNJ-63533054 at 30 uM ([PMID: 29599718](https://pubmed.ncbi.nlm.nih.gov/29599718/)). Li et al. independently found ACTH and alpha-MSH gave only modest binding with no saturation from which to derive Ki. Two labs agree. The main historical competitor for "endogenous peptide agonist of GPR139" is gone, which strengthens the dynorphin claim by elimination.

<i class="fa-circle-question"></i> The open competitor is L-Trp and L-Phe. Vedel et al. describe GPR139 as a receptor *"for which the aromatic amino acids L-Trp and L-Phe as well as ACTH/α-MSH-related peptides have been proposed as endogenous agonists"* with affinity and potency within physiological concentration ranges ([PMID: 31132229](https://pubmed.ncbi.nlm.nih.gov/31132229/)). Li et al. explicitly state they did not explore them. No experiment has tested whether physiological aromatic amino acid concentrations occlude or compete with dynorphin, so the relative weight of the opioid-ligand function in vivo is unknown.

<i class="fa-scale-balanced"></i> The third item is a different molecular function wearing similar words. Wang et al. report that GPR139 *"is coexpressed with MOR in opioid-sensitive brain circuits, binds to MOR, and inhibits signaling to heterotrimeric guanine nucleotide-binding proteins (G proteins)"* ([PMID: 31416932](https://pubmed.ncbi.nlm.nih.gov/31416932/)), and Llinas Del Torrent et al. describe GPR88 and GPR139 as allosterically inhibiting opioid activity through direct muOR interaction ([PMID: 41513185](https://pubmed.ncbi.nlm.nih.gov/41513185/)). That is receptor-receptor allostery measured without a peptide ligand. It needs its own terms and must not be folded into GO:0004985.

### F5. A KOR-like dynorphin pose is sterically impossible in both solved GPR139 structures

<i class="fa-microscope"></i> Dynorphin A(1-8) (chain P of 8F7W, sequence YGGFLRRI, 69 heavy atoms) was transferred from its native KOR complex into eight class A GPCRs. For each target, CA atoms sharing GPCRdb structure-based generic numbers across TM1-TM7 were matched (173-197 pairs), superposed by Kabsch rotation with determinant sign correction, and refined by five rounds of 85th-percentile outlier trimming. The peptide was carried through the resulting transform, and steric compatibility was scored as the percentage of its heavy atoms within 2.5 A of any receptor heavy atom (scipy cKDTree nearest-neighbour).

| Receptor | PDB | CA pairs | RMSD (A) | Clashing atoms (%) | Closest contact (A) |
|---|---|---|---|---|---|
| KOR, native pose, self-control | 8F7W | - | 0.00 | 2.9 | 2.47 |
| NOP + nociceptin | 8F7X | 197 | 0.83 | 2.9 | 2.33 |
| MOR + beta-endorphin | 8F7Q | 197 | 0.54 | 7.2 | 1.82 |
| MOR + endomorphin | 8F7R | 197 | 0.63 | 8.7 | 1.45 |
| DOR + deltorphin | 8F7S | 197 | 0.98 | 29.0 | 1.06 |
| D2 dopamine | 6VMS | 173 | 1.53 | 40.6 | 0.36 |
| beta2-adrenergic | 3SN6 | 176 | 1.41 | 58.0 | 0.28 |
| **GPR139, active** | **7VUH** | **182** | **1.25** | **66.7** | **0.46** |
| **GPR139, Gi state** | **7VUG** | **182** | **1.13** | **73.9** | **0.41** |

The three tiers separate cleanly: 2.9-29.0% for receptors that genuinely bind opioid peptides, 40.6-58.0% for small-molecule receptors, 66.7-73.9% for GPR139. Superposition quality does not explain the result, because the GPR139 fits (1.13-1.25 A) are tighter than both small-molecule controls (1.41-1.53 A). GPR139 scores worst despite the better TM-core alignment.

The per-residue profile in 7VUH localises the problem. Tyr1 comes within 0.93 A of R244, H187, I80 and F109. Phe4 reaches 1.44 A against D84, E105 and W166. Leu5 is 1.31 A from W166 and N168. Arg6 comes within 0.46 A of N168, I169, P167 and Y174. Arg7 has all 11 of its heavy atoms under 2.5 A against I169 and W170. Ile8 sits 1.32 A from D173 and W170. Only Gly2 and Gly3 fit.

{{figure:plot_2.png|caption=Steric compatibility of the KOR dynorphin pose across class A GPCRs. Dynorphin A(1-8) was transferred from 8F7W after superposition on GPCRdb generic-numbered TM CA atoms, and the bar gives the percentage of its 69 heavy atoms within 2.5 A of a receptor atom. Four opioid peptide receptors accommodate the pose (2.9-29.0%), two small-molecule receptors do worse (40.6-58.0%), and both GPR139 structures are worst in the panel (66.7% and 73.9%).}}

<i class="fa-lightbulb"></i> The result does not refute dynorphin binding. Both GPR139 structures are agonist-occupied closed states, and the clashes concentrate in ECL2 (W166, P167, N168, I169, W170, D173, Y174) and the acidic wall (D84, E105), the segments Zhou et al. report as conformationally variable. Three readings survive: dynorphin engages a vestibule or extracellular surface site above the pocket; dynorphin binding needs a large ECL2 rearrangement captured in neither structure; or only a short fragment of the peptide dips into the pocket. All three are different molecular events from the message-address engagement that defines opioid receptor activity in OPRM1, OPRD1, OPRK1 and OPRL1. The small-molecule character of the GPR139 site is independently established by Cabeza de Vaca et al., who *"computationally dock 235 million compounds to the GPR139 binding site. Of 68 top-ranked compounds evaluated experimentally, five are full agonists with potencies ranging from 160 nM to 3.6 µM"*, and whose *"Structure-guided optimization identifies one of the most potent GPR139 agonists, and a cryo-EM structure of the receptor-ligand complex confirms the predicted binding mode"* ([PMID: 41365886](https://pubmed.ncbi.nlm.nih.gov/41365886/)). The pocket geometry used here is reliable, not an artifact of a poorly resolved site.

### F6. GPR139 lacks the opioid message anchor and carries the panel's most acidic vestibule

<i class="fa-chart-column"></i> For each receptor, the TM axis was taken as the unit vector from the centroid of intracellular anchors (1.57, 2.39, 3.50, 4.39, 5.61, 6.37, 7.53) to the centroid of extracellular anchors (1.30, 2.63, 3.28, 4.60, 5.39, 6.58, 7.32), using GPCRdb Ballesteros-Weinstein assignments mapped to author numbering through PDBe SIFTS. The orthosteric centroid was the mean CA of 2.60, 3.32, 3.36, 6.48, 6.51 and 7.39. Each residue was placed by its sidechain heavy-atom centroid. The vestibule shell runs 2-18 A above the orthosteric centroid along the axis and within 16 A of it; the orthosteric shell runs -6 to +2 A, within 10 A.

| Receptor | PDB | Vestibule residues | Acidic (D/E) | Basic (R/K) | Net charge | Orthosteric acidic |
|---|---|---|---|---|---|---|
| **GPR139, active** | 7VUH | 61 | **7** | 2 | **-5** | **0** |
| **GPR139, Gi state** | 7VUG | 58 | **7** | 2 | **-5** | **0** |
| NOP | 8F7X | 61 | 4 | 2 | -2 | 1 |
| KOR | 8F7W | 58 | 3 | 2 | -1 | 1 |
| MOR | 8F7Q | 59 | 3 | 2 | -1 | 1 |
| DOR | 8F7S | 57 | 3 | 3 | 0 | 1 |
| beta2-adrenergic | 3SN6 | 59 | 5 | 4 | -1 | 1 |
| D2 dopamine | 6VMS | 53 | 3 | 0 | -3 | 1 |

Two numbers separate GPR139 from the opioid receptors.

The first is the zero. GPR139 has no acidic and no basic residue in its orthosteric shell, in both structures. All six comparators have exactly one acidic and no basic residue there: the position 3.32 carboxylate. In OPRM1, OPRD1, OPRK1 and OPRL1, Asp 3.32 forms the salt bridge to the protonated amine of the Tyr1 or Phe1 message residue, and that interaction is the defining chemical event of opioid recognition. GPR139 does not have it, which matches the hydrophobic JNJ-63533054 pocket of [PMID: 34916631](https://pubmed.ncbi.nlm.nih.gov/34916631/). A receptor without the message anchor cannot recognise an opioid peptide the way the OPR family does.

The second is the vestibule charge. GPR139 carries 7 acidic residues against 2 basic in that shell (Asp84, Glu88, Asp89, Asp101, Glu105, Glu108, Asp268), more than twice the acidic count of any opioid receptor in the same shell, and the most negative net charge in the panel. KOR has only Glu209, Asp223 and Glu297. Dynorphin A(1-17) carries Arg6, Arg7, Lys11, Arg13 and Lys13 in its address region, giving a net charge near +5 at pH 7.4. The electrostatic complementarity with a net -5 surface is direct.

{{figure:plot_3.png|caption=Net formal charge of the extracellular vestibule shell, defined as 2-18 A above the orthosteric centroid along the TM axis and within 16 A of it. GPR139 carries 7 acidic against 2 basic residues (net -5) in both solved structures, more than twice the acidic count of any of the four opioid receptors, which run from -2 (NOP) to 0 (DOR).}}

<i class="fa-lightbulb"></i> Together these give a concrete mechanism for what F3 and F5 made impossible to explain orthosterically. A +5 peptide is captured on an electronegative outer surface, producing nanomolar apparent affinity in a displacement assay through long-range Coulombic attraction and occlusion of the pocket entrance, while converting into receptor activation only inefficiently, giving a micromolar EC50. The 100-1000 fold potency gap follows from the model rather than being an assay artifact. The model is inference from geometry and charge, not a solved GPR139-dynorphin structure, and it makes a falsifiable prediction stated in the follow-up section.

---

## Mechanistic model

What the data support is a receptor that responds to dynorphin without being an opioid receptor in the structural sense. The molecular function is binding and activation by dynorphin-family peptides at a site distinct from the opioid orthosteric cleft, with Gq/11 coupling and no beta-arrestin recruitment. GO:0038048 names this by ligand identity without asserting a shared mechanism.

```dot
digraph model {
  rankdir=LR;
  "Dynorphin A\nnet charge +5" -> "GPR139 acidic vestibule\nD84 E88 D89 D101\nE105 E108 D268\nnet -5" [label="electrostatic\ncapture"];
  "GPR139 acidic vestibule\nD84 E88 D89 D101\nE105 E108 D268\nnet -5" -> "Displaces\n[3H]-JNJ-63533054\nKi 12-85 nM" [label="occludes\npocket entrance"];
  "GPR139 acidic vestibule\nD84 E88 D89 D101\nE105 E108 D268\nnet -5" -> "Receptor activation\nEC50 micromolar" [label="low efficiency", style=dashed];
  "Receptor activation\nEC50 micromolar" -> "Gq/11 coupling\nno beta-arrestin";
  "Gq/11 coupling\nno beta-arrestin" -> "Calcium rise,\naltered firing in\nmedial habenula";
  "Calcium rise,\naltered firing in\nmedial habenula" -> "Lost in Gpr139 KO,\nblocked by JNJ-3792165" [label="genetic and\npharmacological\nvalidation"];
  "GPR139 buried pocket\nI80 F85 F109 I112 L275\nno acidic 3.32" -> "JNJ-63533054, TAK-041,\nL-Trp, L-Phe" [label="small-molecule\northosteric site"];
  "GPR139 buried pocket\nI80 F85 F109 I112 L275\nno acidic 3.32" -> "Cannot host\nKOR-like dynorphin pose\n67-74% atom clash" [label="steric"];
  "GPR139 - MOR\ndirect interaction" -> "Inhibition of MOR\nG protein signalling" [label="separate\nmolecular function"];
}
```

The three branches of that diagram should be curated as three different things. The top branch is the dynorphin ligand function (GO:0038048, MF). The middle branch is the small-molecule orthosteric site, which carries the surrogate agonist pharmacology and the aromatic amino acid hypothesis. The bottom branch is the GPR139-MOR allostery from [PMID: 31416932](https://pubmed.ncbi.nlm.nih.gov/31416932/), which belongs in a negative regulation BP term plus a MOR-interaction term.

---

## GO curation implications

All items are leads requiring curator verification.

| Term | Aspect | Action | Verdict | Rationale |
|---|---|---|---|---|
| GO:0004985 G protein-coupled opioid receptor activity | MF | Replace with the child term | <i class="fa-circle-xmark"></i> Too broad | Only prodynorphin peptides were shown to bind and activate. Leu-enkephalin did not compete, beta-endorphin and morphine were untested |
| **GO:0038048 dynorphin receptor activity** | MF | **Add, enables, IDA, PMID:40701991** | <i class="fa-circle-check"></i> **Recommended** | Direct `is_a` child of GO:0004985 that matches the measured ligand set exactly, and asserts ligand identity without asserting the OPR recognition mechanism |
| GO:0038046 enkephalin receptor activity | MF | Do not add | <i class="fa-circle-xmark"></i> Refuted | Leu-enkephalin failed to compete |
| GO:0004979 beta-endorphin receptor activity; GO:0038047 morphine receptor activity; GO:0001626 nociceptin receptor activity | MF | Do not add | <i class="fa-circle-question"></i> Untested | No data in either direction |
| GO:0007186 G protein-coupled receptor signaling pathway and Gq-specific children | BP | Retain or add as appropriate | <i class="fa-circle-check"></i> Supported | Gq/11 coupling measured by 15-transducer BRET and independently in PMID:32576659 |
| GO:0038003 opioid receptor signaling pathway | BP | Use with caution | <i class="fa-triangle-exclamation"></i> Weakly supported | The downstream pathway in GPR139 is Gq/11 and calcium, opposite in sign to canonical opioid signalling. If used it should carry the dynorphin-specific context |
| Negative regulation of opioid receptor signaling, plus a MOR-containing complex or receptor-inhibitor relationship | BP, CC/MF | Curate separately | <i class="fa-circle-check"></i> Supported by different evidence | PMID:31416932 describes receptor-receptor allostery, a distinct molecular event from being a dynorphin receptor |
| Core function status | - | Non-core pending replication | <i class="fa-triangle-exclamation"></i> Qualified | One 2025 paper, with the aromatic amino acid hypothesis still untested against dynorphin |

Qualifier: `enables`. Evidence code: IDA. Reference: PMID:40701991. Taxon: human, with the physiological validation performed in mouse.

Propagation: **block**. The 19-22% identity to the OPR family and the structural results mean this annotation must not be transferred to GPR139 orthologs by ISS, used as an IBA seed for the OPR family, or inherited by GPR142.

"Protein binding" is not proposed at any point. GO:0038048 is the more informative supported term.

---

## Mechanistic scope

The direct gene-product activity under test is narrow: GPR139 at the plasma membrane combines with a dynorphin-family peptide and, as a result of that combination, activates a heterotrimeric G protein. That is the whole content of GO:0004985 and its children.

**Supported as direct activity.** Dynorphin A peptide binding (Ki 12-85 nM). Gq/11 activation on peptide application. Absence of beta-arrestin1/2 recruitment and of receptor internalisation.

**Supported as the immediate cellular consequence.** Calcium mobilisation and altered medial habenula firing, both lost in Gpr139 knockout tissue and blocked by JNJ-3792165. These sit one step downstream and make the biochemistry physiologically real, but they belong in BP, not MF.

**Outside the scope of this annotation.** The anti-opioid behavioural phenotypes reported across the GPR139 knockout literature ([PMID: 33479510](https://pubmed.ncbi.nlm.nih.gov/33479510/), [PMID: 42217817](https://pubmed.ncbi.nlm.nih.gov/42217817/)). The homeostatic scaling account the authors propose for how an excitatory GPR139 response offsets inhibitory KOR signalling. The GPR139-MOR direct allosteric inhibition, a protein-protein mechanism measured without any peptide ligand. Any claim about L-Trp or L-Phe as the physiological agonist, which was not tested here.

**Inferred, not demonstrated.** That dynorphin reaches the GPR139 site in vivo at concentrations that matter. The single experiment at a plausible concentration is the 500 nM slice firing experiment.

---

## Conflicts and alternatives

**The structural conflict is the central one** and is set out in full in F5 and F6. A canonical dynorphin pose clashes with 66.7-73.9% of its heavy atoms in the two solved GPR139 structures against 2.9-29.0% in four real opioid receptors, and GPR139 lacks the 3.32 carboxylate that anchors the opioid message amine in every comparator. The term GO:0004985 carries a mechanistic implication the structure does not support.

**The alternative the structure points to** is electrostatic capture of the polycationic peptide at a net -5 vestibule, with pocket-entrance occlusion producing the apparent nanomolar competition. This is inference from geometry and charge, not a solved complex, and it is stated here as a model with a named experimental test.

**Potency gap.** Ki 12-85 nM against a micromolar functional EC50 is a 100-1000 fold discrepancy. Under the vestibule model the gap is expected. Without it, the gap reads as an assay problem.

**Radioligand specificity.** [3H]-JNJ-63533054 binding was reduced but not abolished in Gpr139 knockout brain membranes, and JNJ-63533054 weakly activates KOR. The displacement experiment carries a non-GPR139 component that is not quantified.

**Refuted competing ligand claim.** The ACTH/alpha-MSH deorphanisation is refuted by two independent labs ([PMID: 29599718](https://pubmed.ncbi.nlm.nih.gov/29599718/) and Li et al.'s own non-saturable binding).

**Unresolved competing ligand claim.** L-Trp and L-Phe ([PMID: 31132229](https://pubmed.ncbi.nlm.nih.gov/31132229/)) were never tested against dynorphin. They occupy the buried pocket that dynorphin cannot reach, so they are compatible with dynorphin acting at the vestibule instead of being mutually exclusive with it.

**A different molecular function in the same literature.** [PMID: 31416932](https://pubmed.ncbi.nlm.nih.gov/31416932/) and [PMID: 41513185](https://pubmed.ncbi.nlm.nih.gov/41513185/) describe GPR139 inhibiting MOR signalling through direct receptor-receptor interaction. A curator reading "GPR139" and "opioid" together can conflate this with the ligand claim. They are separate and need separate terms.

**Organism split.** The binding and transducer work is human recombinant GPR139. The knockout validation, calcium imaging and firing data are mouse. The annotation being evaluated is for human GPR139.

**No paralog confusion detected.** Global identity to OPRM1, OPRD1, OPRK1 and OPRL1 is 19-22%, within the class A background of about 25%, and the nearest human relative is GPR142 at 30.7%. GPR139 is not a misannotated opioid receptor paralog.

**No isoform-specific issue identified.** Q6DWJ6 has a single curated sequence in the records checked, so isoform assignment is not in question here.

---

## Limitations and knowledge gaps

### Limitations of the analyses run here

<i class="fa-triangle-exclamation"></i> The structural work is rigid-body transfer and residue counting on deposited coordinates. It establishes that a KOR-like dynorphin pose does not fit the solved GPR139 states and that GPR139 lacks the 3.32 acidic anchor. It does not prove dynorphin binds the vestibule.

Both GPR139 structures (7VUH, 7VUG) are agonist-occupied closed states, so a peptide-induced open conformation is not excluded. ECL2 is the region where the clashes concentrate and is also the region Zhou et al. report as conformationally variable, which is the loophole a future structure could exploit.

Residue counting treats all Asp, Glu, Arg and Lys as fully ionised and ignores His, water and lipid. No Poisson-Boltzmann electrostatics was computed. The shell definitions (2-18 A and 16 A for the vestibule, -6 to +2 A and 10 A for the pocket) were fixed before results were inspected but are arbitrary in detail. The size of the GPR139 outlier (7 acidic against 3-4) should survive modest changes, though this was not swept systematically.

Local `*-bioinformatics` analyses in the repository were withheld from this run by design and were not consulted. No resource failed to respond during this investigation except one Europe PMC full-text endpoint, which was worked around using the NCBI BioC PMC-OA API; no result is reported that was not computed.

### Gaps that matter for curation

| Gap | What was checked | Why it matters | What would resolve it |
|---|---|---|---|
| <i class="fa-circle-question"></i> Where dynorphin actually binds GPR139 | Both solved GPR139 structures against four human opioid peptide receptor complexes, plus vestibule and pocket charge composition | Decides whether GPR139 is a dynorphin receptor in the mechanistic sense or a cationic-peptide sensor, and whether orthosteric-agonist language belongs in the annotation | Cryo-EM of GPR139 with Dyn A17, or photo-crosslinking from substituted peptide positions |
| <i class="fa-circle-question"></i> Whether the acidic vestibule is required | Composition only, computationally | The one testable prediction separating the vestibule model from a large ECL2-rearrangement model | Charge-neutralising mutations at D84, E88, D89, D101, E105, E108 |
| <i class="fa-triangle-exclamation"></i> Independent replication | PubMed searching found no second laboratory reporting dynorphin at GPR139 | One 2025 paper carrying a whole MF annotation is fragile | An independent binding and Gq assay with a radioligand other than [3H]-JNJ-63533054 |
| <i class="fa-circle-question"></i> Ligand breadth within the opioid class | The paper tests prodynorphin peptides and Leu-enkephalin | Decides between GO:0038048 and the parent GO:0004985 | Test beta-endorphin, Met-enkephalin, morphine and nociceptin in the same assays |
| <i class="fa-circle-question"></i> Competition with L-Trp and L-Phe | Li et al. state they did not test them | If aromatic amino acids occupy the pocket constitutively, the in vivo weight of the dynorphin response changes | Schild analysis of dynorphin potency across a range of L-Trp concentrations |
| <i class="fa-triangle-exclamation"></i> Human versus mouse | Binding and transducer work human, knockout validation mouse | The annotation is for human GPR139 | A dynorphin response in a human neuronal model, or side-by-side human and mouse receptor pharmacology |
| <i class="fa-triangle-exclamation"></i> Concentration relevance | The assay concentrations in the paper (40-160 uM in most experiments) | A response needing 40-160 uM peptide is hard to call physiological | Measure extracellular dynorphin in medial habenula during the behaviours where GPR139 matters |

---

## Discriminating tests and proposed follow-up

Ordered by how efficiently each separates the hypotheses.

1. <i class="fa-microscope"></i> **Cryo-EM of GPR139 with Dyn A17 and a Gq mimetic.** Resolves the binding-site question outright. If density appears at the vestibule rather than the buried pocket, GO:0038048 without orthosteric language is confirmed as the right call. If density appears in a rearranged ECL2-opened pocket, the structural objection in F5 is answered and the parent term becomes more defensible.
2. <i class="fa-flask"></i> **Vestibule charge-neutralisation panel.** D84N, E88Q, D89N, D101N, E105Q, E108Q, singly and combined, measuring dynorphin Ki and EC50 alongside JNJ-63533054 potency. A selective loss of dynorphin affinity with intact small-molecule potency confirms the electrostatic capture model and would be the cleanest single experiment in this list.
3. <i class="fa-vial"></i> **Full opioid ligand panel.** Beta-endorphin, Met- and Leu-enkephalin, morphine, nociceptin, DAMGO and U50488 in displacement and Gq assays. This is the experiment that decides between GO:0038048, GO:0004985 and a still narrower term, and it is the one a curator most needs.
4. <i class="fa-dna"></i> **Dynorphin fragment mapping.** Dyn A1-8, A1-13, A2-17, plus an Arg-to-Ala series. If the cationic address region rather than the Tyr-Gly-Gly-Phe message drives binding, that is direct evidence against OPR-like recognition and direct support for the vestibule model.
5. <i class="fa-chart-line"></i> **Schild analysis of dynorphin against L-Trp.** Surmountable antagonism indicates a shared site. Insurmountable antagonism indicates distinct sites, which the structural result predicts.
6. <i class="fa-vial"></i> **An independent radioligand.** For example a tritiated agonist from the series in [PMID: 41365886](https://pubmed.ncbi.nlm.nih.gov/41365886/), repeated in Gpr139 knockout membranes to quantify the residual non-GPR139 component that [3H]-JNJ-63533054 leaves unexplained.
7. <i class="fa-brain"></i> **Human iPSC-derived habenular neurons with GPR139 knockout**, tested at 100 nM to 1 uM Dyn A17. Moves the physiological validation into the annotated species and into a concentration range that is defensible.

---

## Curation leads

All leads require curator verification.

<i class="fa-arrow-right"></i> **Action change.** Replace `GO:0004985 / IDA / PMID:40701991` with `GO:0038048 (dynorphin receptor activity) / enables / IDA / PMID:40701991`. If project policy forbids narrowing below what a paper's authors implied, retain GO:0004985 and attach a curator note recording that only prodynorphin peptides were demonstrated, that Leu-enkephalin failed to compete, and that the OPR recognition mechanism is absent in GPR139.

<i class="fa-arrow-right"></i> **Do not propagate.** Mark the annotation species-specific and exclude it from ISS and IBA inference, citing 19-22% identity to the OPR family and the structural results above.

<i class="fa-arrow-right"></i> **Separate annotation to open.** `negative regulation of opioid receptor signaling pathway` plus an appropriate MOR-interaction term, from PMID:31416932. A distinct molecular event that should not be merged into the ligand annotation.

<i class="fa-arrow-right"></i> **Flag as non-core pending replication**, with a review date once a second laboratory reports dynorphin at GPR139.

### Candidate references with exact snippets to verify

| PMID | Snippet to verify | Use |
|---|---|---|
| 40701991 | "In this study we report the identification of a receptor for the opioid peptide dynorphin." | The authors' own framing supports GO:0038048 over the parent term |
| 40701991 | "By conducting a screen of a custom library of neuropeptides, we found that orphan receptor GPR139 binds to and is activated by a series of dynorphin peptides." | Binding plus activation, the two components GO:0004985 requires |
| 40701991 | "Unlike other opioid receptors, GPR139 couples to Gq/11 and avoids β-arrestin, providing excitatory signaling that homeostatically scales the inhibitory response of neurons to dynorphin." | Transducer polarity opposite to the OPR family |
| 40701991 | "Dose response studies showed that dynorphin A peptides were the most efficacious, exhibiting ~70% efficacy relative to reference agonist JNJ-63533054 and had potency in the micromolar range." | The potency ceiling |
| 40701991 | "Despite the high binding affinity of dynorphin to GPR139, it exhibits modest signaling potency." | The authors' own statement of the binding to function gap |
| 32576659 | "In this study, we report that GPR139 activates multiple heterotrimeric G proteins, including members of the Gq/11 and Gi/o families." | Independent confirmation of the transducer profile |
| 29599718 | "In three different host cell lines stably expressing GPR139, α-MSH, and β-MSH did not stimulate calcium mobilization in contrast to L-Trp, JNJ-63533054, and TC-09311." | Refutes the competing POMC peptide ligand claim |
| 31416932 | "GPR139 is coexpressed with MOR in opioid-sensitive brain circuits, binds to MOR, and inhibits signaling to heterotrimeric guanine nucleotide-binding proteins (G proteins)." | The separate receptor-receptor allosteric function |
| 31132229 | "we focus on the orphan GPR139 receptor, for which the aromatic amino acids L-Trp and L-Phe as well as ACTH/α-MSH-related peptides have been proposed as endogenous agonists" | The untested competing ligand hypothesis |
| 41365886 | "we computationally dock 235 million compounds to the GPR139 binding site. Of 68 top-ranked compounds evaluated experimentally, five are full agonists with potencies ranging from 160 nM to 3.6 µM" | The GPR139 site is small-molecule sized |
| 41365886 | "Structure-guided optimization identifies one of the most potent GPR139 agonists, and a cryo-EM structure of the receptor-ligand complex confirms the predicted binding mode." | The pocket geometry used in the clash analysis is reliable |

### Questions for the curator

<i class="fa-circle-question"></i> Does project policy allow narrowing a term below what the source paper claims, when the broader term's siblings are untested rather than refuted?

<i class="fa-circle-question"></i> Should the Gq/11 coupling be captured by a BP term alongside the MF term, given that it is the feature most distinguishing GPR139 from the OPR family?

<i class="fa-circle-question"></i> Should GO:0038003 (opioid receptor signaling pathway) be applied to a receptor whose downstream sign is opposite to the canonical pathway?

<i class="fa-circle-question"></i> Does the review want the structural non-support recorded as an annotation comment, so that a later curator does not re-broaden the term from the paper title alone?

---

## Evidence base

Thirteen papers were read during this investigation. Their roles:

**Primary source under evaluation.** *Homeostatic scaling of dynorphin signaling by a non-canonical opioid receptor* ([PMID: 40701991](https://pubmed.ncbi.nlm.nih.gov/40701991/)) supplies every piece of direct evidence for the seed hypothesis: the neuropeptide library screen, the Ki values, the 15-transducer BRET fingerprint, the arrestin and internalisation assays, the calcium imaging and the slice electrophysiology with knockout and antagonist controls. The full text (PMC12287315) was retrieved and read, which is where the assay concentrations, the n values and the radioligand caveat come from.

**Structure.** *Molecular insights into ligand recognition and G protein coupling of the neuromodulatory orphan receptor GPR139* ([PMID: 34916631](https://pubmed.ncbi.nlm.nih.gov/34916631/)) defines the orthosteric pocket and the acidic entrance wall. *Ultra-large virtual screening unveils potent agonists of the neuromodulatory orphan receptor GPR139* ([PMID: 41365886](https://pubmed.ncbi.nlm.nih.gov/41365886/)) independently validates that this pocket is a small-molecule site, by recovering five full agonists at 160 nM to 3.6 uM from 235 million docked compounds and confirming the binding mode by cryo-EM. Both support the structural analyses in F5 and F6.

**Transducer coupling.** *The orphan receptor GPR139 signals via Gq/11 to oppose opioid effects* ([PMID: 32576659](https://pubmed.ncbi.nlm.nih.gov/32576659/)) gives independent confirmation of Gq/11-dominant signalling, which is the feature that most clearly separates GPR139 from the Gi/o-coupled opioid receptors.

**Competing ligand claims.** *Re-evaluation of Adrenocorticotropic Hormone and Melanocyte Stimulating Hormone Activation of GPR139 in Vitro* ([PMID: 29599718](https://pubmed.ncbi.nlm.nih.gov/29599718/)) refutes the POMC peptide hypothesis across three assay formats. *Pharmacology and function of the orphan GPR139 G protein-coupled receptor* ([PMID: 31132229](https://pubmed.ncbi.nlm.nih.gov/31132229/)) documents L-Trp and L-Phe as the leading endogenous agonists before 2025, a hypothesis never tested against dynorphin.

**The separate anti-opioid function.** *Genetic behavioral screen identifies an orphan anti-opioid system* ([PMID: 31416932](https://pubmed.ncbi.nlm.nih.gov/31416932/)) establishes GPR139 binding MOR and inhibiting its G protein signalling. *Mechanism of μ-opioid receptor inhibition by orphan GPR88* ([PMID: 41513185](https://pubmed.ncbi.nlm.nih.gov/41513185/)) places GPR139 alongside GPR88 as an allosteric inhibitor of muOR, though its own mechanistic work is on GPR88.

**Context on GPR139 biology, used for orientation only.** *The role of orphan receptor GPR139 in neuropsychiatric behavior* ([PMID: 33479510](https://pubmed.ncbi.nlm.nih.gov/33479510/)), *GPR139, an Ancient Receptor and an Emerging Target for Neuropsychiatric and Behavioral Disorders* ([PMID: 40102345](https://pubmed.ncbi.nlm.nih.gov/40102345/)), *Targeting Mu Opioid Receptor Neurons of the Habenula to Limit Naloxone Aversion* ([PMID: 42217817](https://pubmed.ncbi.nlm.nih.gov/42217817/)), *Mu-Opioid Receptor in Habenula Circuits as a Substrate for Psychiatric Disorders and Addiction* ([PMID: 43015112](https://pubmed.ncbi.nlm.nih.gov/43015112/)) and *Precision pharmacology of CNS GPCRs* ([PMID: 42173424](https://pubmed.ncbi.nlm.nih.gov/42173424/)). These describe the habenular circuits and behavioural phenotypes that sit downstream of the molecular function and are outside the scope of this MF annotation.

**Database records.** QuickGO term definitions, ancestry and annotation sets for GO:0004985, GO:0038048 and Q6DWJ6 (accessed 2026-12-20). PDBe SIFTS mappings, RCSB structure files and GPCRdb generic numbering for the structural panel. UniProt reference sequences for the identity calculations.

---

## Provenance

Every number in this report that is not quoted from a paper was computed during the investigation, and the executed code with its printed output is retained alongside the derived tables.

| Artifact | Contents |
|---|---|
| `provenance/out/GPR139_GO0004985_evidence_matrix.csv` | The evidence matrix as a table, 11 rows |
| `provenance/out/GPR139_GO_decision_table.csv` | The GO decision table, 7 rows |
| `provenance/out/gpr139_pairwise_identity.csv` | Needleman-Wunsch identities of GPR139 against the opioid receptors, GPR142 and the non-OPR GO:0004985 holders |
| `provenance/out/dynorphin_transfer_clash_panel.csv` | The nine-row clash panel: RMSD, CA pair count, percent clashing atoms at 2.0, 2.5 and 3.0 A, closest contact |
| `provenance/out/dynorphin_into_GPR139_clashes.csv` | Per-residue clash profile of the transferred peptide in 7VUH, with the GPR139 partner residues |
| `provenance/out/vestibule_electrostatics.csv` | Vestibule and orthosteric shell composition for all eight receptors |
| `provenance/out/R.npy`, `provenance/out/t.npy`, `provenance/out/superposition_stats.json` | The KOR to GPR139 rigid-body transform |
| `provenance/out/PMC12287315_fulltext.txt` | Full text of the source paper, 67,509 characters |
| `provenance/out/*.pdb` | The downloaded structures 7VUH, 7VUG, 8F7W, 8F7Q, 8F7R, 8F7S, 8F7X, 3SN6, 6VMS |
| `provenance/plot_1.png`, `plot_2.png`, `plot_3.png` | The three figures, each produced by the analysis it depicts |
| `provenance/final_report_iter1.md` | The iteration 1 version of this report, before the structural analyses |

No figure in this report summarises an analysis that was not run.


## Artifacts

- [OpenScientist final report](openscientist_artifacts/final_report.html)
- [OpenScientist final report](openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](openscientist_artifacts/provenance.json)
- [OpenScientist final report iter1](openscientist_artifacts/provenance_final_report_iter1.md)
- [OpenScientist GPR139 GO0004985 evidence matrix](openscientist_artifacts/provenance_out_GPR139_GO0004985_evidence_matrix.csv)
- [OpenScientist GPR139 GO decision table](openscientist_artifacts/provenance_out_GPR139_GO_decision_table.csv)
- [OpenScientist dynorphin into GPR139 clashes](openscientist_artifacts/provenance_out_dynorphin_into_GPR139_clashes.csv)
- [OpenScientist dynorphin transfer clash panel](openscientist_artifacts/provenance_out_dynorphin_transfer_clash_panel.csv)
- [OpenScientist gpr139 pairwise identity](openscientist_artifacts/provenance_out_gpr139_pairwise_identity.csv)
- [OpenScientist superposition stats](openscientist_artifacts/provenance_out_superposition_stats.json)
- [OpenScientist vestibule electrostatics](openscientist_artifacts/provenance_out_vestibule_electrostatics.csv)
- [OpenScientist plot 1](openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](openscientist_artifacts/provenance_plot_3.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.9.1.

| Outcome | Count |
| --- | --- |
| References checked | 18 |
| Resolved | 18 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 18 |
| On topic | 9 |
| Off topic | 0 |

All extracted references resolved successfully.