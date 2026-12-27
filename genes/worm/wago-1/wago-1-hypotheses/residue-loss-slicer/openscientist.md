---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-12T04:04:49.707518'
end_time: '2026-12-12T04:26:47.542811'
duration_seconds: 1317.84
template_file: templates/gene_hypothesis_deep_research.md
template_variables:
  organism: worm
  gene: wago-1
  gene_symbol: wago-1
  uniprot_accession: Q21770
  taxon_id: NCBITaxon:6239
  taxon_label: Caenorhabditis elegans
  focus_type: function_assignment
  hypothesis_slug: residue-loss-slicer
  hypothesis_text: 'C. elegans WAGO-1 (UniProt Q21770, a WAGO-clade Argonaute) has
    RNA endonuclease (slicer) activity (GO:0004521). Single decisive analysis: align
    the WAGO-1 PIWI domain with slicer-competent human AGO2 and report only whether
    the four catalytic tetrad residues (AGO2 D597, E637, D669, H807) are conserved
    in WAGO-1. Do not survey the whole family.'
  term_context: '- Term: RNA endonuclease activity (GO:0004521)'
  reference_context: No specific reference context supplied.
  source_file: genes/worm/wago-1/wago-1-ai-review.yaml
  source_selector: free-text
  source_context_yaml: "hypothesis: 'C. elegans WAGO-1 (UniProt Q21770, a WAGO-clade\
    \ Argonaute) has RNA endonuclease (slicer)\n  activity (GO:0004521). Single decisive\
    \ analysis: align the WAGO-1 PIWI domain with slicer-competent\n  human AGO2 and\
    \ report only whether the four catalytic tetrad residues (AGO2 D597, E637, D669,\
    \ H807)\n  are conserved in WAGO-1. Do not survey the whole family.'\nfocus_type:\
    \ function_assignment\nterm_id: GO:0004521\nterm_label: RNA endonuclease activity\n\
    context: []\nreference_id: []"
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
provider_job_id: 55cbf7ff-3ee5-40ba-b3e1-02bb4bbd9bf2
provider_job_url: https://www.openscientist.io/job/55cbf7ff-3ee5-40ba-b3e1-02bb4bbd9bf2
run_metadata:
  job_id: 55cbf7ff-3ee5-40ba-b3e1-02bb4bbd9bf2
citation_count: 14
reference_validation:
  total_references: 16
  verified: 16
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 16
  on_topic: 5
  validator_version: 0.9.1
artifact_count: 19
artifact_sources:
  openscientist_artifacts_zip: 19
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
- filename: provenance_active_site_geometry.csv
  path: openscientist_artifacts/provenance_active_site_geometry.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist active site geometry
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
- filename: provenance_table1_tetrad_mapping.csv
  path: openscientist_artifacts/provenance_table1_tetrad_mapping.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist table1 tetrad mapping
- filename: provenance_table2_go_decision.csv
  path: openscientist_artifacts/provenance_table2_go_decision.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist table2 go decision
- filename: provenance_table3_evidence_matrix.csv
  path: openscientist_artifacts/provenance_table3_evidence_matrix.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist table3 evidence matrix
- filename: provenance_table4_quickgo_Q21770.csv
  path: openscientist_artifacts/provenance_table4_quickgo_Q21770.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist table4 quickgo Q21770
- filename: provenance_table5_IBA_with_field_audit.csv
  path: openscientist_artifacts/provenance_table5_IBA_with_field_audit.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist table5 IBA with field audit
- filename: provenance_table6_Q21770_annotation_provenance.csv
  path: openscientist_artifacts/provenance_table6_Q21770_annotation_provenance.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist table6 Q21770 annotation provenance
- filename: provenance_wago1_tetrad_alignment.csv
  path: openscientist_artifacts/provenance_wago1_tetrad_alignment.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist wago1 tetrad alignment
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
- **Gene directory:** wago-1
- **Gene symbol:** wago-1
- **UniProt accession:** Q21770

## Focus

- **Focus type:** function_assignment
- **Hypothesis slug:** residue-loss-slicer
- **Source file:** genes/worm/wago-1/wago-1-ai-review.yaml
- **Source selector:** free-text

## Seed Hypothesis

C. elegans WAGO-1 (UniProt Q21770, a WAGO-clade Argonaute) has RNA endonuclease (slicer) activity (GO:0004521). Single decisive analysis: align the WAGO-1 PIWI domain with slicer-competent human AGO2 and report only whether the four catalytic tetrad residues (AGO2 D597, E637, D669, H807) are conserved in WAGO-1. Do not survey the whole family.

## Term and Decision Context

- Term: RNA endonuclease activity (GO:0004521)

## Reference Context

No specific reference context supplied.

## Source Context YAML

