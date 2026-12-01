---
title: Human Proteostasis Network — review batch history
review_batches:
  - id: proteostasis-pr-1217
    title: "[codex] Review proteostasis network genes"
    source_pr: 1217
    source_pr_url: "https://github.com/ai4curation/ai-gene-review/pull/1217"
    merged_at: "2026-06-02T19:59:17Z"
    species: human
    gene_count: 50
    sidecar: PROTEOSTASIS/review_batches.tsv
  - id: proteostasis-batch-2026-06-03
    title: "Proteostasis PN projected candidate additions batch 2"
    status: complete
    source_report: PROTEOSTASIS/reports/pn_projection/pn_projected_candidate_additions.tsv
    species: human
    target_gene_count: 50
    sidecar: PROTEOSTASIS/review_batches.tsv
  - id: proteostasis-batch-2026-06-06
    title: "Proteostasis PN candidate additions batch 3 (V-ATPase, ER folding/QC, autophagy receptors, co-chaperone/UPS)"
    status: complete
    source_report: PROTEOSTASIS/reports/pn_projection/pn_projected_candidate_additions.tsv
    species: human
    target_gene_count: 20
    sidecar: PROTEOSTASIS/review_batches.tsv
    selection_notes: PROTEOSTASIS/batch3_selection_notes.md
  - id: proteostasis-batch-2026-06-07
    title: "Proteostasis PN candidate additions batch 4 (V-ATPase tissue isoforms + ClC-7, mito/ER chaperones, collagen biogenesis, histone chaperones, CRL/UPS adaptors, CK2/CK1)"
    status: complete
    source_report: PROTEOSTASIS/reports/pn_projection/pn_projected_candidate_additions.tsv
    species: human
    target_gene_count: 30
    sidecar: PROTEOSTASIS/review_batches.tsv
    selection_notes: PROTEOSTASIS/batch4_selection_notes.md
  - id: proteostasis-batch-2026-06-07b
    title: "Proteostasis PN candidate additions batch 5 (protein-folding chaperone & co-chaperone network: DNAJ/HSP40 family, small HSPs, HSP70/HSP90 hub co-chaperones, FKBP immunophilins, ER oxidative folding/PPIases)"
    status: complete
    source_report: PROTEOSTASIS/reports/pn_projection/pn_projected_candidate_additions.tsv
    species: human
    target_gene_count: 50
    sidecar: PROTEOSTASIS/review_batches.tsv
    selection_notes: PROTEOSTASIS/batch5_selection_notes.md
  - id: proteostasis-batch-2026-06-07c
    title: "Proteostasis PN candidate additions batch 6 (co-translational quality control: ribosome-associated QC & ribosome rescue, UFMylation, NMD surveillance, nascent-chain N-terminal acetylation)"
    status: complete
    source_report: PROTEOSTASIS/reports/pn_projection/pn_projected_candidate_additions.tsv
    species: human
    target_gene_count: 50
    sidecar: PROTEOSTASIS/review_batches.tsv
    selection_notes: PROTEOSTASIS/batch6_selection_notes.md
  - id: proteostasis-batch-2026-06-11
    title: "Proteostasis PN candidate additions batch 7 (ER protein biogenesis & ERAD: SRP/translocon/signal peptidase, EMC & GET membrane-protein insertion, ER glycoprotein-folding QC mannosidases/lectins, collagen prolyl hydroxylases & ER thioredoxins, ERAD ubiquitin machinery)"
    status: complete
    source_report: PROTEOSTASIS/reports/pn_projection/pn_projected_candidate_additions.tsv
    species: human
    target_gene_count: 50
    sidecar: PROTEOSTASIS/review_batches.tsv
    selection_notes: PROTEOSTASIS/batch7_selection_notes.md
  - id: proteostasis-batch-2026-06-13
    title: "Proteostasis PN candidate additions batch 8 (UPS branch: Cullin-RING ligase substrate-recognition & assembly modules — F-box SCF/CRL1 substrate receptors FBXL/FBXW/FBXO incl. lectin F-box ERAD subfamily and APC/C-inhibitor F-box members, plus CRL4 core DDB1/DDB2/DDA1/DTL and CRL assembly regulators CAND2/GLMN)"
    status: complete
    source_report: PROTEOSTASIS/reports/pn_projection/pn_projected_candidate_additions.tsv
    species: human
    target_gene_count: 50
    sidecar: PROTEOSTASIS/review_batches.tsv
    selection_notes: PROTEOSTASIS/batch8_selection_notes.md
  - id: proteostasis-batch-2026-06-14
    title: "Proteostasis PN candidate additions batch 9 (ALP branch: selective autophagy cargo recognition — SQSTM1/NBR1/OPTN/CCDC50/NUFIP1/RETREG2 receptors, TBK1/AZI2/TANK activation axis, TRIM5/13/16/17, ubiquitin-tagging E3s SIAH1/RNF41/RNF166/LRSAM1, plus MEFV/NLRX1/MAP1S)"
    status: complete
    source_report: PROTEOSTASIS/reports/pn_projection/pn_projected_candidate_additions.tsv
    species: human
    target_gene_count: 20
    sidecar: PROTEOSTASIS/review_batches.tsv
    selection_notes: PROTEOSTASIS/batch9_selection_notes.md
