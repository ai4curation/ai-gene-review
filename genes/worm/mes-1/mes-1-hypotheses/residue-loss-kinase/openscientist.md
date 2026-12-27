---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-10T08:13:29.024362'
end_time: '2026-12-10T08:43:36.786146'
duration_seconds: 1807.76
template_file: templates/gene_hypothesis_deep_research.md
template_variables:
  organism: worm
  gene: mes-1
  gene_symbol: mes-1
  uniprot_accession: G5EBL2
  taxon_id: NCBITaxon:6239
  taxon_label: Caenorhabditis elegans
  focus_type: function_assignment
  hypothesis_slug: residue-loss-kinase
  hypothesis_text: 'C. elegans MES-1 has protein serine/threonine kinase activity
    (GO:0004674), inherited by PAINT from a NEK-family kinase node. Single decisive
    analysis: align the MES-1 kinase domain with an active NEK kinase (human NEK9)
    and report only whether the glycine-rich loop, the VAIK lysine, the HRD catalytic
    aspartate and the DFG aspartate are conserved in MES-1. Do not survey the whole
    family.'
  term_context: '- Term: protein serine/threonine kinase activity (GO:0004674)'
  reference_context: '- PMID:11003841'
  source_file: genes/worm/mes-1/mes-1-ai-review.yaml
  source_selector: free-text
  source_context_yaml: "hypothesis: 'C. elegans MES-1 has protein serine/threonine\
    \ kinase activity (GO:0004674), inherited by\n  PAINT from a NEK-family kinase\
    \ node. Single decisive analysis: align the MES-1 kinase domain with an\n  active\
    \ NEK kinase (human NEK9) and report only whether the glycine-rich loop, the VAIK\
    \ lysine, the HRD\n  catalytic aspartate and the DFG aspartate are conserved in\
    \ MES-1. Do not survey the whole family.'\nfocus_type: function_assignment\nterm_id:\
    \ GO:0004674\nterm_label: protein serine/threonine kinase activity\ncontext: []\n\
    reference_id:\n- PMID:11003841"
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
provider_job_id: e65209b6-ee6b-4f5b-a716-5ab9ae1bab96
provider_job_url: https://www.openscientist.io/job/e65209b6-ee6b-4f5b-a716-5ab9ae1bab96
run_metadata:
  job_id: e65209b6-ee6b-4f5b-a716-5ab9ae1bab96
citation_count: 4
reference_validation:
  total_references: 4
  verified: 4
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 4
  on_topic: 1
  validator_version: 0.3.1rc1
artifact_count: 11
artifact_sources:
  openscientist_artifacts_zip: 11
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
- filename: provenance_mes1_go_decision_table.csv
  path: openscientist_artifacts/provenance_mes1_go_decision_table.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist mes1 go decision table
- filename: provenance_mes1_motif_table.csv
  path: openscientist_artifacts/provenance_mes1_motif_table.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist mes1 motif table
- filename: provenance_mes1_pocket_occlusion.csv
  path: openscientist_artifacts/provenance_mes1_pocket_occlusion.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist mes1 pocket occlusion
- filename: provenance_mes1_superposition_results.csv
  path: openscientist_artifacts/provenance_mes1_superposition_results.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist mes1 superposition results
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
- **Gene directory:** mes-1
- **Gene symbol:** mes-1
- **UniProt accession:** G5EBL2

## Focus

- **Focus type:** function_assignment
- **Hypothesis slug:** residue-loss-kinase
- **Source file:** genes/worm/mes-1/mes-1-ai-review.yaml
- **Source selector:** free-text

## Seed Hypothesis

C. elegans MES-1 has protein serine/threonine kinase activity (GO:0004674), inherited by PAINT from a NEK-family kinase node. Single decisive analysis: align the MES-1 kinase domain with an active NEK kinase (human NEK9) and report only whether the glycine-rich loop, the VAIK lysine, the HRD catalytic aspartate and the DFG aspartate are conserved in MES-1. Do not survey the whole family.

## Term and Decision Context

- Term: protein serine/threonine kinase activity (GO:0004674)

## Reference Context

- PMID:11003841

## Source Context YAML

