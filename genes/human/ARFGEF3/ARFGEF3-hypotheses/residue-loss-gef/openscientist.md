---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-10T07:17:49.037160'
end_time: '2026-12-10T08:11:40.208376'
duration_seconds: 3231.17
template_file: templates/gene_hypothesis_deep_research.md
template_variables:
  organism: human
  gene: ARFGEF3
  gene_symbol: ARFGEF3
  uniprot_accession: Q5TH69
  taxon_id: NCBITaxon:9606
  taxon_label: Homo sapiens
  focus_type: function_assignment
  hypothesis_slug: residue-loss-gef
  hypothesis_text: 'Human ARFGEF3 has guanyl-nucleotide exchange factor activity (GO:0005085)
    through its Sec7 domain. Single decisive analysis: align the ARFGEF3 Sec7 domain
    with active Sec7 GEFs (human ARNO/CYTH2 and BIG1/ARFGEF1) and report only whether
    the catalytic glutamic-finger glutamate is conserved in ARFGEF3 and in its mouse
    ortholog. Do not survey the whole family.'
  term_context: '- Term: guanyl-nucleotide exchange factor activity (GO:0005085)'
  reference_context: No specific reference context supplied.
  source_file: genes/human/ARFGEF3/ARFGEF3-ai-review.yaml
  source_selector: free-text
  source_context_yaml: "hypothesis: 'Human ARFGEF3 has guanyl-nucleotide exchange\
    \ factor activity (GO:0005085) through its Sec7\n  domain. Single decisive analysis:\
    \ align the ARFGEF3 Sec7 domain with active Sec7 GEFs (human ARNO/CYTH2\n  and\
    \ BIG1/ARFGEF1) and report only whether the catalytic glutamic-finger glutamate\
    \ is conserved in ARFGEF3\n  and in its mouse ortholog. Do not survey the whole\
    \ family.'\nfocus_type: function_assignment\nterm_id: GO:0005085\nterm_label:\
    \ guanyl-nucleotide exchange factor activity\ncontext: []\nreference_id: []"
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
provider_job_id: 0016f183-0c54-4491-8433-07115d559081
provider_job_url: https://www.openscientist.io/job/0016f183-0c54-4491-8433-07115d559081
run_metadata:
  job_id: 0016f183-0c54-4491-8433-07115d559081
citation_count: 13
reference_validation:
  total_references: 13
  verified: 12
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.077
  quotes_checked: 2
  quotes_valid: 2
  relevance_assessed: 12
  on_topic: 4
  unresolved_references:
  - PMID:28500289
  needs_review: true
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
- filename: provenance_table1_sec7_catalytic_residue_mapping.csv
  path: openscientist_artifacts/provenance_table1_sec7_catalytic_residue_mapping.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist table1 sec7 catalytic residue mapping
- filename: provenance_table2_go_decision_table.csv
  path: openscientist_artifacts/provenance_table2_go_decision_table.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist table2 go decision table
- filename: provenance_table3_evidence_matrix.csv
  path: openscientist_artifacts/provenance_table3_evidence_matrix.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist table3 evidence matrix
- filename: provenance_table4_alphafold_sec7_superposition.csv
  path: openscientist_artifacts/provenance_table4_alphafold_sec7_superposition.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist table4 alphafold sec7 superposition
- filename: provenance_table4_sec7_structural_superposition.csv
  path: openscientist_artifacts/provenance_table4_sec7_structural_superposition.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist table4 sec7 structural superposition
- filename: provenance_table5_sequence_independent_sec7_fold_scan.csv
  path: openscientist_artifacts/provenance_table5_sequence_independent_sec7_fold_scan.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist table5 sequence independent sec7 fold scan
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
- **Gene directory:** ARFGEF3
- **Gene symbol:** ARFGEF3
- **UniProt accession:** Q5TH69

## Focus

- **Focus type:** function_assignment
- **Hypothesis slug:** residue-loss-gef
- **Source file:** genes/human/ARFGEF3/ARFGEF3-ai-review.yaml
- **Source selector:** free-text

## Seed Hypothesis

Human ARFGEF3 has guanyl-nucleotide exchange factor activity (GO:0005085) through its Sec7 domain. Single decisive analysis: align the ARFGEF3 Sec7 domain with active Sec7 GEFs (human ARNO/CYTH2 and BIG1/ARFGEF1) and report only whether the catalytic glutamic-finger glutamate is conserved in ARFGEF3 and in its mouse ortholog. Do not survey the whole family.

## Term and Decision Context

- Term: guanyl-nucleotide exchange factor activity (GO:0005085)

## Reference Context

No specific reference context supplied.

## Source Context YAML

