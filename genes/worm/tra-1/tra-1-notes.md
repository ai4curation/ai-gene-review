# tra-1 — draft review notes

Date: 2026-12-12
Gene: tra-1 (WBGene00006604, Y47D3A.6), Caenorhabditis elegans
Protein: Sex-determining transformer protein 1, UniProtKB P34708 (TRA1_CAEEL)
Isoforms: TRA-1A / isoform a, 1,110 aa (P34708-1); TRA-1B / isoform b, 288 aa (P34708-2)

## Why tra-1

- Checked ai4curation/ai-gene-review `genes/worm/` on 2026-12-12: 492 worm gene
  directories listed, tra-1 not among them. Direct lookup of
  `genes/worm/tra-1` also returned not found.
- Terminal global regulator of somatic sex determination; GLI-family
  C2H2 zinc-finger transcription factor.
- Connects to already-reviewed worm genes fem-1 and egl-1.

## Core biology (standalone summary)

TRA-1A is active in XX hermaphrodites and directs female/hermaphrodite
somatic development primarily by repressing male-promoting genes, including
mab-3 and dmd-3 (male tail / sexual differentiation), ceh-30 and egl-1
(sex-specific neuronal cell death). In the germ line it represses fog-1 and
fog-3, promoting oogenesis; relief of that repression permits spermatogenesis.
TRA-1 binds a GLI-like nonamer DNA motif; ChIP-seq found 184 binding sites in
C. elegans, many tissue- and stage-specific, including feedback sites at its
own locus and at upstream sex-determination genes.

Regulation is post-translational and spatial, not just transcriptional:
FEM-1/FEM-2/FEM-3 with CUL-2 ubiquitylate TRA-1 for proteasomal degradation
in XO males; TRA-2 interacts with TRA-1; nuclear TRA-1 is higher in
hermaphrodite intestine/germ line than in males and is controlled in part by
CRM1-dependent nuclear export involving binding to tra-2 mRNA 3' UTR.

## Annotation issues to check in the full review

