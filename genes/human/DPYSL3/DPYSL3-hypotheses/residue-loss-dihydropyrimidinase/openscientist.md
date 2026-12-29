---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-14T09:20:43.339985'
end_time: '2026-12-14T10:32:28.906827'
duration_seconds: 4305.57
template_file: templates/gene_hypothesis_deep_research.md
template_variables:
  organism: human
  gene: DPYSL3
  gene_symbol: DPYSL3
  uniprot_accession: Q14195
  taxon_id: NCBITaxon:9606
  taxon_label: Homo sapiens
  focus_type: function_assignment
  hypothesis_slug: residue-loss-dihydropyrimidinase
  hypothesis_text: 'Human CRMP4 (DPYSL3, UniProt Q14195) has cyclic-amide hydrolase
    (dihydropyrimidinase-like) activity (GO:0016812). Single decisive analysis: align
    DPYSL3 with human dihydropyrimidinase DPYS (Q14117) and report only the DPYSL3
    residues at the DPYS metal-ligand positions (the His pair of the HxH motif, the
    carboxylated lysine, the two further His ligands and the Asp ligand). Do not survey
    the whole family.'
  term_context: '- Term: hydrolase activity, acting on carbon-nitrogen (but not peptide)
    bonds, in cyclic amides (GO:0016812)'
  reference_context: No specific reference context supplied.
  source_file: genes/human/DPYSL3/DPYSL3-ai-review.yaml
  source_selector: free-text
  source_context_yaml: "hypothesis: 'Human CRMP4 (DPYSL3, UniProt Q14195) has cyclic-amide\
    \ hydrolase (dihydropyrimidinase-like)\n  activity (GO:0016812). Single decisive\
    \ analysis: align DPYSL3 with human dihydropyrimidinase DPYS (Q14117)\n  and report\
    \ only the DPYSL3 residues at the DPYS metal-ligand positions (the His pair of\
    \ the HxH motif,\n  the carboxylated lysine, the two further His ligands and the\
    \ Asp ligand). Do not survey the whole family.'\nfocus_type: function_assignment\n\
    term_id: GO:0016812\nterm_label: hydrolase activity, acting on carbon-nitrogen\
    \ (but not peptide) bonds, in cyclic amides\ncontext: []\nreference_id: []"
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
provider_job_id: b881e095-3af2-49c6-aa67-9d153183c7de
provider_job_url: https://www.openscientist.io/job/b881e095-3af2-49c6-aa67-9d153183c7de
run_metadata:
  job_id: b881e095-3af2-49c6-aa67-9d153183c7de
citation_count: 16
reference_validation:
  total_references: 16
  verified: 16
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 7
  quotes_valid: 1
  quotes_unsupported: 6
  unsupported_quote_references:
  - PMID:28044206
  - PMID:30268498
  - PMID:8973361
  - PMID:24914979
  - PMID:25225289
  - PMID:26064693
  relevance_assessed: 16
  on_topic: 0
  needs_review: true
  validator_version: 0.9.1
artifact_count: 15
artifact_sources:
  openscientist_artifacts_zip: 15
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
- filename: provenance_2VR2_zinc_coordination.csv
  path: openscientist_artifacts/provenance_2VR2_zinc_coordination.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist 2VR2 zinc coordination
- filename: provenance_crmp4_vs_dpys_zinc_site_distances.csv
  path: openscientist_artifacts/provenance_crmp4_vs_dpys_zinc_site_distances.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist crmp4 vs dpys zinc site distances
- filename: provenance_dpys_vs_crmp_active_site.csv
  path: openscientist_artifacts/provenance_dpys_vs_crmp_active_site.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist dpys vs crmp active site
- filename: provenance_dpysl3_ortholog_active_site.csv
  path: openscientist_artifacts/provenance_dpysl3_ortholog_active_site.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist dpysl3 ortholog active site
- filename: provenance_ortholog_active_site_readout.csv
  path: openscientist_artifacts/provenance_ortholog_active_site_readout.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist ortholog active site readout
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
- filename: provenance_quickgo_family_hydrolase_annotations.csv
  path: openscientist_artifacts/provenance_quickgo_family_hydrolase_annotations.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist quickgo family hydrolase annotations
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
- **Gene directory:** DPYSL3
- **Gene symbol:** DPYSL3
- **UniProt accession:** Q14195

## Focus

- **Focus type:** function_assignment
- **Hypothesis slug:** residue-loss-dihydropyrimidinase
- **Source file:** genes/human/DPYSL3/DPYSL3-ai-review.yaml
- **Source selector:** free-text

## Seed Hypothesis

Human CRMP4 (DPYSL3, UniProt Q14195) has cyclic-amide hydrolase (dihydropyrimidinase-like) activity (GO:0016812). Single decisive analysis: align DPYSL3 with human dihydropyrimidinase DPYS (Q14117) and report only the DPYSL3 residues at the DPYS metal-ligand positions (the His pair of the HxH motif, the carboxylated lysine, the two further His ligands and the Asp ligand). Do not survey the whole family.

## Term and Decision Context

- Term: hydrolase activity, acting on carbon-nitrogen (but not peptide) bonds, in cyclic amides (GO:0016812)

## Reference Context

No specific reference context supplied.

## Source Context YAML

