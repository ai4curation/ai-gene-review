---
title: "GO-CAM review batch plan"
---

# GO-CAM review batch plan

Supporting page for [GOCAM_MODULE_ALIGNMENT](../GOCAM_MODULE_ALIGNMENT.md). The machine-readable plan
is [`gocam_batches.yaml`](gocam_batches.yaml).

## Survey (2026-12-08)

- 2,037 GO-CAM snapshots are cached under `gocams/`. 195 already have a `GoCamReview`.
- 189 are SGD Yeast Pathways imports (title ends "imported from: Saccharomyces Genome
  Database"). They are excluded from this plan for now.
- 20 models are in open PRs (7531, 7281, 7917, 7924, 7925, 6530, 6531). They are excluded.
- That leaves **1,635 models in 169 batches**. The models include **3,259 gene products with
  no gene review** under `genes/`. 1,018 of the unreviewed models are human, 310 mouse,
  129 *S. pombe* and 116 *Drosophila*. The rest are rat, zebrafish, worm, *Xenopus* and a few
  fungal secondary-metabolite models.
- 295 of the 1,635 models are already cited by a module.

## How the batches were made

1. **Themes.** Each model title was matched against an ordered list of pathway rules
   (receptor class, pathway, metabolic area). The first match wins. The themes follow
   pathway identity rather than species, so a mouse purine model, a fission-yeast purine
   model and a human one fall together. This is what lets one session write a
   taxon-independent, paralog-independent module.
2. **Duplicate clusters.** Within a theme, models are joined when their gene sets overlap
   (Jaccard of at least 0.34) or their titles differ only by a number or species. Many
   pathways exist as near-identical copies, for example "Positive regulation of insulin
   secretion 2..11 (Mouse)", one model per MC1R ligand, one per CHRN stoichiometry, or one
   per lectin of the lectin complement pathway. A cluster is never split across batches.
3. **Packing.** Clusters are packed in title order into batches of at most about 28
   unreviewed genes and 45 models. Batches with fewer than 6 unreviewed genes are merged
   into a sibling batch. A single large model can exceed the cap: the largest is the
   *Drosophila* complex I assembly model, with 53 genes.
4. **Gene ownership.** A gene that appears in several batches is reviewed by one batch
   only, its owner. Wave-1 batches own first, then batches in alphabetical order. A batch
   whose models contain genes owned elsewhere lists them under `depends_on_batches_for_genes`.

## Themes (as of 2026-12-08)

| Theme | Batches | Models | Genes to review | Taxa |
| --- | --- | --- | --- | --- |
| Amino acid, amine and sulfur metabolism (incl. gut microbiota) (`amino_acid_metabolism`) | 9 | 80 | 230 | DROME, SCHPO, human, mouse, rat, unknown |
| Central carbon metabolism (`central_carbon`) | 9 | 70 | 182 | DROME, SCHPO, human, mouse, rat |
| RNA modification, processing and tRNA (`rna_modification_processing`) | 7 | 53 | 110 | DROME, SCHPO, human, mouse, yeast |
| Cullin-RING and other E3 ligase substrate models (`ubiquitin_e3_substrates`) | 3 | 52 | 46 | human |
| Glycerolipid, phospholipid, sphingolipid and steroid metabolism (`lipid_metabolism`) | 7 | 51 | 145 | DROME, SCHPO, human, mouse |
| Orphan, adhesion and metabolite-sensing GPCRs (`gpcr_orphan_metabolite`) | 3 | 47 | 43 | DROME, human, mouse |
| cGAS-STING-TBK1-IRF3 signalling (`cgas_sting`) | 2 | 46 | 41 | DROME, human |
| Aminergic GPCR signalling (serotonin, dopamine, adrenergic, TAAR1) (`gpcr_aminergic`) | 2 | 46 | 24 | human |
| Pyrimidine, folate and one-carbon metabolism (`pyrimidine_folate_one_carbon`) | 7 | 46 | 136 | DROME, SCHPO, human, mouse, rat |
| Glycosylation, nucleotide sugars and glycosaminoglycans (`glycosylation_gag`) | 11 | 45 | 209 | DROME, SCHPO, human, mouse |
| Nicotinic acetylcholine receptors (`nachr`) | 1 | 41 | 8 | human, mouse, rat |
| TLR, NOD and NF-kappa-B signalling (`tlr_nfkb_nod`) | 2 | 39 | 30 | human |
| Cofactors, vitamins and protein modification (`cofactor_vitamin_protein_mod`) | 5 | 38 | 101 | DROME, SCHPO, human, mouse |
| Other viral and bacterial effector models (`viral_other_bacterial_effectors`) | 3 | 37 | 54 | NCBITaxon:2697049, human |
| Neuropeptide GPCR signalling (`gpcr_neuropeptide`) | 2 | 36 | 45 | human, mouse |
| Inflammasomes and pyroptosis (`inflammasome_pyroptosis`) | 2 | 36 | 34 | DANRE, human, mouse |
| Chromatin and epigenetic regulation (`chromatin_epigenetics`) | 3 | 35 | 66 | DROME, SCHPO, human, yeast |
| Cytokine JAK-STAT signalling (incl. IL17/IL22-REG3) (`cytokine_jak_stat`) | 2 | 33 | 62 | human, mouse |
| Developmental signalling, TNF and apoptosis (mixed taxa) (`dev_signaling_misc`) | 5 | 33 | 124 | DANRE, DROME, XENLA, human, mouse |
| Canonical mTORC1 signalling (`mtorc1`) | 2 | 33 | 34 | human |
| Insulin and IGF signalling, insulin secretion (`insulin_igf`) | 3 | 31 | 65 | human, mouse |
| Lipid transfer at membrane contact sites, transporters (`lipid_transfer_mcs`) | 1 | 30 | 16 | human, mouse |
| T-cell receptor, co-stimulation and checkpoints (`t_cell_costim_checkpoint`) | 2 | 28 | 29 | human |
| EGFR/ERBB signalling (`egfr_erbb`) | 2 | 27 | 37 | DROME, human, mouse |
| Melanocortin receptor signalling (MC1R-MC5R, OPN3) (`gpcr_melanocortin`) | 1 | 27 | 8 | human |
| Purine metabolism (`purine_metabolism`) | 3 | 27 | 46 | SCHPO, mouse |
| Cell cycle, cytokinesis, cilia and fission-yeast signalling (`cell_cycle_cilia`) | 11 | 26 | 197 | SCHPO, human, mouse, worm |
| Homologous recombination and other DNA repair (`hr_and_dna_repair`) | 2 | 26 | 37 | human, mouse |
| Complement, coagulation and renin-angiotensin (`complement_coagulation_ras`) | 2 | 25 | 43 | human, mouse |
| Vesicle trafficking, endolysosome and peroxisome import (`vesicle_traffic_peroxisome`) | 4 | 25 | 93 | DROME, SCHPO, human, yeast |
| Antigen presentation and myeloid receptors (TREM2, MHC I) (`antigen_presentation_myeloid`) | 1 | 24 | 29 | human, mouse |
| MRN/ATM/ATR DNA-damage signalling (`dsb_repair_mrn_atm`) | 1 | 24 | 21 | human |
| Poxvirus host-evasion models (`viral_poxvirus`) | 2 | 24 | 29 | human |
| Angiogenesis, adhesion receptors and other RTKs (`angiogenesis_adhesion_rtk`) | 2 | 23 | 38 | DANRE, human, mouse |
| TGF-beta/BMP/activin and GDNF-family signalling (`tgfb_bmp_gdnf`) | 2 | 23 | 35 | DANRE, DROME, human, mouse |
| Chemokine and chemoattractant GPCRs (`gpcr_chemokine_chemoattractant`) | 1 | 22 | 26 | human |
| Class B peptide GPCRs (calcitonin/CGRP/amylin/ADM, VIP/PACAP, PTH, TSH) (`gpcr_class_b_peptide`) | 1 | 22 | 24 | human, mouse |
| Herpesvirus host-evasion models (`viral_herpes`) | 2 | 21 | 24 | human |
| NK-cell and B-cell receptors (`nk_b_cell_receptors`) | 1 | 20 | 25 | human, mouse |
| Synaptic transmission and receptor clustering (`synaptic_transmission`) | 2 | 20 | 36 | DROME, human, mouse, rat |
| Integrated stress response, UPR and NRF2/p62 (`isr_upr`) | 1 | 19 | 13 | human, worm, yeast |
| Fungal secondary-metabolite biosynthesis (`fungal_secondary_metabolites`) | 4 | 17 | 94 | NCBITaxon:1392255, NCBITaxon:1403190, NCBITaxon:208964, NCBITaxon:227321, NCBITaxon:229533, NCBITaxon:264951, NCBITaxon:27334, NCBITaxon:367110, NCBITaxon:425011, NCBITaxon:602072, unknown |
| gp130 (IL6ST) family cytokine signalling (`cytokine_gp130`) | 1 | 16 | 16 | human |
| Hedgehog/Smoothened signalling (`hedgehog`) | 1 | 16 | 8 | human |
| Mitochondrial protein import and dynamics (`mito_import_dynamics`) | 3 | 16 | 82 | DROME, SCHPO, human, mouse |
| OXPHOS complex assembly (`oxphos_assembly`) | 5 | 16 | 115 | DROME, SCHPO, human, mouse |
| Sterol, isoprenoid and ubiquinone biosynthesis (`sterol_isoprenoid_quinone`) | 3 | 16 | 64 | DROME, SCHPO, human, mouse, yeast |
| RNA polymerase II transcription control (`rnapii_transcription`) | 1 | 15 | 24 | SCHPO, human, mouse |
| mTORC2, DEPTOR and non-canonical mTORC1/TFEB (`mtorc2_deptor_tfeb`) | 1 | 14 | 9 | human |
| p53 regulation and ufmylation (`p53`) | 1 | 14 | 8 | human |
| Fe-S cluster, heme and iron (`fe_s_heme_iron`) | 5 | 13 | 93 | DROME, SCHPO, human, mouse |
| RIG-I/MDA5-MAVS and IRF7 signalling (`rlr_mavs_irf`) | 1 | 12 | 13 | human, mouse |
| Hippo signalling (`hippo`) | 1 | 11 | 7 | human |
| Miscellaneous (unassigned) (`misc_unassigned`) | 1 | 11 | 14 | DANRE, DROME, human, mouse, worm, yeast |
| Mitochondrial gene expression and tRNA modification (`mito_gene_expression`) | 4 | 11 | 88 | DROME, SCHPO, human, mouse |
| PARP and ADP-ribosylation (`parp_adp_ribosylation`) | 1 | 11 | 18 | human, mouse |
| Olfactory and TAAR GPCR signalling (`gpcr_olfactory`) | 1 | 10 | 8 | human |
| Opsin photoreception (`gpcr_opsins_visual`) | 1 | 5 | 3 | human |

## Wave 1 (10 concurrent sessions, planned 2026-12-08)

Wave 1 is human-centred, with heavy duplication, which gives the most module value per
session. No two wave-1 batches review the same gene. Three of them (`hedgehog`,
`inflammasome_pyroptosis-01` and `t_cell_costim_checkpoint-01`) contain a few genes owned
by another wave-1 batch. They leave those gene reviews to the owner.

| Batch | Models | Genes to review | Notes |
| --- | --- | --- | --- |
| `gpcr_aminergic-01` | 37 | 18 | HTR, ADRA1, DRD and TAAR1 via Gq, Gi and Gs. One generic "aminergic GPCR to G protein to effector" module |
| `gpcr_melanocortin` | 27 | 8 | MC1R-MC5R crossed with POMC ligands, plus Agouti, AgRP, MGRN1 and OPN3 |
| `nachr` | 41 | 8 | one model per CHRN stoichiometry and agonist |
| `mtorc1-01` | 29 | 28 | canonical mTORC1: GATOR1/2, TSC, Rag-Ragulator and RPTOR regulation. `mtor_complex_signaling` module exists |
| `complement_coagulation_ras-02` | 8 | 17 | classical, lectin (MBL2, FCN1-3), alternative and GZMK complement; renin-angiotensin |
| `cytokine_gp130` | 16 | 16 | CNTF, LIF, OSM, CTF1, CLCF1, IL11, IL31 and IL6 via IL6ST |
| `t_cell_costim_checkpoint-01` | 25 | 27 | TCR, CD28/CTLA4, PD-1, LAG3 and related |
| `inflammasome_pyroptosis-01` | 31 | 26 | AIM2, NLRP1, NLRP3, CASP4/11 and gasdermins |
| `hedgehog` | 16 | 8 | SHH/IHH/DHH to PTCH1 to SMO to GLI, GPR161. `hedgehog_signaling` module exists |
| `purine_metabolism-01` | 19 | 27 | mouse purine catabolism and salvage, one model per substrate |

Later waves take the remaining batches in order. Each session's PR must merge before its
slot is reused. Since 2026-12-19 batches run in the smaller groups described below.

## Refresh and restart (2026-12-19)

- **Wave 1 did not land.** All ten wave-1 sessions started on 2026-12-10 stopped after about
  20 minutes when the account reached its 5-hour usage limit. Each was running four or five
  background helpers. None pushed a branch, so nothing from wave 1 is on GitHub, and every
  wave-1 batch starts again from `main`.
- **Plan refreshed.** `gocam_batches.yaml` was regenerated from the 2026-12-08 plan with
  [`refresh_gocam_batches.py`](refresh_gocam_batches.py), against `main` at `d28c6cea` and the
  files changed by open PRs. 91 models and 71 genes reviewed since 2026-12-08 moved to each
  batch's `dropped_since_plan`, leaving 1,544 models and 3,171 genes to review. The tables
  above keep their 2026-12-08 numbers; the YAML and the group table were brought current at
  that refresh, and have since been refreshed again (see "Refresh 2026-12-25").
- **Gene entries cleaned.** Isoforms, cleavage chains (`-PRO_`) and Protein Ontology forms
  now point at the host gene folder they are reviewed in, with the original id kept as
  `resolved_from`. The Protein Ontology root (`PR:000000001`) and ComplexPortal complexes moved
  to `not_gene_reviewable`. `n_gene_products` is recomputed as the distinct `enabled_by` gene
  products in `gocams/index.tsv` for each batch's current models.
- **Ownership.** BTRC (`UniProtKB:Q9Y297`) moved from `t_cell_costim_checkpoint-01` to
  `hedgehog`, so group 1 does not wait on a gene owned by a later group.
  `depends_on_batches_for_genes` is recomputed from the current models.
- **Smaller groups.** Batches restart up to three sessions at a time, with at most two helpers
  per session, so a group cannot exhaust the usage limit before it opens its PRs. A group starts
  once the previous group's PRs are open. Groups are ordered so that a batch never runs before
  a batch that owns genes in its models.

Numbers below are from the 2026-12-25 refresh described under "Refresh 2026-12-25".

| Group | Batch | Models left | Genes left | Genes owned by |
| --- | --- | --- | --- | --- |
| 1 | `hedgehog` | 0 | 1 | |
| 1 | `gpcr_melanocortin` | 27 | 6 | |
| 1 | `nachr` | 1 | 0 | |
| 2 | `complement_coagulation_ras-02` | 7 | 14 | |
| 2 | `cytokine_gp130` | 15 | 16 | |
| 2 | `gpcr_aminergic-01` | 34 | 18 | |
| 3 | `mtorc1-01` | 24 | 24 | |
| 3 | `t_cell_costim_checkpoint-01` | 25 | 24 | `cytokine_gp130` |
| 4 | `inflammasome_pyroptosis-01` | 30 | 24 | `mtorc1-01`, `t_cell_costim_checkpoint-01` |
| 4 | `purine_metabolism-01` | 19 | 27 | |

`hedgehog` and `nachr` are now all but finished — between them one model and one gene
remain — so group 1 is effectively `gpcr_melanocortin` plus two short tails.
`t_cell_costim_checkpoint-01` no longer waits on `hedgehog`, which owns almost nothing.

## Refresh 2026-12-25

- **Two resolution bugs fixed in the generator**, both found in review of this PR.
  Bare Protein Ontology ids (`PR:000050507 "spg1/GTP Spom"`, with no accession embedded)
  had their stripped symbol re-expanded from `gocams/index.tsv`, whose label for that id
  is the state string itself, so they never matched their gene folder; the override now
  applies only when the id actually resolved to a different host. And species suffixes
  outside the model-organism table were bucketed as `"?"` and so never tested, even though
  for non-model organisms the suffix *is* the directory name (`epr BACSU` -> `genes/BACSU`);
  `species_dir()` now returns the suffix itself, and reports the entries it still cannot
  resolve instead of silently retaining them.
- **Effect.** `clp1` and `spg1` drop, both already reviewed on `main`. No mnemonic-species
  entry drops today — none of them is reviewed yet — but future refreshes will catch them
  as they land. What remains untested is 132 entries whose suffix is a bare
  `NCBITaxon:<id>` carrying no mnemonic; the generator now prints that count and its
  breakdown on every run.
- **Regenerated against `main` at `5b439767`**, 2026-12-25: 1,481 models and 3,144 genes
  to review, down from 1,544 and 3,171. Cumulative `dropped_since_plan` is 154 models and
  98 genes. This run used `--ref origin/main` only, without `--open-pr-files`, so the
  open-PR drops recorded by the 2026-12-19 run are preserved but no new ones were
  computed; the refresh command below, run with the TSV before a group starts, remains
  the full form.
- **Known residue.** The `sid4` pair (`PR:000086274`, `PR:000044611`) is still two entries
  in `cell_cycle_cilia-10` for one gene. Deduplication is keyed on the resolved host, which
  for two distinct bare `PR:` ids is two distinct values, so the fix above does not collapse
  them; keying it on the review target instead would, and is left as an author decision.

To refresh again before a group starts, from the repository root:

```bash
python projects/GOCAM_MODULE_ALIGNMENT/refresh_gocam_batches.py --ref origin/main \
    --open-pr-files open_pr_files.tsv
```

`open_pr_files.tsv` holds one `<PR number>\t<path>` line per file changed by an open PR.

## Per-batch protocol

Each batch runs as its own Claude Code on the web session, on its own branch from `main`
and with its own PR:

1. Read the batch entry in `gocam_batches.yaml`. For every model, read
   `gocams/<id>/<id>-src.yaml`.
2. **Genes.** Review every gene in `genes_to_review`. Before starting each one, check
   `main` and the open PRs for an existing review of that gene. Run `just fetch-gene`. For
   human genes, write the Affinage deep research with
   `uv run python projects/AFFINAGE_EVALUATION/affinage_deep_research.py human <GENE> --write`.
   For other species, run `just mod-description-deep-research` where it applies. Where a
   non-human gene has a reviewed human ortholog, reuse that review's evidence and note the
   ortholog relationship. Add PANTHER family reviews where an IBA or paralog question
   needs one.
3. **GO-CAMs.** Write a `GoCamReview` (`gocams/<id>/<id>-review.yaml`) for every model in
   the batch, following the `gocam-curation` skill. Near-duplicate models may share
   reasoning, but each model still gets its own file.
4. **Module.** Represent the pathway as a taxon-independent, paralog-independent module.
   Extend an existing module where one fits; otherwise create one, following the
   `module-curation` skill. Use PANTHER families or PTN nodes for the parts, not
   individual paralogs. List each reviewed model under `gocam_associations`.
5. Add history records (`just new-history`), validate (`just validate`,
   `just validate-quotes` and the module validators), then open one PR. Do not edit
   `projects/*.md` status pages: status updates go in a separate PR after merge.