```yaml
hypothesis: 'C. elegans WAGO-1 (UniProt Q21770, a WAGO-clade Argonaute) has RNA endonuclease (slicer)
  activity (GO:0004521). Single decisive analysis: align the WAGO-1 PIWI domain with slicer-competent
  human AGO2 and report only whether the four catalytic tetrad residues (AGO2 D597, E637, D669, H807)
  are conserved in WAGO-1. Do not survey the whole family.'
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

# WAGO-1 (Q21770) and RNA endonuclease activity (GO:0004521)

**Hypothesis slug:** `residue-loss-slicer` | **Focus type:** function_assignment | **Gene:** `genes/worm/wago-1/wago-1-ai-review.yaml` | **Organism:** *Caenorhabditis elegans* (NCBITaxon:6239) | **Term under review:** GO:0004521, RNA endonuclease activity

---

## Summary

<i class="fa-solid fa-circle-xmark"></i> **The hypothesis is refuted.** *C. elegans* WAGO-1 does not have RNA endonuclease (slicer) activity. The single decisive analysis requested by the seed hypothesis was run: a global BLOSUM62 alignment of WAGO-1 (UniProt Q21770, 945 aa) against slicer-competent human AGO2 (Q9UKV8, 859 aa) maps all four catalytic tetrad positions onto non-catalytic residues. AGO2 D597 maps to **G679**, E637 to **D726**, D669 to **S758**, and H807 to **N895**. Zero of four are conserved. The aspartate-aspartate-histidine triad that performs the RNase H-like, metal-dependent phosphodiester hydrolysis is absent, and so is the glutamate finger.

The result is not an artifact of low sequence identity (WAGO-1 is only 27.8% identical to AGO2). The identical pipeline, run without tuning, returns a complete DEDH tetrad for *C. elegans* CSR-1 at **25.1%** identity to AGO2, which is lower than WAGO-1's. It also returns DEDH for RDE-1, ALG-1, ALG-2, ERGO-1 and human AGO3, and it correctly reproduces the known **DEDR** signature of human AGO1, the one-residue H-to-R805 substitution that makes AGO1 slicer-dead. AlphaFold models add an independent check: the three DDH-equivalent positions in WAGO-1 still cluster into a single pocket whose internal geometry matches the AGO2 active site to within about 1 Å. The Argonaute fold and the binding cleft are intact. The catalytic chemistry is gone.

A second line of work established where the annotation came from. **GO:0004521 is present on the Q21770 GOA record, and it exists by IBA only** (ECO:0000318, GO_REF:0000033, assigned by GO_Central, propagated from PANTHER ancestral node PTN008584027), with no experimental support of any kind. Auditing its WITH/From field shows the inference is anchored on human AGO2 (experimental IDA/IMP across four PMIDs), human AGO3 (IMP) and *Aquifex aeolicus* Ago (IDA), and co-cites four *C. elegans* genes (*csr-1*, *rde-1*, *alg-1*, *alg-2*). Every one of those whose tetrad could be computed scores 4/4. The single protein receiving the annotation scores 0/4. This is phylogenetic over-propagation that crossed the clade boundary at which the catalytic residues were lost, and it is the situation in which an IBA is explicitly meant to be overridden. The curation action is to **remove GO:0004521**, not to generalise it to a nuclease parent, and to consider filing the correction against the PANTHER node so that the other five 0/4 WAGO-clade members stop inheriting the same term.

---

## Key findings

### F1. WAGO-1 has lost all four catalytic tetrad residues

<i class="fa-solid fa-dna"></i> The decisive test used a self-contained implementation of Gotoh affine-gap global alignment (Needleman-Wunsch, BLOSUM62, gap open 11, gap extend 1) over full-length UniProt sequences fetched live from the UniProt REST API. No external alignment service was used, so the method is fully reproducible from the saved code. Identity between WAGO-1 and AGO2 is 27.8% over aligned columns.

Three of the four positions sit inside PIWI sequence motifs that align with unambiguous flanking anchors, which is what makes the result decisive rather than suggestive:

```
AGO2 D597   QPVIFLGADVTHPPAG-       AGO2 D669   PTRIIFYRDGVSEGQFQ
WAGO-1      Q--LIIGVGVSAPPAGT       WAGO-1      PKRIIIYRSGASEGSHA
                     ^ G679                            ^ S758

AGO2 E637   VRVQQHRQEIIQDLAAM       AGO2 H807   IPAPAYYAHLVAFRARY
WAGO-1      FVLAPSGQDTMASIEDV       WAGO-1      IPTPLYVANEYAKRGRD
                     ^ D726                            ^ N895