```yaml
hypothesis: 'C. elegans MES-1 has protein serine/threonine kinase activity (GO:0004674), inherited by
  PAINT from a NEK-family kinase node. Single decisive analysis: align the MES-1 kinase domain with an
  active NEK kinase (human NEK9) and report only whether the glycine-rich loop, the VAIK lysine, the HRD
  catalytic aspartate and the DFG aspartate are conserved in MES-1. Do not survey the whole family.'
focus_type: function_assignment
term_id: GO:0004674
term_label: protein serine/threonine kinase activity
context: []
reference_id:
- PMID:11003841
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

# MES-1 (C. elegans, UniProt G5EBL2) and GO:0004674: hypothesis `residue-loss-kinase`

**Focus type:** function_assignment · **Term under test:** protein serine/threonine kinase activity (GO:0004674) · **Seed reference:** [PMID: 11003841](https://pubmed.ncbi.nlm.nih.gov/11003841/) · **Source file:** `genes/worm/mes-1/mes-1-ai-review.yaml`

---

## Summary

<i class="fa-solid fa-circle-xmark"></i> **Verdict: refuted.** C. elegans MES-1 does not have protein serine/threonine kinase activity. The seed hypothesis asked for one decisive analysis: align the MES-1 kinase domain with an active NEK kinase and report whether the glycine-rich loop, the VAIK lysine, the HRD catalytic aspartate and the DFG aspartate are conserved. Three of the four are gone. Only the β3 VAIK lysine survives.

Aligning the MES-1 kinase domain (residues 656-966) against the human NEK9 kinase domain (Q8TD19, residues 52-308) with Smith-Waterman and Needleman-Wunsch (BLOSUM62, affine gaps open 11 / extend 1) gives a C-lobe local alignment of score 121 over 93 MES-1 residues (815-907) at 31.3 % identity and 51.5 % positives, which fixes the register of the catalytic loop and the DFG motif independently of the global alignment (241 aligned columns, 24.1 % identity). In that register the HRD catalytic aspartate NEK9 D176 aligns to **MES-1 R832** (`HRDIKTLN181` becomes `HTRVTTLN837`), and the DFG aspartate NEK9 D194 aligns to **MES-1 N860** (`KLGDYGLAK` becomes `KLGNFGFAV`). A regular-expression scan for `G.G..G` returns **zero hits** across the whole MES-1 cytoplasmic region (492-966); the β1-β2 segment 656-690 (`HNFNERIEKQAYWLMATVVDVVRRELYSLK`) contains no glycine at all. The β3 lysine K685 is retained and forms a 2.60 Å salt bridge to E701 in the AlphaFold model AF-G5EBL2-F1-v6.

Because the glycine-rich loop call rested on motif absence inside the gap-rich N-lobe part of a 24 %-identity alignment, it was re-tested structurally. The MES-1 AlphaFold model superposes onto ADP/Mg-bound human NEK7 (PDB 2WQN chain A) at **85 Cα pairs, 1.29 Å RMSD**, so MES-1 has a genuine bilobal kinase fold. The nucleotide site inside that fold is filled: **16 MES-1 side-chain heavy atoms overlap the ADP within 2.0 Å, against 0** for an apo NEK7 (2WQM) control superposed onto the same ligand (257 pairs, 0.30 Å RMSD). The occluding residues are W668 (closest atom 0.53 Å), M670 (0.97 Å), Q665 (1.67 Å), I737 (1.66 Å) and Y667 (2.12 Å). W668, Y667, M670 and Q665 sit exactly where the glycine-rich loop belongs. A tryptophan indole occupies the adenine pocket.

The computational result agrees with the paper the seed hypothesis itself cites. [PMID: 11003841](https://pubmed.ncbi.nlm.nih.gov/11003841/) states that MES-1 "lacks several residues conserved in all kinases and therefore is predicted not to have kinase activity", and UniProt G5EBL2 carries the DOMAIN comment "The protein kinase domain is predicted to be catalytically inactive" (ECO:0000255, PROSITE-ProRule PRU00159). GO:0004674 should be **removed**, not generalized to GO:0004672 or GO:0016301, which carry the same unsupported claim at lower resolution. GO:0005524 (ATP binding) should **not** be offered as a fallback, because the pocket is occluded rather than merely imperfect.

---

## Executive judgment

| Item | Call |
|---|---|
| Verdict on GO:0004674 for MES-1 | <i class="fa-solid fa-circle-xmark"></i> **Refuted** |
| Glycine-rich loop (GxGxxG) | **Lost.** Zero matches in 492-966; no glycine at all in 656-690 |
| β3 VAIK lysine | **Retained.** K685, salt bridge to E701 at 2.60 Å |
| HRD catalytic aspartate | **Lost.** D176 (NEK9) aligns to R832 (Asp to Arg) |
| DFG aspartate | **Lost.** D194 (NEK9) aligns to N860 (Asp to Asn) |
| Kinase fold present | **Yes.** 85 Cα pairs at 1.29 Å RMSD onto NEK7 2WQN |
| Nucleotide pocket open | **No.** 16 side-chain atoms overlap ADP < 2.0 Å, vs 0 for apo control |
| Likely origin of the annotation | PAINT/IBA propagation from a NEK node; PANTHER PTHR44535:SF1 is labelled "SERINE_THREONINE-PROTEIN KINASE NEK9" |

The reasoning is cumulative and does not rest on any single motif. Loss of the HRD aspartate removes the catalytic base that deprotonates the substrate hydroxyl. Loss of the DFG aspartate removes the carboxylate that chelates Mg²⁺-ATP. Absence of the glycine-rich loop removes the phosphate-positioning element, and the structural analysis shows the space is filled by bulky side chains rather than simply unoccupied. The retained K685-E701 pair is a fold-stabilising remnant and does not confer catalysis on its own.

<i class="fa-solid fa-triangle-exclamation"></i> **Most important caveats.** No in vitro kinase assay on purified MES-1 has been published, so the negative call is ISS/IC-grade inference from sequence and structure, not an experimental negative. The occlusion count is an upper bound, because AlphaFold side-chain rotamers in an apo model can in principle rearrange on ligand binding. Motif absence alone is not decisive for the G-loop: NEK7's own loop is `G41-R42-G43-Q44-F45-S46`, with a serine at the third glycine position, and NEK7 is fully active. The MES-1 call rests on complete glycine absence across 656-690 together with steric occlusion.

---

## Key findings

### Finding 1: three of the four catalytic elements are absent

<i class="fa-solid fa-dna"></i> The comparison the seed hypothesis requested was run twice, locally and globally, so the register of each motif could be checked against an independent alignment. The Smith-Waterman local alignment of the C-lobe (score 121, MES-1 815-907 against NEK9 159-247, 99 columns, 31.3 % identity, 51.5 % positives) anchors the catalytic loop and the DFG motif without depending on how the gap-rich N-lobe aligns. The Needleman-Wunsch global alignment over the full domain gives 327 columns, 241 aligned positions and 24.1 % identity, which is within the normal range for a divergent kinase-fold pair and is low enough that N-lobe assignments need independent support.

**Glycine-rich loop: lost.** NEK9 carries `L58-GRGAFG64-EA`. A scan for `G.G..G` returns no hit anywhere in residues 492-966, and the β1-β2 region 656-690 (`HNFNERIEKQAYWLMATVVDVVRRELYSLK`) has no glycine residue at any position. This is a stronger statement than "the motif is degenerate". The segment that should carry the phosphate-binding loop has no glycine to give it the required backbone flexibility.

**β3 VAIK lysine: retained.** MES-1 K685 sits in the context `Y-S-L-K685-V` and is annotated as a binding site by UniProt via PROSITE-ProRule PRU00159. In AF-G5EBL2-F1-v6 its NZ atom forms a 2.60 Å salt bridge with E701 OE2, the αC glutamate equivalent, with local mean pLDDT 88.9-93. An earlier reading of the global alignment placed the β3 lysine at K700 instead; the AlphaFold geometry settles this in favour of K685 (K685 NZ to N860 CG = 4.4 Å, K700 NZ to N860 CG = 12.4 Å).

**HRD catalytic aspartate: lost.** NEK9 `H174-R175-D176` within `HRDIKTLN181` aligns to MES-1 `H830-T831-R832` within `HTRVTTLN837`. The proton-accepting aspartate is an arginine. The catalytic-loop lysine NEK9 K178 is replaced by T834. The downstream catalytic-loop asparagine NEK9 N181 is conserved as MES-1 N837, so part of the loop architecture survives while its chemistry does not.

**DFG aspartate: lost.** NEK9 `D194-Y195-G196` within `LIKLGDYGLAKK` aligns to MES-1 `V-V-K856-L-G-N860-F861-G862-F-A-V`. The Mg²⁺-chelating aspartate is an asparagine. The glycine of DFG is present as G862, so the motif position is structurally recognisable with the catalytic carboxylate swapped for an amide.

AlphaFold geometry across the pseudo-active site (mean pLDDT 89-90 over residues 825-845 and 855-870) gives K685 NZ to N860 OD1 = 3.33 Å and K685 NZ to R832 CZ = 10.2 Å. The fold is a recognisable bilobal kinase with an intact β3 Lys-αC Glu pair, and both aspartates that perform phosphotransfer and metal coordination are absent.

{{figure:plot_1.png|caption=Left: the four catalytic elements of MES-1 compared with human NEK9, from Smith-Waterman and Needleman-Wunsch alignments of the kinase domains (BLOSUM62, gap open 11, extend 1). The glycine-rich loop, the HRD aspartate and the DFG aspartate are all absent; only the beta3 lysine K685 is retained. Right: distances measured in the AlphaFold model AF-G5EBL2-F1-v6, showing the intact K685-E701 salt bridge at 2.60 A beside an active site that has lost both catalytic carboxylates.}}

### Finding 2: the nucleotide pocket is sterically occluded, in a controlled comparison

<i class="fa-solid fa-microscope"></i> The one weak point in the sequence-only argument was that the G-loop call sat in the least reliable part of the alignment. The structural test removes that dependence. The MES-1 AlphaFold model was superposed onto chain A of ADP/Mg-bound human NEK7 (PDB 2WQN). Correspondence came from a Smith-Waterman alignment of MES-1 656-966 against the deposited 2WQN chain A sequence (score 93, 118 Cα pairs, MES-1 815-961 to NEK7 144-296, 35.6 % identity), and the fit used Kabsch superposition with iterative outlier trimming. The final core is **85 Cα pairs at 1.29 Å RMSD**. MES-1 has a real protein kinase fold.

The control matters as much as the test. Superposing apo NEK7 (PDB 2WQM) onto 2WQN by the same procedure gives 257 Cα pairs at 0.30 Å RMSD, and calibrates how many steric overlaps an apo structure produces against a ligand taken from a holo structure by construction.

| Side-chain heavy atoms overlapping an ADP atom | MES-1 (AF model) | Apo NEK7 2WQM (control) |
|---|---|---|
| within 2.0 Å | **16** | **0** |
| within 2.5 Å | 21 | 1 (K63 NZ at 2.26 Å, the β3 lysine, expected) |
| within 3.0 Å | 28 | 3 |

The occluding MES-1 residues, with closest-atom distance and local pLDDT: W668 (CZ3, 0.53 Å, pLDDT 88), M670 (CE, 0.97 Å, pLDDT 85), I737 (CD1, 1.66 Å, pLDDT 93), Q665 (OE1, 1.67 Å, pLDDT 62) and Y667 (CD2, 2.12 Å, pLDDT 85). Four of the five (W668, Y667, M670, Q665) lie in the β1-β2 region that carries the glycine-rich loop in active kinases. Q665 is the one residue of the set with modest local confidence.

Catalytic positions after superposition, measured as closest approach to ADP:

| Element | NEK7 crystal (2WQN) | MES-1 superposed | Reading |
|---|---|---|---|
| β3 lysine | K63 NZ, 3.28 Å | K685 NZ, 2.56 Å | position retained |
| Glycine-rich loop | G43 CA, 2.87 Å | W668 NE1, 1.32 Å | position filled by a tryptophan indole |
| HRD aspartate | D161 OD1, 8.80 Å | R832 CZ, 5.49 Å | chemistry lost |
| DFG aspartate | D179 OD1, 3.59 Å | N860 OD1, 2.62 Å | position retained, chemistry lost |
| Catalytic-loop asparagine | N166 ND2, 6.54 Å | N837 ND2, 7.22 Å | retained |

NEK7 motif numbering was verified against the deposited chain A sequence rather than assumed: `IGRGQFSEV` at 40, `VALKK` at 60 giving K63, `MHRDIKPANV` at 158 giving D161 and N166, and `VKLGD` at 175 giving D179. An initial assumption of D159/N164 was wrong and produced "atom not present" errors, which is how the error was caught.

Because the apo control superposed onto the same ligand produces zero overlaps below 2.0 Å, the 16 overlaps seen for MES-1 are a property of the MES-1 model, not an artifact of comparing an apo model against a holo ligand. MES-1 has a kinase fold with a closed cleft, two missing catalytic carboxylates and no phosphate-binding loop.

{{figure:plot_2.png|caption=Left: side-chain heavy atoms overlapping the NEK7-bound ADP at 2.0, 2.5 and 3.0 A cutoffs, for the superposed MES-1 AlphaFold model and for the apo NEK7 2WQM control fitted onto the same ligand. The control gives 0 overlaps below 2.0 A where MES-1 gives 16. Right: per-residue closest approach to ADP for the elements tested, with the occluding beta1-beta2 cluster (W668, Y667, M670, Q665) in red, the retained beta3 lysine K685 in green, and the asparagine at the DFG position in amber.}}

### Finding 3: the characterized function of MES-1 is a localized membrane cue upstream of SRC-1

<i class="fa-solid fa-circle-check"></i> UniProt G5EBL2 describes a single-pass type I membrane protein: signal peptide 1-19, extracellular domain 20-470, transmembrane helix 471-491, cytoplasmic domain 492-966 with the degenerate kinase domain at 656-966, and six N-linked glycosylation sites in the ectodomain (N62, N126, N183, N214, N251, N372). The DOMAIN comment reads "The protein kinase domain is predicted to be catalytically inactive" (ECO:0000255, PROSITE-ProRule PRU00159).

The experimental work maps onto cell-cell contact signalling. [PMID: 11003841](https://pubmed.ncbi.nlm.nih.gov/11003841/) reports that MES-1 "is present in four- to 24-cell embryos, where it is localized in a crescent at the junction between the germline cell and its neighboring gut cell", at the EMS/P2 (4-cell), P3/E (12-cell) and P4/Ep (26-cell) contacts, and in the membrane of isolated germline blastomeres. [PMID: 7555722](https://pubmed.ncbi.nlm.nih.gov/7555722/) describes the loss-of-function phenotype: "P0 and P1 undergo apparently normal unequal divisions and cytoplasmic partitioning, but P2 (in some embryos) and P3 (in most embryos) display defects in cleavage asymmetry and fail to partition lineage-specific components to only one daughter cell", with P4 transformed into a muscle precursor that generates up to 20 body muscle cells. [PMID: 27086039](https://pubmed.ncbi.nlm.nih.gov/27086039/) places MES-1 in a module with a catalytically active partner: "The extracellular signal MES-1/SRC-1 has been shown to induce polarity reversal, but the detailed mechanism remains elusive."

The allelic evidence points the same way. The two missense alleles recorded by UniProt, q367 (residue 89) and q222 (residue 441), both fall in the extracellular domain. No characterized loss-of-function lesion maps into the pseudokinase domain, so there is no allele-level evidence that the kinase domain carries catalytic function.

---

## Mechanistic model

MES-1 is a single-pass transmembrane protein whose ectodomain marks the germline-gut cell contact and whose cytoplasmic pseudokinase domain works as a scaffold. The kinase activity in the pathway comes from SRC-1. The downstream readouts (spindle orientation, P-granule partitioning, endoderm induction, the P4-to-muscle transformation in mutants) are cellular consequences of a spatially restricted cue, several steps removed from any molecular activity that would justify an MF catalytic term.

```dot
digraph mes1 {
  rankdir=LR;
  "MES-1 ectodomain\nat germline/gut contact" -> "MES-1 cytoplasmic\npseudokinase domain";
  "MES-1 cytoplasmic\npseudokinase domain" -> "SRC-1 tyrosine kinase\n(the catalytic step)";
  "SRC-1 tyrosine kinase\n(the catalytic step)" -> "Local tyrosine\nphosphorylation at contact";
  "Local tyrosine\nphosphorylation at contact" -> "Spindle orientation\nin P2, P3, P4";
  "Local tyrosine\nphosphorylation at contact" -> "P-granule partitioning\nto one daughter";
  "Spindle orientation\nin P2, P3, P4" -> "mes-1 mutant:\nP4 to muscle,\nup to 20 muscle cells";
  "P-granule partitioning\nto one daughter" -> "mes-1 mutant:\nP4 to muscle,\nup to 20 muscle cells";
  "MES-1 cytoplasmic\npseudokinase domain" -> "No phosphotransfer:\nno G-loop, R832, N860,\npocket filled by W668" [style=dashed];
}
```

The dashed link records what the analysis rules out. Within the MES-1 kinase fold there is no glycine-rich loop, the HRD aspartate is an arginine, the DFG aspartate is an asparagine, and the nucleotide cleft is filled.

### Element-by-element summary

| Catalytic element | NEK9 (active) | MES-1 | Status | Functional consequence |
|---|---|---|---|---|
| Glycine-rich loop | `L58-GRGAFG64-EA` | no glycine in 656-690 | <i class="fa-solid fa-circle-xmark"></i> lost | No phosphate-positioning loop; position filled by W668/Y667/M670 |
| β3 VAIK lysine | K81 | K685, `Y-S-L-K685-V` | <i class="fa-solid fa-circle-check"></i> retained | Salt bridge to E701 at 2.60 Å; stabilises the fold |
| Catalytic-loop lysine | K178 | T834 | <i class="fa-solid fa-circle-xmark"></i> lost | No transition-state stabilisation |
| HRD aspartate | D176 in `HRDIKTLN181` | R832 in `HTRVTTLN837` | <i class="fa-solid fa-circle-xmark"></i> lost | No catalytic base for the substrate hydroxyl |
| Catalytic-loop asparagine | N181 | N837 | <i class="fa-solid fa-circle-check"></i> retained | Architecture only, no catalysis without the HRD Asp |
| DFG aspartate | D194 in `KLGDYGLAK` | N860 in `KLGNFGFAV` | <i class="fa-solid fa-circle-xmark"></i> lost | No Mg²⁺ chelation |

---

## Evidence base

| Citation | Evidence type | Stance | Claim tested | Key finding | Context | Confidence and limitations |
|---|---|---|---|---|---|---|
| [PMID: 11003841](https://pubmed.ncbi.nlm.nih.gov/11003841/) | Primary, sequence analysis reported in the paper | <i class="fa-solid fa-circle-xmark"></i> Refutes | MES-1 has kinase activity | MES-1 "lacks several residues conserved in all kinases and therefore is predicted not to have kinase activity" | C. elegans embryo; cloning and sequence analysis | High relevance. This is the reference the seed hypothesis cites. The statement is a prediction in the paper, not an enzyme assay |
| [PMID: 11003841](https://pubmed.ncbi.nlm.nih.gov/11003841/) | Localization (immunofluorescence) | Qualifies | Where MES-1 acts | MES-1 "is present in four- to 24-cell embryos, where it is localized in a crescent at the junction between the germline cell and its neighboring gut cell" | 4- to 24-cell C. elegans embryos | High. Supports a CC term at the cell-cell contact; silent on catalysis |
| [PMID: 7555722](https://pubmed.ncbi.nlm.nih.gov/7555722/) | Mutant phenotype | Qualifies | What loss of MES-1 does | P2 and P3 "display defects in cleavage asymmetry and fail to partition lineage-specific components to only one daughter cell"; P4 becomes a muscle precursor | C. elegans germline blastomeres | High for the BP term. A polarity and asymmetric-division defect is a cellular outcome, not evidence of a kinase reaction |
| [PMID: 27086039](https://pubmed.ncbi.nlm.nih.gov/27086039/) | Primary, signalling genetics | <i class="fa-solid fa-scale-balanced"></i> Competing interpretation | Which protein supplies the kinase activity | "The extracellular signal MES-1/SRC-1 has been shown to induce polarity reversal, but the detailed mechanism remains elusive" | C. elegans early embryo | Moderate-high. Places the catalytic step in SRC-1 with MES-1 upstream |
| [PMID: 15470638](https://pubmed.ncbi.nlm.nih.gov/15470638/) | Comparative embryology | Background | Conservation of the germline polarity reversal | "We found that a C. elegans mutant in the mes-1 gene shows a similar deviation" in the reversal of germline cleavage polarity seen across Rhabditis species | C. elegans and three Rhabditis species | Low direct weight. Orientation only; bears on the BP, not on catalysis |
| This work, alignment | Structural/evolutionary, computational | <i class="fa-solid fa-circle-xmark"></i> Refutes | Are the four catalytic elements conserved | G-loop absent (0 `G.G..G` hits in 492-966, no Gly in 656-690); D176 to R832; D194 to N860; K685 retained | MES-1 656-966 vs NEK9 52-308; SW score 121 at 31.3 % identity over the C-lobe; NW 241 columns at 24.1 % | High for the C-lobe calls, anchored by the local alignment. The N-lobe call needed the structural check |
| This work, AlphaFold geometry | Computational, structure model | <i class="fa-solid fa-circle-xmark"></i> Refutes | Is the active site assembled | K685 NZ to E701 OE2 = 2.60 Å (intact pair), K685 NZ to N860 OD1 = 3.33 Å, K685 NZ to R832 CZ = 10.2 Å | AF-G5EBL2-F1-v6, local mean pLDDT 89-90 | High. Predicted model, not an experimental structure |
| This work, superposition with control | Computational, structure comparison | <i class="fa-solid fa-circle-xmark"></i> Refutes | Can MES-1 bind a nucleotide | Fold real (85 Cα pairs, 1.29 Å RMSD onto 2WQN); pocket occluded (16 side-chain atoms within 2.0 Å of ADP, vs 0 for apo NEK7 2WQM at 257 pairs / 0.30 Å) | MES-1 AF model vs PDB 2WQN and 2WQM chain A | High, because the apo control calibrates the comparison. Rotamer caveat: the overlap count is an upper bound |
| UniProt G5EBL2 | Database, rule-based | <i class="fa-solid fa-circle-xmark"></i> Refutes | Is the kinase domain active | DOMAIN comment: "The protein kinase domain is predicted to be catalytically inactive" (ECO:0000255, PROSITE-ProRule PRU00159) | Database record | Moderate. Rule-based (ECO:0000255), independent in method from the alignment above but not in underlying logic |
| UniProt G5EBL2 variants | Database, allelic | Qualifies | Does the kinase domain carry function | q367 (residue 89) and q222 (residue 441) are both in the ectodomain (20-470) | C. elegans alleles | Moderate. Absence of a kinase-domain allele is weak evidence, since the allele set is small |

Four papers were reviewed. Three bear directly on the question ([PMID: 11003841](https://pubmed.ncbi.nlm.nih.gov/11003841/), [PMID: 7555722](https://pubmed.ncbi.nlm.nih.gov/7555722/), [PMID: 27086039](https://pubmed.ncbi.nlm.nih.gov/27086039/)); the fourth ([PMID: 15470638](https://pubmed.ncbi.nlm.nih.gov/15470638/)) is comparative embryology that mentions the mes-1 mutant in the context of germline cleavage polarity across nematode species and carries no weight on the catalytic question. No paper found reports an enzyme assay on MES-1, in either direction.

---

## GO curation implications

All items below are **leads requiring curator verification**.

**1. Remove GO:0004674 (protein serine/threonine kinase activity).** The PAINT/IBA inheritance from a NEK-family node is paralog over-annotation. Three of the four catalytic elements are absent and the nucleotide cleft is occluded.

**2. Do not generalize.** GO:0004672 (protein kinase activity) and GO:0016301 (kinase activity) carry the same unsupported claim at lower resolution. Generalizing would preserve the error in a form that is harder to audit.

**3. Do not substitute GO:0005524 (ATP binding) as a fallback.** This is firmer than the position after iteration 1, which had ATP binding merely unsupported. The superposition argues against it: the adenine and ribose positions are filled by W668, Y667 and M670, with 16 side-chain overlaps under 2.0 Å against 0 for the apo control. If GO:0005524 appears on MES-1 propagated from PRU00159 positional feature transfer onto K685, it should be removed on the same grounds.

**4. Put the supported evidence in CC and BP.** Plasma membrane and the germline-gut cell contact for CC, supported by the IDA immunolocalization in [PMID: 11003841](https://pubmed.ncbi.nlm.nih.gov/11003841/). Asymmetric cell division and germ-plasm / P-granule partitioning for BP, supported by the IMP phenotype in [PMID: 7555722](https://pubmed.ncbi.nlm.nih.gov/7555722/).

**5. Treat the kinase domain as a non-catalytic module.** If the curation model allows it, a pseudokinase or protein-kinase-domain-containing descriptor with an explicit "predicted catalytically inactive" qualifier carries the structural information without asserting activity.

**6. Avoid "protein binding" as the final MF.** The informative statement available is the CC and BP pair plus the pseudokinase qualifier, which is more specific than GO:0005515 and does not require a named partner.

A machine-readable version of these calls is saved as `provenance/mes1_go_decision_table.csv` (9 rows: term_id, term_label, aspect, current_evidence, proposed_action, rationale).

---

## Mechanistic scope

The immediate molecular activity under test is phosphotransfer from ATP to a serine or threonine hydroxyl on a substrate protein, catalysed by the MES-1 cytoplasmic domain. That activity requires four things in place: a glycine-rich loop to position the phosphates, the β3 lysine to orient the α and β phosphates, the HRD aspartate to deprotonate the substrate hydroxyl, and the DFG aspartate to chelate Mg²⁺. MES-1 has the second of these.

Everything else attributed to mes-1 sits downstream. Spindle orientation in P2, P3 and P4, partitioning of germ granules to a single daughter, endoderm induction at the EMS/P2 contact, and the transformation of P4 into a muscle precursor generating up to 20 body muscle cells are all cellular and developmental outcomes read out from loss of function. They fit MES-1 acting as a spatially restricted membrane cue and give no information about whether MES-1 itself catalyses a reaction. The catalytic step in that pathway is attributed to SRC-1 ([PMID: 27086039](https://pubmed.ncbi.nlm.nih.gov/27086039/)).

The distinction matters for curation because the strength of the mes-1 mutant phenotype can otherwise be mistaken for strength of evidence for the MF term. A dramatic loss-of-function phenotype is evidence about a BP.

---

## Conflicts and alternatives

**Database carry-over is the most likely source of the annotation.** PANTHER family PTHR44535, subfamily SF1, is labelled "SERINE_THREONINE-PROTEIN KINASE NEK9". A PAINT annotation propagated from a node carrying that label assigns GO:0004674 to every member, including pseudokinase members, unless a curator explicitly blocks the branch. This is the standard pseudokinase failure mode in family-based annotation.

**The "receptor tyrosine kinase-like" description is a second route to confusion.** [PMID: 11003841](https://pubmed.ncbi.nlm.nih.gov/11003841/) describes MES-1 as resembling a receptor tyrosine kinase, which in a title or a summary field reads as an activity claim. The same abstract also states the protein is predicted not to have kinase activity. A curator reading the title alone and a curator reading the abstract reach opposite conclusions.

**PROSITE positional feature transfer.** PRU00159 annotates K685 as a binding site. A positional feature on an otherwise degenerate domain can seed ATP-binding and kinase-activity annotations even when the rule's own DOMAIN-level comment says the domain is inactive. The UniProt record contains both statements.

**Pseudokinases can retain nucleotide binding without catalysis.** This is the most serious alternative to a flat removal, and is why the controlled occlusion analysis was run. Several pseudokinases (CASK, STRADα, HER3) bind ATP by non-canonical means despite missing catalytic residues. The MES-1 result does not support that alternative here: the pocket is filled, with 16 overlaps under 2.0 Å against 0 for the apo control.

**One self-correction against over-reading.** NEK7's own glycine-rich loop reads `G41-R42-G43-Q44-F45-S46`, with a serine where the third glycine of GxGxxG would be, and NEK7 is catalytically active. A strict GxGxxG regular expression therefore produces false negatives on real kinases. The MES-1 conclusion does not rest on that expression; it rests on the complete absence of glycine across 656-690 together with the steric result.

**A paralog survey was run and is excluded from the conclusion.** A 50-member scan of PANTHER PTHR44535 nematode entries was executed but returned inconclusive orthology assignments. It is reported here as run and set aside, both because the seed hypothesis said "do not survey the whole family" and because its result does not bear on the four-element test.

**NEK7 2WQN is in an αC-out conformation,** with the NEK7 αC glutamate 13.88 Å from the ADP. The αC comparison was therefore not used to draw any conclusion. Only the four elements the seed hypothesis named, plus the direct steric measurement, carry the verdict.

---

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> The central limitation is that no enzyme assay on MES-1 has been published, so the verdict is a prediction, however well supported. The structural evidence comes from an AlphaFold model rather than an experimental structure, and apo-model side-chain rotamers could in principle rearrange on binding, which makes the 16-atom overlap an upper bound on the true occlusion. The sequence identity between MES-1 and NEK9 over the kinase domain is 24.1 %, low enough that individual alignment columns in the N-lobe are unreliable on their own, which is why the structural test was run. The UniProt "predicted to be catalytically inactive" comment is rule-based (ECO:0000255) and shares its underlying logic with the alignment presented here, so the two are not fully independent.

### Specific gaps

<i class="fa-solid fa-circle-question"></i> **1. No in vitro kinase assay on MES-1 exists.** Checked by PubMed searching around MES-1, kinase activity and SRC-1. This matters because every statement that MES-1 is catalytically dead is inference from sequence and structure (ISS/IC), not an experimental negative. Resolved by an in vitro kinase assay on the purified cytoplasmic domain (492-966) with myelin basic protein and γ-³²P-ATP, alongside a catalytically dead control.

<i class="fa-solid fa-circle-question"></i> **2. Rotamer flexibility of the occluding cluster.** Checked by measuring closest-approach distances from the AlphaFold apo model with an apo NEK7 control for calibration. This matters because if W668, Y667 and M670 can swing out, the cleft could open and weak nucleotide binding would not be excluded. Resolved by side-chain repacking or a short molecular-dynamics run with a nucleotide present, or by an experimental structure of the MES-1 cytoplasmic domain.

<i class="fa-solid fa-circle-question"></i> **3. No allele in the pseudokinase domain.** Checked against the UniProt variant set, where q367 (residue 89) and q222 (residue 441) both fall in the ectodomain. This matters because a domain-specific allele would test whether the cytoplasmic domain is required at all, independent of catalysis. Resolved by CRISPR deletion of 656-966 or a K685M substitution, scored for the P-granule partitioning and P4 fate phenotypes.

<i class="fa-solid fa-circle-check"></i> **4. Whether the kinase fold is real (resolved).** The superposition answers this: 85 Cα pairs at 1.29 Å RMSD onto NEK7 2WQN. MES-1 has a genuine bilobal kinase fold. This matters because a scaffold function depends on the fold being intact even when catalysis is lost.

<i class="fa-solid fa-circle-question"></i> **5. What the cytoplasmic domain binds.** No interaction dataset was queried for the pseudokinase domain specifically. This matters because a named partner would support a more informative MF term than the CC and BP pair. Resolved by immunoprecipitation of the cytoplasmic domain from embryo extract with mass spectrometry, or by a targeted test of a direct MES-1/SRC-1 interaction.

---

## Discriminating tests and proposed follow-up

<i class="fa-solid fa-flask"></i> **1. In vitro kinase assay on the purified MES-1 cytoplasmic domain.** Express residues 492-966, test against generic substrates (myelin basic protein, histone H1) and for autophosphorylation, with an active NEK as a positive control. This is the single assay that would convert the prediction into an experimental result and change the evidence code from ISS/IC to IDA.

<i class="fa-solid fa-circle-check"></i> ~~**2. Structural superposition onto an ATP-bound NEK.**~~ Done in iteration 2. The MES-1 model superposes at 85 Cα pairs / 1.29 Å RMSD onto 2WQN with 16 side-chain overlaps against the ADP, versus 0 for the apo 2WQM control.

<i class="fa-solid fa-vial"></i> **3. Nucleotide binding by a label-free method.** Differential scanning fluorimetry or ITC on the purified cytoplasmic domain with ATP and with a type-I kinase inhibitor. A flat thermal shift would confirm the occluded pocket experimentally and close gap 2 without needing a crystal structure.

<i class="fa-solid fa-dna"></i> **4. Separation-of-function alleles.** CRISPR K685M (removes the one retained catalytic element) and a 656-966 domain deletion, scored on P-granule partitioning in P3 and on P4 fate. If K685M is phenotypically wild type while the domain deletion is not, the domain works as a scaffold and the residue works only as a fold stabiliser.

<i class="fa-solid fa-magnifying-glass"></i> **5. Audit the PAINT branch.** Check whether other PTHR44535 members with the same residue losses also carry GO:0004674. If so, the fix belongs at the PAINT node, not only on the MES-1 record, and the same correction applies across the family.

<i class="fa-solid fa-microscope"></i> **6. Computational step with the best return.** A short molecular-dynamics or side-chain repacking run on the MES-1 kinase domain with and without a docked nucleotide, to bound the rotamer caveat on the occlusion result. This is the only remaining analysis that can be done without new wet-lab work.

---

## Curation leads

All items here require curator verification.

**Action change.** The current action on GO:0004674 is blinded in the supplied context. The lead is: remove GO:0004674, and do not replace it with GO:0004672, GO:0016301 or GO:0005524. Record the reason as pseudokinase residue loss confirmed by structural occlusion, citing [PMID: 11003841](https://pubmed.ncbi.nlm.nih.gov/11003841/) and the computed provenance below.

**Candidate references with exact snippets to verify.**

| PMID | Snippet to verify against the abstract | Use |
|---|---|---|
| 11003841 | "This paper shows that mes-1 encodes a receptor tyrosine kinase-like protein, though it lacks several residues conserved in all kinases and therefore is predicted not to have kinase activity." | Direct support for removing the MF catalytic term |
| 11003841 | "Immunolocalization analysis shows that MES-1 is present in four- to 24-cell embryos, where it is localized in a crescent at the junction between the germline cell and its neighboring gut cell." | Support for a CC term at the cell-cell contact, IDA |
| 7555722 | "mes-1 embryos display a premature and progressive loss of polarity in these divisions: P0 and P1 undergo apparently normal unequal divisions and cytoplasmic partitioning, but P2 (in some embryos) and P3 (in most embryos) display defects in cleavage asymmetry and fail to partition lineage-specific components to only one daughter cell." | Support for BP terms on asymmetric division and germ-plasm partitioning, IMP |
| 27086039 | "The extracellular signal MES-1/SRC-1 has been shown to induce polarity reversal, but the detailed mechanism remains elusive." | Places the catalytic step in SRC-1, with MES-1 upstream |

**Candidate GO terms.** CC: plasma membrane and a cell-cell contact term covering the germline-gut junction, from the IDA in PMID:11003841. BP: asymmetric cell division and germ-plasm / P-granule partitioning, from the IMP in PMID:7555722. MF: no catalytic term supported; a pseudokinase or inactive-protein-kinase-domain descriptor if the model permits one.

**Suggested questions for the curator.** Does the GO record carry GO:0005524 propagated from PRU00159 onto K685, and if so should it be removed on the same evidence? Is the GO:0004674 annotation traceable to PANTHER PTHR44535:SF1, and should the correction be applied at the PAINT node? Should the review note that the title of PMID:11003841 ("resembles receptor tyrosine kinases") conflicts with the body of its own abstract, since that is a likely source of repeated error?

**Suggested experiments.** The in vitro kinase assay and the DSF nucleotide-binding test above are the two that would convert the current ISS/IC call into experimental evidence.

---

## Provenance artifacts

Executed code and its outputs were saved rather than drawn:

| File | Contents |
|---|---|
| `provenance/plot_1.png`, `plot_1.json` | Four-motif comparison table and AlphaFold active-site distances |
| `provenance/plot_2.png`, `plot_2.json` | Controlled occlusion counts (MES-1 vs apo NEK7) and per-residue closest approach to ADP |
| `provenance/mes1_motif_table.csv` | Motif conservation table, 5 rows |
| `provenance/mes1_superposition_results.csv` | Per-element distances to ADP for the NEK7 crystal and for superposed MES-1 |
| `provenance/mes1_pocket_occlusion.csv` | `cutoff_A,MES1_sidechain_atoms_overlapping_ADP,apo_NEK7_2WQM_control` = 2.0,16,0 / 2.5,21,1 / 3.0,28,3 |
| `provenance/mes1_go_decision_table.csv` | 9 rows: term_id, term_label, aspect, current_evidence, proposed_action, rationale |
| `provenance/iter1_transcript.json` | Iteration 1 transcript |

**Tools that could not be reached, stated plainly.** Host-side network access is blocked: `curl` to AlphaFold DB returned HTTP 403 and wrote two 134-byte junk files, which were deleted. All network fetches were done inside the code executor with `requests`; `urllib.request` is not an allowed import there, and biopython is not available, so the Smith-Waterman, Needleman-Wunsch and Kabsch routines were written by hand in numpy. The AlphaFold v4 URL returns 404; the API reports `latestVersion: 6`, and AF-G5EBL2-F1-model_v6.pdb was used. The PubMed search tool returned "No papers found" for several well-formed queries, including one exact paper title; PMID:11003841 was eventually retrieved with the query "Berkowitz Strome 2000 Development MES-1 germline gut cells receptor tyrosine kinase". Local `*-bioinformatics` analyses in the repository were withheld by design and were not consulted.

---

## Closing assessment

What makes the verdict firm despite the absence of an enzyme assay is convergence across four lines that fail in different ways: the sequence alignment (HRD Asp to Arg at R832, DFG Asp to Asn at N860, no glycine anywhere in 656-690), the controlled structural superposition (pocket occluded, 16 overlaps against 0 for the apo NEK7 control), the rule-based UniProt and PROSITE call, and the explicit statement in [PMID: 11003841](https://pubmed.ncbi.nlm.nih.gov/11003841/), the paper the seed hypothesis itself cites. For a curator, the practical consequence is that GO:0004674 on MES-1 can be removed without waiting for an enzyme assay, and that the same correction is likely to apply to other PTHR44535 members carrying the PAINT-inherited term.


## Artifacts

- [OpenScientist final report](openscientist_artifacts/final_report.html)
- [OpenScientist final report](openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](openscientist_artifacts/provenance.json)
- [OpenScientist mes1 go decision table](openscientist_artifacts/provenance_mes1_go_decision_table.csv)
- [OpenScientist mes1 motif table](openscientist_artifacts/provenance_mes1_motif_table.csv)
- [OpenScientist mes1 pocket occlusion](openscientist_artifacts/provenance_mes1_pocket_occlusion.csv)
- [OpenScientist mes1 superposition results](openscientist_artifacts/provenance_mes1_superposition_results.csv)
- [OpenScientist plot 1](openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](openscientist_artifacts/provenance_plot_2.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.3.1rc1.

| Outcome | Count |
| --- | --- |
| References checked | 4 |
| Resolved | 4 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 4 |
| On topic | 1 |
| Off topic | 0 |

All extracted references resolved successfully.