1. Activator vs repressor. Mammalian GLI proteins are often activators, and
   UniProt-style summaries can imply activation (e.g. fog-3 activation "by
   similarity"). In C. elegans the validated direct targets above are
   repressed by TRA-1A. Any GO annotation to DNA-binding transcription
   activator activity (GO:0001228) for P34708 should be scrutinised; the
   defensible molecular function is DNA-binding transcription repressor
   activity, RNA polymerase II-specific (GO:0001227), plus sequence-specific
   DNA binding.
2. Isoform blurring. Almost all functional evidence is for TRA-1A (1,110 aa).
   TRA-1B (288 aa) shares the zinc-finger region but lacks most of the
   C-terminal regulatory sequence. Annotations should not silently transfer
   TRA-1A repression / degradation / export behaviour to isoform b.
3. Location. "Nucleus" alone misses regulated cytoplasmic pool and export;
   "cytoplasm" alone misses chromatin binding. Both, with the sex/tissue
   conditionality noted, is more accurate.
4. Process granularity. Generic "sex determination" (GO:0007530) and
   "sexual differentiation" are too general if specific children are
   supported: female somatic sex determination, germ-line sex determination /
   oogenesis vs spermatogenesis, and sex-specific programmed cell death via
   egl-1 repression.
5. Protein binding. Bare GO:0005515 IPI rows (TRA-2, FEM-1/2/3) are
   uninformative in the style of the fem-1 review; the biologically meaningful
   statements are substrate of CBC(FEM-1) ubiquitin ligase and TRA-2
   interaction regulating activity/localisation.
6. Spermatogenesis direction. TRA-1 does not simply "promote
   spermatogenesis" as a molecular activity; in the germ line it represses
   fog-1/fog-3, and spermatogenesis occurs when TRA-1 activity is lowered /
   modulated (FEM proteins, TRA-2). Process annotations need that direction
   stated carefully.

## Key references used so far

- PMID:1339311 — Zarkower & Hodgkin 1992, molecular analysis of tra-1, two
  zinc-finger proteins.
- PMID:10458607 — Conradt & Horvitz 1999, TRA-1A represses egl-1 in HSNs.
- PMID:10862749 — Chen & Ellis 2000, TRA-1A regulates fog-3 transcription.
- PMID:11703944 — Segal et al. 2001, RNA-regulated TRA-1 nuclear export.
- PMID:17609115 — Starostina et al. 2007, CUL-2/FEM ubiquitin ligase degrades
  TRA-1.
- PMID:24046365 — Berkseth et al. 2013, TRA-1 ChIP-seq, 184 binding sites.

## QuickGO / UniProt check, 2026-12-12

QuickGO for UniProtKB:P34708 showed 34 annotations. This supersedes the
smaller CATH-derived list used in the first draft: there are no current
QuickGO rows for distal-enhancer binding (GO:0000980) or protein C-terminus
binding (GO:0008022). Current rows include, in addition to the terms already
reviewed: cis-regulatory region DNA binding GO:0000978 (IBA + IDA
PMID:10458607, PMID:11003845), transcription factor activity GO:0000981
(IBA), zinc ion binding GO:0008270 (IEA InterPro), negative regulation of
transcription by RNA polymerase II GO:0000122 (IBA), positive regulation of
transcription by RNA polymerase II GO:0045944 (IBA), regulation of gene
expression GO:0010468 (IMP PMID:33021200), and multiple nucleus/cytoplasm
rows (IBA/IEA/IDA/EXP).

The IBA positive-regulation row and the UniProt "by similarity" fog-3
activation / Tip60 statements are the activator-transfer problem in concrete
form: they sit alongside an IBA negative-regulation row and direct
C. elegans repression evidence. Both directions cannot be core.

## Status / what is still missing

This is a draft, not a validated repo submission.

- Chris approved running the repo fetch/validate workflow on 2026-12-12;
  `just fetch-gene worm tra-1` was started in a sparse checkout that day.
- Every GOA row still needs reviewing in `existing_annotations:` before this
  can be called COMPLETE, and the YAML still needs `just validate worm tra-1`.
- No branch, commit, issue, or PR has been created.

## Fetch merge, 2026-12-12

`just fetch-gene worm tra-1` completed: 34 GOA annotations fetched, 32 seeded
into `genes/worm/tra-1/tra-1-ai-review.yaml` (duplicate assigned-by rows
collapsed), 21 GOA references seeded, PANTHER family PTHR45718
("TRANSCRIPTIONAL ACTIVATOR CUBITUS INTERRUPTUS") fetched. Draft merged into
the stub: 32 existing-annotation reviews (17 ACCEPT, 8 KEEP_AS_NON_CORE,
4 TOO_GENERAL, 3 REMOVE), 24 references, 2 core functions, nucleus-only core
location. Notable revisions from the first draft: spermatogenesis and
positive regulation of neuron apoptotic process are KEEP_AS_NON_CORE with
context (TRA-1/TRA-2 onset of hermaphrodite spermatogenesis; CEM death via
ceh-30 repression versus HSN survival via egl-1 repression), gonad
development is KEEP_AS_NON_CORE (somatic gonadal precursors in both sexes),
cytoplasm is KEEP_AS_NON_CORE per repo cytoplasm policy, and positive
regulation of transcription by RNA polymerase II (IBA) is REMOVE.

## Validation, 2026-12-12

`just validate worm tra-1` passed. First run: valid with 8 warnings.
Addressed by adding a NEW GO:0001227 DNA-binding transcription repressor
activity annotation, supported_by quotes for PMID:18056429 / 24682813 /
21571224 ACCEPT rows, and propagation_review (PROPAGATION_BAD,
REGULATORY_SIGN_INVERSION) on the removed GO:0045944 IBA row.
Final run: valid with 1 warning — the GO:0045944 REMOVE does not cite
PANTHER tree placement; `just phylo worm tra-1` requires downloading the
PANTHER release (~1.3 GB), not done. Status remains DRAFT; no branch/PR.

## Phylo, 2026-12-12

PANTHER 19.0 release fetched (first attempt failed: .cache/panther_release
directory missing; created it and retried). `just phylo worm tra-1` wrote
tra-1-phylo.yaml. GO:0045944 row: PAINT node PTN007676384 (Protostomia
speciation), tra-1 5 steps below across 1 duplication, inside the seed
clade; seeds FB:FBgn0003002, FB:FBgn0039039, WB:WBGene00004335 (nearest,
worm paralog, 44% identity over 162 columns spanning 15% of tra-1).
The negative-regulation IBA at the same node is self-seeded by tra-1
(WB:WBGene00006604). Phylo summary quoted in supported_by; reason amended
to state tree placement alone does not separate tra-1 from activator seeds,
verdict rests on direct repression evidence. Re-validated: valid, no
warnings.

## PR #8337 claude-review fixes, 2026-12-12 (local only, not pushed)

Addressed REQUEST_CHANGES findings 1-4 and suggestions 5-9 in
tra-1-ai-review.yaml: removed all YAML anchors/shared supported_by objects
(deep-copied; grep finds no &id/*id); GO:0043525 now cites ceh-30/CEM
evidence from PMID:18056429 plus a full_text_request FIND_SUPPORT for
abstract-only PMID:10458607; GO:0000122 cites its own self-seed phylo
summary; GO:0019099 cites PMID:10862749 fog-3 quotes. GO:0045944 REMOVE
now engages UniProt's by-similarity "activates fog-3" (ECO:0000250)
statements, rebutted with PMID:24682813 direct fog-3 repression, with a
WRONG_STATEMENT source_defect against UNIPROT (CHECK) on the
tra-1-uniprot.txt reference. Added verbatim supported_by to
KEEP_AS_NON_CORE rows GO:0007283, GO:0008406 x3, GO:0008270, GO:0005737 x2.
Ran `just mod-description-deep-research worm tra-1`: wrote
tra-1-deep-research-wormbase.md (WB:WBGene00006604); reference_review
HIGH/VERIFIED, no WormBase source_defects (its "positively regulates" is
genetic, not transcriptional activation). Provider deep research was
attempted (`just deep-research worm tra-1 --provider perplexity`) and
FAILED before any provider call: "Template error: Template file not
found: templates/gene_research_go_focused.md" in this sparse checkout;
no provider deep-research file exists and none was hand-written.
Suggestions: isoform P34708-1 on GO:0043565 and NEW GO:0001227;
GO:0000977 TOO_GENERAL -> KEEP_AS_NON_CORE per 2026-11-14 maintainer
ruling (tallies now 17 ACCEPT, 9 KEEP_AS_NON_CORE, 3 TOO_GENERAL,
3 REMOVE, 1 NEW); GO:0000122 added to both core_functions
directly_involved_in; proteolytic processing of TRA-1 to the ~90 kDa
feminizing form added to description (PMID:24682813, WormBase);
ceh-30 PMID 18056428 (UniProt) vs 18056429 (GOA) cross-check noted.
Validation: `just validate worm tra-1` valid, no warnings;
`just validate-quotes genes/worm/tra-1/tra-1-ai-review.yaml`: 61 quotes
verified, 0 not found.