```yaml
hypothesis: 'Human ARFGEF3 has guanyl-nucleotide exchange factor activity (GO:0005085) through its Sec7
  domain. Single decisive analysis: align the ARFGEF3 Sec7 domain with active Sec7 GEFs (human ARNO/CYTH2
  and BIG1/ARFGEF1) and report only whether the catalytic glutamic-finger glutamate is conserved in ARFGEF3
  and in its mouse ortholog. Do not survey the whole family.'
focus_type: function_assignment
term_id: GO:0005085
term_label: guanyl-nucleotide exchange factor activity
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

# ARFGEF3 / BIG3 (Q5TH69) and GO:0005085: hypothesis `residue-loss-gef`

**Gene:** ARFGEF3 (BIG3), Homo sapiens (NCBITaxon:9606), UniProt Q5TH69
**Focus type:** function_assignment
**Term under evaluation:** GO:0005085, guanyl-nucleotide exchange factor activity
**Source:** `genes/human/ARFGEF3/ARFGEF3-ai-review.yaml`, selector `free-text`

---

## Summary

<i class="fa-solid fa-circle-xmark"></i> **Verdict: refuted.** Human ARFGEF3 does not have the catalytic machinery for guanine-nucleotide exchange. The seed hypothesis asked for one decisive analysis: whether the Sec7 catalytic glutamic finger is conserved in ARFGEF3 and in its mouse ortholog. It is not. Aligning UniProt-annotated SEC7 domains with a global BLOSUM62 Needleman-Wunsch alignment (affine gaps -11/-1), the ARNO/CYTH2 glutamic finger Glu156 maps to **Asn692** in human ARFGEF3 (Q5TH69) and **Ser688** in mouse Arfgef3 (Q3UGY8), while mapping to glutamate in every active paralog tested: ARFGEF1/BIG1 Glu793, ARFGEF2/BIG2 Glu738, GBF1 Glu795. The exact catalytic motif `RLPGEA` occurs once inside the Sec7 domain of each active GEF and **zero times anywhere** in the 2177-residue human or 2170-residue mouse ARFGEF3 protein. Across seven vertebrate ARFGEF3 orthologs the finger position is Asn (human, chimp), Ser (mouse, rat, chicken, zebrafish) or Arg (Xenopus), never glutamate, so the loss is fixed across vertebrates and is not a human-specific or isoform-specific artifact.

Two objections a curator could raise against a single pairwise alignment at 23.5% identity were tested directly and both failed. First, the alignment register. A position-specific profile was built from **11 active Sec7 GEFs** spanning the family and roughly 1.2 billion years of divergence (CYTH1-4, ARFGEF1, ARFGEF2, GBF1, IQSEC1/BRAG2, PSD/EFA6A, yeast SEC7, yeast GEA2). At the catalytic column that profile reads `EEEEEEEEEEE`: 11 of 11 glutamate with no exceptions, including both yeast enzymes. ARFGEF3 contributed nothing to the profile and still maps Asn692 and Ser688 there, while the identical procedure recovers Glu793 in BIG1 and Glu795 in GBF1 as positive controls. Second, whether the InterPro Sec7 signature match is structurally real. Against the experimental ARNO Sec7 domain bound to ARF1 (PDB 1R8Q chain F), ARFGEF1/BIG1 superposes at **1.22 Å** core RMSD over 153 of 154 Cα pairs with its Glu793 Cα **1.98 Å** from ARNO Glu156, whereas human ARFGEF3 gives **26.71 Å** all-pair RMSD with only 1.3% of pairs within 4 Å and Asn692 **40.09 Å** away. A sequence-independent sliding-probe scan finds BIG1's Sec7 fold at window start 709, exactly its annotated SEC7 domain start, at 2.32 Å, and finds **zero windows below 6 Å anywhere** in either ARFGEF3 protein.

The annotation that the hypothesis defends has no experimental backing to fall back on. A QuickGO query of UniProtKB:Q5TH69 returned 8 annotations in total. GO:0005085 rests on exactly two non-experimental lines: IEA with GO_REF:0000002 and With/From **IPR000904** (the InterPro Sec7 domain signature), and IBA with GO_REF:0000033 and With/From a set of plant, Drosophila and mouse Sec7 GEFs. The only experimental annotation on the entire record is CC GO:0005737 (cytoplasm, EXP, [PMID: 19496786](https://pubmed.ncbi.nlm.nih.gov/19496786/)). No published paper reporting a direct ARF nucleotide-exchange assay, an ARF-GTP loading assay or brefeldin A sensitivity for ARFGEF3 was recovered. Everything experimentally measured on this protein is binding, scaffolding, localization or a downstream secretory phenotype. The curation lead is to **remove GO:0005085** as unsupported domain-presence propagation, not to assert `NOT GO:0005085`, because no exchange assay exists in either direction.

---

## Key findings

### F001: the Sec7 catalytic glutamic finger is absent in human and mouse ARFGEF3

<i class="fa-solid fa-circle-xmark"></i> The decisive analysis the seed hypothesis requested returns a negative. The reference residue is CYTH2/ARNO **Glu156**, the glutamic finger that displaces Mg²⁺ and the GDP β-phosphate from ARF1. Its functional necessity is established by mutagenesis: *A glutamic finger in the guanine nucleotide exchange factor ARNO displaces Mg2+ and the beta-phosphate to destabilize GDP on ARF1* reports that "The conservative mutation E156D and the charge reversal mutation E156K reduce the exchange activity of ARNO-Sec7 by several orders of magnitude" ([PMID: 9649435](https://pubmed.ncbi.nlm.nih.gov/9649435/)). Even the conservative Glu to Asp substitution, which preserves charge and loses one methylene, costs orders of magnitude of activity. Asn and Ser are not conservative substitutions.

Mapping ARNO Glu156 onto each paralog by global alignment of the UniProt-annotated SEC7 domains, padded by 10 residues on each side:

| Protein | UniProt | Residue at the ARNO Glu156 column | Sec7 identity to ARNO |
|---|---|---|---|
| CYTH2/ARNO (reference) | Q99418 | **Glu156** | 100% |
| ARFGEF1/BIG1 | Q9Y6D6 | **Glu793** | 50.0% |
| ARFGEF2/BIG2 | Q9Y6D5 | **Glu738** | 49.3% |
| GBF1 | Q92538 | **Glu795** | 47.9% |
| ARFGEF3/BIG3 human | Q5TH69 | <i class="fa-solid fa-circle-xmark"></i> **Asn692** | 23.5% |
| Arfgef3/Big3 mouse | Q3UGY8 | <i class="fa-solid fa-circle-xmark"></i> **Ser688** | 22.8% |

The result is robust to the choice of anchor. Using BIG1 Glu793, BIG2 Glu738 or ARNO Glu156 as independent anchors, all three map to the same position in ARFGEF3 (Asn692 human, Ser688 mouse). Only the most divergent anchor, GBF1 Glu795, shifted the column (to Val696 human, Leu679 mouse), which is itself not a glutamate.

The loss extends beyond the single residue to the whole catalytic loop. A motif scan for the exact finger sequence `RLPGEA` finds it once in each of ARNO (position 152), BIG1 (789), BIG2 (734) and GBF1 (791), always inside the annotated Sec7 domain, and **zero times** across the full 2177 residues of human ARFGEF3 or the full 2170 residues of mouse Arfgef3. A relaxed pattern `[FLYMI]x[LRKM]PG[ED]` gives one in-Sec7 hit in each active GEF and no in-Sec7 hit in either ARFGEF3. The nearest glutamates in human ARFGEF3 are Glu694 and Glu695, two to three residues downstream, which align to ARNO Gln158 and Lys159, not to the finger.

A qualifier worth keeping: the ARF1 switch-II contact **Asp183** of ARNO *is* retained, as Asp732 in human and Asp728 in mouse. The domain keeps part of the Sec7 contact architecture while specifically losing the catalytic residue. That pattern is compatible with non-catalytic ARF binding, which is untested.

{{figure:plot_1.png|caption=Decisive residue mapping. ARNO Glu156, the glutamic finger, is mapped onto ARFGEF3 Sec7 domains using four independent anchor GEFs, alongside a scan for the RLPGEA catalytic motif and the aligned sequence window. Active GEFs carry glutamate at the catalytic column (BIG1 E793, BIG2 E738, GBF1 E795); human ARFGEF3 carries Asn692 and mouse Arfgef3 carries Ser688.}}

{{figure:plot_2.png|caption=All characterised ARNO catalytic and ARF-contact residues mapped onto ARFGEF3. The ARF1 switch-II contact Asp183 is retained as Asp732 (human) and Asp728 (mouse), while the catalytic glutamate and the surrounding hydrophilic loop motif are lost.}}

### F004: a profile from 11 active Sec7 GEFs closes the alignment-register objection

<i class="fa-solid fa-circle-check"></i> At 23.5% identity, a single pairwise alignment can misplace a column by one or two residues, and a curator could reasonably argue that human Glu694 or Glu695 is the real finger. That objection is now closed. An ARNO-anchored position-specific scoring profile was built from 11 active Sec7 GEFs: CYTH1 (Q15438), CYTH2/ARNO (Q99418), CYTH3 (O43739), CYTH4 (Q9UIA0), ARFGEF1/BIG1 (Q9Y6D6), ARFGEF2/BIG2 (Q9Y6D5), GBF1 (Q92538), IQSEC1/BRAG2 (Q6DN90), PSD/EFA6A (A5PKW4), yeast SEC7 (P11075) and yeast GEA2 (P39993). Profile dimensions: 11 sequences × 154 ARNO-anchored columns.

At the catalytic column (profile column 96, corresponding to ARNO Glu156), the profile residues are:

```
E E E E E E E E E E E     11/11 glutamate, zero exceptions
```

The column is invariant glutamate across the entire family, including both *Saccharomyces cerevisiae* enzymes, which places the constraint well before the vertebrate radiation. ARFGEF3 contributed nothing to the profile. Aligning each test sequence to that profile with the same affine gap penalties gives:

| Test sequence | Residue at profile column 96 | Expected if active |
|---|---|---|
| ARFGEF1/BIG1 (positive control) | <i class="fa-solid fa-circle-check"></i> Glu793 | Glu |
| GBF1 (positive control) | <i class="fa-solid fa-circle-check"></i> Glu795 | Glu |
| ARFGEF3/BIG3 human | <i class="fa-solid fa-circle-xmark"></i> Asn692 | Glu |
| Arfgef3/Big3 mouse | <i class="fa-solid fa-circle-xmark"></i> Ser688 | Glu |

The controls recover the correct catalytic glutamate; ARFGEF3 lands on the same non-glutamate positions found by the pairwise method. The absence of the catalytic residue is a property of the protein, not of the alignment procedure.

### F005: the ARFGEF3 region annotated as SEC7 does not reproduce the Sec7 fold

<i class="fa-solid fa-circle-xmark"></i> The second question is whether the IPR000904 signature match, which generates the IEA, corresponds to a real Sec7 domain at all. The reference used is the experimental ARNO Sec7 domain bound to ARF1, PDB **1R8Q chain F** (residues 56-249, with Glu156 present inside `RLPGEA`). As a method sanity control, superposing chain E onto chain F, two copies of the same molecule, gives RMSD **0.38 Å over 191 Cα**, confirming the pipeline is not inflating distances.

Models are AlphaFold DB v6 for Q9Y6D6, Q5TH69 and Q3UGY8, retrieved through the prediction API (the v4 static file URL returns HTTP 404 for all three, which is reported here rather than substituted for). Sequence-guided superposition with outlier-trimmed Kabsch:

| Protein | Core pairs | Core RMSD | All-pair RMSD | % pairs <4 Å | Catalytic Cα distance | Mean pLDDT |
|---|---|---|---|---|---|---|
| ARFGEF1/BIG1 (human) | 153 / 154 | **1.22 Å** | 1.26 Å | 99.4% | **1.98 Å** (Glu793) | 89.3 |
| ARFGEF3/BIG3 (human) | 30 / 153 | 6.60 Å | **26.71 Å** | 1.3% | **40.09 Å** (Asn692) | 58.3 |
| Arfgef3/Big3 (mouse) | 30 / 153 | 6.52 Å | 27.16 Å | 1.3% | 39.73 Å (Ser688) | 58.8 |

BIG1 reproduces the experimental Sec7 fold at near-crystallographic accuracy and places its catalytic glutamate 2 Å from where ARNO's sits. ARFGEF3 matches 1.3% of the fold and puts the corresponding residue 40 Å away, which is further than the diameter of the domain.

{{figure:plot_3.png|caption=Structural superposition onto the experimental ARNO Sec7 domain (PDB 1R8Q chain F). The chain E versus chain F control gives 0.38 A over 191 Calpha. Per-residue deviation and pLDDT profiles are shown for ARFGEF1/BIG1 and for human and mouse ARFGEF3, together with the displacement of the residue occupying the catalytic position: 1.98 A for BIG1 Glu793, 40.09 A for human ARFGEF3 Asn692.}}

A sequence-independent control removes any dependence on the alignment. The rigid 130-residue experimental ARNO Sec7 Cα probe (1R8Q chain F, residues 72-201) was slid across every position of each full-length AlphaFold model:

| Protein | Length | Global min RMSD | Global min start | Annotated SEC7 | Best RMSD inside annotated SEC7 | Windows <4 Å | Windows <6 Å |
|---|---|---|---|---|---|---|---|
| ARFGEF1/BIG1 | 1849 aa | **2.32 Å** | **709** | 709-840 | 2.32 Å | 3 | 6 |
| ARFGEF3 human | 2177 aa | 8.92 Å | 23 | 583-796 | 13.81 Å | **0** | **0** |
| Arfgef3 mouse | 2170 aa | 8.87 Å | 23 | 579-792 | 13.64 Å | **0** | **0** |

The probe finds BIG1's Sec7 fold at window start 709, which is exactly the annotated SEC7 domain start. In ARFGEF3 there is no Sec7-like substructure anywhere in 2177 residues; the unconstrained global minimum of 8.92 Å falls at residue 23, outside the annotated domain, and is not a meaningful match. This independently supports the fold-recognition result of [PMID: 24997568](https://pubmed.ncbi.nlm.nih.gov/24997568/), which reports that "Fold recognition tools predicted BIG3 to adopt an α-helical repeat structure similar to that of the armadillo (ARM) family."

{{figure:plot_4.png|caption=Sequence-independent scan. The rigid 130-residue experimental ARNO Sec7 Calpha probe is slid across every position of the AlphaFold models of BIG1 and of human and mouse ARFGEF3. BIG1 shows a sharp minimum at 2.32 A precisely at its annotated SEC7 domain start (residue 709). Neither ARFGEF3 protein has any window below 6 A across its full length.}}

<i class="fa-solid fa-triangle-exclamation"></i> Two limits on this structural result, stated plainly. The sliding probe is a rigid contiguous 130-mer and is blind to insertions, and the ARFGEF3 annotated SEC7 region is 214 aa against 130 aa in ARNO, so an insertion-containing but genuinely Sec7-like domain could be missed by that control alone. The sequence-guided superposition does tolerate indels and gives the same answer. The mean pLDDT of 58 over the ARFGEF3 region means AlphaFold has low confidence there, so "does not adopt the Sec7 fold" is bounded by model quality; its force comes mainly from the contrast with 89.3 for BIG1 over the matched region.

### F002: GO:0005085 on Q5TH69 rests only on domain-presence inference

<i class="fa-solid fa-circle-xmark"></i> A QuickGO query of UniProtKB:Q5TH69 returned 8 annotations in total. The evidence behind the term in question:

| GO term | Aspect | Evidence | Reference | With/From |
|---|---|---|---|---|
| GO:0005085 guanyl-nucleotide exchange factor activity | MF | IEA | GO_REF:0000002 | **IPR000904** (InterPro Sec7 signature) |
| GO:0005085 guanyl-nucleotide exchange factor activity | MF | IBA | GO_REF:0000033 | AT1G13980, FBgn0028538, FBgn0264560, MGI:1334257 |
| GO:0032012 regulation of ARF protein signal transduction | BP | IEA | GO_REF:0000002 | IPR000904 |
| GO:0005737 cytoplasm | CC | **EXP** | [PMID: 19496786](https://pubmed.ncbi.nlm.nih.gov/19496786/) | - |

The GEF annotation is domain-signature propagation plus phylogenetic inference from catalytically active paralogs. InterPro2GO maps IPR000904 to GO:0005085 on domain presence alone and cannot see that the catalytic loop is destroyed. The IBA With/From list is a plant gene, two Drosophila Sec7 GEFs and a mouse entry, which is the signature of annotation flowing from active family members into a divergent one. Because the residue-level and structural analyses both contradict the inference, neither line survives, and the only experimental annotation on the record is a cytoplasmic localization. The UniProt Q5TH69 FUNCTION comment itself makes no claim of nucleotide-exchange activity: it describes negative regulation of insulin and glucagon granule biogenesis (by similarity) and inhibition of PHB2 nuclear translocation.

### F003: the experimentally supported functions are scaffolding and granule control

<i class="fa-solid fa-circle-check"></i> Every assay published on ARFGEF3/BIG3 measures protein binding, scaffolding, localization or a downstream secretory phenotype. None measures GDP/GTP exchange on an ARF-family GTPase.

- BIG3 binds PHB2 in the cytoplasm and blocks its estrogen-dependent nuclear import via KPNA1, KPNA5 and KPNA6 ([PMID: 26052702](https://pubmed.ncbi.nlm.nih.gov/26052702/)).
- BIG3 is an A-kinase anchoring protein that binds PKA and PP1Cα; PKA phosphorylation of BIG3-S305 and -S1208 raises PP1Cα activity and dephosphorylates PHB2-S39 ([PMID: 28555617](https://pubmed.ncbi.nlm.nih.gov/28555617/)).
- The BIG3-PHB2 interface is a 13-residue α-helical segment of BIG3 (residues 165-177), which is the basis of the ERAP and stapled-ERAP peptide inhibitors ([PMID: 28500289](https://pubmed.ncbi.nlm.nih.gov/28500289/)).
- Big3-knockout mice show increased biogenesis of glucagon granules and elevated glucagon secretion, with BIG3 described as a negative regulator of insulin-granule biogenesis ([PMID: 25737957](https://pubmed.ncbi.nlm.nih.gov/25737957/)).
- In hippocampal neurons BIG3 localises to lysosomes and its depletion selectively impairs inhibitory synaptic transmission ([PMID: 27696409](https://pubmed.ncbi.nlm.nih.gov/27696409/)).

The granule and synaptic results are loss-of-function consequences at the cell and organism level. They cannot be used to assign a molecular-function term of any kind, including GEF activity.

---

## Mechanistic model

The question is narrow: does the Q5TH69 gene product directly catalyse guanine-nucleotide exchange? The chain from annotation to claim breaks at the first step.

```dot
digraph model {
  rankdir=LR;
  "InterPro IPR000904\nSec7 signature match" -> "IEA GO:0005085\nGEF activity" [style=dashed];
  "Active paralogs\nBIG1, BIG2, GBF1" -> "IBA GO:0005085" [style=dashed];
  "IEA GO:0005085\nGEF activity" -> "Seed hypothesis:\nARFGEF3 is an ARF GEF";
  "IBA GO:0005085" -> "Seed hypothesis:\nARFGEF3 is an ARF GEF";
  "Glu156 finger absent\nN692 / S688" -> "No exchange\nchemistry possible";
  "RLPGEA motif\n0 hits in 2177 aa" -> "No exchange\nchemistry possible";
  "No Sec7 fold\n26.7 A RMSD, 0 windows <6 A" -> "Signature match\nnot corroborated";
  "No exchange\nchemistry possible" -> "Seed hypothesis:\nARFGEF3 is an ARF GEF" [label="refutes"];
  "Signature match\nnot corroborated" -> "Seed hypothesis:\nARFGEF3 is an ARF GEF" [label="refutes"];
}
```

What the protein does instead, as supported by assays:

```dot
digraph scaffold {
  rankdir=LR;
  "ARFGEF3 / BIG3\ncytoplasm (EXP)" -> "Binds PHB2\nvia helix 165-177";
  "Binds PHB2\nvia helix 165-177" -> "Blocks KPNA-dependent\nnuclear import of PHB2";
  "ARFGEF3 / BIG3\ncytoplasm (EXP)" -> "Anchors PKA\nand PP1C-alpha";
  "Anchors PKA\nand PP1C-alpha" -> "PHB2-S39\ndephosphorylation";
  "ARFGEF3 / BIG3\ncytoplasm (EXP)" -> "Restrains secretory\ngranule biogenesis";
  "Restrains secretory\ngranule biogenesis" -> "Big3-KO mice:\nglucagon granules up";
  "ARFGEF3 / BIG3\ncytoplasm (EXP)" -> "Lysosomal pool\nin hippocampal neurons";
  "Lysosomal pool\nin hippocampal neurons" -> "Inhibitory synaptic\ntransmission impaired";
  "Retained Asp732\n(ARNO D183 equivalent)" -> "Possible non-catalytic\nARF binding" [style=dashed];
}
```

The direct molecular activity being tested is nucleotide exchange on an ARF-family GTPase: binding ARF-GDP, inserting the glutamic finger to displace Mg²⁺ and the GDP β-phosphate, releasing GDP, allowing GTP to load. That chemistry requires the glutamate. Asn and Ser cannot perform it, and the surrounding hydrophilic loop that positions it is gone as well.

Everything else documented for ARFGEF3 is downstream or indirect: granule biogenesis in islets, glucagon secretion in knockout mice, inhibitory synaptic transmission in hippocampal neurons, estrogen-receptor signalling in breast cancer cells, and mitochondrial BIG3-PHB2 complex effects in osteosarcoma cells. These are phenotypes of a scaffold, measured at the cell or organism level, and none of them licenses a molecular-function GEF term.

<i class="fa-solid fa-lightbulb"></i> One residual possibility the data do not exclude: the retained Asp732 (the ARNO Asp183 equivalent, an ARF1 switch-II contact) leaves room for non-catalytic ARF binding or GEF inhibition. *Conformational states of the small G protein Arf-1 in complex with the guanine nucleotide exchange factor ARNO-Sec7* reports that "The catalytically inactive mutants ARNO-Sec7(E156A) and ARNO-Sec7(E156K) induce a release of magnesium from Arf1.GDP.Mg(2+) but do not promote GDP release" ([PMID: 14739276](https://pubmed.ncbi.nlm.nih.gov/14739276/)), which shows a finger-less Sec7 domain can still engage ARF1 productively without catalysing exchange. For ARFGEF3 this is a hypothesis with no supporting assay, and the structural result argues against even that, since the fold itself is not reproduced.

---

## Evidence matrix

| Citation | Evidence type | Stance | Claim tested | Key finding | Context | Confidence and limitations |
|---|---|---|---|---|---|---|
| This work, Table 1 | Structural / evolutionary (computational) | <i class="fa-solid fa-circle-xmark"></i> Refutes | Is ARNO Glu156 conserved in ARFGEF3? | ARNO E156 maps to Asn692 (human) and Ser688 (mouse); BIG1 E793, BIG2 E738, GBF1 E795 | UniProt SEC7 domains, global BLOSUM62 NW, gaps -11/-1 | High. Pairwise at 23.5% identity, resolved by the profile analysis below |
| This work, motif scan | Computational | <i class="fa-solid fa-circle-xmark"></i> Refutes | Is the catalytic loop motif present? | `RLPGEA` once in Sec7 of ARNO/BIG1/BIG2/GBF1, zero times in 2177 aa human and 2170 aa mouse ARFGEF3 | Full-length sequence scan | High. Exact-string and relaxed-pattern scans agree |
| This work, ortholog panel | Evolutionary | <i class="fa-solid fa-circle-xmark"></i> Refutes | Is the loss human-specific? | Finger position is Asn (human, chimp), Ser (mouse, rat, chicken, zebrafish), Arg (Xenopus); never Glu in 7/7 | Vertebrate orthologs | High. Fixed loss across vertebrates |
| This work, 11-GEF profile | Computational | <i class="fa-solid fa-circle-xmark"></i> Refutes | Is the result an alignment-register artifact? | Profile column 96 is `EEEEEEEEEEE` (11/11); ARFGEF3 still N692/S688; controls recover E793 and E795 | CYTH1-4, ARFGEF1/2, GBF1, IQSEC1, PSD, yeast SEC7, yeast GEA2 | High. Closes the register objection; controls pass |
| This work, 1R8Q superposition | Structural | <i class="fa-solid fa-circle-xmark"></i> Refutes | Does the annotated region form a Sec7 fold? | BIG1 1.22 Å core / 1.98 Å catalytic Cα; ARFGEF3 26.71 Å all-pair / 40.09 Å catalytic Cα; chain E vs F control 0.38 Å | PDB 1R8Q chain F vs AlphaFold v6 models | Moderate to high. ARFGEF3 model pLDDT 58 is low; BIG1 control at 89.3 passes |
| This work, sliding Cα probe | Structural | <i class="fa-solid fa-circle-xmark"></i> Refutes | Is there any Sec7-like substructure anywhere? | BIG1 minimum 2.32 Å at residue 709 = annotated SEC7 start; ARFGEF3 zero windows <6 Å in 2177 aa | Rigid 130-mer probe, full-length scan | Moderate. Rigid probe is blind to large insertions |
| This work, QuickGO | Review / database | <i class="fa-solid fa-circle-xmark"></i> Refutes | What supports GO:0005085 on Q5TH69? | IEA (GO_REF:0000002, IPR000904) + IBA (GO_REF:0000033) only; sole EXP annotation is GO:0005737 | UniProtKB:Q5TH69, 8 annotations | High. Direct database query |
| [PMID: 9649435](https://pubmed.ncbi.nlm.nih.gov/9649435/) | Direct assay (mutagenesis) | <i class="fa-solid fa-circle-xmark"></i> Refutes (by establishing necessity) | Is Glu156 required for exchange? | "The conservative mutation E156D and the charge reversal mutation E156K reduce the exchange activity of ARNO-Sec7 by several orders of magnitude" | Human ARNO Sec7, in vitro ARF1 exchange | High. Establishes the residue as essential |
| [PMID: 24997568](https://pubmed.ncbi.nlm.nih.gov/24997568/) | Computational (independent) | <i class="fa-solid fa-circle-xmark"></i> Refutes | Does BIG3 have GEF potential? | "Although BIG3 contains Sec7 domain, the lack of the conserved motif and the critical glutamate residue suggested no potential guaninyl-exchange factor (GEF) activity" | Bioinformatic analysis of BIG3 | High. Independent group, same conclusion; also predicts an ARM-repeat fold |
| [PMID: 27696409](https://pubmed.ncbi.nlm.nih.gov/27696409/) | Review-level statement by primary group | <i class="fa-solid fa-circle-xmark"></i> Refutes | Is the SEC7 catalytic motif functional? | "we recently identified BIG3 as a novel ARF GEF protein with a non-functional catalytic motif in the SEC7 domain" | Mouse islets and hippocampal neurons | Moderate. An assertion in an introduction, not an assay |
| [PMID: 14739276](https://pubmed.ncbi.nlm.nih.gov/14739276/) | Direct assay (structural / kinetic) | <i class="fa-solid fa-scale-balanced"></i> Qualifies | Can a finger-less Sec7 still engage ARF1? | "The catalytically inactive mutants ARNO-Sec7(E156A) and ARNO-Sec7(E156K) induce a release of magnesium from Arf1.GDP.Mg(2+) but do not promote GDP release" | Human ARNO Sec7 + ARF1 in vitro | High for ARNO. Leaves open non-catalytic ARF engagement by ARFGEF3, untested |
| [PMID: 10954741](https://pubmed.ncbi.nlm.nih.gov/10954741/) | Direct assay | <i class="fa-solid fa-scale-balanced"></i> Qualifies | Which Sec7 residues matter for which step? | "The catalytic glutamic (E156) residue of Sec7d is not necessary for BFA binding"; residues 190-191 and 198-208 contribute to BFA binding | Human ARNO Sec7 + ARF1, ³H-BFA | High. Separates the BFA-binding surface from the catalytic residue |
| [PMID: 28555617](https://pubmed.ncbi.nlm.nih.gov/28555617/) | Direct assay / interaction | <i class="fa-solid fa-circle-check"></i> Competing function | What is the documented molecular function? | "BIG3 functions as an A-kinase anchoring protein that binds protein kinase A (PKA) and the α isoform of the catalytic subunit of protein phosphatase 1 (PP1Cα), thereby dephosphorylating and inactivating PHB2" | Human breast cancer cells | High for the interaction; supports MF scaffolding terms |
| [PMID: 26052702](https://pubmed.ncbi.nlm.nih.gov/26052702/) | Interaction / localization | <i class="fa-solid fa-circle-check"></i> Competing function | Is the activity sequestration? | "BIG3 blocks the estrogen (E2)-dependent nuclear import of PHB2 via the karyopherin alpha (KPNA) family in breast cancer cells" | Human breast cancer cells | High. Cell-line specific |
| [PMID: 28500289](https://pubmed.ncbi.nlm.nih.gov/28500289/) | Direct assay (peptide inhibition) | <i class="fa-solid fa-circle-check"></i> Competing function | Is the PHB2 interface mapped? | ERAP (BIG3 residues 165-177) and its stapled form specifically inhibit the BIG3-PHB2 interaction and regress E2-dependent tumours in mice | Human breast cancer cells, mouse xenograft | High. Maps the interaction to a defined BIG3 segment |
| [PMID: 25737957](https://pubmed.ncbi.nlm.nih.gov/25737957/) | Mutant phenotype | <i class="fa-solid fa-scale-balanced"></i> Qualifies | Does loss of function reveal a GEF role? | "BIG3 is a negative regulator of insulin-granule biogenesis and insulin secretion"; Big3-KO raises glucagon granule biogenesis and secretion | Mouse islet alpha cells | High for the phenotype; a BP-level result, not an MF assignment |
| [PMID: 34363714](https://pubmed.ncbi.nlm.nih.gov/34363714/) | Direct assay / localization | <i class="fa-solid fa-circle-check"></i> Competing function | Where does BIG3 act in other cell types? | "BIG3-PHB2 complexes were localized mainly in mitochondria in OS cells, unlike in estrogen-dependent breast cancer cells"; peptide disruption suppresses growth | Human osteosarcoma cells | Moderate. Cell-type dependent localization |
| [PMID: 25483453](https://pubmed.ncbi.nlm.nih.gov/25483453/) | Direct assay (chemical) | <i class="fa-solid fa-circle-check"></i> Competing function | Is the BIG3-PHB2 complex druggable? | Xanthohumol binds PHB2, prevents the BIG3-PHB2 interaction and releases PHB2 to bind ERα | Human breast cancer cells, in vivo | Moderate. Supports the complex as the functional unit |
| [PMID: 25736224](https://pubmed.ncbi.nlm.nih.gov/25736224/) | Direct assay | <i class="fa-solid fa-circle-check"></i> Competing function | Does disrupting BIG3-PHB2 affect ER signalling? | ERAP disrupts membrane ERα complexes with IGF-1Rβ, EGFR, PI3K and HER2, suppressing ERα-positive growth | Human breast cancer cells | Moderate. Downstream signalling, informative for BP not MF |
| [PMID: 19496786](https://pubmed.ncbi.nlm.nih.gov/19496786/) | Localization (EXP, via QuickGO) | <i class="fa-solid fa-circle-check"></i> Supports CC only | Where is the protein? | Sole experimental GO annotation on Q5TH69: GO:0005737 cytoplasm | Human | High for CC. Says nothing about MF |

---

## GO curation implications

All entries below are **leads requiring curator verification**, not applied decisions.

| GO ID | Label | Aspect | Current basis | Lead action |
|---|---|---|---|---|
| GO:0005085 | guanyl-nucleotide exchange factor activity | MF | IEA (IPR000904) + IBA | <i class="fa-solid fa-circle-xmark"></i> **Remove, do not propagate.** The catalytic glutamate and the whole hydrophilic loop are absent in human and mouse, the loss is fixed across 7 vertebrate orthologs, and the Sec7 fold is not reproduced structurally. No experimental support exists |
| GO:0032012 | regulation of ARF protein signal transduction | BP | IEA (same IPR000904) | Remove, or demote to non-core. It derives from the same signature match that the structural analysis fails to corroborate. Retain only if an independent ARF-pathway result is found |
| GO:0016192 | vesicle-mediated transport | BP | Supported by granule phenotypes | <i class="fa-solid fa-circle-check"></i> Retain. Consider a more specific secretory-granule term given [PMID: 25737957](https://pubmed.ncbi.nlm.nih.gov/25737957/) |
| GO:0005737 | cytoplasm | CC | EXP, [PMID: 19496786](https://pubmed.ncbi.nlm.nih.gov/19496786/) | <i class="fa-solid fa-circle-check"></i> Retain. The only experimentally supported annotation on the record |
| GO:0051018 | protein kinase A binding | MF (candidate) | [PMID: 28555617](https://pubmed.ncbi.nlm.nih.gov/28555617/) | <i class="fa-solid fa-lightbulb"></i> Add as a candidate. More informative than "protein binding" and directly stated: BIG3 is an AKAP binding PKA and PP1Cα |
| GO:0034504 / GO:0090316 | protein localization to nucleus / regulation of protein import into nucleus | BP (candidate) | [PMID: 26052702](https://pubmed.ncbi.nlm.nih.gov/26052702/) | <i class="fa-solid fa-lightbulb"></i> Add as a candidate, negative regulation sense. BIG3 blocks KPNA-dependent nuclear import of PHB2 |

**Why removal and not `NOT GO:0005085`.** A `NOT` qualifier asserts that the activity was looked for and was absent. No published GDP/GTP exchange assay on ARFGEF3 exists in either direction. The correct action is to withdraw an inference that the sequence and structure contradict, leaving the record silent on an untested activity. If an exchange assay is later published as negative, `NOT GO:0005085` becomes appropriate.

<i class="fa-solid fa-lightbulb"></i> **Upstream lead beyond this gene review.** The structural result (zero windows below 6 Å in 2177 residues, against a positive control that hits its annotated domain start at 2.32 Å) suggests the IPR000904 match on Q5TH69 may itself be questionable. If so, fixing this gene-by-gene treats the symptom. Consider reporting the match to InterPro, since the same signature drives both the GO:0005085 and GO:0032012 IEAs here and may do so on other divergent family members. This is a suggestion for a curator to evaluate, not an established error in InterPro.

---

## Mechanistic scope

**Direct activity being tested.** Catalytic acceleration of GDP release from an ARF-family GTPase by a Sec7 domain. The mechanism requires inserting a glutamate side chain into the nucleotide site to displace Mg²⁺ and the GDP β-phosphate ([PMID: 9649435](https://pubmed.ncbi.nlm.nih.gov/9649435/)). Human ARFGEF3 has Asn at that position, mouse has Ser, and the loop that would present the side chain does not match the catalytic motif at all.

**Direct activities that are supported.** Binding PHB2 through a defined α-helical segment (residues 165-177), anchoring PKA and PP1Cα, and cytoplasmic localization. These are molecular-level, assay-backed properties.

**Downstream phenotypes, which must not be converted into MF terms.** Increased glucagon granule biogenesis and secretion in Big3-knockout mice; negative regulation of insulin-granule biogenesis; impaired inhibitory synaptic transmission on BIG3 depletion in hippocampal neurons; estrogen-dependent ERα activation and tumour growth in breast cancer cells; PARP-1/AIF-dependent apoptosis on BIG3-PHB2 disruption in osteosarcoma cells. Each is a cell- or organism-level consequence of removing a scaffold.

**Inference from loss of function only.** The insulin-granule role in the UniProt FUNCTION comment is flagged "by similarity" for human and rests on mouse knockout data. It is a reasonable BP lead, and it is not evidence for any molecular function.

---

## Conflicts and alternatives

**Paralog overannotation.** This is the central mechanism producing the hypothesis. ARFGEF3 shares a name, a family and a domain signature with BIG1 and BIG2, which are genuine brefeldin A-inhibited ARF GEFs. [PMID: 24997568](https://pubmed.ncbi.nlm.nih.gov/24997568/) reports that "Homology search results showed that BIG3 had distinct features from its paralogues, BIG1 and BIG2, with a unique region between the two shared domains, Sec7 and DUF1981." Shared domain annotation here does not imply shared activity. The protein's own name, "brefeldin A-inhibited guanine nucleotide exchange protein 3", encodes the inference as a fact and will keep regenerating it.

**Organism differences: none found.** Human Asn692 and mouse Ser688 differ from each other but neither is glutamate, and across 7 vertebrate orthologs the position is never glutamate. There is no species in which the catalytic residue is retained, so a mouse-versus-human discrepancy cannot rescue the hypothesis.

**Isoform-specific findings: none found.** The catalytic loop motif `RLPGEA` is absent from the entire 2177-residue human sequence, so no alternative isoform of ARFGEF3 can contain it.

**Alternative interpretation that survives.** A pseudo-GEF that binds ARF-family GTPases without catalysing exchange, acting as a competitive inhibitor or an adaptor. [PMID: 14739276](https://pubmed.ncbi.nlm.nih.gov/14739276/) shows that catalytically dead ARNO-Sec7 (E156A, E156K) still engages ARF1 and even releases magnesium without promoting GDP release, which makes the model mechanistically plausible in principle. Retention of ARNO Asp183 as ARFGEF3 Asp732 is weak support. Against it: the structural analysis finds no Sec7 fold at all in ARFGEF3, so the binding surface may not exist either, and no ARF-binding assay for ARFGEF3 has been published.

**Possible artifact in the refutation.** The low pLDDT (58) of the ARFGEF3 AlphaFold model over the region. A disordered or badly modelled region cannot be superposed well regardless of its true fold. This is why the sequence-independent sliding probe was run as a separate control, and why the pLDDT values are reported rather than suppressed.

**Database carry-over.** GO:0005085 and GO:0032012 both trace to the same IPR000904 match, so they are one piece of evidence counted twice. The IBA line draws from plant and Drosophila Sec7 GEFs, which are active enzymes, so it inherits the same assumption. A curator reading the record could easily mistake two IEAs plus an IBA for independent corroboration.

---

## Limitations and knowledge gaps

<i class="fa-solid fa-circle-question"></i> **No direct exchange assay on ARFGEF3 exists.** What was checked: PubMed searches for ARFGEF3 or BIG3 combined with nucleotide exchange, ARF, GEF assay and brefeldin A terms recovered no paper reporting a GDP/GTP exchange measurement, ARF-GTP loading assay or brefeldin A sensitivity test for this protein. Why it matters: a published negative assay would license `NOT GO:0005085`; its absence restricts the action to removal. Resolution: a tryptophan-fluorescence or [³⁵S]GTPγS loading assay with recombinant ARFGEF3 Sec7-region protein against ARF1, ARF5 and ARF6.

<i class="fa-solid fa-circle-question"></i> **Non-catalytic ARF binding is untested.** What was checked: the retained ARNO Asp183 equivalent (Asp732 human, Asp728 mouse) was identified by alignment. Why it matters: if ARFGEF3 binds ARF-GDP without catalysis, the correct MF term is an ARF-binding or GEF-inhibitor term, not GO:0005085 and not simply nothing. Resolution: pull-down or ITC with ARF1-GDP and ARF1-GTPγS, plus a competition assay against active BIG1.

<i class="fa-solid fa-circle-question"></i> **The structural claim is bounded by model quality and tool access.** *Largely closed.* The superposition and sliding-probe analyses were run and agree, with a passing positive control (BIG1 at 1.22 Å, hitting its annotated domain start) and a passing method control (1R8Q chain E vs F at 0.38 Å). What remains open: the ARFGEF3 model has mean pLDDT 58 over the region, and the rigid probe is blind to large insertions, which matters because the annotated ARFGEF3 SEC7 is 214 aa against 130 aa in ARNO. Two resources could not be reached programmatically and are reported as such rather than substituted for: **the InterPro REST API returned HTTP 408** on repeated attempts, so the signature match boundaries and E-value were not retrieved directly, and **no Foldseek endpoint was reachable**, so an independent structure-based fold search was not run. Resolution: a Foldseek or DALI search of the ARFGEF3 model region against the PDB, or an experimental structure of the ARFGEF3 middle region.

<i class="fa-solid fa-triangle-exclamation"></i> **The IBA line was not traced to its source trees.** The With/From entries (AT1G13980, FBgn0028538, FBgn0264560, MGI:1334257) were read from QuickGO but the PAINT family tree and the node at which the annotation was propagated were not inspected. If the PAINT curator placed the GEF annotation at an ancestral node that includes ARFGEF3, the fix belongs in the reference phylogeny, not only in this gene record.

<i class="fa-solid fa-triangle-exclamation"></i> **Assays are concentrated in two cell contexts.** Most ARFGEF3 molecular work comes from breast cancer cell lines (the BIG3-PHB2 axis) and mouse islets. [PMID: 34363714](https://pubmed.ncbi.nlm.nih.gov/34363714/) reports that in osteosarcoma cells the BIG3-PHB2 complex is mitochondrial, "unlike in estrogen-dependent breast cancer cells", so localization and partner context vary by cell type. Candidate CC terms beyond cytoplasm should be made cell-type specific or left off.

---

## Discriminating tests

<i class="fa-solid fa-flask"></i> **Direct exchange assay, the decisive experiment.** Express the ARFGEF3 Sec7-annotated region (human residues ~583-796) and, as a control, the BIG1 Sec7 domain (~709-840). Measure GDP release from myristoylated ARF1, ARF5 and ARF6 by tryptophan fluorescence or [³⁵S]GTPγS loading. Expected outcome under the refutation: BIG1 accelerates exchange, ARFGEF3 shows no activity above buffer. This resolves the gap that currently blocks a `NOT` qualifier.

<i class="fa-solid fa-flask"></i> **Gain-of-function rescue.** Make the ARFGEF3 N692E (human) and S688E (mouse) substitutions and repeat the exchange assay. If the only defect were the single residue, restoring it should restore some activity. Given that the entire catalytic loop and apparently the fold are missing, the prediction is no rescue, which would distinguish "one residue lost" from "the domain is no longer a Sec7 domain".

<i class="fa-solid fa-vial"></i> **ARF binding without catalysis.** Pull down ARF1-GDP and ARF1-GTPγS with the ARFGEF3 region, and test whether it competes with BIG1 for ARF1 in a mixed exchange assay. A positive would support a pseudo-GEF or inhibitor model and would change the MF lead from "remove, add nothing" to "remove, add an ARF-binding term".

<i class="fa-solid fa-microscope"></i> **Brefeldin A sensitivity in cells.** BIG1 and BIG2 are brefeldin A targets through the Sec7-ARF1 interface; [PMID: 10954741](https://pubmed.ncbi.nlm.nih.gov/10954741/) maps the BFA site to residues 190-191 and 198-208 in ARNO numbering, separate from Glu156. Test whether ARFGEF3 function (PHB2 sequestration, granule biogenesis) is BFA-sensitive. Insensitivity would show the name is a misnomer in a second, independent way.

<i class="fa-solid fa-magnifying-glass"></i> **Independent structure-based fold search.** Run Foldseek or DALI on the ARFGEF3 annotated SEC7 region against the PDB and against the AlphaFold database. If the top hits are armadillo-repeat proteins rather than Sec7 domains, it confirms the prediction of [PMID: 24997568](https://pubmed.ncbi.nlm.nih.gov/24997568/) with a method independent of the superposition used here. This analysis could not be run because no Foldseek endpoint was reachable from this environment.

<i class="fa-solid fa-dna"></i> **Family-wide sweep for the same failure mode.** Score every human protein carrying IPR000904 for the catalytic column residue using the 11-GEF profile built here. Any other protein with a non-glutamate at that column carries the same questionable IEA, and the set would make a stronger case to InterPro than a single gene does.

---

## Curation leads

All leads require curator verification.

**Action change on the term under evaluation.** Remove GO:0005085 from the ARFGEF3 review as unsupported domain-presence propagation. Do not replace it with `NOT GO:0005085`, because no exchange assay exists in either direction. Record the reason in the review as residue-level and structural evidence against the catalytic machinery, with the two provenance tables attached.

**Secondary action.** Remove or demote GO:0032012 (regulation of ARF protein signal transduction), which derives from the same IPR000904 match and inherits the same failure.

**Candidate references with exact snippets to verify.**

| PMID | Snippet to verify | Use |
|---|---|---|
| 9649435 | "The conservative mutation E156D and the charge reversal mutation E156K reduce the exchange activity of ARNO-Sec7 by several orders of magnitude." | Establishes that the residue absent in ARFGEF3 is essential |
| 24997568 | "Although BIG3 contains Sec7 domain, the lack of the conserved motif and the critical glutamate residue suggested no potential guaninyl-exchange factor (GEF) activity." | Independent bioinformatic agreement; cite alongside the removal |
| 24997568 | "Fold recognition tools predicted BIG3 to adopt an α-helical repeat structure similar to that of the armadillo (ARM) family." | Matches the structural result here |
| 27696409 | "we recently identified BIG3 as a novel ARF GEF protein with a non-functional catalytic motif in the SEC7 domain" | The primary group working on BIG3 states the motif is non-functional |
| 14739276 | "The catalytically inactive mutants ARNO-Sec7(E156A) and ARNO-Sec7(E156K) induce a release of magnesium from Arf1.GDP.Mg(2+) but do not promote GDP release." | Supports the untested pseudo-GEF alternative; do not cite as evidence for ARFGEF3 |
| 28555617 | "BIG3 functions as an A-kinase anchoring protein that binds protein kinase A (PKA) and the α isoform of the catalytic subunit of protein phosphatase 1 (PP1Cα), thereby dephosphorylating and inactivating PHB2." | Supports candidate MF GO:0051018 |
| 26052702 | "BIG3 blocks the estrogen (E2)-dependent nuclear import of PHB2 via the karyopherin alpha (KPNA) family in breast cancer cells." | Supports a candidate negative-regulation-of-nuclear-import BP term |
| 25737957 | "BIG3 is a negative regulator of insulin-granule biogenesis and insulin secretion" | Supports a BP granule term; do not use for MF |

**Candidate new GO terms.** GO:0051018 (protein kinase A binding, MF) from [PMID: 28555617](https://pubmed.ncbi.nlm.nih.gov/28555617/). A negative-regulation-of-protein-import-into-nucleus BP term (GO:0034504 or GO:0090316 branch) from [PMID: 26052702](https://pubmed.ncbi.nlm.nih.gov/26052702/). A more specific secretory-granule biogenesis BP term from [PMID: 25737957](https://pubmed.ncbi.nlm.nih.gov/25737957/). "Protein binding" is deliberately avoided; the PKA and PP1Cα interactions support a more informative term.

**Questions for the curator.** Should the IPR000904 match on Q5TH69 be reported upstream to InterPro rather than corrected gene-by-gene? Does the PAINT reference tree place GO:0005085 at a node ancestral to ARFGEF3, and if so should the correction be made there? Is the protein name "brefeldin A-inhibited guanine nucleotide exchange protein 3" itself worth flagging, given no BFA sensitivity or exchange activity has been demonstrated for it?

**Suggested experiments to propose.** The direct exchange assay and the N692E rescue described under discriminating tests are the two that would settle the record.

---

## Provenance artifacts

All analyses were executed; no figure in this report implies an analysis that was not run.

| Artifact | Contents |
|---|---|
| `provenance/table1_sec7_catalytic_residue_mapping.csv` | ARNO E156, D183, F190, A191, S198, P208 mapped onto BIG1, BIG2, GBF1 and human/mouse ARFGEF3 |
| `provenance/table2_go_decision_table.csv` | The GO decision table reproduced above |
| `provenance/table3_evidence_matrix.csv` | The evidence matrix |
| `provenance/table4_sec7_structural_superposition.csv` | Core and all-pair RMSD, pair fractions, catalytic Cα distances, mean pLDDT |
| `provenance/table5_sequence_independent_sec7_fold_scan.csv` | Sliding-probe scan results across all three full-length models |
| `provenance/plot_1.png` to `plot_4.png` | The four figures embedded above |

**Methods.** Sequences were retrieved from the UniProt REST API, GO annotations from EBI QuickGO, the experimental structure from RCSB (PDB 1R8Q), and AlphaFold models through the AlphaFold DB prediction API (the v4 static file URL returns HTTP 404; the API serves v6). Biopython was not importable in the execution environment, so Needleman-Wunsch global alignment with affine gaps (Gotoh, open -11, extend -1), the BLOSUM62 matrix, the profile scoring (gap-weighted mean BLOSUM62 per column) and Kabsch superposition with SVD and determinant sign correction were implemented directly. Core RMSD uses iterative outlier trimming. The InterPro REST API returned HTTP 408 and no Foldseek endpoint was reachable, so neither was used; nothing was substituted for them.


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
- [OpenScientist table1 sec7 catalytic residue mapping](openscientist_artifacts/provenance_table1_sec7_catalytic_residue_mapping.csv)
- [OpenScientist table2 go decision table](openscientist_artifacts/provenance_table2_go_decision_table.csv)
- [OpenScientist table3 evidence matrix](openscientist_artifacts/provenance_table3_evidence_matrix.csv)
- [OpenScientist table4 alphafold sec7 superposition](openscientist_artifacts/provenance_table4_alphafold_sec7_superposition.csv)
- [OpenScientist table4 sec7 structural superposition](openscientist_artifacts/provenance_table4_sec7_structural_superposition.csv)
- [OpenScientist table5 sequence independent sec7 fold scan](openscientist_artifacts/provenance_table5_sequence_independent_sec7_fold_scan.csv)

## Reference Validation

Checked with `linkml-reference-validator` 0.3.1rc1.

| Outcome | Count |
| --- | --- |
| References checked | 13 |
| Resolved | 12 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 12 |
| On topic | 4 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:28500289` (5 mentions) - Identifier did not resolve to a record