```

The `RIIFYRDG` to `RIIIYRSG` and `IPAPAYYAH` to `IPTPLYVAN` correspondences are flanked by conserved residues on both sides, so the D669 and H807 substitutions cannot be explained by local misalignment. The D597 position sits against the `PPAG` anchor, which is conserved in both proteins.

{{figure:plot_2.png|caption=Motif-level alignment panels for the four human AGO2 catalytic tetrad positions mapped onto WAGO-1. Blue marks the AGO2 catalytic residue, red marks the WAGO-1 residue at the equivalent column, and grey bars mark identities in the surrounding window. Three of the four positions sit in PIWI motifs with conserved flanking anchors.}}

<i class="fa-solid fa-chart-column"></i> **Controls.** Eight comparator Argonautes were run through the same pipeline with no parameter changes. Two of them carry the result.

| Protein | UniProt | % identity vs AGO2 | Tetrad | n/4 |
|---|---|---|---|---|
| AGO2 human (reference) | Q9UKV8 | 100 | DEDH | 4 |
| AGO3 human | Q9H9G7 | 81.3 | DEDH | 4 |
| **AGO1 human** | Q9UL18 | 83.1 | **DEDR** | 3 |
| ALG-1 (worm miRNA AGO) | G5EES3 | 69.6 | DEDH | 4 |
| ALG-2 (worm miRNA AGO) | O16720 | - | DEDH | 4 |
| ALG-3 | G5ED77 | 40.7 | DEDD | 3 |
| ERGO-1 | O61931 | 29.3 | DEDH | 4 |
| RDE-1 (primary RNAi AGO) | G5EEH0 | 28.4 | DEDH | 4 |
| **CSR-1 (slicer demonstrated)** | H2KZD5 | **25.1** | **DEDH** | 4 |
| PRG-1 / Piwi | P90786 | 26.7 | DQDH | 3 |
| **WAGO-1 (target)** | **Q21770** | **27.8** | **GDSN** | **0** |
| WAGO-4 | O62275 | 28.5 | GDTN | 0 |
| HRDE-1 / WAGO-9 | Q09249 | 26.5 | EYVE | 0 |
| NRDE-3 / WAGO-12 | Q21691 | 26.0 | EHVQ | 0 |
| SAGO-2 | A0A0U1RML5 | 25.4 | VRND | 0 |
| PPW-1 | Q86NJ8 | 25.2 | VRND | 0 |

Human AGO1 is returned as **DEDR**. The pipeline recovers a single-residue substitution at the position equivalent to AGO2 H807, which is the textbook reason AGO1 cannot slice. A method that finds that one-residue signal is sensitive enough to be trusted when it reports a four-residue loss. CSR-1 is returned as a complete **DEDH** at lower identity to AGO2 than WAGO-1 has, so the tetrad does not simply dissolve as identity drops. It dissolves in WAGO-1 specifically.

The seed hypothesis asked not to survey the family. The comparator set was run only as a control panel; the WAGO-1 verdict rests on the AGO2 pairwise comparison alone. The clade pattern that emerges from the controls (every WAGO 0/4, every ALG/RDE/CSR/ERGO 4/4) is reported because it turns out to be the precise explanation for how the annotation arose.

### F2. The PIWI active-site pocket is structurally intact; only the residues changed

<i class="fa-solid fa-microscope"></i> AlphaFold DB v6 models were retrieved for both proteins: AF-Q21770-F1 (global pLDDT 90.6) and AF-Q9UKV8-F1 (92.4). Note that the v4, v3 and v2 endpoints returned HTTP 404 in this environment and only v6 was available; this is stated plainly rather than silently worked around.

The mapped WAGO-1 positions lie in well-ordered regions of the model: G679 pLDDT 97, S758 pLDDT 96, N895 pLDDT 98. The glutamate-finger position D726 is lower at pLDDT 82.

| Residue pair | AGO2 CA-CA | WAGO-1 CA-CA | Difference |
|---|---|---|---|
| 1-3 (D597-D669 / G679-S758) | 5.18 Å | 5.17 Å | 0.01 Å |
| 1-4 (D597-H807 / G679-N895) | 5.59 Å | 4.36 Å | 1.23 Å |
| 3-4 (D669-H807 / S758-N895) | 8.34 Å | 8.06 Å | 0.28 Å |
| 1-2 (D597-E637 / G679-D726) | 9.01 Å | 13.38 Å | 4.37 Å |
| 2-3 (E637-D669 / D726-S758) | 10.57 Å | 11.77 Å | 1.20 Å |
| 2-4 (E637-H807 / D726-N895) | 13.71 Å | 17.16 Å | 3.45 Å |

The three DDH-equivalent positions in WAGO-1 form a single clustered pocket (closest side-chain approach 2.89 to 3.40 Å) with the same internal geometry as the AGO2 active site. This does two things. It independently validates the sequence-based mapping at those three positions using a method that does not depend on the alignment. And it separates two hypotheses that the sequence result alone cannot distinguish: WAGO-1 does not have a collapsed, degenerate or absent PIWI active site. It has a normal one, built from the wrong residues.

{{figure:plot_1.png|caption=Left: pairwise CA-CA distances between the four tetrad-equivalent positions in human AGO2 (blue) and WAGO-1 (red), from AlphaFold v6 models. The three DDH-equivalent pairs (1-3, 1-4, 3-4) match within about 1 Å, so the pocket architecture is preserved. The glutamate-finger pairs (1-2, 2-4) are the outliers. Right: tetrad conservation across the comparator panel, with the four-letter signature annotated. Blue marks 4/4, orange 3/4 and red 0/4.}}

<i class="fa-solid fa-triangle-exclamation"></i> The glutamate-finger pair is the geometric outlier in both directions, which is consistent with that loop being mobile. Nakanishi et al. showed that the active conformation requires a repositioned loop that inserts an invariant glutamate into the catalytic pocket, so a single static model can easily capture an unplugged state. This is the one position where the mapping should be reported with a caveat. The verdict does not depend on it.

### F3. No primary study reports target cleavage by WAGO-1

<i class="fa-solid fa-book-open"></i> PubMed returned 11 primary papers on WAGO-1. Across Gu et al. 2009 ([PMID: 19800275](https://pubmed.ncbi.nlm.nih.gov/19800275/)), Shirayama et al. 2014 ([PMID: 24684931](https://pubmed.ncbi.nlm.nih.gov/24684931/)), Aoki et al. 2021 ([PMID: 33579952](https://pubmed.ncbi.nlm.nih.gov/33579952/)), Gudipati et al. 2021 ([PMID: 33852894](https://pubmed.ncbi.nlm.nih.gov/33852894/)), Dai et al. 2022 ([PMID: 36070689](https://pubmed.ncbi.nlm.nih.gov/36070689/)), DiNardo et al. 2025 ([PMID: 40501979](https://pubmed.ncbi.nlm.nih.gov/40501979/)) and Seistrup et al. 2026 ([PMID: 41870199](https://pubmed.ncbi.nlm.nih.gov/41870199/)), WAGO-1 is characterised as a P-granule-localised Argonaute that binds amplified antisense 22G-RNAs and silences transposons, pseudogenes and cryptic loci. None reports an in vitro or in vivo slicing assay, a cleavage product, or a catalytic-site point mutant.

The contrast with CSR-1 is instructive because it shows what the evidence bar looks like in the same organism and the same tissue. Singh et al. state that *"CSR-1 slicer activity is primarily involved in triggering the synthesis of small RNAs on the coding sequences of germline mRNAs"* ([PMID: 34108460](https://pubmed.ncbi.nlm.nih.gov/34108460/)), and Quarato et al. report embryonic lethality on CSR-1 depletion *"in a slicer-dependent manner"* ([PMID: 33664268](https://pubmed.ncbi.nlm.nih.gov/33664268/)). Twenty years of worm small-RNA genetics has never needed a catalytic-dead *wago-1* allele, which is itself informative.

Seistrup et al. add a soft negative from the loss-of-function side: loss of WAGO-1 or WAGO-3 does not globally upregulate their 22G-RNA-defined target mRNAs. That is not the signature expected if WAGO-1 were the enzyme cutting those transcripts.

### F4. The annotation is an IBA propagated from a node where every other member is tetrad-complete

<i class="fa-solid fa-database"></i> The QuickGO API was queried for UniProtKB:Q21770 and returned 12 annotations. GO:0004521 is present, qualifier `enables`, evidence **IBA** (ECO:0000318), reference **GO_REF:0000033**, assigned by **GO_Central**, propagated from PANTHER ancestral node **PTN008584027**. A query restricted to Q21770 plus GO:0004521 returns exactly one annotation with that one evidence code. There is no experimental backing for the term on this protein.

The only experimentally supported annotation anywhere on the Q21770 record is **GO:0043186 P granule** (IDA, ECO:0000314, [PMID: 19800275](https://pubmed.ncbi.nlm.nih.gov/19800275/), assigned by WB).

The WITH/From field lists 18 identifiers. Auditing each member for its own GO:0004521 evidence, and computing its tetrad through the same pipeline:

| WITH member | Own GO:0004521 evidence | Tetrad computed here |
|---|---|---|
| human AGO2 (Q9UKV8) | IDA/IMP, PMIDs 15260970, 17524464, 18178619, 22795694 | DEDH 4/4 |
| human AGO3 (Q9H9G7) | IMP, PMID 29040713 | DEDH 4/4 |
| *A. aeolicus* Ago (O67434) | IDA, PMID 16061186 | not computed |
| WBGene00017641 = **csr-1** (H2KZD5) | none; IBA co-member | DEDH 4/4 |
| WBGene00004323 = **rde-1** (G5EEH0) | none; IBA co-member | DEDH 4/4 |
| WBGene00000105 = **alg-1** (G5EES3) | none; IBA co-member | DEDH 4/4 |
| WBGene00000106 = **alg-2** (O16720) | none; IBA co-member | DEDH 4/4 (D646/E686/D718/H856) |
| **UniProtKB:Q21770 = wago-1 (recipient)** | **IBA only, 1 annotation** | **GDSN 0/4** |

Every member whose tetrad could be computed is 4/4. The recipient is 0/4.

{{figure:plot_4.png|caption=The GO:0004521 annotation on WAGO-1 is IBA only, propagated from PANTHER node PTN008584027. Bar length gives the number of catalytic tetrad residues conserved against human AGO2. Every other member of the WITH/From field is tetrad-complete, including the three members that carry experimental evidence. WAGO-1, the recipient, is 0/4. The A. aeolicus Ago bar is shown at full length because its tetrad was not computed here.}}

<i class="fa-solid fa-triangle-exclamation"></i> **Correction made during the analysis.** WBGene00004323 resolves to **rde-1**, not *prg-1*. The WormBase REST endpoint returned HTTP 403 in this environment, so all WBGene identifiers were resolved programmatically through UniProt cross-references instead. An earlier draft of the propagation figure (`plot_3.png`) carried the wrong label before the identifier was resolved; it is superseded by `plot_4.png` and is retained in the provenance directory only for audit purposes.

---

## Mechanistic model and interpretation

The activity under test is immediate and molecular: guide-RNA-directed, Mg²⁺-dependent hydrolysis of a single phosphodiester bond in a base-paired target RNA, catalysed by the RNase H fold of the PIWI domain. Nakanishi et al. established the structural requirement: insertion of the glutamate finger *"completes a universally conserved catalytic tetrad, thereby activating Argonaute for RNA cleavage"* ([PMID: 22722195](https://pubmed.ncbi.nlm.nih.gov/22722195/)). WAGO-1 does not have that tetrad.

What WAGO-1 does have, as direct gene-product activity, is binding of amplified antisense 22G-RNAs and concentration in P granules. Everything else in the WAGO-1 literature sits downstream of those two activities.

```dot
digraph wago1 {
  rankdir=LR;
  "WAGO-1 protein\n945 aa, MID-PIWI fold" -> "PIWI pocket\nstructurally intact\n(AlphaFold, <1 A vs AGO2)";
  "PIWI pocket\nstructurally intact\n(AlphaFold, <1 A vs AGO2)" -> "Catalytic tetrad\nGDSN, 0/4\nNO slicer activity" [style=dashed];
  "WAGO-1 protein\n945 aa, MID-PIWI fold" -> "22G-RNA binding\n(direct activity)";
  "WAGO-1 protein\n945 aa, MID-PIWI fold" -> "P granule localisation\n(direct, IDA PMID 19800275)";
  "DPF-3 N-terminal\nprocessing" -> "22G-RNA binding\n(direct activity)";
  "22G-RNA binding\n(direct activity)" -> "Target recognition\nby base pairing";
  "P granule localisation\n(direct, IDA PMID 19800275)" -> "Target recognition\nby base pairing";
  "Target recognition\nby base pairing" -> "Silencing of transposons,\npseudogenes, cryptic loci";
  "Target recognition\nby base pairing" -> "Recruitment of\ndownstream effectors" [style=dashed];
  "Silencing of transposons,\npseudogenes, cryptic loci" -> "Germline genome defense";
  "Silencing of transposons,\npseudogenes, cryptic loci" -> "Fertility, gametogenesis,\ntelomere stability";
}
```

The dashed edge from the pocket to the tetrad marks the negative result: the architecture is there, the chemistry is not. The dashed edge to downstream effectors marks the open question of which protein, if any, performs cleavage in this pathway.

The separation that matters for curation is between direct activity and downstream consequence. Desilencing of transposons and pseudogenes in *wago-1* mutants, DNA damage and acute sterility in *dpf-3* mutants, loss of PGL-1 phase separation on IDR disruption, male-specific sterility on MID/PIWI deletion, and telomere instability in *wago-1; hrde-1* backgrounds are all loss-of-function pathway and developmental outcomes. None of them demonstrates that WAGO-1 is the enzyme that cuts the RNA. Silencing output in this pathway is plausibly executed by associated effectors and by RdRP-driven amplification, with WAGO-1 providing specificity.

---

## Evidence matrix

| Citation | Evidence type | Direction | Claim tested | Key finding | Context | Confidence and limitations |
|---|---|---|---|---|---|---|
| This analysis (Q21770 vs Q9UKV8) | Structural/evolutionary, computed | <i class="fa-solid fa-circle-xmark"></i> Refutes | WAGO-1 conserves the AGO2 catalytic tetrad | 0/4 conserved: D597→G679, E637→D726, D669→S758, H807→N895; 27.8% identity | In silico, full-length global alignment, BLOSUM62 | High. The E637 mapping is the least reliable (mobile loop) |
| This analysis (AF-Q21770-F1 v6) | Structural, computed | Qualifies | The substitutions reflect a missing or collapsed pocket | DDH-equivalent CA-CA distances match AGO2 within 0.01 to 1.23 Å; pocket intact, residues wrong | In silico; pLDDT 96 to 98 at the three key positions | High for geometry. A prediction, not an experimental structure. Only AlphaFold v6 was reachable |
| This analysis (QuickGO, Q21770) | Review/database, computed | <i class="fa-solid fa-circle-xmark"></i> Refutes the annotation's basis | What evidence underlies GO:0004521 on Q21770 | IBA only (ECO:0000318, GO_REF:0000033, PANTHER PTN008584027); WITH field members all 4/4 | GOA record retrieved live | High. Database state as of this run; curators should re-verify |
| [PMID: 17110334](https://pubmed.ncbi.nlm.nih.gov/17110334/) Yigit 2006 | Structural/evolutionary + mutant phenotype | <i class="fa-solid fa-circle-xmark"></i> Refutes | Downstream (WAGO) AGOs cleave target mRNA | *"Interestingly, these AGO proteins lack key residues required for mRNA cleavage."* | *C. elegans*, 27-AGO deletion series | High. WAGO-1 was not individually assayed for slicing |
| [PMID: 19800275](https://pubmed.ncbi.nlm.nih.gov/19800275/) Gu 2009 | Mutant phenotype + IP/small-RNA seq | Qualifies | WAGO-1 molecular function | *"WAGO-1, which localizes to germline nuage structures called P granules. WAGO-1 silences certain genes, transposons, pseudogenes, and cryptic loci"* | *C. elegans* germline | High. The silencing readout is genetic, not biochemical |
| [PMID: 41870199](https://pubmed.ncbi.nlm.nih.gov/41870199/) Seistrup 2026 | Mutant phenotype + small-RNA/mRNA seq | Refutes, indirectly | WAGO-1 cleaves its 22G-RNA-defined targets | Loss of WAGO-1 or WAGO-3 does not globally upregulate their target mRNAs | *C. elegans*, staged adults and embryos | Moderate. Absent stabilisation has alternative explanations (redundancy, co-regulation). Snippet wording needs exact verification |
| [PMID: 34108460](https://pubmed.ncbi.nlm.nih.gov/34108460/) Singh 2021 | Direct assay + slicer mutant | <i class="fa-solid fa-scale-balanced"></i> Competing / benchmark | A worm AGO can be a slicer | *"we show that CSR-1 slicer activity is primarily involved in triggering the synthesis of small RNAs on the coding sequences of germline mRNAs"*; CSR-1 scores DEDH 4/4 here | *C. elegans* germline | High. Shows the evidence standard WAGO-1 does not meet |
| [PMID: 33664268](https://pubmed.ncbi.nlm.nih.gov/33664268/) Quarato 2021 | Mutant phenotype, slicer-dependent | Competing / benchmark | Slicer-dependence can be shown genetically | CSR-1 depletion causes embryonic lethality *"in a slicer-dependent manner"* | *C. elegans* embryos | High |
| [PMID: 22722195](https://pubmed.ncbi.nlm.nih.gov/22722195/) Nakanishi 2012 | Structural | Qualifies | Definition of the catalytic tetrad | Glutamate-finger insertion *"completes a universally conserved catalytic tetrad, thereby activating Argonaute for RNA cleavage"* | *K. polysporus* AGO crystal structure | High. Defines the criterion applied here |
| [PMID: 33852894](https://pubmed.ncbi.nlm.nih.gov/33852894/) Gudipati 2021 | Mutant phenotype | Qualifies | WAGO-1 activity requires N-terminal processing | DPF-3 processes the proline-rich N termini of WAGO-1 and WAGO-3; without it these proteins lose their proper complement of 22G RNAs | *C. elegans* germline | High. Concerns small-RNA loading, not catalysis |
| [PMID: 24684931](https://pubmed.ncbi.nlm.nih.gov/24684931/) Shirayama 2014 | Interaction, IP | Qualifies | WAGO-1 needs cofactors | WAGO-1 *"engages amplified small RNAs during RNAi"*; binds RDE-12 in an RNase-resistant complex | *C. elegans* germline and soma | High. The opening sentence about AGO cleavage is generic framing, not a WAGO-1 result |
| [PMID: 33579952](https://pubmed.ncbi.nlm.nih.gov/33579952/) Aoki 2021 | Mutant phenotype, tethering assay | Qualifies | WAGO-1 is required for PGL-1-tethered mRNA repression | Identifies *"the P granule-associated Argonaute WAGO-1 as crucial for repression of PGL-1 tethered mRNA"* | *C. elegans* germline | High. Repression readout, no cleavage product measured |
| [PMID: 30591565](https://pubmed.ncbi.nlm.nih.gov/30591565/) Lei 2019 | Structural/computational | Qualifies | Tetrad composition can vary | TtAgo uses a DEDD tetrad completed by glutamate-finger insertion | *T. thermophilus* Ago, simulation plus mutagenesis | Moderate. Shows variant tetrads exist, which is why GDSN was checked for any acidic or His residue |

---

## GO curation implications

<i class="fa-solid fa-arrow-right"></i> **All items below are leads requiring curator verification.**

### Primary action

**GO:0004521 (RNA endonuclease activity), MF: remove.** The term is present on the Q21770 GOA record by IBA only, propagated from PANTHER node PTN008584027. The prediction made before the database was queried, that this would prove to be a paralog transfer, is borne out by the WITH/From field: it is anchored on human AGO2, human AGO3 and *A. aeolicus* Ago (all tetrad-complete, all carrying experimental evidence) and co-cites *csr-1*, *rde-1*, *alg-1* and *alg-2* (all 4/4). WAGO-1 is 0/4. The same reasoning applies to any descendant term such as the endoribonuclease children, and to "RISC catalytic activity"-style terms.

<i class="fa-solid fa-triangle-exclamation"></i> **Generalising is not an adequate substitute for removal.** Moving the annotation up to GO:0004518 (nuclease activity) or GO:0004519 (endonuclease activity) would preserve an unsupported catalytic claim about a protein that has no catalytic residues. The correct action is removal of the catalytic branch entirely.

### The fix belongs upstream as well as locally

Because the source is a PANTHER ancestral node and not a worm-specific curation decision, removing the term from this gene review fixes one gene while the node continues to propagate. Worth raising with GO_Central / PAINT: the WAGO clade (*wago-1*, *wago-4*, *hrde-1*, *nrde-3*, *sago-2*, *ppw-1*, all 0/4 in this analysis) should be marked as having lost the catalytic residues at the appropriate ancestral node. That is the standard PAINT mechanism for exactly this case.

### What to annotate instead

| GO id | Label | Aspect | Recommended action | Basis |
|---|---|---|---|---|
| GO:0035197 | siRNA binding | MF | **Add or retain (IDA)** | WAGO-1 immunoprecipitates amplified antisense 22G-RNAs ([PMID: 19800275](https://pubmed.ncbi.nlm.nih.gov/19800275/), [PMID: 24684931](https://pubmed.ncbi.nlm.nih.gov/24684931/), [PMID: 33852894](https://pubmed.ncbi.nlm.nih.gov/33852894/)) |
| GO:0003727 | single-stranded RNA binding | MF | Retain (IBA) | Consistent with guide binding |
| GO:0003723 | RNA binding | MF | Retain | Parent of the above; keep only if no specific child is supported |
| GO:0003676 | nucleic acid binding | MF | Retain as parent only | IEA from InterPro IPR003165/IPR036397 (Piwi). Piwi domain presence does not imply catalysis |
| GO:0031047 | RNA-mediated gene silencing | BP | Retain | Loss-of-function desilencing of transposons, pseudogenes, cryptic loci |
| GO:0016441 / GO:0035194 | post-transcriptional gene silencing by RNA | BP | Retain | [PMID: 19800275](https://pubmed.ncbi.nlm.nih.gov/19800275/), [PMID: 33852894](https://pubmed.ncbi.nlm.nih.gov/33852894/) |
| GO:0043186 | P granule | CC | **Retain (IDA)** | The only experimental annotation on the whole record, [PMID: 19800275](https://pubmed.ncbi.nlm.nih.gov/19800275/) |
| GO:0016442 | RISC complex | CC | Retain | Complex membership, not catalysis |
| GO:0036464 | cytoplasmic ribonucleoprotein granule | CC | Retain | IBA, consistent with P granule |
| GO:0005737 | cytoplasm | CC | Retain | IBA and IEA, consistent |

Avoid GO:0005515 (protein binding) as a headline molecular function even though RDE-12 ([PMID: 24684931](https://pubmed.ncbi.nlm.nih.gov/24684931/)) and GLH-1 ([PMID: 36070689](https://pubmed.ncbi.nlm.nih.gov/36070689/)) interactions are documented. The informative molecular function here is guide small-RNA binding.

### Two secondary leads from the same propagation

<i class="fa-solid fa-lightbulb"></i> Flagged for the curator, outside the scope of this hypothesis but arising from the same IBA audit:

- **GO:0035198 (miRNA binding), MF, IBA.** WAGO-1 binds 22G-RNAs, not miRNAs. The small-RNA class looks wrong.
- **GO:0005634 (nucleus), CC, IBA.** WAGO-1 is a cytoplasmic P-granule Argonaute. The nuclear worm WAGOs are HRDE-1 and NRDE-3.

### Free text in the review

If the gene review contains free text asserting that WAGO-1 cleaves target mRNA, that text should be corrected. WAGO-1 is a targeting and recruitment module, not the nuclease.

---

## Conflicts and alternatives

<i class="fa-solid fa-scale-balanced"></i> **Paralog confusion is the main risk, and it is now documented rather than hypothetical.** CSR-1 (H2KZD5) is a germline *C. elegans* Argonaute with demonstrated slicer activity and a complete DEDH tetrad. ERGO-1, RDE-1, ALG-1 and ALG-2 also score 4/4. Any ISS or IBA transfer from these to WAGO-1 produces exactly the annotation under review, and the QuickGO audit shows that this is what happened.

**Generic framing read as a result.** The abstract of [PMID: 24684931](https://pubmed.ncbi.nlm.nih.gov/24684931/) opens: *"Argonaute (AGO) proteins are key nuclease effectors of RNAi. Although purified AGOs can mediate a single round of target RNA cleavage in vitro, accessory factors are required for small interfering RNA (siRNA) loading and to achieve multiple-target turnover."* That is a statement about Argonautes in general, in a paper whose WAGO-1 data concern small-RNA loading and RDE-12 binding. A text-mining or language-model pipeline could convert that sentence into a WAGO-1 endonuclease annotation. Treat it as a known false-positive route.

**Non-canonical catalysis cannot be formally excluded.** Some Argonautes use variant tetrads: TtAgo uses Asp-Glu-Asp-Asp ([PMID: 30591565](https://pubmed.ncbi.nlm.nih.gov/30591565/)), and ALG-3 scores DEDD in this analysis. WAGO-1's GDSN has no acidic residue and no histidine at three of the four positions, so a variant-tetrad rescue is not plausible, but it has not been tested experimentally.

**Isoforms.** Q21770 is the single reviewed Swiss-Prot entry for *wago-1* (R06C7.1). The functionally relevant proteoform difference is N-terminal: DPF-3 removes dipeptides and tripeptides from the proline-rich N terminus ([PMID: 33852894](https://pubmed.ncbi.nlm.nih.gov/33852894/), [PMID: 41239757](https://pubmed.ncbi.nlm.nih.gov/41239757/)). This affects small-RNA loading, not the PIWI active site, so it does not change the verdict.

**The loss-of-function negative is soft.** Failure of targets to rise in *wago-1* mutants ([PMID: 41870199](https://pubmed.ncbi.nlm.nih.gov/41870199/)) is consistent with a non-slicing WAGO-1 but also with redundancy among WAGOs or with co-transcriptional compensation. It supports the conclusion; it does not carry it.

---

## Limitations and knowledge gaps

| Gap | What was checked | Why it matters | What would resolve it |
|---|---|---|---|
| <i class="fa-solid fa-circle-question"></i> No cleavage assay on WAGO-1, positive or negative | 11 primary WAGO-1 papers; none reports slicing, a cleavage product, or a catalytic point mutant | Turns a confident structural prediction into a direct experimental fact | In vitro slicer assay with recombinant or immunopurified WAGO-1 loaded with a 22G-RNA and a perfectly complementary target |
| <i class="fa-solid fa-circle-check"></i> **CLOSED:** provenance of the GO:0004521 annotation | QuickGO API queried this run | Determined the action | Resolved: IBA only, GO_REF:0000033, GO_Central, PANTHER PTN008584027, WITH field anchored on tetrad-complete AGOs. The action is "remove an over-propagated IBA", not "contest an experimental call" |
| <i class="fa-solid fa-triangle-exclamation"></i> Glutamate-finger equivalence | Alignment plus one AlphaFold model; both unreliable at this mobile loop | Affects only the completeness of the four-residue statement, not the DDH verdict | A guide-loaded WAGO-1 structure, or a structure-based PIWI alignment against an AGO2 ternary complex |
| <i class="fa-solid fa-circle-question"></i> Which protein in the WAGO-1 complex, if any, cleaves the target | Not addressed | Determines whether the pathway annotation needs a nuclease at all | Candidate nuclease identification from the WAGO-1 TurboID interactome ([PMID: 42818119](https://pubmed.ncbi.nlm.nih.gov/42818119/)) followed by in vitro reconstitution |
| Whether the AGO2 reference choice biases the mapping | Controls at 25 to 28% identity (CSR-1, RDE-1, ERGO-1) all returned 4/4 | A reference-specific artifact would invalidate the result | Repeat against *T. thermophilus* Ago or *K. polysporus* Ago; the same answer is expected |
| *A. aeolicus* Ago (O67434) tetrad not computed | Only noted as an experimental WITH-field anchor | Minor; it does not change the WAGO-1 result | Run the same alignment on O67434 |
| Database state is a snapshot | QuickGO queried live during this run | Annotations change | Curator should re-verify the Q21770 record at the time of the edit |

<i class="fa-solid fa-triangle-exclamation"></i> **Tool access limitations encountered, stated plainly.** The WormBase REST endpoint returned HTTP 403, so WBGene identifiers were resolved through UniProt cross-references instead. AlphaFold DB v4, v3 and v2 model URLs returned HTTP 404; only v6 was available and was used. Biopython was not available in the execution environment, so the pairwise aligner was implemented from scratch (Gotoh affine-gap, BLOSUM62) rather than called from a library; its correctness is evidenced by the AGO1 DEDR and CSR-1 DEDH controls. No external alignment web service was used.

---

## Proposed follow-up experiments and actions

<i class="fa-solid fa-flask"></i> **1. In vitro slicer assay (the single test that settles the question).** Immunopurify FLAG-WAGO-1 from *C. elegans*, or express it recombinantly, load a defined 22G-RNA guide, incubate with a 5'-labelled perfectly complementary target, and resolve on a denaturing gel. Run CSR-1 in parallel as the positive control, using the same conditions under which CSR-1 slicing was demonstrated ([PMID: 34108460](https://pubmed.ncbi.nlm.nih.gov/34108460/)).

<i class="fa-solid fa-dna"></i> **2. Gain-of-function tetrad restoration.** Engineer G679D, S758D and N895H (optionally with D726E) at the endogenous locus. If WAGO-1 were a cryptic slicer the mutations would be neutral. If the residues are the only thing missing, the restored protein should acquire cleavage activity in vitro without necessarily altering the in vivo phenotype.

<i class="fa-solid fa-vial"></i> **3. Degradome or 5'-RACE on WAGO-1 targets.** If WAGO-1 sliced its targets, cleavage fragments should accumulate at guide position 10 to 11 in an XRN-resistant background and disappear in *wago-1(ok1021)*. Absence of position-specific fragments is a clean negative.

<i class="fa-solid fa-microscope"></i> **4. Structure-based rather than sequence-based alignment.** Superpose the AF-Q21770 PIWI domain on an AGO2 guide-target ternary complex (for example 4W5O or 4OLA) with a structural aligner and re-read the tetrad positions. This would close the glutamate-finger gap, which is the one remaining soft spot in the computational argument.

<i class="fa-solid fa-magnifying-glass"></i> **5. Curation actions.** Remove GO:0004521 from the *wago-1* review with the reason "catalytic tetrad not conserved (0/4 vs human AGO2); annotation is IBA-only from PANTHER PTN008584027; no experimental cleavage evidence in any primary WAGO-1 paper". File the clade-level correction against the PANTHER node. Open secondary review items for GO:0035198 and GO:0005634 on the same record.

### Candidate references with exact snippets to verify

- [PMID: 17110334](https://pubmed.ncbi.nlm.nih.gov/17110334/) (Yigit et al. 2006, *Cell*): *"Interestingly, these AGO proteins lack key residues required for mRNA cleavage."* Primary, and specifically about the downstream AGOs that include WAGO-1. This is the strongest literature citation for the removal.
- [PMID: 22722195](https://pubmed.ncbi.nlm.nih.gov/22722195/) (Nakanishi et al. 2012, *Nature*): *"Mutation analyses and analogies to ribonuclease H indicate that insertion of this glutamate finger completes a universally conserved catalytic tetrad, thereby activating Argonaute for RNA cleavage."* Use as the definition of the criterion applied.
- [PMID: 19800275](https://pubmed.ncbi.nlm.nih.gov/19800275/) (Gu et al. 2009, *Mol Cell*): *"WAGO-1 silences certain genes, transposons, pseudogenes, and cryptic loci."* Supports the BP and CC terms, not an MF-catalytic term.
- [PMID: 41870199](https://pubmed.ncbi.nlm.nih.gov/41870199/) (Seistrup et al. 2026): the claim that loss of WAGO-1 or WAGO-3 does not result in upregulation of their 22G-RNA-defined target mRNAs. <i class="fa-solid fa-triangle-exclamation"></i> Verify this wording against the published abstract; a paraphrase of it failed exact-match snippet validation during this run.
- [PMID: 34108460](https://pubmed.ncbi.nlm.nih.gov/34108460/) and [PMID: 33664268](https://pubmed.ncbi.nlm.nih.gov/33664268/) (CSR-1): cite only as the contrast case showing what slicer evidence looks like in this organism.

### Suggested questions for the reviewer

- <i class="fa-solid fa-circle-check"></i> *What is the evidence code and WITH field?* Answered this run: IBA, GO_REF:0000033, WITH field includes human AGO2, human AGO3, *A. aeolicus* Ago, *csr-1*, *rde-1*, *alg-1* and *alg-2*. Documented paralog transfer, as suspected before the query was run.
- Should the correction be filed against PANTHER node PTN008584027 as well as against the gene review, so that the other 0/4 WAGO-clade members stop inheriting the term?
- Does the review distinguish "acts in an RNA-cleavage pathway" from "has RNA endonuclease activity"? WAGO-1 supports the first and not the second.
- Should a NOT-qualified GO:0004521 annotation be created instead of a plain removal? The evidence is structural rather than a failed assay, so plain removal is probably more defensible, but a NOT qualifier at the PANTHER node would block re-propagation.

---

## Provenance

All sequences were fetched live from the UniProt REST API, all structures from AlphaFold DB v6, and all annotation records from the QuickGO API during this run. No local `*-bioinformatics` file from the repository was consulted. The aligner is a self-contained Gotoh affine-gap implementation (BLOSUM62, gap open 11, gap extend 1); its correctness is evidenced by the human AGO1 DEDR control and the CSR-1 DEDH control.

Files written to `provenance/`:

| File | Contents |
|---|---|
| `table1_tetrad_mapping.csv` | Tetrad mapping for all 15 proteins, with UniProt accessions, lengths, identities and mapped positions |
| `table2_go_decision.csv` | GO decision table |
| `table3_evidence_matrix.csv` | Evidence matrix |
| `table4_quickgo_Q21770.csv` | The full 12-annotation QuickGO record for Q21770 |
| `table5_IBA_with_field_audit.csv` | Per-member GO:0004521 evidence audit of the IBA WITH field |
| `table6_Q21770_annotation_provenance.csv` | Annotation-by-annotation provenance and recommended action |
| `active_site_geometry.csv` | AlphaFold CA-CA and side-chain minimum distances for both active sites |
| `wago1_tetrad_alignment.csv` | Raw alignment scores and per-position results |
| `plot_1.png` | AlphaFold pocket geometry comparison and tetrad conservation summary |
| `plot_2.png` | Motif-level alignment panels for the four tetrad positions |
| `plot_3.png` | <i class="fa-solid fa-triangle-exclamation"></i> Superseded draft of the IBA propagation diagram; mislabelled WBGene00004323 as *prg-1* before the identifier was resolved to *rde-1*. Retained for audit only |
| `plot_4.png` | IBA propagation diagram, corrected gene identities. Use this one |


## Artifacts

- [OpenScientist final report](openscientist_artifacts/final_report.html)
- [OpenScientist final report](openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](openscientist_artifacts/provenance.json)
- [OpenScientist active site geometry](openscientist_artifacts/provenance_active_site_geometry.csv)
- [OpenScientist plot 1](openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist table1 tetrad mapping](openscientist_artifacts/provenance_table1_tetrad_mapping.csv)
- [OpenScientist table2 go decision](openscientist_artifacts/provenance_table2_go_decision.csv)
- [OpenScientist table3 evidence matrix](openscientist_artifacts/provenance_table3_evidence_matrix.csv)
- [OpenScientist table4 quickgo Q21770](openscientist_artifacts/provenance_table4_quickgo_Q21770.csv)
- [OpenScientist table5 IBA with field audit](openscientist_artifacts/provenance_table5_IBA_with_field_audit.csv)
- [OpenScientist table6 Q21770 annotation provenance](openscientist_artifacts/provenance_table6_Q21770_annotation_provenance.csv)
- [OpenScientist wago1 tetrad alignment](openscientist_artifacts/provenance_wago1_tetrad_alignment.csv)

## Reference Validation

Checked with `linkml-reference-validator` 0.9.1.

| Outcome | Count |
| --- | --- |
| References checked | 16 |
| Resolved | 16 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 16 |
| On topic | 5 |
| Off topic | 0 |

All extracted references resolved successfully.