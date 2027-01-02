---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-14T08:02:33.129989'
end_time: '2026-12-14T08:02:34.459048'
duration_seconds: 1.33
template_file: templates/gene_hypothesis_deep_research.md
template_variables:
  organism: human
  gene: CFLAR
  gene_symbol: CFLAR
  uniprot_accession: O15519
  taxon_id: NCBITaxon:9606
  taxon_label: Homo sapiens
  focus_type: function_assignment
  hypothesis_slug: residue-loss-caspase
  hypothesis_text: 'Human c-FLIP (CFLAR, UniProt O15519) has cysteine-type endopeptidase
    activity (GO:0004197), inherited by PAINT from the caspase family. Single decisive
    analysis: align the CFLAR caspase-like domain with human caspase-8 (Q14790) and
    report only the CFLAR residues at the caspase-8 catalytic His317 and Cys360 positions
    and whether the QACXG active-site pentapeptide is conserved. Do not survey the
    whole family.'
  term_context: '- Term: cysteine-type endopeptidase activity (GO:0004197)'
  reference_context: No specific reference context supplied.
  source_file: genes/human/CFLAR/CFLAR-ai-review.yaml
  source_selector: free-text
  source_context_yaml: "hypothesis: 'Human c-FLIP (CFLAR, UniProt O15519) has cysteine-type\
    \ endopeptidase activity (GO:0004197),\n  inherited by PAINT from the caspase\
    \ family. Single decisive analysis: align the CFLAR caspase-like domain\n  with\
    \ human caspase-8 (Q14790) and report only the CFLAR residues at the caspase-8\
    \ catalytic His317 and\n  Cys360 positions and whether the QACXG active-site pentapeptide\
    \ is conserved. Do not survey the whole\n  family.'\nfocus_type: function_assignment\n\
    term_id: GO:0004197\nterm_label: cysteine-type endopeptidase activity\ncontext:\
    \ []\nreference_id: []"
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
provider_job_id: 93cc23c4-cdfe-4438-9f50-719ccbed4adc
provider_job_url: https://www.openscientist.io/job/93cc23c4-cdfe-4438-9f50-719ccbed4adc
run_metadata:
  job_id: 93cc23c4-cdfe-4438-9f50-719ccbed4adc
citation_count: 7
reference_validation:
  total_references: 7
  verified: 7
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 7
  on_topic: 1
  validator_version: 0.9.1
artifact_count: 16
artifact_sources:
  openscientist_artifacts_zip: 16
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
- filename: provenance_3H11_IETD_contacts_4A.csv
  path: openscientist_artifacts/provenance_3H11_IETD_contacts_4A.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist 3H11 IETD contacts 4A
- filename: provenance_CFLAR_GO0004197_evidence_matrix.csv
  path: openscientist_artifacts/provenance_CFLAR_GO0004197_evidence_matrix.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist CFLAR GO0004197 evidence matrix
- filename: provenance_CFLAR_GO_decision_table.csv
  path: openscientist_artifacts/provenance_CFLAR_GO_decision_table.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist CFLAR GO decision table
- filename: provenance_CFLAR_catalytic_residue_table.csv
  path: openscientist_artifacts/provenance_CFLAR_catalytic_residue_table.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist CFLAR catalytic residue table
- filename: provenance_CFLAR_ortholog_catalytic_conservation.csv
  path: openscientist_artifacts/provenance_CFLAR_ortholog_catalytic_conservation.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist CFLAR ortholog catalytic conservation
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

- **Organism code:** human
- **Taxon:** Homo sapiens (NCBITaxon:9606)
- **Gene directory:** CFLAR
- **Gene symbol:** CFLAR
- **UniProt accession:** O15519

## Focus

- **Focus type:** function_assignment
- **Hypothesis slug:** residue-loss-caspase
- **Source file:** genes/human/CFLAR/CFLAR-ai-review.yaml
- **Source selector:** free-text

## Seed Hypothesis

Human c-FLIP (CFLAR, UniProt O15519) has cysteine-type endopeptidase activity (GO:0004197), inherited by PAINT from the caspase family. Single decisive analysis: align the CFLAR caspase-like domain with human caspase-8 (Q14790) and report only the CFLAR residues at the caspase-8 catalytic His317 and Cys360 positions and whether the QACXG active-site pentapeptide is conserved. Do not survey the whole family.

## Term and Decision Context

- Term: cysteine-type endopeptidase activity (GO:0004197)

## Reference Context

No specific reference context supplied.

## Source Context YAML