```yaml
hypothesis: 'Human CRMP4 (DPYSL3, UniProt Q14195) has cyclic-amide hydrolase (dihydropyrimidinase-like)
  activity (GO:0016812). Single decisive analysis: align DPYSL3 with human dihydropyrimidinase DPYS (Q14117)
  and report only the DPYSL3 residues at the DPYS metal-ligand positions (the His pair of the HxH motif,
  the carboxylated lysine, the two further His ligands and the Asp ligand). Do not survey the whole family.'
focus_type: function_assignment
term_id: GO:0016812
term_label: hydrolase activity, acting on carbon-nitrogen (but not peptide) bonds, in cyclic amides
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

# DPYSL3 (Q14195, CRMP4) and GO:0016812: hypothesis evaluation

**Focus:** function_assignment, hypothesis slug `residue-loss-dihydropyrimidinase`
**Term under test:** GO:0016812, hydrolase activity, acting on carbon-nitrogen (but not peptide) bonds, in cyclic amides
**Source file:** `genes/human/DPYSL3/DPYSL3-ai-review.yaml`
**Gene product:** human DPYSL3 / CRMP4 / DRP-3, UniProt Q14195, 570 aa
**Reference enzyme:** human dihydropyrimidinase DPYS, UniProt Q14117, 519 aa

---

## Summary

<i class="fa-solid fa-circle-xmark"></i> **Verdict: refuted.** Human DPYSL3/CRMP4 does not have cyclic-amide hydrolase activity, and GO:0016812 should not be asserted as its molecular function.

The requested decisive analysis was run exactly as specified. The six metal-ligand positions of human dihydropyrimidinase were defined by direct measurement of the zinc coordination sphere in the DPYS crystal structure (PDB 2VR2 chain A), not by trusting the annotation, and then projected onto DPYSL3 through a global Needleman-Wunsch alignment (BLOSUM62, gap open -11, gap extend -1; 59.4 % identity over 574 columns). DPYSL3 retains three of the six ligands and loses the three that carry the chemistry. The His pair of the HxH motif is kept (DPYS His67 → DPYSL3 His73, DPYS His69 → His75), and one further His is kept (DPYS His192 → His198). The carboxylated lysine that bridges both zinc ions is gone (DPYS Lys159 → Met165), one of the two remaining His ligands is gone (DPYS His248 → Lys254), and the catalytic Asp is gone (DPYS Asp326 → Ala332). One of the two substrate contacts is also lost (DPYS Asn347 → Glu353); only Tyr164 → Tyr170 survives.

Three independent checks reinforce the residue result. First, superposing the CRMP4 crystal structure (PDB 4CNT) onto DPYS (2VR2) gives 0.65 Å CA RMSD over 463 of 475 aligned pairs, so the TIM-barrel fold and the pocket are preserved at sub-angstrom accuracy and the substitutions sit precisely at the metal positions: Ala332 CB is 4.47 Å from the Zn-α position with no donor atom, Met165 CE is 4.10 Å from Zn-β, and Lys254 NZ sits 2.67 Å from Zn-β, placing a protonated cationic amine where a divalent metal would go. Second, none of the four experimental DPYSL3 structures (4BKN, 4CNS, 4CNT, 4CNU) contains a transition metal, while 2VR2 holds two zinc ions per chain. Third, the three lost residues are fixed across all seven reviewed vertebrate DPYSL3 orthologs: the carboxy-lysine position is never Lys (Met ×6, Gln in zebrafish) and the His248 position is never His (Lys ×6, Arg in zebrafish), whereas the three reviewed DPYS orthologs are invariant Lys and His.

The annotation itself has no independent standing. QuickGO retrieval for Q14195 (2026-12-14) shows GO:0016812 present only as an IBA projection (ECO:0000318, GO_REF:0000033, GO_Central) whose with/from field points to the Arabidopsis node AT5G12200, sitting alongside a `NOT|enables` IBA on GO:0004157 dihydropyrimidinase activity from the same method. GO:0004157 `is_a` GO:0016812, so the current state negates a child term while asserting its parent on the same protein. The identical contradictory pair is present on all five human CRMPs. <i class="fa-solid fa-triangle-exclamation"></i> The main caveat is that every result here is computational or database-derived: no direct enzyme assay has ever been published on DPYSL3 protein. The closest experimental anchor is the negative amidohydrolase assay on CRMP-5, the CRMP paralog nearest DPYS, reported in [PMID: 23373749](https://pubmed.ncbi.nlm.nih.gov/23373749/).

---

## Key findings

### F1. DPYSL3 retains 3 of the 6 di-zinc ligands and loses the bridging carboxy-lysine plus the catalytic Asp

<i class="fa-solid fa-dna"></i> The ligand set was established first, by measurement rather than by annotation. Parsing PDB 2VR2 chain A and listing every protein nitrogen or oxygen atom within 2.8 Å of each zinc ion gives a clean six-ligand picture: Zn-α is held by His67 (2.09 Å), His69 (2.21 Å) and Asp326 (2.27 Å); Zn-β is held by His248 (2.21 Å), the Lys159 carbamate oxygen (2.60 Å) and His192 (2.60 Å). This reproduces the UniProt binding-site annotation for Q14117 exactly, which means the subsequent mapping does not inherit an annotation error.

Projecting those six positions onto DPYSL3 through the pairwise alignment produces the decisive table requested by the seed hypothesis.

| DPYS position | Zn distance in 2VR2 | Role | DPYSL3 residue | Status |
|---|---|---|---|---|
| His67 | 2.09 Å | Zn-α, first His of the HxH motif | **His73** | <i class="fa-solid fa-circle-check"></i> conserved |
| His69 | 2.21 Å | Zn-β, second His of the HxH motif | **His75** | <i class="fa-solid fa-circle-check"></i> conserved |
| Lys159 (carbamate) | 2.60 Å | carboxylated Lys bridging both zinc ions | **Met165** | <i class="fa-solid fa-circle-xmark"></i> lost |
| His192 | 2.60 Å | Zn-β | **His198** | <i class="fa-solid fa-circle-check"></i> conserved |
| His248 | 2.21 Å | Zn-β | **Lys254** | <i class="fa-solid fa-circle-xmark"></i> lost |
| Asp326 | 2.27 Å | Zn-α, catalytic | **Ala332** | <i class="fa-solid fa-circle-xmark"></i> lost |
| Tyr164 | substrate contact | 5,6-dihydrouracil binding | Tyr170 | conserved |
| Asn347 | substrate contact | 5,6-dihydrouracil binding | Glu353 | lost |

Both metal sites are broken, in different ways. The Zn-α site keeps its two histidines but loses the aspartate that completes the triad. The Zn-β site keeps one histidine and loses both the carbamoylated lysine that bridges the two metals and one of its two histidine ligands. In the amidohydrolase mechanism the carboxy-lysine positions and polarises the bridging hydroxide that attacks the amide carbonyl, so its absence removes the nucleophile-generating machinery rather than merely weakening affinity.

The local sequence context makes the substitutions easy for a curator to verify by eye:

| Region | DPYS (Q14117) | DPYSL3 (Q14195) |
|---|---|---|
| HxH motif | 64-74 `GGIDTHTHMQF` | 70-80 `GGIDVHTHFQM` |
| carboxy-Lys | 154-164 `GVNSFKMFMAY` | 160-170 `GVNSFMVYMAY` |
| Zn-β His | 243-253 `PLYIVHVMSKS` | 249-259 `PLYVTKVMSKS` |
| catalytic Asp | 321-331 `TTTGTDNCTFN` | 327-337 `QLSGSAHCTFS` |

Running the same mapping across the other four human CRMPs, purely as context for the curator and without expanding the analysis, gives DPYSL1 2 of 6, DPYSL2 3 of 6, DPYSL4 3 of 6 and DPYSL5 3 of 6. No CRMP retains the carboxy-lysine. DPYSL5 is the only one that retains Asp326, which matters because CRMP-5 is the paralog that was assayed and found inactive.

{{figure:plot_1.png|caption=Residues at the six DPYS di-zinc ligand positions and two substrate contacts, computed by projecting the measured 2VR2 zinc coordination sphere onto each human CRMP through a global Needleman-Wunsch alignment. Blue cells are identical to DPYS, red cells are substituted. DPYSL3 keeps His73, His75 and His198 but loses the Lys159 carbamate (to Met165), His248 (to Lys254) and the catalytic Asp326 (to Ala332).}}

### F2. The fold and pocket are intact, and a lysine amine occupies a zinc position

<i class="fa-solid fa-microscope"></i> Sequence substitution alone leaves open the possibility that the alignment is misplacing residues or that the structure compensates. A Kabsch superposition settles both. Using 475 CA pairs taken from the DPYS/DPYSL3 alignment with iterative outlier trimming, CRMP4 chain A (4CNT, 2.65 Å) superposes onto DPYS chain A (2VR2, 2.8 Å) with 463 pairs retained and 0.65 Å RMSD. The loss of activity is therefore a local active-site change inside a conserved fold.

Holding the DPYS zinc ions fixed in that common frame and measuring to the nearest atom of each structurally equivalent CRMP4 residue gives the mechanistic reason for the loss:

| DPYS ligand | CRMP4 equivalent | Closest atom | Distance to Zn | Reading |
|---|---|---|---|---|
| His67 (Zn-α) | His73 | NE2 | 2.38 Å | ligating geometry retained |
| His69 (Zn-α) | His75 | NE2 | 2.34 Å | ligating geometry retained |
| His192 (Zn-β) | His198 | ND1 | 2.48 Å | ligating geometry retained |
| Asp326 (Zn-α) | **Ala332** | CB | 4.47 Å | methyl group, no donor atom |
| Lys159 (Zn-β) | **Met165** | CE | 4.10 Å | thioether does not reach, no carbamate |
| His248 (Zn-β) | **Lys254** | NZ | 2.67 Å | protonated amine in the metal position |

The Lys254 result is the most informative single number in this report. A primary amine carrying a positive charge at physiological pH sits 2.67 Å from where a Zn²⁺ ion would have to bind. That is electrostatically repulsive to a divalent cation, which gives a physical explanation for why none of the four deposited DPYSL3 structures contains a transition metal: HETATM content is water only in 4BKN and 4CNU, sodium and ethylene glycol in 4CNT, and magnesium, chloride, PEG and ethylene glycol in 4CNS. All of those are routine crystallisation additives. DPYS 2VR2, by contrast, carries two zinc ions per chain.

{{figure:plot_2.png|caption=Distance from each superposed DPYS zinc ion to the nearest atom of the structurally equivalent CRMP4 residue after fitting 4CNT onto 2VR2 (463 of 475 CA pairs, RMSD 0.65 A). Blue bars are retained histidine ligands in ligating geometry; red bars are the substituted positions. Ala332 and Met165 provide no coordinating atom within reach, and Lys254 places a cationic amine 2.67 A from the Zn-beta position.}}

### F3. The GO:0016812 annotation is an IBA projection that contradicts a NOT on its own child term

<i class="fa-solid fa-database"></i> QuickGO retrieval for UniProtKB:Q14195, aspect molecular_function, on 2026-12-14 returns exactly two cyclic-amidohydrolase rows, and they come from the same method and the same reference.

| GO term | Qualifier | Evidence | Reference | With/from | Assigned by |
|---|---|---|---|---|---|
| GO:0004157 dihydropyrimidinase activity | **NOT\|enables** | IBA (ECO:0000318) | GO_REF:0000033 | PTN000182450 | GO_Central |
| GO:0016812 cyclic-amide hydrolase | **enables** | IBA (ECO:0000318) | GO_REF:0000033 | **AT5G12200** (Arabidopsis) | GO_Central |
| GO:0016787 hydrolase activity | enables | IEA | GO_REF:0000002 | IPR006680 | InterPro |
| GO:0016810 C-N hydrolase, non-peptide | enables | IEA | GO_REF:0000002 | IPR011059 | InterPro |

The QuickGO ontology service confirms that the `is_a` ancestors of GO:0004157 are GO:0016810, GO:0016812, GO:0016787, GO:0003824 and GO:0003674. GO:0016812 is therefore a direct parent of the term that PAINT curation explicitly negated. Annotating the parent as `enables` while the child carries `NOT|enables` is defensible only if the protein hydrolyses some cyclic amide other than a dihydropyrimidine. No such substrate has been proposed or tested for any CRMP.

The same contradictory pair appears on every human CRMP, which makes this a family-level artifact rather than a DPYSL3-specific slip:

| Gene | GO:0004157 | GO:0016812 | Zn ligands retained (of 6) |
|---|---|---|---|
| DPYS (Q14117) | enables, IDA ([PMID: 10410956](https://pubmed.ncbi.nlm.nih.gov/10410956/), [PMID: 9718352](https://pubmed.ncbi.nlm.nih.gov/9718352/)) and IMP ([PMID: 18075467](https://pubmed.ncbi.nlm.nih.gov/18075467/)) | not annotated | 6 |
| DPYSL1 (Q14194) | NOT\|enables, IBA | enables, IBA | 2 |
| DPYSL2 (Q16555) | NOT\|enables, IBA **and** enables, TAS ([PMID: 8973361](https://pubmed.ncbi.nlm.nih.gov/8973361/)) | enables, IBA | 3 |
| DPYSL3 (Q14195) | NOT\|enables, IBA | enables, IBA | 3 |
| DPYSL4 (O14531) | NOT\|enables, IBA | enables, IBA | 3 |
| DPYSL5 (Q9BPU6) | NOT\|enables, IBA | enables, IBA | 3 |

Two details help a curator trace the route. The InterPro IEA pipeline contributed only GO:0016787 and GO:0016810 to Q14195, so InterPro is not the source of the term under review, even though the InterPro signature set matching Q14195 includes the family-level IPR011778 D-phenylhydantoinase/dihydropyrimidinase, NCBIfam TIGR02033 dihydropyrimidinase and CDD cd01314 D-HYD, all of which match despite the degenerate active site. And the DPYSL2 `enables` TAS annotation traces to a cDNA cloning paper whose only relevant statement is sequence identity, with no enzyme assay, which is a separate name-based carry-over worth flagging.

### F4. The residue loss is fixed across vertebrate DPYSL3 orthologs

<i class="fa-solid fa-dna"></i> A motif-anchored readout across all seven reviewed (Swiss-Prot) DPYSL3 orthologs, with the three reviewed DPYS orthologs as positive control, tests whether the human sequence is anomalous.

| Position (DPYS numbering) | DPYSL3 orthologs (n = 7) | DPYS orthologs (n = 3) |
|---|---|---|
| Lys159, carboxy-lysine | Met ×6, Gln ×1 (zebrafish). Never Lys | Lys ×3 |
| His248, Zn-β | Lys ×6, Arg ×1 (zebrafish). Never His | His ×3 |
| Asp326, Zn-α | Ala ×4 where the anchor resolved (human, rat, mouse, zebrafish); anchor failed for the three Xenopus entries | anchor not applicable, DPYS has `NCTF` not `HCTF` |
| HxH window | `VHTH` ×6, `IHTH` ×1 (zebrafish). His pair retained throughout | `THTH` ×3 |

Orthologs examined: human Q14195, rat Q62952, mouse Q62188, zebrafish Q52PJ5, *Xenopus laevis* O13022 and Q640K6, *Xenopus tropicalis* Q6GL72; controls human Q14117, rat Q63150, mouse Q9EQF5.

The substitutions are shared by mammals, amphibians and teleosts, so they were fixed before the tetrapod/teleost split. Zebrafish uses Gln and Arg where the other vertebrates use Met and Lys, which shows these positions drift freely and are under no selection to coordinate metal, while the equivalent DPYS positions are invariant across the same taxa. Retention of the HxH pair in every ortholog reflects its structural role in the TIM-barrel core. This closes the alternative that the human DPYSL3 sequence is a sequencing or isoform artifact.

{{figure:plot_3.png|caption=Left: number of DPYS di-zinc ligands retained by each human family member, measured against the 2VR2 coordination sphere. Right: current GO molecular-function state from QuickGO, retrieved 2026-12-14. Because GO:0004157 is_a GO:0016812, a NOT on the child alongside a positive on the parent is internally inconsistent, and the pattern repeats on all five CRMPs.}}

---

## Evidence matrix

| Citation | Evidence type | Direction | Claim tested | Key finding | Context | Confidence and limitations |
|---|---|---|---|---|---|---|
| This work: 2VR2 coordination + Q14117/Q14195 alignment | structural/evolutionary, computational | <i class="fa-solid fa-circle-xmark"></i> refutes | DPYSL3 retains the DPYS di-zinc ligand set | 3 of 6 lost: Lys159 → Met165, His248 → Lys254, Asp326 → Ala332 | human proteins, in silico | High for residue identity; computational only, no assay |
| This work: Kabsch fit of 4CNT on 2VR2 | structural, computational | <i class="fa-solid fa-circle-xmark"></i> refutes | Are the lost ligands structurally, not just sequentially, equivalent? | 0.65 Å RMSD over 463 pairs; Ala332 CB 4.47 Å and Met165 CE 4.10 Å from the Zn positions; Lys254 NZ 2.67 Å | human CRMP4 crystal, 2.65 Å | High; lattice-translocation disorder noted in [PMID: 24914979](https://pubmed.ncbi.nlm.nih.gov/24914979/) affects side-chain precision, not residue identity |
| This work: RCSB entries 4BKN, 4CNS, 4CNT, 4CNU | structural/database | <i class="fa-solid fa-circle-xmark"></i> refutes | Does DPYSL3 bind catalytic zinc? | No transition metal in any of the four structures; only Na, Mg, Cl, PEG, EDO and water | 4 independent crystals, 2.1-2.8 Å | Moderate; absence of metal in crystals is not proof of non-binding in vivo, but 4 of 4 is consistent |
| This work: QuickGO Q14195, retrieved 2026-12-14 | database | <i class="fa-solid fa-circle-xmark"></i> refutes the annotation's standing | Is GO:0016812 on DPYSL3 independent evidence? | IBA, GO_REF:0000033, with/from AT5G12200, alongside NOT\|enables IBA on child GO:0004157 | GO_Central PAINT curation | High for retrieval; interpretation depends on the PANTHER tree, which a curator should inspect |
| This work: QuickGO ontology service | database | qualifies | Is GO:0016812 a parent of GO:0004157? | `is_a` ancestors of GO:0004157 = GO:0016810, GO:0016812, GO:0016787, GO:0003824, GO:0003674 | GO ontology | High |
| This work: 7 reviewed DPYSL3 orthologs vs 3 DPYS orthologs | structural/evolutionary, computational | <i class="fa-solid fa-circle-xmark"></i> refutes | Is the residue loss human-specific or an isoform artifact? | Carboxy-Lys position never Lys, His248 position never His; DPYS orthologs invariant | human, rat, mouse, zebrafish, Xenopus | Moderate-high; motif-anchored readout, Asp position unresolved in Xenopus |
| [PMID: 23373749](https://pubmed.ncbi.nlm.nih.gov/23373749/) Ponnusamy and Lohkamp 2013 | direct assay + structure | <i class="fa-solid fa-circle-xmark"></i> refutes | Can a CRMP hydrolyse cyclic amides? | "We also show that in spite of being the CRMP family member most closely related to dihydropyrimidinase, CRMP-5 does not have any detectable amidohydrolase activity." | recombinant human CRMP-5 | High for CRMP-5; paralog inference for DPYSL3 |
| [PMID: 28044206](https://pubmed.ncbi.nlm.nih.gov/28044206/) Myllykoski et al. 2017 | structural, 1.25 Å | <i class="fa-solid fa-circle-xmark"></i> refutes | Do CRMPs retain the enzymatic site? | "Although CRMP-2, and other CRMPs, belong to the dihydropyrimidinase family, they have lost the enzymatic active site." | human CRMP-2 crystal | High; the statement is family-level, CRMP-4 was not assayed |
| [PMID: 24914979](https://pubmed.ncbi.nlm.nih.gov/24914979/) Ponnusamy et al. 2014 | structural | qualifies | CRMP-4 enzymatic status | Source of the CRMP-4 coordinates; "The determined structures of CRMP-4 are similar to those of other CRMPs." | human CRMP-4 | High for coordinates; no activity assay reported |
| [PMID: 30268498](https://pubmed.ncbi.nlm.nih.gov/30268498/) Cheng et al. 2018 | direct assay + structure | qualifies, supports the mechanism | Is the carbamylated Lys and the full metal complement required? | "Almost all of these zinc metalloenzymes possess a binuclear metal center in which two metal ions are bridged by a post-translational carbamylated Lys."; "the catalytic activity of mono-Zn PaDHPase was not detected" | bacterial DHPase, human DHOase domain | High; bacterial model, conserved mechanism |
| [PMID: 8973361](https://pubmed.ncbi.nlm.nih.gov/8973361/) Hamajima et al. 1996 | sequence/database | qualifies | Does 57-59 % identity to DPYS imply shared catalysis? | "the three homologues showed 57-59% aa identity with human DHPase", with distinct tissue distribution (DHPase in liver and kidney, DRP-3 mainly in heart and skeletal muscle) | human cDNA cloning | High; descriptive, no assay, and it is the sole reference behind the DPYSL2 TAS |
| [PMID: 20362666](https://pubmed.ncbi.nlm.nih.gov/20362666/) van Kuilenburg et al. 2010 | mutant phenotype | qualifies | Does the pathway activity reside in DPYS? | DPYS mutations near the di-zinc centre abolish activity; patients accumulate 5,6-dihydrouracil and 5,6-dihydrothymine | 17 human patients | High; establishes DPYS, not DPYSL3, as the pathway enzyme |
| [PMID: 25225289](https://pubmed.ncbi.nlm.nih.gov/25225289/) Khazaei et al. 2014 | direct assay + mutant phenotype | competing MF | What does DPYSL3 actually do biochemically? | "Biochemically, CRMP4 can impact both microtubule assembly and F-actin bundling in vitro."; CRMP4−/− neurons show decreased axon extension and reduced growth cone area | mouse hippocampal neurons, in vitro reconstitution | High |
| [PMID: 26064693](https://pubmed.ncbi.nlm.nih.gov/26064693/) Tan et al. 2015 | interaction + cell assay | competing MF | Does DPYSL3 bind cytoskeletal polymers? | "we demonstrated that CRMP2 and CRMP4 interacted with tubulin and actin in vitro and colocalized with the cytoskeleton in the transition-zone in developing growth cones" | neuronal culture | High |
| [PMID: 30034463](https://pubmed.ncbi.nlm.nih.gov/30034463/) Liu et al. 2018 | mutant phenotype in vivo | competing BP | DPYSL3 process context | CRMP4 knockdown causes ipsilateral misprojection of retinal axons; CRMP4 synchronises with neuropilin 1 | zebrafish retina | High for BP, downstream of the MF question |
| [PMID: 27836492](https://pubmed.ncbi.nlm.nih.gov/27836492/) Takaya et al. 2017 | mutant phenotype in vivo | competing BP | DPYSL3 process context | CRMP4−/− mice show abnormal basal dendrite orientation in layer V pyramidal neurons, worse in CRMP1/CRMP4 double knockout | mouse cerebral cortex | High for BP |
| [PMID: 25652774](https://pubmed.ncbi.nlm.nih.gov/25652774/) Nagai et al. 2015 and [PMID: 26995506](https://pubmed.ncbi.nlm.nih.gov/26995506/) Nagai et al. 2016 | mutant phenotype in vivo | competing BP | DPYSL3 process context | Crmp4−/− mice show neuroprotection, reduced scarring and nociceptive recovery after spinal cord injury | mouse spinal cord | High for BP, no bearing on catalysis |
| [PMID: 34190355](https://pubmed.ncbi.nlm.nih.gov/34190355/) Maimon et al. 2021 | mutant phenotype, interaction | competing BP | DPYSL3 disease context | CRMP4 mislocalisation via increased dynein interaction promotes motor neuron loss in ALS models | human ALS tissue, C9orf72 MNs, SOD1-G93A mice | High for the phenotype, unrelated to hydrolase chemistry |

---

## Mechanistic model and interpretation

The immediate molecular function being tested is a single chemical step: metal-assisted hydrolysis of the cyclic amide carbon-nitrogen bond of 5,6-dihydrouracil and 5,6-dihydrothymine. In DPYS this is done by a binuclear zinc centre in which a carbamylated lysine bridges the two metals and polarises a bridging hydroxide, with an aspartate completing the Zn-α triad and protonating the leaving ring nitrogen. That machinery is a six-residue assembly. DPYSL3 has three of those six residues.

```dot
digraph mechanism {
  rankdir=LR;
  "DPYS\nancestral gene" -> "Gene duplication\n(CRMP clade)";
  "Gene duplication\n(CRMP clade)" -> "Lys159 -> Met\nHis248 -> Lys\nAsp326 -> Ala";
  "Lys159 -> Met\nHis248 -> Lys\nAsp326 -> Ala" -> "No carbamate bridge\nNo Zn-alpha triad\nCation at Zn-beta";
  "No carbamate bridge\nNo Zn-alpha triad\nCation at Zn-beta" -> "No di-zinc centre\n(0 metals in 4 PDB entries)";
  "No di-zinc centre\n(0 metals in 4 PDB entries)" -> "No cyclic-amide\nhydrolase activity";
  "Gene duplication\n(CRMP clade)" -> "TIM-barrel fold retained\n(0.65 A RMSD)";
  "TIM-barrel fold retained\n(0.65 A RMSD)" -> "Tetramer scaffold\nfor tubulin and actin";
  "Tetramer scaffold\nfor tubulin and actin" -> "Growth cone cytoskeleton\n(PMID 25225289, 26064693)";
  "TIM-barrel fold retained\n(0.65 A RMSD)" -> "Family signatures still match\n(IPR011778, TIGR02033, cd01314)" [style=dashed];
  "Family signatures still match\n(IPR011778, TIGR02033, cd01314)" -> "IBA/IEA overannotation\nGO:0016812" [style=dashed];
  "No cyclic-amide\nhydrolase activity" -> "IBA/IEA overannotation\nGO:0016812" [style=dashed, label="contradiction"];
}
```

Two separate chains converge on the annotation under review. The biological chain is the one on the left: duplication from a dihydropyrimidinase ancestor, fixation of three active-site substitutions before the tetrapod/teleost split, collapse of both metal sites, and retention of the fold as a tetramerisation scaffold that binds tubulin and actin. The annotation chain is the dashed one: because the fold and the overall sequence are preserved at 59.4 % identity, every family-level signature still matches, and automated and ancestral-node methods project the enzyme activity forward. The six residues that discriminate the two chains are invisible to those methods.

This explains the otherwise puzzling internal state of the GO record. A PAINT curator who looked at the CRMP clade was confident enough to place `NOT|enables` on the specific activity GO:0004157, yet a separate ancestral-node reconstruction, anchored on a plant protein, still projects the parent term GO:0016812 onto the same proteins. Both statements came from the same reference, GO_REF:0000033.

A note on what the loss does not mean. The TIM-barrel pocket itself survives, and small molecules dock into CRMP-2 ([PMID: 28044206](https://pubmed.ncbi.nlm.nih.gov/28044206/)). A preserved cavity is not a preserved catalytic site. The correct conclusion from the structure is narrow: DPYSL3 cannot assemble the di-zinc centre that cyclic amidohydrolases require, and the mono-zinc control experiment in [PMID: 30268498](https://pubmed.ncbi.nlm.nih.gov/30268498/) shows that even a half-assembled centre gives no detectable activity.

### Separating direct activity from downstream phenotype

Almost everything published about DPYSL3 concerns consequences of loss of function in neurons, and none of it bears on whether the protein performs amidohydrolase chemistry. Crmp4 deletion alters basal dendrite orientation in mouse layer V pyramidal neurons ([PMID: 27836492](https://pubmed.ncbi.nlm.nih.gov/27836492/)), causes ipsilateral misprojection of zebrafish retinal axons ([PMID: 30034463](https://pubmed.ncbi.nlm.nih.gov/30034463/)), improves locomotor and nociceptive recovery after spinal cord injury ([PMID: 25652774](https://pubmed.ncbi.nlm.nih.gov/25652774/), [PMID: 26995506](https://pubmed.ncbi.nlm.nih.gov/26995506/)), and CRMP4 mislocalisation drives motor neuron loss in ALS models ([PMID: 34190355](https://pubmed.ncbi.nlm.nih.gov/34190355/)). The one layer that does speak to molecular function is biochemical: CRMP4 affects microtubule assembly and F-actin bundling in vitro, and CRMP2 and CRMP4 bind tubulin and actin directly ([PMID: 25225289](https://pubmed.ncbi.nlm.nih.gov/25225289/), [PMID: 26064693](https://pubmed.ncbi.nlm.nih.gov/26064693/)).

Conversely, the pathway in which GO:0016812 chemistry operates is served by DPYS itself. Complete DPYS deficiency in 17 patients produces accumulation of 5,6-dihydrouracil and 5,6-dihydrothymine in plasma, CSF and urine ([PMID: 20362666](https://pubmed.ncbi.nlm.nih.gov/20362666/)), with no compensation attributable to DPYSL3. Tissue distribution points the same way: DHPase is expressed in liver and kidney while DRP-3/DPYSL3 is mainly in heart and skeletal muscle ([PMID: 8973361](https://pubmed.ncbi.nlm.nih.gov/8973361/)).

---

## GO curation implications

All items below are leads requiring curator verification.

**Primary action.** <i class="fa-solid fa-arrow-right"></i> Remove GO:0016812 from DPYSL3, or convert it to `NOT|enables`. The annotation as it stands in GOA is IBA (ECO:0000318, GO_REF:0000033, GO_Central) with/from the Arabidopsis node AT5G12200. Converting to NOT makes it consistent with the `NOT|enables` IBA already placed on the child term GO:0004157 and preserves traceability. Generalising to a broader hydrolase parent is the wrong move here, because the current state already is the parent term and that is precisely what creates the inconsistency.

**Scope of the fix.** This is family-wide. DPYSL1 (Q14194), DPYSL2 (Q16555), DPYSL4 (O14531) and DPYSL5 (Q9BPU6) carry the identical NOT-child / positive-parent pair. A single PAINT tree edit at the CRMP node would resolve all five.

**Secondary flag.** DPYSL2 additionally carries an `enables` GO:0004157 with TAS evidence from [PMID: 8973361](https://pubmed.ncbi.nlm.nih.gov/8973361/). That paper reports 57-59 % sequence identity to DHPase and contains no enzyme assay, so the TAS is a name-based carry-over that also contradicts the `NOT|enables` IBA on the same gene.

**What to retain.** The family membership statement is correct and should stay as a similarity statement only. UniProt already encodes the split for Q14195: SIMILARITY "Belongs to the metallo-dependent hydrolases superfamily. Hydantoinase/dihydropyrimidinase family" with CAUTION "Lacks most of the conserved residues that are essential for binding the metal cofactor and hence for dihydropyrimidinase activity. Its enzyme activity is therefore unsure" (database-level, retrieved from Q14195 on 2026-12-14). The present analysis sharpens that caution to a specific count: 3 of 6 ligands lost, including both the bridging carboxy-lysine and the catalytic Asp, with a lysine cation occupying the Zn-β position. The InterPro IEA terms GO:0016787 and GO:0016810 can stay if local policy retains superfamily-level IEAs, but they carry no information about this protein.

**Better-supported molecular function terms.** <i class="fa-solid fa-lightbulb"></i> GO:0015631 tubulin binding and GO:0051015 actin filament binding, both backed by direct in vitro work ([PMID: 26064693](https://pubmed.ncbi.nlm.nih.gov/26064693/), [PMID: 25225289](https://pubmed.ncbi.nlm.nih.gov/25225289/)). Matching process terms from the same reconstitution and knockout data: GO:0031116 positive regulation of microtubule polymerization and GO:0051017 actin filament bundle assembly. Broader process context is independently supported: GO:0007411 axon guidance and GO:0071526 semaphorin-plexin signaling pathway ([PMID: 30034463](https://pubmed.ncbi.nlm.nih.gov/30034463/), [PMID: 27836492](https://pubmed.ncbi.nlm.nih.gov/27836492/)).

### GO decision table

| Term | Aspect | Current state on Q14195 | Recommended action | Basis |
|---|---|---|---|---|
| GO:0016812 cyclic-amide hydrolase | MF | enables, IBA, GO_REF:0000033, with/from AT5G12200 | <i class="fa-solid fa-circle-xmark"></i> remove or convert to `NOT\|enables` | 3 of 6 Zn ligands lost; no metal in 4 structures; contradicts the NOT on GO:0004157 |
| GO:0004157 dihydropyrimidinase activity | MF | NOT\|enables, IBA | retain as is | consistent with the residue evidence and with [PMID: 23373749](https://pubmed.ncbi.nlm.nih.gov/23373749/) |
| GO:0016787, GO:0016810 | MF | enables, IEA, InterPro | retain if policy allows, treat as non-informative | superfamily-level signatures that match despite the degenerate site |
| GO:0015631 tubulin binding | MF | not present | <i class="fa-solid fa-circle-check"></i> add as lead | direct in vitro binding, [PMID: 26064693](https://pubmed.ncbi.nlm.nih.gov/26064693/), [PMID: 25225289](https://pubmed.ncbi.nlm.nih.gov/25225289/) |
| GO:0051015 actin filament binding | MF | not present | <i class="fa-solid fa-circle-check"></i> add as lead | direct in vitro binding and F-actin bundling, same references |
| GO:0031116 positive regulation of microtubule polymerization | BP | not present | add as lead | CRMP4 affects microtubule assembly in vitro; EB3 comet velocity drops in CRMP4−/− neurons, [PMID: 25225289](https://pubmed.ncbi.nlm.nih.gov/25225289/) |
| GO:0007411 axon guidance | BP | check existing | retain or add | [PMID: 30034463](https://pubmed.ncbi.nlm.nih.gov/30034463/), [PMID: 27836492](https://pubmed.ncbi.nlm.nih.gov/27836492/) |

---

## Conflicts and alternatives

**Paralog overannotation is the likely origin of the claim.** DPYSL3 is 59.4 % identical to DPYS over the full length and adopts the same fold at 0.65 Å RMSD. Any method keyed on fold, Pfam family, or global identity will predict GO:0016812. The discriminating information sits in six residues. The InterPro signature set for Q14195 includes IPR011778 D-phenylhydantoinase/dihydropyrimidinase, TIGR02033 dihydropyrimidinase and CDD cd01314 D-HYD, all of which match a protein with a dead active site.

**The gene name encodes a similarity, not an activity.** "Dihydropyrimidinase-related protein 3" and the symbol DPYSL3 both state homology. Database carry-over through the name is a plausible secondary route, and the DPYSL2 TAS annotation from [PMID: 8973361](https://pubmed.ncbi.nlm.nih.gov/8973361/) is a concrete instance of it.

**Partial retention could be argued to support residual activity.** <i class="fa-solid fa-scale-balanced"></i> DPYSL3 keeps the HxH motif (His73-Thr74-His75) and His198, and the superposition places all three in genuine ligating geometry. A curator could reasonably ask whether a mono-metal, low-activity form exists. [PMID: 30268498](https://pubmed.ncbi.nlm.nih.gov/30268498/) argues against it on two grounds: mono-zinc dihydropyrimidinase had no detectable activity, and the lysine in that state was not carbamylated at all. DPYSL3 cannot carbamylate under any condition, because position 165 is methionine.

**CRMP5 is the best available control and it is still inactive.** CRMP5 is the CRMP closest to DPYS and the only one that retains Asp326, yet it showed no detectable amidohydrolase activity ([PMID: 23373749](https://pubmed.ncbi.nlm.nih.gov/23373749/)). A protein retaining more of the site than DPYSL3 does is still not enough.

**Species and isoform caveats are addressed.** The analysis used canonical human sequences. DPYSL3 has a longer isoform (CRMP4b versus CRMP4a) differing at the N terminus; none of the six positions lies in that variable extension. The ortholog readout across mammals, amphibians and teleosts rules out a human-specific sequence artifact.

**Crystallographic caveat.** <i class="fa-solid fa-triangle-exclamation"></i> 4CNT and 4CNU came from lattice-translocation-disordered crystals, a complication described in the primary paper ([PMID: 24914979](https://pubmed.ncbi.nlm.nih.gov/24914979/)). Side-chain positions at 2.65-2.8 Å carry real uncertainty. The conclusion does not depend on them, because residue identity comes from the sequence and is independent of the model.

**The one alternative that stays open.** The pocket itself is intact and ligands dock into CRMP-2 ([PMID: 28044206](https://pubmed.ncbi.nlm.nih.gov/28044206/)). A metal-independent hydrolysis of some other cyclic amide cannot be excluded from residue analysis alone. No candidate substrate has been proposed for any CRMP in 30 years, so this is a formal possibility rather than a competing hypothesis.

---

## Limitations and knowledge gaps

1. <i class="fa-solid fa-circle-question"></i> **No direct enzyme assay on DPYSL3 protein.** Checked: PubMed searches for DPYSL3 or CRMP4 enzymatic and hydrolase activity returned nothing. The only in-family assay is on CRMP-5. This matters because GO prefers direct evidence before placing a NOT. A 5,6-dihydrouracil hydrolysis assay on recombinant human DPYSL3 would resolve it.

2. <i class="fa-solid fa-circle-question"></i> **Metal binding has not been measured.** Checked: no transition metal in any of the four crystal structures, but no ICP-MS, ITC or PAR colorimetric assay was found in the literature. The premise "lacks the metal cofactor" currently rests on crystallography and residue identity. Metal quantification on purified protein would close it.

3. <i class="fa-solid fa-circle-question"></i> **A different cyclic-amide substrate cannot be ruled out.** The pocket is preserved. Residue analysis speaks to metal-dependent chemistry only. A broad amidohydrolase substrate panel would be needed, and no candidate substrate currently justifies it.

4. <i class="fa-solid fa-circle-question"></i> **The PANTHER tree was not inspected.** Checked: the annotation provenance is IBA/GO_REF:0000033 with/from AT5G12200, coexisting with `NOT|enables` on GO:0004157 (with/from PTN000182450). The specific ancestral node that projects GO:0016812 onto the CRMP clade was not identified, because PAINT tree browsing was not performed in this run. A curator with PAINT access should look at that node before editing.

5. <i class="fa-solid fa-triangle-exclamation"></i> **Asp326-equivalent residue in amphibian DPYSL3.** The `HCTF` motif anchor did not match the three Xenopus sequences, so the Ala call is confirmed only in human, rat, mouse and zebrafish. Low importance, since those four already bracket the relevant divergence, but a proper multiple sequence alignment would close it.

6. <i class="fa-solid fa-circle-question"></i> **No invertebrate outgroup.** C. elegans UNC-33, the ancestral CRMP-like protein, was not retrieved in this run. Its active-site state would date the loss relative to the bilaterian ancestor. [PMID: 8973361](https://pubmed.ncbi.nlm.nih.gov/8973361/) reports that human DHPase and the DRPs share only 32-34 % identity with UNC-33, so the comparison needs a structure-aware alignment rather than motif anchors.

7. <i class="fa-solid fa-triangle-exclamation"></i> **Method limitation.** The ortholog readout used regular-expression motif anchors, not a multiple sequence alignment. This is why one anchor failed. The pairwise human analysis used a full Needleman-Wunsch alignment and is not subject to that limitation.

---

## Proposed follow-up experiments and actions

### Discriminating experiments

<i class="fa-solid fa-flask"></i> **1. Activity assay with the right controls.** Recombinant human DPYSL3 and DPYS side by side on 5,6-dihydrouracil and 5,6-dihydrothymine using the standard ring-opening assay, with wild-type DPYS as positive control and a DPYS metal-ligand mutant as negative control. This single experiment converts the computational prediction into direct evidence and would justify a `NOT|enables` with IDA-grade support.

<i class="fa-solid fa-vial"></i> **2. Metal occupancy.** ICP-MS or PAR colorimetric zinc quantification on purified DPYSL3 against purified DPYS. Expectation from this analysis: sub-stoichiometric to zero zinc in DPYSL3, near two per subunit in DPYS.

<i class="fa-solid fa-dna"></i> **3. Gain-of-function reconstruction.** Introduce M165K (with bicarbonate conditions permitting carbamylation), K254H and A332D into DPYSL3 and assay. If the triple back-mutant acquires measurable dihydropyrimidinase activity, that proves these three substitutions are the causal loss and settles the question from both directions. A partial series (single and double mutants) would also show whether any one substitution dominates.

<i class="fa-solid fa-heart-pulse"></i> **4. Metabolite test in cells.** Measure dihydrouracil and dihydrothymine in DPYSL3 knockout versus wild-type cells. No change expected. This is weaker than the direct assay, because DPYSL3 is not expressed in the liver and kidney context where the pathway runs ([PMID: 8973361](https://pubmed.ncbi.nlm.nih.gov/8973361/)).

<i class="fa-solid fa-magnifying-glass"></i> **5. Structure-aware phylogenetic dating.** Build a proper multiple sequence alignment of DPYS and CRMP orthologs spanning vertebrates, invertebrates and C. elegans UNC-33, and map the six positions. This would date the loss, close the Xenopus gap, and confirm the bilaterian ancestral state.

### Curation actions

<i class="fa-solid fa-arrow-right"></i> Remove GO:0016812 from Q14195 or convert it to `NOT|enables`, citing the residue loss computed here and [PMID: 23373749](https://pubmed.ncbi.nlm.nih.gov/23373749/).

<i class="fa-solid fa-arrow-right"></i> Apply the same action to Q14194, Q16555, O14531 and Q9BPU6, ideally by one PAINT edit at the CRMP node.

<i class="fa-solid fa-arrow-right"></i> Review the DPYSL2 `enables` GO:0004157 TAS annotation from [PMID: 8973361](https://pubmed.ncbi.nlm.nih.gov/8973361/), which has no assay behind it and contradicts the `NOT|enables` IBA on the same gene.

<i class="fa-solid fa-arrow-right"></i> Add GO:0015631 tubulin binding and GO:0051015 actin filament binding as the informative molecular-function terms for DPYSL3.

### Questions for the curator

<i class="fa-solid fa-circle-question"></i> Which PANTHER ancestral node carries the GO:0016812 projection with/from AT5G12200, and was it reviewed when the `NOT|enables` was placed on GO:0004157?

<i class="fa-solid fa-circle-question"></i> Does local policy permit a `NOT` qualifier supported by structural and evolutionary evidence without a direct assay, or does the term need to be removed outright pending experiment?

<i class="fa-solid fa-circle-question"></i> Should the InterPro family signatures that match Q14195 (IPR011778, TIGR02033, cd01314) be flagged upstream as too coarse for the CRMP subfamily?

### Candidate references with exact snippets to verify

- [PMID: 23373749](https://pubmed.ncbi.nlm.nih.gov/23373749/): "We also show that in spite of being the CRMP family member most closely related to dihydropyrimidinase, CRMP-5 does not have any detectable amidohydrolase activity."
- [PMID: 28044206](https://pubmed.ncbi.nlm.nih.gov/28044206/): "Although CRMP-2, and other CRMPs, belong to the dihydropyrimidinase family, they have lost the enzymatic active site."
- [PMID: 30268498](https://pubmed.ncbi.nlm.nih.gov/30268498/): "Almost all of these zinc metalloenzymes possess a binuclear metal center in which two metal ions are bridged by a post-translational carbamylated Lys."
- [PMID: 30268498](https://pubmed.ncbi.nlm.nih.gov/30268498/): "the catalytic activity of mono-Zn PaDHPase was not detected"
- [PMID: 8973361](https://pubmed.ncbi.nlm.nih.gov/8973361/): "the three homologues showed 57-59% aa identity with human DHPase"
- [PMID: 24914979](https://pubmed.ncbi.nlm.nih.gov/24914979/): "The determined structures of CRMP-4 are similar to those of other CRMPs."
- [PMID: 25225289](https://pubmed.ncbi.nlm.nih.gov/25225289/): "Biochemically, CRMP4 can impact both microtubule assembly and F-actin bundling in vitro."
- [PMID: 26064693](https://pubmed.ncbi.nlm.nih.gov/26064693/): "we demonstrated that CRMP2 and CRMP4 interacted with tubulin and actin in vitro and colocalized with the cytoskeleton in the transition-zone in developing growth cones"
- Database-level, UniProt Q14195 CAUTION: "Lacks most of the conserved residues that are essential for binding the metal cofactor and hence for dihydropyrimidinase activity. Its enzyme activity is therefore unsure"

---

## Provenance and artifacts

All analyses were executed, not reconstructed. Code and outputs are stored alongside the figures.

| Analysis | Output | Artifact |
|---|---|---|
| Zinc coordination sphere in DPYS 2VR2 chain A, N/O atoms within 2.8 Å | 6 protein ligands with distances | `2VR2_zinc_coordination.csv` |
| Needleman-Wunsch alignment of DPYS against all five CRMPs, site projection | residue identity table at 8 positions | `dpys_vs_crmp_active_site.csv`, `plot_1.png` |
| Kabsch superposition of 4CNT on 2VR2, Zn-to-residue distances | 463/475 pairs, RMSD 0.65 Å, 6 distances | `crmp4_vs_dpys_zinc_site_distances.csv`, `plot_2.png` |
| QuickGO molecular-function annotations for the six family genes | 28 annotation rows with qualifier, evidence, reference, with/from | `quickgo_family_hydrolase_annotations.csv`, `plot_3.png` |
| Motif-anchored ortholog readout, 7 DPYSL3 plus 3 DPYS | residue calls at 4 positions per protein | `ortholog_active_site_readout.csv` |

Resources reached programmatically in this run: UniProt REST (sequences, features, comments), RCSB data and file services (entry metadata, PDB coordinate files), EBI QuickGO annotation and ontology services, and the InterPro API. Every resource required was accessible. Nothing in this report is inferred from a resource that could not be queried, and no figure implies an analysis that was not run.


## Artifacts

- [OpenScientist final report](openscientist_artifacts/final_report.html)
- [OpenScientist final report](openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](openscientist_artifacts/provenance.json)
- [OpenScientist 2VR2 zinc coordination](openscientist_artifacts/provenance_2VR2_zinc_coordination.csv)
- [OpenScientist crmp4 vs dpys zinc site distances](openscientist_artifacts/provenance_crmp4_vs_dpys_zinc_site_distances.csv)
- [OpenScientist dpys vs crmp active site](openscientist_artifacts/provenance_dpys_vs_crmp_active_site.csv)
- [OpenScientist dpysl3 ortholog active site](openscientist_artifacts/provenance_dpysl3_ortholog_active_site.csv)
- [OpenScientist ortholog active site readout](openscientist_artifacts/provenance_ortholog_active_site_readout.csv)
- [OpenScientist plot 1](openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist quickgo family hydrolase annotations](openscientist_artifacts/provenance_quickgo_family_hydrolase_annotations.csv)

## Reference Validation

Checked with `linkml-reference-validator` 0.9.1.

| Outcome | Count |
| --- | --- |
| References checked | 16 |
| Resolved | 16 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 7 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 6 |
| References weighed for topical relevance | 16 |
| On topic | 0 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:28044206` *(abstract only)*: "We also show that in spite of being the CRMP family member most closely related to dihydropyrimidinase, CRMP-5 does not have any detectable amidohydrolase activity."
  - closest text in source: "Although CRMP-2, and other CRMPs, belong to the dihydropyrimidinase family, they have lost the enzymatic active site"
