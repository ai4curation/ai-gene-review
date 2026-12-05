---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-11-28T21:49:35.083834'
end_time: '2026-11-28T23:14:41.377045'
duration_seconds: 5106.29
template_file: templates/gene_hypothesis_deep_research.md
template_variables:
  organism: human
  gene: RIGI
  gene_symbol: RIGI
  uniprot_accession: O95786
  taxon_id: NCBITaxon:9606
  taxon_label: Homo sapiens
  focus_type: free_text
  hypothesis_slug: hel2i-gate-sms2-variants
  hypothesis_text: 'The Singleton-Merten syndrome 2 substitutions in the RIG-I helicase
    insertion domain Hel2i (E510V, Q517H, D550A, D550Y; UniProt O95786 numbering)
    cause constitutive signalling by weakening the autoinhibitory Hel2i-CARD2 interface
    and Hel2i RNA proofreading contacts, a mechanism distinct from the ATPase-site
    substitutions C268F and E373A that trap RIG-I on self RNA by blocking ATP hydrolysis.
    Test with one decisive structural analysis: residue-level contacts of positions
    510, 517 and 550 in experimental RNA-bound human RIG-I structures and in the autoinhibited
    full-length state.'
  term_context: No specific term context supplied.
  reference_context: '- PMID:35580046

    - PMID:30047865

    - PMID:33495304'
  source_file: genes/human/RIGI/RIGI-ai-review.yaml
  source_selector: free-text
  source_context_yaml: "hypothesis: 'The Singleton-Merten syndrome 2 substitutions\
    \ in the RIG-I helicase insertion domain Hel2i\n  (E510V, Q517H, D550A, D550Y;\
    \ UniProt O95786 numbering) cause constitutive signalling by weakening the\n \
    \ autoinhibitory Hel2i-CARD2 interface and Hel2i RNA proofreading contacts, a\
    \ mechanism distinct from\n  the ATPase-site substitutions C268F and E373A that\
    \ trap RIG-I on self RNA by blocking ATP hydrolysis.\n  Test with one decisive\
    \ structural analysis: residue-level contacts of positions 510, 517 and 550 in\n\
    \  experimental RNA-bound human RIG-I structures and in the autoinhibited full-length\
    \ state.'\nfocus_type: free_text\ncontext: []\nreference_id:\n- PMID:35580046\n\
    - PMID:30047865\n- PMID:33495304"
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
    max_iterations: 3
    use_hypotheses: false
    investigation_mode: autonomous
    poll_interval: 30
    timeout: 7200
provider_instance_url: https://www.openscientist.io
provider_job_id: 0e0a5947-4b64-4964-9732-213bff6cf8c3
provider_job_url: https://www.openscientist.io/job/0e0a5947-4b64-4964-9732-213bff6cf8c3
run_metadata:
  job_id: 0e0a5947-4b64-4964-9732-213bff6cf8c3
citation_count: 11
reference_validation:
  total_references: 13
  verified: 12
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.077
  relevance_assessed: 12
  on_topic: 0
  unresolved_references:
  - PMID:25620203
  needs_review: true
  validator_version: 0.3.1rc1
artifact_count: 12
artifact_sources:
  openscientist_artifacts_zip: 12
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
- filename: provenance_provenance_GO_curation_decisions.csv
  path: openscientist_artifacts/provenance_provenance_GO_curation_decisions.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist GO curation decisions
- filename: provenance_provenance_RIGI_GO_annotations_quickgo.csv
  path: openscientist_artifacts/provenance_provenance_RIGI_GO_annotations_quickgo.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist RIGI GO annotations quickgo
- filename: provenance_provenance_evidence_matrix.csv
  path: openscientist_artifacts/provenance_provenance_evidence_matrix.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist evidence matrix
- filename: provenance_provenance_hel2i_CARD2_distance_4A2W.csv
  path: openscientist_artifacts/provenance_provenance_hel2i_CARD2_distance_4A2W.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist hel2i CARD2 distance 4A2W
- filename: provenance_provenance_hel2i_residue_RNA_contacts.csv
  path: openscientist_artifacts/provenance_provenance_hel2i_residue_RNA_contacts.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist hel2i residue RNA contacts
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
- **Gene directory:** RIGI
- **Gene symbol:** RIGI
- **UniProt accession:** O95786

## Focus

- **Focus type:** free_text
- **Hypothesis slug:** hel2i-gate-sms2-variants
- **Source file:** genes/human/RIGI/RIGI-ai-review.yaml
- **Source selector:** free-text

## Seed Hypothesis

The Singleton-Merten syndrome 2 substitutions in the RIG-I helicase insertion domain Hel2i (E510V, Q517H, D550A, D550Y; UniProt O95786 numbering) cause constitutive signalling by weakening the autoinhibitory Hel2i-CARD2 interface and Hel2i RNA proofreading contacts, a mechanism distinct from the ATPase-site substitutions C268F and E373A that trap RIG-I on self RNA by blocking ATP hydrolysis. Test with one decisive structural analysis: residue-level contacts of positions 510, 517 and 550 in experimental RNA-bound human RIG-I structures and in the autoinhibited full-length state.

## Term and Decision Context

No specific term context supplied.

## Reference Context

- PMID:35580046
- PMID:30047865
- PMID:33495304

## Source Context YAML