```yaml
hypothesis: 'Human c-FLIP (CFLAR, UniProt O15519) has cysteine-type endopeptidase activity (GO:0004197),
  inherited by PAINT from the caspase family. Single decisive analysis: align the CFLAR caspase-like domain
  with human caspase-8 (Q14790) and report only the CFLAR residues at the caspase-8 catalytic His317 and
  Cys360 positions and whether the QACXG active-site pentapeptide is conserved. Do not survey the whole
  family.'
focus_type: function_assignment
term_id: GO:0004197
term_label: cysteine-type endopeptidase activity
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

# CFLAR (O15519) and GO:0004197 cysteine-type endopeptidase activity

**Hypothesis slug:** `residue-loss-caspase`
**Focus type:** function_assignment
**Source:** `genes/human/CFLAR/CFLAR-ai-review.yaml`, free-text selector
**Term under evaluation:** GO:0004197 cysteine-type endopeptidase activity (MF)
**Organism:** *Homo sapiens* (NCBITaxon:9606)

---

## Summary

<i class="fa-solid fa-circle-xmark"></i> **Verdict: refuted (over-annotated).** Human c-FLIP does not have cysteine-type endopeptidase activity. The PAINT-inherited GO:0004197 annotation is a homology-driven over-annotation of a pseudo-enzyme. The caspase-like domain of c-FLIP retains the caspase/hemoglobinase fold and 32.5 percent identity to the caspase-8 protease domain over 237 aligned columns, which is exactly why a family-level inference propagates catalysis onto it, but the Cys-His catalytic dyad that defines the activity is destroyed at both positions by non-conservative substitutions.

The decisive analysis requested by the seed hypothesis was run directly. Aligning the CFLAR caspase-like domain with human caspase-8 (Q14790) and reading only the two catalytic positions gives: **caspase-8 His317 corresponds to CFLAR Arg315**, and **caspase-8 Cys360 corresponds to CFLAR Tyr360**. The **QACXG active-site pentapeptide is not conserved**: caspase-8 QACQG (358-362) corresponds to CFLAR QNYVV (358-362), and a regular-expression scan for `QAC.G` returns exactly one hit in the 479-residue caspase-8 sequence and **zero hits anywhere in the 480-residue CFLAR sequence**. That answers the seed question completely and negatively.

Two further analyses, run to close gaps identified after the first pass, convert the sequence argument into a structural and phylogenetic one. In PDB **3H11** (zymogen caspase-8:c-FLIP_L protease domain complex, X-ray, 1.9 Å) all **eight** protein residues within 4.0 Å of the IETD-aldehyde substrate analogue lie in the **caspase-8** subunit and **zero** lie in c-FLIP; the closest contact in the entire structure is caspase-8 Cys360 at 2.51 Å, the expected thiohemiacetal distance to an aldehyde warhead. Across **106 vertebrate CFLAR orthologs**, 105/106 carry Tyr at the nucleophile position and 102/106 carry Arg at the general-base position, while 4/4 CASP8/CASP10 controls conserve His, Cys and QACXG. Dyad loss is fixed across the ortholog group, which means the curation problem is not specific to the human gene file and the fix should be considered at the PANTHER node where PAINT propagates catalysis.

One methodological caveat matters for anyone reproducing this. <i class="fa-triangle-exclamation"></i> A naive global Needleman-Wunsch alignment with affine gaps (open -11, extend -1) over the whole protease domain inserts a spurious three-residue gap just N-terminal to the pentapeptide and reports the catalytic position as Ser363 instead of Tyr360. The correct register is fixed three independent ways: the invariant anchor KPK**V**FFIQ (caspase-8 351-358) and KPK**M**FFIQ (CFLAR 351-358), which sit at identical numbering in both proteins with offset 0; Smith-Waterman local alignment of residues 330-420, which places both chains starting at residue 332; and the deposited crystal coordinates of 3H13. All three give **Tyr**360, matching the original 1997 description of FLIP(L). Any bioinformatics report stating "Cys360 to Ser" has mis-registered the alignment.

---

## Key findings

### F1. Both catalytic residues are substituted and QACXG is absent

The analysis was run on the UniProt canonical sequences Q14790 (CASP8_HUMAN, 479 aa) and O15519 (CFLAR_HUMAN, 480 aa), fetched programmatically from the UniProt REST API.

For the **nucleophile**, the register was fixed by the invariant anchor KPKxFFIQ. In caspase-8 this block occupies residues 351-358 (KPKVFFIQ); in CFLAR it occupies residues 351-358 (KPKMFFIQ). The offset between the two is zero, so numbering is directly comparable through this block without any gap. Reading two residues past the anchor Q gives the nucleophile position. Caspase-8 has Q358-A359-**C360**-Q361-G362 (QACQG). CFLAR has Q358-N359-**Y360**-V361-V362 (QNYVV). Smith-Waterman local alignment of residues 330-420 (score 92) independently recovers the same register, with both chains starting at residue 332.

For the **general base**, local alignment of the caspase-8 299-330 window against CFLAR (score 61) gives the register:

```
CASP8:  D H S N M D C F I C C I L S H G D K G I I Y G T D
CFLAR:  E H R D Y D S F V C V L V S R G G S Q S V Y G V D
```

Caspase-8 S316-**H317**-G318 corresponds to CFLAR S314-**R315**-G316-G317. The flanking Ser and Gly are conserved, confirming the register; the catalytic His is not.

Neither substitution is conservative. BLOSUM62 scores Cys/Tyr at -2. His/Arg scores 0, but the replacement removes the imidazole entirely, and an arginine guanidinium cannot act as the general base that deprotonates a thiol.

Across the whole caspase-like domain (caspase-8 217-479 versus CFLAR 226-480), global alignment gives 237 aligned columns at 32.5 percent identity and 51.5 percent similarity. The fold-level homology is real. The catalytic machinery is not.

{{figure:plot_1.png|caption=Residue-level comparison of the two catalytic blocks in the ungapped register recovered by Smith-Waterman local alignment and the invariant KPKxFFIQ anchor. Top row caspase-8, bottom row CFLAR. The catalytic positions are boxed in red: caspase-8 His317 corresponds to CFLAR Arg315, and caspase-8 Cys360 corresponds to CFLAR Tyr360. The QACQG pentapeptide of caspase-8 corresponds to QNYVV in CFLAR.}}

{{figure:plot_2.png|caption=Domain schematic of caspase-8 (Q14790) and CFLAR (O15519) drawn from UniProt feature coordinates. Blue, tandem death effector domains DED1 and DED2. Green, the catalytically competent CASc domain of caspase-8 with His317 and the QACQG pentapeptide marked. Red, the CASc pseudo-protease domain of c-FLIP with Arg315 and QNYVV at the same structural positions.}}

### F2. The crystal structures place Arg315 and Tyr360 in the modelled domain

The substitutions are not an inference from sequence alone. PDB **3H13** (*c-FLIPL protease-like domain*, 2.2 Å, chain A, modelled residues 240-479, author numbering matching UniProt O15519) contains **Arg at 315** and **Tyr at 360**, with Q358-N359-Y360-V361-V362 occupying the structural position of the caspase-8 QACQG pentapeptide. PDB **3H11** (*Zymogen caspase-8:c-FLIPL protease domain complex*, 1.9 Å, chain A = CFLAR residues 237-480) likewise has Arg315 and Tyr360. In 3H11 the EC number 3.4.22.61 is assigned to the caspase-8 chain B and to no other chain.

The curated database records agree and are explicit. UniProt annotates **Active site 317** and **Active site 360** for Q14790 and **no active-site feature at all** for O15519. The O15519 DOMAIN comment reads "The caspase domain lacks the active site residues involved in catalysis" and the FUNCTION comment reads "Lacks enzymatic (caspase) activity (PubMed:9217161)". These are database-level orientation rather than new primary evidence, but they show that the curated human entry already carries the information that the PAINT MF annotation contradicts.

Both structures share a primary citation per the RCSB entry API: Yu, Jeffrey and Shi, *Mechanism of procaspase-8 activation by c-FLIPL*, Proc Natl Acad Sci USA 2009. <i class="fa-triangle-exclamation"></i> RCSB returns no PMID and no DOI for this citation, and the PubMed search tool available in this run did not retrieve it. The curator should resolve that identifier manually rather than rely on this report for it. Resolutions of 1.9 Å and 2.2 Å were verified through the RCSB entry API, not recalled.

### F3. Every substrate-analogue contact in 3H11 lies in caspase-8, none in c-FLIP

All heavy-atom distances were computed between the IETD-aldehyde inhibitor (chain C, 8 atoms) and every protein atom in 3H11. Eight residues fall within 4.0 Å, **all in chain B (caspase-8)** and **none in chain A (c-FLIP, residues 237-480)**.

Chain B numbering was calibrated against UniProt Q14790 by exhaustive offset scan. An offset of +15 gives 229/229 = 100 percent residue identity match, so the mapping is unambiguous.

| 3H11 chain B | UniProt Q14790 | Minimum distance to inhibitor (Å) | Role |
|---|---|---|---|
| R245 | Arg260 | 2.61 | S1 pocket |
| **H302** | **His317** | **3.14** | **catalytic general base** |
| G303 | Gly318 | 3.67 | oxyanion loop |
| Q343 | Gln358 | 2.87 | pentapeptide Gln |
| **C345** | **Cys360** | **2.51** | **catalytic nucleophile** |
| S396 | Ser411 | 2.87 | S1 pocket |
| R398 | Arg413 | 2.89 | S1 pocket |
| T404 | Thr419 | 3.78 | S1 pocket |

The two residues making the tightest and most functionally decisive contacts, His317 and Cys360, are exactly the two positions that c-FLIP has lost. In a crystal of the caspase-8:c-FLIP(L) heterodimer there is one occupied active site and it belongs to caspase-8. c-FLIP contributes no substrate-binding and no catalytic residue to the shared enzyme.

<i class="fa-triangle-exclamation"></i> This reads the deposited model, so it inherits any modelling error in the deposition. It does not depend on any alignment.

### F4. Dyad loss is fixed across 106 vertebrate CFLAR orthologs

106 non-fragment CFLAR-named UniProt entries were pulled, spanning 106 vertebrate species across primates, rodents, carnivores, cetaceans, ungulates, bats, marsupials, birds, crocodilians, turtles, squamates and teleosts, together with 4 reviewed CASP8/CASP10 entries as positive controls. The nucleophile position was located in each sequence by the invariant anchor KPKxFFIQ (anchor Gln plus 2); the general-base position by Smith-Waterman local alignment of the caspase-8 295-335 window.

| Group | n | His at base position | Cys at nucleophile | QACXG present |
|---|---|---|---|---|
| CASP8 / CASP10 controls | 4 | 4/4 (100%) | 4/4 (100%) | 4/4 (100%) |
| CFLAR orthologs | 106 | **1/106 (0.9%)** | **1/106 (0.9%)** | **1/106 (0.9%)** |

Residue at the His317-equivalent position across CFLAR orthologs: **Arg in 102/106**, Leu in 2 (*Mus musculus* O35732 and *Mus caroli* A0A6P5PPF9), unmodelled in 1, His in 1. Residue at the Cys360-equivalent position: **Tyr in 105/106**, Cys in 1.

The internal control for alignment register is decisive. Position 1 of the pentapeptide, caspase-8 Gln358, is **Gln in 106/106 CFLAR entries**. The register is therefore correct in every single entry, and the Tyr at position 3 is a genuine position-specific substitution rather than an alignment slip. The commonest pentapeptides are QNYVV (32), QSYIV (17), QNYVT (9), QSYVK (7), QSYVV (6) and QNYVA (5): the Gln is invariant, the Tyr is near-invariant, and positions 2, 4 and 5 drift freely.

{{figure:plot_3.png|caption=Left, residue found at the caspase-8 His317-equivalent and Cys360-equivalent positions in each CFLAR ortholog and each CASP8 or CASP10 control, with the local pentapeptide. Green marks conservation of the caspase element, red marks loss. Right, count of protein residues within 4.0 Angstrom of the IETD-aldehyde substrate analogue in PDB 3H11, split by chain. All eight contacts lie in the caspase-8 chain.}}

{{figure:plot_4.png|caption=Percentage of entries conserving each catalytic element, CFLAR orthologs against CASP8 and CASP10 controls. Counts are printed above each bar. The single apparent CFLAR exception is A0A670HWS2 from Podarcis muralis, an automatic TrEMBL entry most economically read as a caspase-8 or caspase-10 paralog mislabelled CFLAR.}}

The Gln of the pentapeptide is invariant in both groups while the Cys is invariant only in the caspases. That pattern is the signature of a position-specific loss inside a scaffold that remains under selection, which is what a pseudo-enzyme that has acquired a new binding role looks like. The independent structural and phylogenetic analysis in [PMID: 42237682](https://pubmed.ncbi.nlm.nih.gov/42237682/) reaches the same conclusion from a different direction, reporting "an evolutionarily conserved LYR triad within the pseudoprotease domain (CASc*) of c-FLIP". The Tyr of that triad is the tyrosine that replaced the catalytic cysteine.

---

## Mechanistic model and interpretation

The molecular event under test is covalent nucleophilic attack on a substrate peptide bond by an active-site cysteine thiolate, with a histidine general base, followed by collapse of a tetrahedral intermediate. c-FLIP cannot perform the first step. Position 360 carries a tyrosine hydroxyl, not a thiol. Position 315 carries an arginine guanidinium, not an imidazole.

What is directly attributable to the gene product is binding. Procaspase-8 is engaged through the tandem death effector domains (residues 1-73 and 92-170) and through the CASc* domain, and the resulting caspase-8:c-FLIP(L) heterodimer has one competent active site, contributed by caspase-8. Everything else in the c-FLIP literature is downstream of that binding event.

```dot
digraph cflip_mechanism {
  rankdir=LR;
  node [shape=box, style="rounded,filled", fontname="Helvetica", fontsize=10];

  anc  [label="Ancestral CASP8-like protease\nCys-His dyad intact\nQACXG present", fillcolor="#d7ecd9"];
  dup  [label="Gene duplication", fillcolor="#ffffff", shape=ellipse];
  sub  [label="CFLAR lineage\nCys360 to Tyr\nHis317 to Arg\nQACXG lost", fillcolor="#f8d7da"];
  casc [label="CASc* pseudo-protease\nfold retained\n32.5% identity, 237 columns", fillcolor="#f8d7da"];
  dedb [label="Tandem DED binding\nto procaspase-8 at the DISC", fillcolor="#dbe6f6"];
  het  [label="caspase-8 : c-FLIP(L) heterodimer\nONE active site, in caspase-8\n8/8 substrate contacts in CASP8", fillcolor="#dbe6f6"];
  ripk [label="RIPK1 cleavage\nnecroptosis restrained", fillcolor="#ffffff"];
  apop [label="Extrinsic apoptosis set point", fillcolor="#ffffff"];
  fe   [label="Fe2+ binding via LYR triad\n(single report, unreplicated)", fillcolor="#fff3cd"];
  paint[label="PAINT propagates GO:0004197\nOVER-ANNOTATION", fillcolor="#f5c6cb"];

  anc -> dup -> sub -> casc;
  casc -> dedb -> het;
  het -> ripk;
  het -> apop;
  casc -> fe [style=dashed];
  casc -> paint [style=dashed, color="#b02a37"];
}
```

Separating direct activity from downstream consequence:

| Layer | Attribution | Evidence |
|---|---|---|
| Direct gene-product activity | Procaspase-8 binding via tandem DEDs and CASc*; heterodimer formation; setting of caspase-8 activity | [PMID: 26990987](https://pubmed.ncbi.nlm.nih.gov/26990987/), PDB 3H11 |
| Pathway consequence | Inhibition of Fas and TRAIL extrinsic apoptosis; necroptosis restraint; NF-kB modulation | [PMID: 9880531](https://pubmed.ncbi.nlm.nih.gov/9880531/), [PMID: 9217161](https://pubmed.ncbi.nlm.nih.gov/9217161/) |
| Organismal and disease phenotype | Tumour cell dependence on c-FLIP, therapy sensitivity | [PMID: 42542455](https://pubmed.ncbi.nlm.nih.gov/42542455/) |
| Not supported at any layer | c-FLIP-intrinsic peptide bond hydrolysis | This analysis; [PMID: 9217161](https://pubmed.ncbi.nlm.nih.gov/9217161/) |

A separate point for the curator: c-FLIP is a protease **substrate**. UniProt O15519 carries SITE features for cleavage by CASP8 at 369/370 and 376/377. Observing a cleaved p43 c-FLIP band is not evidence of c-FLIP activity.

---

## Evidence base

### Evidence matrix

| Citation | Evidence type | Direction | Claim tested | Key finding | Context | Confidence and limitations |
|---|---|---|---|---|---|---|
| Computed this run from UniProt Q14790 and O15519 | Structural and evolutionary (sequence) | <i class="fa-solid fa-circle-xmark"></i> Refutes | CFLAR retains a Cys-His catalytic dyad | Anchor-fixed ungapped register gives caspase-8 QACQG(358-362) to CFLAR QNYVV(358-362), Cys360 to Tyr360; local alignment of caspase-8 303-327 to CFLAR 301-325 (score 61) gives His317 to Arg315; `QAC.G` returns 0 hits in all 480 aa of O15519 | Human canonical sequences | High. Register verified three ways. Global Needleman-Wunsch alone is misleading |
| PDB **3H13**, chain A (computed this run) | Structural | <i class="fa-solid fa-circle-xmark"></i> Refutes | The CFLAR pocket can do thiol catalysis | Modelled residues 240-479 in UniProt numbering contain **Arg315** and **Tyr360**, with Q358-N359-Y360-V361-V362 at the pentapeptide position | Recombinant human c-FLIP_L protease domain crystal, 2.2 Å | High. Experimental coordinates; author numbering matches UniProt |
| PDB **3H11** ligand contact analysis (computed this run) | Structural | <i class="fa-solid fa-circle-xmark"></i> Refutes | c-FLIP contributes substrate-binding or catalytic residues to the shared active site | **8 residues within 4.0 Å of the IETD-aldehyde, all in caspase-8 chain B, 0 in c-FLIP chain A**. Mapped to Q14790 as R260 (2.61), **H317 (3.14)**, G318 (3.67), Q358 (2.87), **C360 (2.51)**, S411 (2.87), R413 (2.89), T419 (3.78). Numbering calibrated by offset scan: +15 at 229/229 exact | Heterodimer crystal, X-ray, 1.9 Å | High. Direct from deposited coordinates; inherits any modelling error in the deposition |
| 106 vertebrate CFLAR orthologs vs 4 CASP8/CASP10 controls (computed this run) | Structural and evolutionary (comparative) | <i class="fa-solid fa-circle-xmark"></i> Refutes, and widens scope | The substitutions are human-specific or annotation noise | Controls 4/4 conserve His, Cys and QACXG. CFLAR orthologs **1/106 (0.9%)** at each. Nucleophile position **Tyr in 105/106**; base position **Arg in 102/106**, Leu in 2 (both *Mus*). Pentapeptide position 1 is **Gln in 106/106**, confirming correct register in every entry | 106 vertebrate species across 12 clades | High for the pattern. Most entries are automatic TrEMBL annotations, so species assignment is more reliable than isoform choice |
| [PMID: 9217161](https://pubmed.ncbi.nlm.nih.gov/9217161/) Irmler et al., Nature 1997 | Direct assay plus sequence | <i class="fa-solid fa-circle-xmark"></i> Refutes | FLIP(L) caspase-like domain is catalytic | "the long form, FLIP(L), contains in addition a caspase-like domain in which the active-centre cysteine residue is substituted by a tyrosine residue" | Human FLIP(L) and FLIP(S); death receptor apoptosis assays | High. Primary identification paper; exactly reproduces the computed Cys to Tyr result |
| [PMID: 26990987](https://pubmed.ncbi.nlm.nih.gov/26990987/) Hughes et al., Mol Cell 2016 | Direct assay (reconstituted DISC) plus structure-guided mutagenesis | <i class="fa-solid fa-scale-balanced"></i> Qualifies, supports the replacement term | Does c-FLIP contribute catalysis, or set caspase-8 activity | "procaspase-8:c-FLIPL exhibits localized enzymatic activity and is preferentially an activator, promoting DED-mediated procaspase-8 oligomer assembly, whereas procaspase-8:c-FLIPS lacks activity and potently blocks procaspase-8 activation" | Functional reconstituted human DISC, quantitative LC-MS/MS | High. Primary data. Activity is a property of the heterodimer and the isoform sets the outcome |
| [PMID: 42237682](https://pubmed.ncbi.nlm.nih.gov/42237682/) DSouza et al. 2026 | Direct assay plus structural and phylogenetic | <i class="fa-solid fa-circle-xmark"></i> Refutes seed, offers competing MF | The pseudo-protease domain has no molecular function | "During evolution, c-FLIP diverged from its ancestral caspase-8 (Casp8) via amino acid substitutions at the active site of its protease domain, resulting in enzymatic inactivity and anti-apoptotic function"; "our structural and phylogenetic analyses revealed an evolutionarily conserved LYR triad within the pseudoprotease domain (CASc*) of c-FLIP" | Recombinant CASc*, cultured cells | Medium. Recent, single group, not replicated. The Tyr of the proposed triad is the Tyr that replaced the catalytic cysteine |
| [PMID: 15317488](https://pubmed.ncbi.nlm.nih.gov/15317488/) Peter, Biochem J 2004 | Review of primary data | <i class="fa-solid fa-scale-balanced"></i> Qualifies | Measured heterodimer protease activity implies CFLAR is a protease | "a catalytically inactive caspase-8/-10 homologue, was reported"; "the resulting heterodimer is enzymically active with a substrate specificity identical with that of the caspase-8 homodimer" | In vitro reconstitution of recombinant proteins | Medium (review-level). Identical specificity to the caspase-8 homodimer is the argument that the single active site is caspase-8's |
| UniProt **O15519** curated entry (queried this run) | Review and database | <i class="fa-solid fa-circle-xmark"></i> Refutes | GO:0004197 for CFLAR | No ACT_SITE feature at all; DOMAIN comment "The caspase domain lacks the active site residues involved in catalysis"; FUNCTION comment "Lacks enzymatic (caspase) activity (PubMed:9217161)". Q14790 carries ACT_SITE 317 and ACT_SITE 360 | Curated human entries | High as orientation. Database-level, so it echoes rather than adds primary evidence |
| [PMID: 18250974](https://pubmed.ncbi.nlm.nih.gov/18250974/) Chaigne-Delalande et al. 2008 | Review | <i class="fa-solid fa-circle-xmark"></i> Refutes | CFLAR acts as an active caspase at the DISC | The DISC contains "two members of the caspase family caspase-8 and -10, and a pseudo-caspase termed c-FLIP" | Fas/CD95 DISC | Low to medium. Terminology in a review |
| [PMID: 42542455](https://pubmed.ncbi.nlm.nih.gov/42542455/) Stachelscheid et al. 2026 | Primary, cancer cell biology | <i class="fa-solid fa-circle-xmark"></i> Refutes | CFLAR is treated in the field as an active protease | "cFLIP, a catalytically inactive paralogue of caspase-8 (CASP8)" | Tumour cells | Medium. Current field consensus statement rather than new enzymology |
| [PMID: 9880531](https://pubmed.ncbi.nlm.nih.gov/9880531/) Scaffidi et al. 1999 | Direct assay (DISC recruitment, immunoblot) | <i class="fa-solid fa-scale-balanced"></i> Qualifies | Is c-FLIP cleavage evidence of c-FLIP activity | c-FLIP is expressed as two isoforms, both recruited to the CD95 DISC in a stimulation-dependent fashion, and in BJAB cells c-FLIP blocks caspase-8 activation at the DISC | Stably transfected BJAB cells | Medium. Shows c-FLIP is a DISC component and a protease substrate, which is sometimes mistaken for evidence of activity |

### Conflicts and alternatives

**Heterodimer activity misread as c-FLIP activity.** This is the main trap. Boatright et al., summarized in [PMID: 15317488](https://pubmed.ncbi.nlm.nih.gov/15317488/), showed the c-FLIP(L):caspase-8 heterodimer is enzymically active. The reported substrate specificity is **identical to that of the caspase-8 homodimer**, which is the strongest biochemical argument that the one functional active site in the heterodimer is caspase-8's. [PMID: 26990987](https://pubmed.ncbi.nlm.nih.gov/26990987/) reaches the same place from the DISC side: activity belongs to the procaspase-8:c-FLIP(L) heterodimer and is absent from procaspase-8:c-FLIP(S). A curator reading only "the heterodimer is enzymically active" could assign GO:0004197 to CFLAR. The correct assignment is a regulator term.

**Alignment artifact.** The three-residue gap produced by global affine-gap alignment would report the catalytic position as Ser363. The ortholog scan gives a built-in check: caspase-8 Gln358 is Gln in 106/106 CFLAR entries, so the register is verifiable per sequence.

**c-FLIP is a protease substrate.** UniProt O15519 carries CASP8 cleavage SITE features at 369/370 and 376/377, and [PMID: 9880531](https://pubmed.ncbi.nlm.nih.gov/9880531/) places c-FLIP at the CD95 DISC where caspase-8 is active. Detecting cleaved p43 c-FLIP is evidence that c-FLIP is cut, not that it cuts.

**One ortholog entry looks catalytic and is probably mislabelled.** <i class="fa-triangle-exclamation"></i> Of 106 CFLAR-named entries, A0A670HWS2 (*Podarcis muralis*, automatic TrEMBL, 490 aa) has His313, Cys356 and QACQG intact. Treat this as a gene-name misassignment to a caspase-8 or caspase-10 paralog pending a reciprocal-best-hit check, not as evidence of an active c-FLIP. It is itself an example of the automatic gene-name carry-over that seeds this class of over-annotation.

**Isoform scope.** Only isoform 1 (FLIP-L, 480 aa) contains the CASc* domain. FLIP-S has no caspase-like domain at all, so GO:0004197 is not even superficially plausible for it. Any retained annotation would have had to be isoform-qualified, and it is not.

**Alternative function for the dead site.** [PMID: 42237682](https://pubmed.ncbi.nlm.nih.gov/42237682/) proposes that the CASc* pocket acquired a new job, binding Fe2+ through an LYR triad that includes the tyrosine which replaced the catalytic cysteine. If it replicates, this changes the recommended replacement MF. It does not rescue GO:0004197.

---

## GO curation implications

All items below are **leads requiring curator verification**.

<i class="fa-solid fa-arrow-right"></i> **Primary action: GO:0004197 cysteine-type endopeptidase activity (MF), remove, or retain with the NOT qualifier.**

The PAINT IBA annotation should not stand as a positive MF assertion. Removal is the lower-risk lead. If the project's convention is to keep a record of a refuted inference rather than delete it, `NOT GO:0004197` is defensible here, because the loss is positively documented (both catalytic positions substituted, zero substrate contacts in the heterodimer structure, fixed across the ortholog group) rather than merely unobserved. The supporting reference for a NOT would be [PMID: 9217161](https://pubmed.ncbi.nlm.nih.gov/9217161/), with PDB 3H13 and 3H11 as structural support.

Because dyad loss is fixed in 105/106 orthologs, the same removal should be considered for CFLAR orthologs generally, and the propagating PANTHER family node should be revisited. The caspase family contains at least one pseudo-protease, so a family-wide catalysis inference is unsafe at that node.

<i class="fa-triangle-exclamation"></i> **Do not generalize upward.** Replacing the term with **GO:0008233 peptidase activity** or **GO:0140096 catalytic activity, acting on a protein** would carry the same error forward in weaker form. There is no evidence that c-FLIP hydrolyses peptide bonds by any mechanism.

### Decision table

| Term | Aspect | Lead action | Basis |
|---|---|---|---|
| GO:0004197 cysteine-type endopeptidase activity | MF | **REMOVE** (or retain as `NOT`) | Both catalytic residues substituted in 105/106 CFLAR orthologs; QACXG absent; zero CFLAR atoms within 4 Å of the substrate analogue in 3H11 |
| GO:0008233 peptidase activity, GO:0140096 | MF | **DO NOT ADD** as a generalization | Preserves the same error; no peptide bond hydrolysis documented by any mechanism |
| GO:0043028 cysteine-type endopeptidase regulator activity involved in apoptotic process | MF | **ADD** as the informative MF replacement | CASc* heterodimerizes with procaspase-8 and sets its activity; avoids the uninformative "protein binding" fallback |
| GO:0043027 cysteine-type endopeptidase inhibitor activity involved in apoptotic process | MF | **CONSIDER**, isoform-qualified to FLIP-S | FLIP-S lacks CASc* entirely and blocks procaspase-8 activation |
| GO:0043280 positive regulation of cysteine-type endopeptidase activity involved in apoptotic process | BP | **CONSIDER** for the FLIP-L heterodimer mode | procaspase-8:c-FLIPL "exhibits localized enzymatic activity and is preferentially an activator" |
| GO:0008198 ferrous iron binding | MF | **WATCH ITEM** only, do not curate yet | LYR triad in CASc* reported to bind Fe2+; single group, 2026, unreplicated |

**Keep the family statement separate from the activity statement.** c-FLIP genuinely belongs to peptidase family C14A by fold and by 32.5 percent identity over the protease domain, and UniProt records that similarity for both O15519 and Q14790. That justifies a sequence-similarity note in the review text. It does not justify an MF catalysis term.

---

## Limitations and knowledge gaps

<i class="fa-solid fa-circle-check"></i> **Resolved during this investigation**

- *Which chain the IETD-aldehyde contacts in 3H11.* All 8 residues within 4.0 Å are in caspase-8 chain B, zero in c-FLIP chain A. Provenance: `3H11_IETD_contacts_4A.csv`.
- *Cross-species conservation.* 105/106 CFLAR orthologs carry Tyr at the nucleophile position and 102/106 carry Arg at the base position, against 4/4 conservation in the CASP8/CASP10 controls. Provenance: `CFLAR_ortholog_catalytic_conservation.csv`.

<i class="fa-solid fa-circle-question"></i> **Open gaps that matter for curation**

1. **No direct negative enzymology on isolated recombinant c-FLIP CASc*.** Checked: repeated PubMed searches for c-FLIP protease assays returned regulation papers and the Boatright commentary, not an explicit "purified c-FLIP CASc* shows no activity on Ac-IETD-AFC" result. This matters because GO prefers a positive experimental basis for a NOT annotation.

2. **The basis of the existing PAINT annotation.** Checked: not retrievable from the supplied prompt, and the GO PAINT family tree and propagating node were not queried programmatically in this run. <i class="fa-triangle-exclamation"></i> This is a plain statement of what was not done, not an inference. It matters because the fix may belong upstream at the PANTHER node, where other pseudo-caspases could be mis-annotated the same way.

3. **The single ortholog outlier, A0A670HWS2 (*Podarcis muralis*).** Checked: an automatic TrEMBL entry named CFLAR that carries intact His, Cys and QACQG. A curator scanning orthologs will hit it and may read it as counter-evidence.

4. **Replication of the Fe2+-binding claim.** Checked: one 2026 paper, [PMID: 42237682](https://pubmed.ncbi.nlm.nih.gov/42237682/), single group. This matters only if a replacement MF for the CASc* domain is wanted beyond the regulator terms.

5. **Resolution of the 3H11 and 3H13 primary citation identifier.** Checked: the RCSB entry API returns the title, journal and year (Yu, Jeffrey and Shi, PNAS 2009) but no PMID and no DOI, and the PubMed tool in this run did not retrieve the paper. <i class="fa-triangle-exclamation"></i> No identifier is asserted here; the curator should resolve it manually.

**General limitations.** The ortholog set is drawn largely from automatic TrEMBL annotations, so species assignment is more reliable than isoform choice; a sequence labelled CFLAR in a given species may be any of several isoforms. The structural arguments read deposited models and inherit any modelling error in those depositions. Biopython was unavailable in the execution environment, so the alignment algorithms were implemented from scratch with a hardcoded BLOSUM62 matrix; this is why the global-versus-local register discrepancy was caught explicitly rather than hidden inside a library call. The PubMed search tool returned no results for long multi-term queries, so the literature sweep used short queries and may have missed papers that only long specific queries would reach.

---

## Proposed follow-up experiments and actions

Ordered by value for resolving the curation decision.

1. <i class="fa-solid fa-flask"></i> **Fluorogenic peptide hydrolysis on purified CASc*.** Ac-IETD-AFC and a wider tetrapeptide panel, with caspase-8 as positive control and caspase-8 C360A as negative control. A flat trace from CASc* at enzyme concentrations where caspase-8 saturates is the direct negative evidence that a GO NOT annotation wants. This is the single most useful missing experiment.

2. <i class="fa-solid fa-vial"></i> **Activity-based probe labelling of the heterodimer.** Apply a thiol-reactive caspase probe (biotin-VAD-fmk or an AOMK-based probe) to the reconstituted caspase-8:c-FLIP(L) heterodimer, pull down with streptavidin and blot for each subunit. Labelling of caspase-8 only, with no c-FLIP band, localizes the single active site in solution rather than in a crystal.

3. <i class="fa-solid fa-dna"></i> **Gain-of-function reversion.** Build c-FLIP Y360C, R315H and the double mutant and test for acquired peptidase activity. A negative result would show that dyad loss is not the only barrier and that the whole site is degenerate, which strengthens the removal case.

4. <i class="fa-solid fa-magnifying-glass"></i> **Query the PANTHER family node behind the IBA.** Identify which node propagates GO:0004197 and which other members are pseudo-proteases. If the node contains more than one, propose the fix at the node rather than per gene.

5. <i class="fa-solid fa-dna"></i> **Reciprocal-best-hit and synteny check for A0A670HWS2.** Cheap, and it closes the one apparent counter-example in the ortholog table before a curator trips over it.

### Curation leads with exact snippets to verify

| Reference | Exact snippet to verify | Use |
|---|---|---|
| [PMID: 9217161](https://pubmed.ncbi.nlm.nih.gov/9217161/) | "the long form, FLIP(L), contains in addition a caspase-like domain in which the active-centre cysteine residue is substituted by a tyrosine residue" | Primary citation for removing or NOT-ing GO:0004197 |
| [PMID: 26990987](https://pubmed.ncbi.nlm.nih.gov/26990987/) | "procaspase-8:c-FLIPL exhibits localized enzymatic activity and is preferentially an activator, promoting DED-mediated procaspase-8 oligomer assembly, whereas procaspase-8:c-FLIPS lacks activity and potently blocks procaspase-8 activation" | Primary support for isoform-qualified regulator terms (GO:0043028, GO:0043027, GO:0043280) |
| [PMID: 15317488](https://pubmed.ncbi.nlm.nih.gov/15317488/) | "the resulting heterodimer is enzymically active with a substrate specificity identical with that of the caspase-8 homodimer" | Explains why heterodimer activity is not CFLAR activity |
| [PMID: 42237682](https://pubmed.ncbi.nlm.nih.gov/42237682/) | "During evolution, c-FLIP diverged from its ancestral caspase-8 (Casp8) via amino acid substitutions at the active site of its protease domain, resulting in enzymatic inactivity and anti-apoptotic function." | Supporting; also the source of the Fe2+ watch item |
| [PMID: 42542455](https://pubmed.ncbi.nlm.nih.gov/42542455/) | "cFLIP, a catalytically inactive paralogue of caspase-8 (CASP8)" | Current field consensus statement |
| [PMID: 18250974](https://pubmed.ncbi.nlm.nih.gov/18250974/) | "two members of the caspase family caspase-8 and -10, and a pseudo-caspase termed c-FLIP" | Terminology support |
| UniProt O15519 | "The caspase domain lacks the active site residues involved in catalysis"; "Lacks enzymatic (caspase) activity (PubMed:9217161)" | Shows the curated entry already contradicts the PAINT MF term |
| PDB 3H13 (2.2 Å), 3H11 (1.9 Å) | Arg315 and Tyr360 in chain A; zero chain A contacts to the IETD-aldehyde | Structural evidence. Primary citation per RCSB is Yu, Jeffrey and Shi, PNAS 2009; identifier must be resolved manually |

### Questions for the curator

- Does the project prefer deletion of refuted IBA annotations, or `NOT` with a documented substitution? The evidence supports either, and the choice is a convention question rather than an evidence question.
- Should the fix be escalated to the PANTHER family node, given that PAINT propagated catalysis across a family containing at least one pseudo-protease?
- Should the replacement MF be isoform-qualified, given that FLIP-S lacks the CASc* domain entirely while FLIP-L has it?

---

## Provenance

All computational results in this report were executed, not estimated. Files written under `provenance/`:

| File | Contents |
|---|---|
| `CFLAR_catalytic_residue_table.csv` | Computed catalytic-residue comparison with the method used for each row |
| `CFLAR_GO0004197_evidence_matrix.csv` | Evidence matrix |
| `CFLAR_GO_decision_table.csv` | Per-term lead action, basis and references |
| `3H11_IETD_contacts_4A.csv` | Every residue within 4.0 Å of the substrate analogue, with chain, residue number and minimum distance |
| `CFLAR_ortholog_catalytic_conservation.csv` | 110 rows: accession, organism, residue at each catalytic position, pentapeptide, conservation flags |
| `plot_1.png` | Residue-level alignment of the His-Gly and QACXG blocks in the ungapped register |
| `plot_2.png` | Domain schematic, CASc versus CASc* |
| `plot_3.png` | Per-ortholog catalytic positions beside the 3H11 contact counts |
| `plot_4.png` | Conservation summary, CFLAR orthologs versus CASP8 and CASP10 controls |

Methods executed: UniProt REST fetches of Q14790 and O15519 and of 106 CFLAR plus 4 CASP8/CASP10 entries; hand-implemented Needleman-Wunsch and Smith-Waterman with BLOSUM62 and affine gaps (open -11, extend -1); regex scans for `QAC.G`; UniProt JSON feature and comment queries; an RCSB text search returning 17 entries mapped to O15519; direct parsing of ATOM and HETATM records from 3H13 and 3H11; full heavy-atom distance computation between the 3H11 inhibitor and all protein atoms; an exhaustive offset scan calibrating 3H11 chain B numbering to Q14790 (+15, 229/229 exact); and RCSB entry API queries for resolution and primary citation.


## Artifacts

- [OpenScientist final report](openscientist_artifacts/final_report.html)
- [OpenScientist final report](openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](openscientist_artifacts/provenance.json)
- [OpenScientist 3H11 IETD contacts 4A](openscientist_artifacts/provenance_3H11_IETD_contacts_4A.csv)
- [OpenScientist CFLAR GO0004197 evidence matrix](openscientist_artifacts/provenance_CFLAR_GO0004197_evidence_matrix.csv)
- [OpenScientist CFLAR GO decision table](openscientist_artifacts/provenance_CFLAR_GO_decision_table.csv)
- [OpenScientist CFLAR catalytic residue table](openscientist_artifacts/provenance_CFLAR_catalytic_residue_table.csv)
- [OpenScientist CFLAR ortholog catalytic conservation](openscientist_artifacts/provenance_CFLAR_ortholog_catalytic_conservation.csv)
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
| References checked | 7 |
| Resolved | 7 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 7 |
| On topic | 1 |
| Off topic | 0 |

All extracted references resolved successfully.