---
# Human Proteostasis Network — review batch history

This page is the provenance log for the [Human Proteostasis Network project](../PROTEOSTASIS.md).
It records how the gene reviews were scheduled; the project page itself
describes the resource, the method and the findings without this history.
Per-gene metadata is in [review_batches.tsv](review_batches.tsv); session-level
records are under `history/projects/PROTEOSTASIS/`.

## Batches

Genes were reviewed in batches themed by PN branch, chosen from the projected
candidate additions report.


Genes are reviewed in branch-themed batches selected from the projected candidate
additions report. Per-gene metadata is tracked in
[review_batches.tsv](review_batches.tsv); the full selection
rationale and notable calls for each batch live in the linked selection notes.

| Batch | PN branch / theme | Genes | Selection notes |
|-------|-------------------|------:|-----------------|
| [#1217](https://github.com/ai4curation/ai-gene-review/pull/1217) (merged 2026-06-02) | First PN pass (mixed) | 50 | — |
| `2026-06-03` | Projected candidate additions, batch 2 | 50 | — |
| `2026-06-06` | Candidate additions batch 3 (V-ATPase, ER folding/QC, autophagy receptors) | 20 | [batch3](batch3_selection_notes.md) |
| `2026-06-07` | Batch 4 (V-ATPase isoforms, mito/ER chaperones, collagen, CRL/UPS adaptors) | 30 | [batch4](batch4_selection_notes.md) |
| `2026-06-07b` | Chaperone & co-chaperone network (DNAJ/HSP40, small HSPs, HSP70/90 co-chaperones, FKBPs, ER PPIases) | 50 | [batch5](batch5_selection_notes.md) |
| `2026-06-07c` | Co-translational QC (RQC & ribosome rescue, UFMylation, NMD, N-terminal acetylation) | 51 | [batch6](batch6_selection_notes.md) |
| `2026-06-11` | **ER proteostasis** (SRP/translocon, EMC & GET insertion, glycoprotein QC, ERAD machinery) | 50 | [batch7](batch7_selection_notes.md) |
| `2026-06-13` | **UPS** Cullin-RING ligases (44 F-box receptors, CRL4 core, assembly regulators) | 50 | [batch8](batch8_selection_notes.md) |
| `2026-06-14` | **ALP** selective-autophagy receptors (SQSTM1/NBR1/OPTN, TBK1 axis, TRIMs, tagging E3s) | 20 | [batch9](batch9_selection_notes.md) |

Action-mix totals are recorded per batch where computed (counts sum to each
batch's annotation total): ER batch (`1347`) ran `783` ACCEPT / `476`
KEEP_AS_NON_CORE / `75` MARK_AS_OVER_ANNOTATED / `8` REMOVE / `3` MODIFY / `1`
NEW / `1` UNDECIDED; UPS batch (`1590`) ran `649` ACCEPT / `878`
KEEP_AS_NON_CORE / `23` MARK_AS_OVER_ANNOTATED / `19` MODIFY / `11` NEW / `8`
UNDECIDED / `2` REMOVE; ALP batch (`1222`) ran `505` ACCEPT / `690`
KEEP_AS_NON_CORE / `19` MARK_AS_OVER_ANNOTATED / `5` NEW / `2` UNDECIDED / `1`
REMOVE. The dominant pattern across UPS/ALP is elevating a specific
**adaptor/receptor MF** (substrate-adaptor activity; ubiquitin + LIR/Atg8
binding) over bare `protein binding`, which is uniformly kept non-core. Mega-hubs
(`HSPA5`/BiP, `HSP90AA1/AB1`, `HSP90B1`/GRP94, `HUWE1`, `OGT`, the UPR sensors
`ERN1`/`EIF2AK3`) are deferred to dedicated single-gene reviews.

These per-batch counts and the protein-binding remark describe the reviews as
they stood when each batch merged. Reviews have been revised since, so the
current counts differ; they are in section 4.3 of the project page, generated by
[pn_review_action_counts.py](scripts/pn_review_action_counts.py).

## Early rereview of existing reviews against PN projections

Before the branch batches, 83 genes that already had reviews were re-examined
against their PN projections. Representative outcomes:


On the `83`-gene existing-review queue, the useful distinction was not just the
pipeline label but whether the PN-projected term was actually a better GO
assertion than the current AIGR review. In practice,
`more_specific_than_existing_goa` is a projection label, not a guarantee that
the PN term remains the most specific biologically defensible choice after
manual rereview.

- `BCAP31` (`more_specific_than_existing_goa`): accepted `GO:0036503 ERAD pathway`.
  This is a good positive-control case where the PN mapping is exact and the
  biology holds up. The current review already supported direct ERAD
  participation, and the rereview added the pathway term because BCAP31 helps
  handle retrotranslocation of ERAD substrates rather than only acting in a
  looser ER-stress or regulatory context.
- `EDF1` (`new_to_goa`): PN suggested `GO:0002181 cytoplasmic translation`,
  `GO:0006412 translation`, and `GO:0006515 protein quality control for
  misfolded or incompletely synthesized proteins`. Only `GO:0006515` survived
  conservative rereview. The broad translation terms were not added because the
  best-supported biology is collided-ribosome surveillance and
  ribosome-associated quality control rather than generic translation.
- `TOMM20` (`more_specific_than_existing_goa` in the queue): rejected. The PN
  mitochondrial mapping propagates the group-level `Protein import` bucket to
  `GO:0017038 protein import`, but the current AIGR review already uses the
  route-specific mitochondrial import term `GO:0030150 protein import into
  mitochondrial matrix`. At the gene-review level, the PN suggestion was
  broader rather than more specific.
- `HSPA8` (`more_specific_than_existing_goa` in the queue): rejected. The PN
  `GO:0035973 aggrephagy` projection comes from a selective-autophagy-receptor
  path, whereas the current review already captures HSPA8's direct and much
  better supported CMA biology with `GO:0061684 chaperone-mediated autophagy`
  and `GO:0061740 protein targeting to lysosome involved in chaperone-mediated
  autophagy`. HSPA8 clearly participates in proteostasis and aggregate handling,
  but that did not justify promoting it to aggrephagy here.
- `RAB7A` (`more_specific_than_existing_goa` in the queue): rejected on
  conservative rereview. PN projected `GO:0061909 autophagosome-lysosome
  fusion`, but the local evidence base is mixed, and mammalian knockout work
  supports a stronger role in post-fusion autolysosome maturation than in the
  fusion step itself. That was not strong enough to add the more specific term
  to the human review.

## Boundary genes outside the batches

The genes in [priority_genes.tsv](priority_genes.tsv) (HSPA12A/B, AARSD1,
TTC28, BAG6, BTF3 and others) were reviewed individually as first-pass
boundary cases and are not yet listed in `review_batches.tsv`.