```yaml
hypothesis: 'The Singleton-Merten syndrome 2 substitutions in the RIG-I helicase insertion domain Hel2i
  (E510V, Q517H, D550A, D550Y; UniProt O95786 numbering) cause constitutive signalling by weakening the
  autoinhibitory Hel2i-CARD2 interface and Hel2i RNA proofreading contacts, a mechanism distinct from
  the ATPase-site substitutions C268F and E373A that trap RIG-I on self RNA by blocking ATP hydrolysis.
  Test with one decisive structural analysis: residue-level contacts of positions 510, 517 and 550 in
  experimental RNA-bound human RIG-I structures and in the autoinhibited full-length state.'
focus_type: free_text
context: []
reference_id:
- PMID:35580046
- PMID:30047865
- PMID:33495304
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

# Hel2i gating and the Singleton-Merten syndrome 2 alleles of human RIG-I

**Gene:** human RIGI (DDX58), UniProt O95786, NCBITaxon:9606
**Hypothesis slug:** `hel2i-gate-sms2-variants`
**Source file:** `genes/human/RIGI/RIGI-ai-review.yaml`
**Focus type:** free_text
**Reference context:** [PMID: 35580046](https://pubmed.ncbi.nlm.nih.gov/35580046/), [PMID: 30047865](https://pubmed.ncbi.nlm.nih.gov/30047865/), [PMID: 33495304](https://pubmed.ncbi.nlm.nih.gov/33495304/)

## Summary

The seed hypothesis is **partially supported**. Its two-cluster architecture is correct and its residue-level mechanism is too coarse.

The decisive structural analysis the hypothesis asked for was run end to end on deposited experimental coordinates. The claim that the Hel2i substitutions act by a mechanism spatially distinct from C268F and E373A holds with clear margins. In the human transition-state structure 5E3H (RIG-I with dsRNA, ADP, BeF3 and Mg) Cys268 sits 3.83 Å and Glu373 sits 3.08 Å from the nucleotide and Mg, while Glu510, Gln517 and Asp550 are 22.40, 28.22 and 25.62 Å away. Cα-Cα separations between the two groups run 34.2 to 50.1 Å, against 8.5 to 16.1 Å inside the Hel2i trio. A Hel2i gate also exists: in the only experimental autoinhibited full-length structure, duck RIG-I 4A2W, CARD2 (92-176) makes 38 residue pairs within 4.5 Å with Hel2i across 20 Hel2i positions.

What fails is the single shared mechanism for the four Hel2i alleles. The three positions split into three different situations. **E510** is a direct RNA reader: its carboxylate hydrogen bonds a ribose 2'-OH in 30 of 31 protein chains across 11 human RNA-bound structures, median minimum distance 2.55 Å, and it sits 10.17 Å from CARD2, so it cannot act on the autoinhibitory interface directly. **Q517** is at the interface but is its weakest member, a single contact at 4.44 Å ranked 20 of 20, and position 517 is histidine in 14 of 48 vertebrate orthologs, every one a rodent or lagomorph, so Q517H installs the rodent wild-type residue. **D550** contacts neither partner: 6.39 Å from RNA and 8.31 Å from CARD2, invariant across 48 orthologs and buried at 2.4% relative solvent accessibility. The authors of the 2025 D550Y case report reached the same negative conclusion from 4A2W independently and still measured loss of CARDs binding by co-immunoprecipitation, which places the D550 effect inside the Hel2i fold.

A fourth result reframes the hypothesis. The dominant residue of the CARD2-Hel2i interface is duck Arg108, which makes 51 atom pairs with Hel2i (minimum 2.40 Å), more than three times the next residue. Duck Arg108 is human Arg109, and DDX58 R109C is reported in five unrelated lupus nephritis families as a gain-of-function allele acting by reduced autoinhibition. The best-evidenced human allele that directly breaks the autoinhibitory interface sits on CARD2, not in Hel2i. For a curator, the practical consequence is that the Hel2i alleles should be sourced and described one at a time, and the phrase "weakening the autoinhibitory Hel2i-CARD2 interface and Hel2i RNA proofreading contacts" should be retained only as a pathway-level description, with the residue-level mechanism stated separately for each allele.

## Executive judgment

<i class="fa-scale-balanced"></i> **Verdict: partially supported.**

Three components of the hypothesis survive the structural test, two do not.

| Component of the seed hypothesis | Verdict | Basis |
|---|---|---|
| Hel2i alleles act by a mechanism distinct from the ATPase-site alleles | <i class="fa-circle-check"></i> Supported | C268 3.83 Å and E373 3.08 Å from ADP/BeF3/Mg in 5E3H; E510/Q517/D550 at 22.4-28.2 Å; 34.2-50.1 Å Cα-Cα between clusters |
| C268F and E373A act at the ATP site | <i class="fa-circle-check"></i> Supported | Nucleotide contacts above; [PMID: 25620203](https://pubmed.ncbi.nlm.nih.gov/25620203/) assigns both to ATP-binding motifs I and II; [PMID: 30047865](https://pubmed.ncbi.nlm.nih.gov/30047865/) shows C268F signals independently of ATP |
| Hel2i houses an RNA proofreading contact | <i class="fa-circle-check"></i> Supported, but only at E510 | E510 carboxylate to ribose O2' in 30/31 chains, median 2.55 Å |
| All four Hel2i substitutions weaken the Hel2i-CARD2 interface | <i class="fa-circle-xmark"></i> Refuted as stated | E510 is 10.17 Å and D550 is 8.31 Å from CARD2 in 4A2W; only Q517 contacts CARD2, as the weakest of 20 positions |
| All four Hel2i substitutions weaken Hel2i RNA proofreading contacts | <i class="fa-circle-xmark"></i> Refuted as stated | Q517 is 7.20 Å and D550 is 6.39 Å from RNA across 31 chains; neither ever comes within 5.3 Å |

The verdict is partially supported rather than refuted because every allele named is a genuine gain-of-function interferonopathy allele and the Hel2i gate is real and is supported by direct biophysics ([PMID: 35580046](https://pubmed.ncbi.nlm.nih.gov/35580046/), [PMID: 26612866](https://pubmed.ncbi.nlm.nih.gov/26612866/)). What fails is the assignment of one shared residue-level mechanism to four substitutions that occupy three distinct structural situations.

<i class="fa-triangle-exclamation"></i> **Most important caveats.** No experimental autoinhibited structure of human RIG-I exists; every statement about the human CARD2-Hel2i interface is transferred from a 3.7 Å duck model whose CARD2 side is only 20.0% identical to human. Q517H, D550A and D550Y have no ClinVar record. D550A and D550Y each rest on a single family or a single de novo case.

## Key findings

### Finding 1: E510 is the only Hel2i residue that touches RNA, and it reads the ribose 2'-OH

Heavy-atom contact analysis covered 11 experimental human RIG-I structures containing bound RNA (5E3H, 5F98, 5F9F, 5F9H, 6GPG, 6KYV, 7TNX, 7TO0, 8DVU, 9KTW, 9KU4), 31 protein chains in total. Glu510 makes a close approach to RNA in every chain: median minimum heavy-atom distance 2.55 Å, range 2.26 to 4.93 Å. The nearest RNA atom is a ribose 2'-hydroxyl oxygen (O2') in 30 of 31 chains; the single exception contacts C4' at 3.12 Å. The contact is made by the carboxylate oxygens OE1 and OE2, which is the chemistry expected for a hydrogen-bonded readout of a 2'-OH.

Gln517 and Asp550 never approach RNA. Gln517 has a median minimum distance of 7.20 Å (range 6.30 to 8.36 Å) and Asp550 a median of 6.39 Å (range 5.36 to 7.86 Å). Neither comes within 5.3 Å in any chain. The distant control Asp580 lies at a median 21.68 Å (range 19.98 to 23.38 Å).

Solvent accessibility was computed with a Shrake-Rupley implementation (1.4 Å probe, 256-point Fibonacci sphere) on RNA-bound 5F9F chain A: E510 4.9%, Q517 19.2%, D550 2.4%, D580 19.5%. In three further human helicase structures solved without an RNA contact at this site (2YKG, 4AY2, 3ZD7) E510 instead packs against Q507, K508, W512, I513, V514 and R546, so the carboxylate has a defined alternative partner set in the RNA-free state.

The 2'-OH is the chemical feature that distinguishes A-form RNA from DNA. E510 therefore implements, at the residue level, the duplex-discrimination duty that Lei et al. attribute to Hel2i: *"We showed that the mutations cause a loosened latch-gate engagement in apo RIG-I, which in turn gradually dampens its self RNA (Cap2 moiety:m7G cap and N1-2-2'-O-methylation RNA) proofreading ability, leading to increased immunopathy"* ([PMID: 35580046](https://pubmed.ncbi.nlm.nih.gov/35580046/)). Replacing Glu with Val removes both the hydrogen-bonding group and the charge at this position. The "Hel2i RNA proofreading contact" clause of the seed hypothesis applies specifically and only to E510.

{{figure:plot_1.png|caption=Scan of every Hel2i residue in two states. Left: minimum heavy-atom distance to bound RNA in the RNA-bound human structure 5F9F. Right: minimum heavy-atom distance to CARD2 in the autoinhibited full-length duck structure 4A2W, mapped to human numbering. Positions 510, 517 and 550 are marked. E510 is the RNA-proximal outlier; 517 falls inside the CARD2 contact band; 550 is in neither.}}

### Finding 2: Only Q517 reaches CARD2, and it is the weakest of 20 interface positions

The autoinhibited state was mapped on PDB 4A2W, duck RIG-I full length at 3.7 Å (UniProt D3TI84). Duck-to-human residue mapping used Needleman-Wunsch global alignment with BLOSUM62 and affine gaps (54.2% overall identity), giving a clean +1 offset through Hel2i: duck E511, Q518 and D551 correspond to human E510, Q517 and D550.

Contacts between CARD2 (92-176) and Hel2i (459-592) within 4.5 Å give 38 residue pairs over 20 Hel2i positions. In human numbering those positions are 517, 520, 521, 522, 523, 524, 528, 531, 535, 536, 539, 540, 543, 547, 570, 573, 574, 576, 577 and 578.

| Residue (human numbering) | Min distance to CARD2 (Å) | Interface status |
|---|---|---|
| Q517 | 4.44 | Yes, ranked 20 of 20, one pair, to duck CARD2 Thr112 |
| D580 (control) | 7.21 | No |
| D550 | 8.31 | No |
| E510 | 10.17 | No |

The strongest contacts in the interface are duck CARD2 Arg108 to Hel2i Glu532 at 2.43 Å and to Cys521 at 2.59 Å, and CARD2 Glu115 to Hel2i Lys548 at 2.68 Å. Q517 relative solvent accessibility drops from 19.2% in the RNA-bound open state (5F9F) to 3.2% when CARD2 is docked (4A2W), which identifies it as a position whose environment changes with gating. D550 forms a buried intra-Hel2i hydrogen-bond network with duck R547, K548, Y549, I554, I555 and Y567 (human R546, K547, Y548, I553, I554, Y566).

An inference made during iteration 1, that D550 orients K547 for a salt bridge to CARD2 Glu115, was withdrawn in iteration 2 and is reported here as a correction. Human and duck are only 20.0% identical across the CARD2 side of the interface, and duck Glu115 maps to human **Thr116**, so that specific salt bridge does not exist in human. The duck K548-E115 contact is real in duck and does not transfer.

{{figure:plot_2.png|caption=Three-panel summary of the decisive structural test. Left: minimum distance to bound RNA for E510, Q517, D550 and the control D580 across 31 protein chains in 11 human RNA-bound structures; E510 clusters at 2.5 Å with a ribose O2' as the nearest atom in 30 of 31 chains. Middle: scan of Hel2i residues 459-592 against CARD2 in 4A2W, red bars marking the 20 contact positions; Q517 is at 4.44 Å, D550 at 8.31 Å and E510 at 10.17 Å. Right: minimum distance to ADP, BeF3 and Mg in 5E3H; C268 and E373 are at 3.83 and 3.08 Å, the three Hel2i positions at 22 to 28 Å.}}

### Finding 3: No experimental autoinhibited human structure exists, and AlphaFold does not model the closed state

The RCSB search API returns 44 entries mapped to UniProt O95786: 2LWD, 2LWE, 2QFB, 2QFD, 2RMJ, 2YKG, 3LRN, 3LRR, 3NCU, 3OG8, 3ZD6, 3ZD7, 4AY2, 4BPB, 4NQK, 4ON9, 4P4H, 5E3H, 5F98, 5F9F, 5F9H, 6GPG, 6KYV, 7BAH, 7BAI, 7JL1, 7JL3, 7MK1, 7TNX-7TO2, 8DVR, 8DVS, 8DVU, 8G7T-8G7V, 8SCZ, 8SD0, 9KTW and 9KU4. None contains CARD2 packed on Hel2i. The human helicase structures are either CARD-deleted or RNA-bound in the open signalling conformation. Duck 4A2W is the only experimental autoinhibited full-length RIG-I.

AlphaFold adds nothing for this question. AF-O95786-F1 v6 has mean pLDDT 87.7 for CARD1, 86.9 for CARD2 and 87.2 for Hel2i, but 38.4 for the CARD-helicase linker 173-238. It places zero Hel2i residues within 4.5 Å of CARD2 and puts E510, Q517 and D550 at 25.2, 23.4 and 20.8 Å from CARD2. The model predicts the open arrangement, so it must not be cited as evidence for the closed-state interface.

Two human structures do bear directly on the competing ATPase mechanism: 6GPG (the SMS variant C268F bound to dsRNA) and 9KU4 (the E373A mutant with 5'p-RNA at 2.4 Å by cryo-EM, alongside wild-type 9KTW).

### Finding 4: Q517H installs the rodent wild-type residue; E510 and D550 are invariant

An anchored ungapped window scan of human RIG-I 505-560 against 48 vertebrate RIG-I orthologs retrieved from UniProt (window identity 35/56 to 56/56) gives a clear split.

| Position (human) | Conservation across 48 orthologs |
|---|---|
| E510 | Glu in 48/48 |
| D550 | Asp in 48/48 |
| Q517 | Gln in 34/48, **His in 14/48** |

Every histidine-carrying species is a rodent or lagomorph: *Mus musculus*, *Mus caroli*, *Cricetulus griseus*, *Mesocricetus auratus*, *Nannospalax galili*, *Cavia porcellus*, *Chinchilla lanigera*, *Octodon degus*, *Oryctolagus cuniculus*, *Lepus granatensis*, *Ictidomys tridecemlineatus*, *Marmota marmota*, *Urocitellus parryii* and *Sciurus vulgaris*. Manual verification of the human/mouse register confirms the alignment: human Q500 to mouse Q501, human E510 to mouse E511, human Q517 to mouse H518, human C520 to mouse C521. An earlier naive per-index comparison that reported mouse position 517 as valine was wrong, because mouse carries a one-residue insertion upstream; that error is recorded here as a correction.

The Singleton-Merten allele Q517H therefore substitutes the residue that is wild type in mouse and 13 other rodents and lagomorphs, which are not constitutively interferon-active. Position 517 is not under the absolute constraint that 510 and 550 are. Two practical consequences follow. A mouse knock-in of Q517H is a poor model, because mouse already carries histidine at the equivalent position. A curator should not describe position 517 as an evolutionarily constrained interface residue.

Interface-level conservation reinforces the asymmetry: the Hel2i side of the interface is 55.0% identical between human and duck and 75.0% between human and mouse, while the CARD2 side is 20.0% human/duck and 73.3% human/mouse.

### Finding 5: The dominant CARD2 anchor is R109, and its disease variant R109C is the true interface-disruption allele

Per-residue contact burden on the CARD2 side of the 4A2W interface (mean of chains A and B, 4.5 Å cut-off) is dominated by one residue.

| Duck CARD2 residue | Atom pairs with Hel2i | Minimum distance (Å) |
|---|---|---|
| Arg108 | 51 | 2.40 |
| Glu115 | 15.5 | 2.68 |
| Leu114 | 14.5 | - |
| Thr112 | 12.0 | 4.44 (to Q517) |
| Ala147 | 11.5 | - |

Duck Arg108 corresponds to human Arg109 (register duck K107-R108-I109-E110-A111-T112 against human K108-R109-L110-Q111-P112-E113), and arginine is present at this position in human, mouse and duck. Its Hel2i partners, duck Glu532 and Cys521, are human Glu531 and Cys520. Human RIGI p.Glu531Asp appears in ClinVar as a VUS.

Human genetics validates this computed map. *Clinical Implications of a New DDX58 Pathogenic Variant That Causes Lupus Nephritis due to RIG-I Hyperactivation* reports: *"The DDX58 R109C variant is a gain-of-function mutation, elevating type I IFN signaling due to reduced autoinhibition, which leads to RIG-I hyperactivation, increased RIG-I K63 ubiquitination, and MAVS aggregation"* ([PMID: 36261300](https://pubmed.ncbi.nlm.nih.gov/36261300/)). The one RIG-I disease variant that lands on a high-burden CARD2-Hel2i contact sits on CARD2. This sharpens the seed hypothesis: direct disruption of the autoinhibitory interface is a real RIG-I disease mechanism, and the allele that does it is R109C, with Q517 peripheral and D550 behind the interface.

### Finding 6: The ATPase and Hel2i clusters are 34 to 50 Å apart

In 5E3H, the human transition-state structure with dsRNA, ADP, BeF3 and Mg, minimum heavy-atom distances to the nucleotide and Mg are 3.83 Å for Cys268 and 3.08 Å for Glu373, against 22.40 Å for Glu510, 28.22 Å for Gln517 and 25.62 Å for Asp550.

| Pair | Cα-Cα distance (Å) |
|---|---|
| 268-510 | 42.8 |
| 268-517 | 50.1 |
| 268-550 | 41.2 |
| 373-510 | 34.2 |
| 373-517 | 39.6 |
| 373-550 | 34.5 |
| 510-550 | 8.5 |
| 510-517 | 11.1 |
| 517-550 | 16.1 |

In the C268F variant structure 6GPG no nucleotide is bound and the mutant Phe268 lies 18.30 Å from the nearest Mg, consistent with the pocket collapsing without ligand. These measurements confirm the structural prediction made in the original SMS2 report: *"Cys268 and Glu373 residues of DDX58 belong to ATP-binding motifs I and II, respectively, and these residues are predicted to be located closer to the ADP and RNA molecules than other nonpathogenic missense variants by protein structure analysis"* ([PMID: 25620203](https://pubmed.ncbi.nlm.nih.gov/25620203/)).

ClinVar germline classifications were retrieved by E-utilities. C268F is Pathogenic for Singleton-Merten syndrome 2, E373A is Pathogenic, E510V is Likely pathogenic, D580E is Benign/Likely benign and E510K is a VUS. Queries for `RIGI[gene] AND "Gln517His"`, `"Asp550Tyr"` and `"Asp550Ala"` returned zero records on this run. The evidence weight behind the six alleles is therefore uneven, and the three without ClinVar entries should be sourced individually.

### Finding 7: D550Y comes from one de novo case whose authors also place D550 off the interface

The PubMed record for [PMID: 41467011](https://pubmed.ncbi.nlm.nih.gov/41467011/) (*A novel pathogenic mutation of DDX58 causes Singleton-Merten syndrome*, Peng et al., Fundam Res 2025;5(6):3001-3004, doi 10.1016/j.fmre.2025.09.004) carries no abstract, so the full text was read from PMC12744616 by NCBI efetch (22,194 characters, 30 mentions of D550Y). It describes a single de novo p.Asp550Tyr case, absent from public databases and Chinese cohorts, with elevated IFN-β, NF-κB and ISRE luciferase activity with and without 2.5 µg/ml poly(I:C), increased K63-linked ubiquitination, increased oligomerisation, increased MAVS co-immunoprecipitation, greater CARD Thr170 dephosphorylation, an elevated PBMC interferon signature and suppression of that signature by a JAK inhibitor.

The paper's own structural statement matches the computation reported here: *"Although structural modeling based on duck RIG-I indicated that D550 is not located at the interface between the DEAD helicase domain and the CARDs domain (PDB accession 4a2w), the disrupted interaction between D550Y ΔCARD and WT CARDs was demonstrated by co-immunoprecipitation"*. The independent recomputation gives D550 at 8.31 Å from CARD2, versus Q517 at 4.44 Å and E510 at 10.17 Å.

D550 therefore acts on the gate indirectly. It is invariant, buried at 2.4% relative solvent accessibility, 8.3 Å behind the interface and 6.4 Å from RNA, so neither a direct CARD2 contact nor a direct RNA contact can explain D550Y or D550A. The co-immunoprecipitation result is real and must be transmitted through the Hel2i fold. The same paper lists the canonical SMS allele set as C268F, E373A, E510V and Q517H, and R109C for lupus nephritis, and it does not mention D550A, so D550A and D550Y come from two independent single-family reports that do not cite each other's allele.

### Finding 8: The current GO annotation set has no term for the autoinhibition gate

The QuickGO REST API (geneProductId UniProtKB:O95786, taxonId 9606) returned 199 annotation lines over 45 distinct terms: 13 molecular function, 24 biological process, 8 cellular component.

Molecular function terms with experimental support are GO:0003725 double-stranded RNA binding (IDA, IMP, TAS, IBA; 5 references), GO:0038187 pattern recognition receptor activity (IDA, 3 references), GO:0003727 single-stranded RNA binding (IMP, IBA), GO:0008270 zinc ion binding (IDA), GO:0031625 ubiquitin protein ligase binding (IPI), GO:0042802 identical protein binding (IPI) and GO:0005515 protein binding (IPI, 46 references). GO:0003724 RNA helicase activity and GO:0016887 ATP hydrolysis activity carry only IEA and IMP, and GO:0005524 ATP binding only IEA. No term in the set describes intramolecular autoinhibition, CARD release, or self versus non-self RNA discrimination.

Core biological process terms are GO:0039529 RIG-I signaling pathway (IDA, IMP), GO:0032728 positive regulation of interferon-beta production (IDA, IMP; 6 references) and GO:0002753 cytoplasmic pattern recognition receptor signaling pathway (IDA, TAS). Cellular component is dominated by GO:0005829 cytosol (IDA, TAS; 43 references), with single-reference IDA terms for GO:0005923 bicellular tight junction, GO:0032587 ruffle membrane, GO:0015629 actin cytoskeleton and GO:0005886 plasma membrane.

## Evidence matrix

| Citation | Evidence type | Stance | Claim tested | Key finding | Organism / assay context | Confidence and limitations |
|---|---|---|---|---|---|---|
| [PMID: 30047865](https://pubmed.ncbi.nlm.nih.gov/30047865/) (Lässig 2018) | Direct assay, biochemistry + cell signalling | <i class="fa-circle-check"></i> Supports (ATPase arm) | ATP hydrolysis removes RIG-I from self RNA; C268F signals ATP-independently | *"a different, mechanistically unexplained SMS variant, C268F, which is localized in the ATP-binding P-loop, can signal independently of ATP but is still dependent on RNA"* | Human RIG-I, in vitro and cells | High for C268F and E373A; silent on Hel2i alleles |
| [PMID: 35580046](https://pubmed.ncbi.nlm.nih.gov/35580046/) (Lei 2022) | Direct assay, HDX-MS + single-molecule magnetic tweezers | <i class="fa-circle-check"></i> Supports (gate arm) | Hel2i gates self RNA and stabilises CARD2 | *"the mutations cause a loosened latch-gate engagement in apo RIG-I, which in turn gradually dampens its self RNA ... proofreading ability"* | Human RIG-I, purified protein | High; conformational readout without a residue-level contact map |
| [PMID: 26612866](https://pubmed.ncbi.nlm.nih.gov/26612866/) (Ramanathan 2016) | Structural + biochemistry | <i class="fa-circle-check"></i> Supports (framework) | CARD2-Hel2i contact is an RNA-selectivity gate | *"RIG-I uses its autoinhibitory CARD2-Hel2i ... interface as a barrier to select against non-blunt ended dsRNAs"*; interface point mutations cut selectivity from ≈3000 to 750 | Human RIG-I | High for the framework; not variant-specific |
| [PMID: 33495304](https://pubmed.ncbi.nlm.nih.gov/33495304/) (Prasov 2022) | Mutant phenotype, human genetics + luciferase + scRNA-seq | <i class="fa-circle-check"></i> Supports (allele) | E510V is pathogenic and ligand-independent | *"a novel DDX58 variant c.1529A>T p.(Glu510Val) that segregates with disease in two families with SGMRT2"*; *"a dominant gain-of-function activator of interferon pathways in the absence of exogenous RNA ligands"* | Human families, HEK293, patient lesional skin | High for pathogenicity; no structural mechanism given |
| [PMID: 30574673](https://pubmed.ncbi.nlm.nih.gov/30574673/) (Ferreira 2019) | Mutant phenotype, human genetics + IFN promoter assay | <i class="fa-circle-check"></i> Supports (allele) | Q517H causes classic Singleton-Merten syndrome | *"a DDX58 autosomal dominant gain-of-function mutation, with constitutive upregulation of type I interferon"* | One human family, HEK293 with poly(I:C) | Moderate; single family, no structural mechanism |
| [PMID: 25620203](https://pubmed.ncbi.nlm.nih.gov/25620203/) (Jang 2015) | Mutant phenotype, human genetics + functional assay | <i class="fa-circle-check"></i> Supports (ATPase arm) | C268F and E373A lie in ATP-binding motifs I and II | *"Cys268 and Glu373 residues of DDX58 belong to ATP-binding motifs I and II"*; both confer constitutive activation | Human families, trabecular meshwork cells | High; the structural claim was a prediction, confirmed here on 5E3H |
| [PMID: 38752537](https://pubmed.ncbi.nlm.nih.gov/38752537/) (Huang 2024) | Mutant phenotype + cell biology | <i class="fa-scale-balanced"></i> Supports (allele), qualifies (phenotype) | D550A causes childhood glaucoma | *"a novel DDX58 variant (c.1649A>C [p.Asp550Ala]) in a family with childhood glaucoma"*; raised ISG and IFN-β; IFN-β raises intraocular pressure via RSAD2-dependent autophagy | One human family, human TM cells, mouse anterior chamber | Moderate; single family; the downstream mechanism is not RIG-I structural |
| [PMID: 41467011](https://pubmed.ncbi.nlm.nih.gov/41467011/) (Peng 2025) | Mutant phenotype, single case + cell assays | <i class="fa-scale-balanced"></i> Qualifies (mechanism) | D550Y disrupts the autoinhibitory conformation | Authors state D550 is not at the CARD-helicase interface in 4A2W, yet ΔCARD/CARDs co-IP is lost; raised IFN-β, NF-κB, ISRE reporters, K63 ubiquitination, oligomerisation, MAVS binding | Human de novo case, HEK293T, patient PBMC | Moderate; n=1; no PubMed abstract, text read from PMC12744616 |
| [PMID: 36261300](https://pubmed.ncbi.nlm.nih.gov/36261300/) (Peng 2023) | Mutant phenotype, human genetics + biochemistry + scRNA-seq | <i class="fa-lightbulb"></i> Competing | R109C raises type I IFN by reduced autoinhibition | *"The DDX58 R109C variant is a gain-of-function mutation, elevating type I IFN signaling due to reduced autoinhibition, which leads to RIG-I hyperactivation, increased RIG-I K63 ubiquitination, and MAVS aggregation"* | Five unrelated human lupus nephritis families, cells | High; the strongest human evidence for direct interface disruption, and it is a CARD2 residue |
| [PMID: 33119735](https://pubmed.ncbi.nlm.nih.gov/33119735/) (transgenic E373A mice) | Mutant phenotype, in vivo | <i class="fa-circle-check"></i> Supports (pathway outcome) | An SMS variant drives interferon-dependent disease in vivo | *"spontaneous development of psoriasis-like skin lesions as an SMS-like symptom in transgenic mice harboring one of the RIG-I SMS variants, E373A"*; tofacitinib improved the phenotype | Transgenic mouse skin | High for the pathway outcome; speaks to the ATPase allele, not to Hel2i |
| [PMID: 37342449](https://pubmed.ncbi.nlm.nih.gov/37342449/) (pediatric rheumatic cohort) | Database/cohort | <i class="fa-scale-balanced"></i> Qualifies (control) | D580E is a common non-pathogenic DDX58 variant | *"A common non-pathogenic variant p.D580E has been found in five children"* | 92 children with pediatric rheumatic disease | Moderate; supports the use of D580 as a negative control in the structural scans |
| This work | Computational, on deposited experimental coordinates | <i class="fa-scale-balanced"></i> Qualifies and partly refutes | Residue-level contacts of 510, 517 and 550 in RNA-bound and autoinhibited states | E510 reads a ribose 2'-OH in 30/31 chains at median 2.55 Å; Q517 is the weakest of 20 CARD2 contacts at 4.44 Å; D550 contacts neither (6.39 Å RNA, 8.31 Å CARD2); C268/E373 at 3.83/3.08 Å from ADP-BeF3-Mg | 11 human RNA-bound entries, 31 chains; duck 4A2W as the only autoinhibited proxy | 4A2W is 3.7 Å and duck, with 20.0% CARD2-side identity to human; contacts in the 3.5-4.5 Å band, including the single Q517 contact, are provisional |

## Mechanistic model

The evidence resolves one phenotype into three molecular routes. All six alleles converge on constitutive CARD release, K63 ubiquitination, MAVS engagement and type I interferon production, and they reach that endpoint from different starting points.

```dot
digraph rigi {
  rankdir=LR;
  "C268F\nE373A" -> "ATP site blocked\n3.1-3.8 A from ADP/Mg";
  "ATP site blocked\n3.1-3.8 A from ADP/Mg" -> "No hydrolysis-driven\nejection from self RNA";
  "No hydrolysis-driven\nejection from self RNA" -> "RIG-I trapped\non self RNA";

  "E510V" -> "Loss of ribose 2'-OH\nreadout (2.55 A)";
  "Loss of ribose 2'-OH\nreadout (2.55 A)" -> "Weaker A-form\ndiscrimination";
  "Weaker A-form\ndiscrimination" -> "RIG-I trapped\non self RNA";

  "Q517H" -> "Peripheral interface\nposition (4.44 A)";
  "D550A\nD550Y" -> "Hel2i fold\ndestabilised (8.3 A behind)";
  "Peripheral interface\nposition (4.44 A)" -> "Loosened CARD2-Hel2i\ngate";
  "Hel2i fold\ndestabilised (8.3 A behind)" -> "Loosened CARD2-Hel2i\ngate";

  "R109C\n(CARD2)" -> "Direct loss of the\ndominant interface anchor";
  "Direct loss of the\ndominant interface anchor" -> "Loosened CARD2-Hel2i\ngate";

  "RIG-I trapped\non self RNA" -> "Constitutive CARD release";
  "Loosened CARD2-Hel2i\ngate" -> "Constitutive CARD release";
  "Constitutive CARD release" -> "K63 ubiquitination\nat K172" -> "MAVS aggregation" -> "Type I IFN\nISG induction";
  "Type I IFN\nISG induction" -> "Singleton-Merten\nsyndrome 2";
  "Type I IFN\nISG induction" -> "Lupus nephritis" [style=dashed];
  "Type I IFN\nISG induction" -> "Juvenile glaucoma\nvia RSAD2 autophagy" [style=dashed];
}
```

**Mechanism A, ATP-dependent proofreading failure (C268F, E373A).** Both residues line the nucleotide pocket. Blocking hydrolysis prevents the ejection step that normally removes RIG-I from low-affinity self RNA. C268F signals independently of ATP while remaining RNA-dependent ([PMID: 30047865](https://pubmed.ncbi.nlm.nih.gov/30047865/)). Scope: ATPase cycle at the Hel1/Hel2 RecA interface.

**Mechanism B, loss of an RNA proofreading contact (E510V).** E510 is the only Hel2i position that touches RNA, and the contact is chemically specific to the ribose 2'-OH that distinguishes A-form RNA. E510 is buried at 4.9% RSA and invariant in 48 of 48 vertebrates. It is 10.17 Å from CARD2, so a direct interface effect is unavailable. Scope: duplex recognition by Hel2i, allele-specific to position 510.

**Mechanism C, indirect destabilisation of the closed state (Q517H, D550A, D550Y).** Q517 makes one 4.44 Å contact and changes burial from 19.2% to 3.2% on CARD2 docking, which identifies it as a position whose environment changes with gating. D550 contacts neither partner and sits inside the Hel2i fold. The measured readout is a shift in conformational equilibrium, which is what HDX-MS and magnetic tweezers detect ([PMID: 35580046](https://pubmed.ncbi.nlm.nih.gov/35580046/)) and what co-immunoprecipitation detects for D550Y ([PMID: 41467011](https://pubmed.ncbi.nlm.nih.gov/41467011/)). Scope: Hel2i fold stability.

**Mechanism D, direct interface disruption (R109C).** Human Arg109 is the dominant CARD2-side anchor, 51 atom pairs with Hel2i at 2.40 Å minimum. R109C is reported as gain-of-function by reduced autoinhibition in five families ([PMID: 36261300](https://pubmed.ncbi.nlm.nih.gov/36261300/)). This is the allele the seed hypothesis describes, and it is not in Hel2i.

The seed hypothesis statement that the Hel2i alleles act "by weakening the autoinhibitory Hel2i-CARD2 interface and Hel2i RNA proofreading contacts" is accurate as a description of the pathway-level outcome and inaccurate as a description of what each residue does.

## GO curation implications

<i class="fa-triangle-exclamation"></i> All of the following are **leads requiring curator verification**, not curated statements.

The hypothesis adds no new GO term. GO is not allele-aware, and the current set has no term for intramolecular autoinhibition or for self versus non-self RNA discrimination. What the structural result changes is which existing terms are core and which evidence lines should be strengthened.

### Molecular function

| GO ID | Term | Current evidence | Lead | Basis |
|---|---|---|---|---|
| GO:0003725 | double-stranded RNA binding | IDA, IMP, TAS, IBA (5 refs) | <i class="fa-circle-check"></i> Retain as core | E510 hydrogen bonds a ribose 2'-OH in 30/31 chains, median 2.55 Å. A-form 2'-OH readout is the structural content of this term for RIG-I |
| GO:0038187 | pattern recognition receptor activity | IDA (3 refs) | <i class="fa-circle-check"></i> Retain as core | Direct assay support |
| GO:0016887 | ATP hydrolysis activity | IEA, IMP only | <i class="fa-arrow-trend-up"></i> Retain as core, strengthen evidence | C268 3.83 Å and E373 3.08 Å from ADP/BeF3/Mg in 5E3H; [PMID: 30047865](https://pubmed.ncbi.nlm.nih.gov/30047865/) supplies direct biochemistry that would support an IDA line |
| GO:0003724 | RNA helicase activity | IEA, IMP only | <i class="fa-arrow-trend-up"></i> Retain, strengthen evidence | Same ATPase-site structural and biochemical support; no IDA line currently exists |
| GO:0003727 | single-stranded RNA binding | IMP, IBA | Retain, lower priority | Relevant to 5'ppp-ssRNA ends, not to the Hel2i gate |
| GO:0042802 | identical protein binding | IPI | Retain, pair with a BP oligomerisation term | D550Y ([PMID: 41467011](https://pubmed.ncbi.nlm.nih.gov/41467011/)) and R109C ([PMID: 36261300](https://pubmed.ncbi.nlm.nih.gov/36261300/)) both increase oligomerisation |
| GO:0031625 | ubiquitin protein ligase binding | IPI (3 refs) | Retain | Supports the K63/TRIM25 arm of the pathway |
| GO:0008270 | zinc ion binding | IDA, IBA | Retain | CTD zinc site |
| GO:0005515 | protein binding | IPI (46 refs) | <i class="fa-triangle-exclamation"></i> Non-core, uninformative | Not recommended as the mechanism-bearing term for this hypothesis |
| GO:0005525 | GTP binding | IMP, one reference | <i class="fa-circle-question"></i> Flag for curator review | Inconsistent with the ATPase-site structures; single-reference IMP |
| GO:0003690 | double-stranded DNA binding | IEA | <i class="fa-circle-question"></i> Flag for curator review | No structural support in any of the 44 O95786-mapped PDB entries |

### Biological process

| GO ID | Term | Current evidence | Lead |
|---|---|---|---|
| GO:0039529 | RIG-I signaling pathway | IDA, IMP | Retain as core |
| GO:0032728 | positive regulation of interferon-beta production | IDA, IMP (6 refs) | Retain as core; every SGMRT2 allele tested raises the IFN-β reporter |
| GO:0002753 | cytoplasmic pattern recognition receptor signaling pathway | IDA, TAS, IBA | Retain as core |
| GO:0032727 | positive regulation of interferon-alpha production | IDA, IMP | Retain |
| GO:0071360 | cellular response to exogenous dsRNA | IMP | Retain |
| GO:0030334 | regulation of cell migration | IDA, one reference | Non-core |
| GO:0032725 | positive regulation of GM-CSF production | IDA, one reference | Non-core |
| none exists | intramolecular autoinhibition; self versus non-self RNA discrimination | - | <i class="fa-circle-question"></i> **Gap.** The hypothesis cannot be expressed as a GO annotation. If a term is wanted, the closest existing option is negative regulation of RIG-I signaling pathway (GO:0039536) attributed to the CARD-helicase interface, which would be an unusual self-regulation annotation and should be discussed before being made |

### Cellular component

GO:0005829 cytosol (IDA, TAS; 43 references) and GO:0005737 cytoplasm are core. GO:1990904 ribonucleoprotein complex (IDA) is consistent with the RNA-bound filament state and can be retained. GO:0005923 bicellular tight junction, GO:0032587 ruffle membrane, GO:0015629 actin cytoskeleton and GO:0005886 plasma membrane each rest on a single IDA reference and should be marked non-core context rather than removed.

### Free-text review lead

The free-text hypothesis in `genes/human/RIGI/RIGI-ai-review.yaml` should be split. Retain the two-cluster statement as written for C268F and E373A versus the Hel2i group. Replace the single Hel2i clause with three allele-specific statements: E510V removes a direct ribose 2'-OH contact; Q517H perturbs a peripheral interface position that is the wild-type histidine in rodents; D550A and D550Y act through the Hel2i fold without contacting either RNA or CARD2. Add R109C as the documented example of direct interface disruption, with the note that it is on CARD2.

## Conflicts and alternatives

<i class="fa-scale-balanced"></i> **Conflict 1: Q517H is the rodent wild-type residue.** Histidine at the equivalent position is the consensus in 14 of 48 vertebrate orthologs, all rodents and lagomorphs, including *Mus musculus*. Mouse RIG-I is not constitutively active. Either the surrounding Hel2i sequence compensates (human/mouse Hel2i interface identity is 75.0%, so compensation is plausible and unproven), or the human phenotype depends on context beyond this one position. This weakens any claim that Q517H works by removing a conserved interface contact.

<i class="fa-triangle-exclamation"></i> **Conflict 2: the closed-state evidence is a duck protein at 3.7 Å.** None of the 44 PDB entries mapped to O95786 contains CARD2 packed on Hel2i. Human/duck identity is 54.2% overall and 20.0% across the CARD2 side of the interface. Residue-level transfer is reliable for the Hel2i side (55.0% identity, clean +1 register) and unreliable for the CARD2 side. The withdrawn D550-K547-Glu115 salt-bridge inference is a concrete example: duck Glu115 maps to human Thr116.

<i class="fa-circle-xmark"></i> **Conflict 3: AlphaFold cannot substitute.** AF-O95786-F1 v6 has mean pLDDT 87.7, 86.9 and 87.2 for CARD1, CARD2 and Hel2i, and 38.4 for the CARD-helicase linker (173-238). It places zero Hel2i residues within 4.5 Å of CARD2 and puts E510, Q517 and D550 at 25.2, 23.4 and 20.8 Å from CARD2. It predicts the open arrangement and is not interface evidence.

<i class="fa-lightbulb"></i> **Alternative 1: allele dosage on one shared equilibrium.** All six alleles could shift the same open/closed equilibrium by different amounts through different local perturbations, making the mechanisms above three routes to one biophysical endpoint. The graded "loosened latch-gate engagement" measured by Lei et al. ([PMID: 35580046](https://pubmed.ncbi.nlm.nih.gov/35580046/)) supports this reading at the conformational level.

<i class="fa-lightbulb"></i> **Alternative 2: the real interface allele is on CARD2.** If the curation goal is to annotate interface disruption in human disease, R109C is the better-evidenced example than any Hel2i substitution, with five unrelated families and an explicit mechanism statement ([PMID: 36261300](https://pubmed.ncbi.nlm.nih.gov/36261300/)).

<i class="fa-lightbulb"></i> **Alternative 3: tissue context drives the phenotype split.** D550A presents as isolated childhood glaucoma and acts on intraocular pressure through IFN-β-induced, RSAD2-dependent autophagy in trabecular meshwork cells ([PMID: 38752537](https://pubmed.ncbi.nlm.nih.gov/38752537/)), while E510V families range from glaucoma alone to severe systemic disease with interferon-stimulated gene induction restricted to lesional keratinocytes and fibroblasts ([PMID: 33495304](https://pubmed.ncbi.nlm.nih.gov/33495304/)). Phenotypic variation may track the responding cell type as much as the residue.

**Paralog and database checks.** No paralog confusion was detected: all structures used map to O95786 or to the duck orthologue D3TI84, and IFIH1/MDA5 variants were kept separate throughout. The one database carry-over risk flagged is GO:0003690 double-stranded DNA binding (IEA) on a cytosolic RNA sensor.

## Limitations and knowledge gaps

| Gap | What was checked | Why it matters | What would resolve it |
|---|---|---|---|
| <i class="fa-triangle-exclamation"></i> No human autoinhibited structure | RCSB search API over 44 O95786-mapped entries; AlphaFold AF-O95786-F1 v6 | Every human CARD2-Hel2i statement is transferred from a 3.7 Å duck model with 20.0% CARD2-side identity | Cryo-EM of human full-length RIG-I in the closed state, wild type and Q517H |
| <i class="fa-dna"></i> Three alleles absent from ClinVar | E-utilities queries `RIGI[gene] AND "Gln517His"`, `"Asp550Tyr"`, `"Asp550Ala"` returned zero records | Q517H, D550A and D550Y cannot be cited as a block with the ClinVar-classified alleles | Submission of the three variants with their family evidence |
| <i class="fa-book-open"></i> D550A and D550Y rest on single reports | PMC full text of PMID 41467011; abstract of PMID 38752537 | Two independent single-family reports that do not cite each other's allele | Additional families, or a joint functional comparison of D550A and D550Y |
| <i class="fa-vial"></i> No head-to-head assay of all six alleles | Literature search across the 13 papers reviewed | Cross-paper comparison mixes luciferase constructs, cell lines and stimulation conditions | One study measuring all six alleles with one readout in one cell line |
| <i class="fa-flask"></i> No RNA affinity or ATPase rate for E510V | Literature search | E510V has the cleanest structural prediction in the set and no biochemical test of it | Filter binding or EMSA plus steady-state ATPase on purified E510V |
| <i class="fa-circle-question"></i> Rodent tolerance of His517 untested | 48-ortholog alignment with manual register verification | Decides whether Q517H removes a contact or shifts an equilibrium on a human-specific background | Reverse substitution in mouse RIG-I and matched human cell assay |
| <i class="fa-triangle-exclamation"></i> Contacts in the 3.5-4.5 Å band are provisional | Contact map at 4.5 Å cut-off on a 3.7 Å structure | The single Q517-CARD2 contact at 4.44 Å is the weakest observation carrying mechanistic weight | Higher-resolution closed-state structure |
| <i class="fa-magnifying-glass"></i> Local `*-bioinformatics` analyses withheld | Not consulted by design | Results here are independent and have not been cross-checked against the repository's own analyses | Post-run comparison |

## Discriminating tests

| <i class="fa-flask"></i> Test | Prediction if the sub-mechanism is right | What it rules out |
|---|---|---|
| Filter binding or EMSA of purified E510V against blunt 5'ppp-dsRNA versus 2'-O-methylated RNA and DNA duplexes | E510V loses 2'-OH discrimination specifically: RNA affinity falls toward the DNA-duplex baseline, while Q517H and D550A are unchanged | If E510V binds RNA normally, mechanism B collapses and E510V joins mechanism C |
| Steady-state ATPase (kcat, KM for ATP) for all six alleles on the same RNA | C268F and E373A near zero; E510V, Q517H, D550A, D550Y near wild type | A shared ATPase defect would merge the two clusters |
| Limited proteolysis or HDX-MS of ΔCARD Hel2i for D550A and D550Y versus wild type | Increased deuterium uptake across the Hel2i fold, including segments 517-547 and 570-578, without a change localised to 550 alone | A purely local change would mean D550 acts through a contact that 4A2W does not resolve |
| Quantitative CARD-release assay (FRET, or the published magnetic-tweezers assay) across all six alleles in one run | Q517H and the D550 variants shift the open/closed equilibrium at zero RNA; E510V shifts it less at zero RNA and more with self RNA present | Separates an equilibrium shift from RNA-dependent release failure |
| Cryo-EM of human full-length autoinhibited RIG-I, wild type and Q517H | Resolves whether Q517 makes one contact or several in human, and identifies the human CARD2 partner (predicted Thr116) | Settles the duck-to-human transfer problem |
| Mouse RIG-I carrying the reverse substitution (His to Gln at the position equivalent to human 517), plus a human cell line carrying Q517H | If reverting mouse His to Gln changes nothing, the rodent-wild-type objection stands | Decides conflict 1 |
| Side-by-side co-IP of ΔCARD with CARDs for R109C, Q517H, D550Y and E510V | R109C and Q517H lose binding most; E510V least | Tests whether interface proximity predicts co-IP loss |

## Curation leads

<i class="fa-triangle-exclamation"></i> Leads requiring curator verification. Exact snippets to check are quoted.

1. **Q517H primary source.** [PMID: 30574673](https://pubmed.ncbi.nlm.nih.gov/30574673/), *DDX58 and Classic Singleton-Merten Syndrome*. Snippet: *"We demonstrate a DDX58 autosomal dominant gain-of-function mutation, with constitutive upregulation of type I interferon. DDX58 mutations may be associated with the classic features of Singleton-Merten syndrome including dental dysplasia, tendon rupture, and severe cardiac sequela."* A Europe PMC full-text search for "Gln517His" returns only this paper and PMID 33495304, so this is the probable first report.
2. **E510V primary source.** [PMID: 33495304](https://pubmed.ncbi.nlm.nih.gov/33495304/). Snippet: *"We have identified a novel DDX58 variant c.1529A>T p.(Glu510Val) that segregates with disease in two families with SGMRT2."*
3. **D550A primary source.** [PMID: 38752537](https://pubmed.ncbi.nlm.nih.gov/38752537/). Snippet: *"This study presented a novel DDX58 variant (c.1649A>C [p.Asp550Ala]) in a family with childhood glaucoma."*
4. **D550Y primary source and its structural caveat.** [PMID: 41467011](https://pubmed.ncbi.nlm.nih.gov/41467011/) (Peng et al., Fundam Res 2025;5(6):3001-3004, doi 10.1016/j.fmre.2025.09.004). The PubMed record carries no abstract; text was read from PMC12744616. Snippet to verify in the full text: *"Although structural modeling based on duck RIG-I indicated that D550 is not located at the interface between the DEAD helicase domain and the CARDs domain (PDB accession 4a2w), the disrupted interaction between D550Y ΔCARD and WT CARDs was demonstrated by co-immunoprecipitation"*. Second snippet: *"In this study, we identified a novel de novo variant in DDX58 (p.D550Y) in a patient with SMS."*
5. **ATPase-site alleles.** [PMID: 25620203](https://pubmed.ncbi.nlm.nih.gov/25620203/). Snippet: *"Cys268 and Glu373 residues of DDX58 belong to ATP-binding motifs I and II, respectively, and these residues are predicted to be located closer to the ADP and RNA molecules than other nonpathogenic missense variants by protein structure analysis."*
6. **Add R109C as the interface-disruption exemplar.** [PMID: 36261300](https://pubmed.ncbi.nlm.nih.gov/36261300/). Snippet: *"The DDX58 R109C variant is a gain-of-function mutation, elevating type I IFN signaling due to reduced autoinhibition, which leads to RIG-I hyperactivation, increased RIG-I K63 ubiquitination, and MAVS aggregation."* Pair with the structural lead that human Arg109 corresponds to duck Arg108, the largest single contributor to the 4A2W CARD2-Hel2i interface.
7. **Gating evidence citation.** [PMID: 35580046](https://pubmed.ncbi.nlm.nih.gov/35580046/), *A loosened gating mechanism of RIG-I leads to autoimmune disorders*. This is the primary biophysical support for Hel2i as a gate and should be attached to any mechanistic statement about Hel2i gating. Pair with [PMID: 26612866](https://pubmed.ncbi.nlm.nih.gov/26612866/) for the interface-as-barrier framework.
8. **GO terms to flag.** GO:0005525 GTP binding (IMP, one reference) and GO:0003690 double-stranded DNA binding (IEA). Neither is consistent with the nucleotide-pocket and RNA-binding structures examined here.
9. **Note the absent ClinVar records.** Q517H, D550A and D550Y returned no entries. Submission would improve downstream variant interpretation for SGMRT2.
10. **Suggested review question.** Should the free-text hypothesis be rewritten as four allele-specific mechanism statements plus one shared pathway-level outcome, with R109C added as the CARD2-side comparator?

## Methods and provenance

All structural analysis ran on deposited experimental coordinates fetched from `files.rcsb.org`, using hand-written parsers because Biopython is not available in the execution sandbox: fixed-column PDB parsing with altloc and hydrogen filtering, heavy-atom distance matrices with a 4.5 Å contact cut-off, Shrake-Rupley solvent accessibility with a 1.4 Å probe and a 256-point Fibonacci sphere against Tien et al.-style maximum ASA values, Needleman-Wunsch global alignment with BLOSUM62 and affine gaps for the human/duck mapping, and anchored ungapped window scanning for ortholog residue assignment across 48 vertebrate RIG-I sequences from UniProt.

Public resources used: UniProt REST (`rest.uniprot.org`), the RCSB search API v2 and data API, AlphaFold DB (`alphafold.ebi.ac.uk/api/prediction/O95786`, which returns the current v6 model; the hard-coded v4 filename returns HTTP 404), NCBI E-utilities for ClinVar, PubMed and PMC, Europe PMC search REST, and the QuickGO annotation and ontology REST endpoints.

Figures in `provenance/` were produced by the code that computed the numbers reported here. `plot_1.png` is the iteration-1 two-panel scan of all Hel2i residues against RNA (5F9F) and against CARD2 (4A2W). `plot_2.png` is the iteration-3 three-panel summary rerun from scratch: RNA distance distributions across 31 chains, the Hel2i scan against CARD2 in 4A2W, and ATPase-site versus Hel2i distances in 5E3H. Tables were written in the executor working directory as `evidence_matrix.csv`, `GO_curation_decisions.csv`, `RIGI_GO_annotations_quickgo.csv`, `hel2i_residue_RNA_contacts.csv` and `hel2i_CARD2_distance_4A2W.csv`; their contents are reproduced in full in the sections above.

Two results were corrected during the investigation and are reported as corrections rather than silently dropped. An initial claim that D550 orients K547 for a salt bridge to CARD2 Glu115 was withdrawn when human/duck CARD2-side identity turned out to be 20.0% and duck Glu115 mapped to human Thr116. An initial per-index human/mouse comparison that reported mouse position 517 as valine was wrong because mouse carries a one-residue insertion upstream, corrected by anchored window alignment to human Q517 / mouse H518.

The local `*-bioinformatics` analyses for this gene were withheld by design and were not consulted.


## Artifacts

- [OpenScientist final report](openscientist_artifacts/final_report.html)
- [OpenScientist final report](openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist GO curation decisions](openscientist_artifacts/provenance_provenance_GO_curation_decisions.csv)
- [OpenScientist RIGI GO annotations quickgo](openscientist_artifacts/provenance_provenance_RIGI_GO_annotations_quickgo.csv)
- [OpenScientist evidence matrix](openscientist_artifacts/provenance_provenance_evidence_matrix.csv)
- [OpenScientist hel2i CARD2 distance 4A2W](openscientist_artifacts/provenance_provenance_hel2i_CARD2_distance_4A2W.csv)
- [OpenScientist hel2i residue RNA contacts](openscientist_artifacts/provenance_provenance_hel2i_residue_RNA_contacts.csv)

## Reference Validation

Checked with `linkml-reference-validator` 0.3.1rc1.

| Outcome | Count |
| --- | --- |
| References checked | 13 |
| Resolved | 12 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| References weighed for topical relevance | 12 |
| On topic | 0 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:25620203` (9 mentions) - Identifier did not resolve to a record