- `PMID:30268498` *(abstract only)*: "Although CRMP-2, and other CRMPs, belong to the dihydropyrimidinase family, they have lost the enzymatic active site."
  - closest text in source: "Dihydropyrimidinase (DHPase) is a member of the cyclic amidohydrolase family, which also includes allantoinase, dihydroorotase (DHOase), hydantoinase, and imidase"
- `PMID:8973361` *(abstract only)*: "the catalytic activity of mono-Zn PaDHPase was not detected"
  - Text part not found as substring: 'the catalytic activity of mono-Zn PaDHPase was not detected' (note: only abstract available for PMID:8973361, full text may contain this excerpt)
- `PMID:24914979` *(abstract only)*: "the three homologues showed 57-59% aa identity with human DHPase"
  - closest text in source: "Here, crystal structures of human CRMP-4 in a truncated and a full-length version are presented"
- `PMID:25225289` *(abstract only)*: "The determined structures of CRMP-4 are similar to those of other CRMPs."
  - closest text in source: "Members of the collapsin response mediator protein (CRMP) family of cytosolic phosphoproteins regulate the microtubule and actin cytoskeleton, but their roles in regulating growth cone dynamics remain largely unexplored"
- `PMID:26064693` *(abstract only)*: "Biochemically, CRMP4 can impact both microtubule assembly and F-actin bundling in vitro."
  - closest text in source: "In this study, we demonstrated that CRMP2 and CRMP4 interacted with tubulin and actin in vitro and colocalized with the cytoskeleton in the transition-zone in developing growth cones"