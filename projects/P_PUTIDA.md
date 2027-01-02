---
title: "P. putida Gene Annotation Review Project"
maturity: IN_PROGRESS
tags: [BIOLOGY_DOMAIN]
species: [PSEPK]
sidecars:
  slide_assets:
    - P_PUTIDA/slides/actions-bar.svg
    - P_PUTIDA/slides/d-ala-hole.svg
    - P_PUTIDA/slides/module-first-workflow.svg
    - P_PUTIDA/slides/ppu00470-batch-page.jpg
manifest:
  slides:
    - href: P_PUTIDA/slides/P_PUTIDA-slides.html
      description: AI generated
  artifacts:
    - href: https://claude.ai/artifact/VKu1DkAxygSJMd4VvmN5Mn
      title: Project brief
index_group: BACTERIA
---

# P. putida Gene Annotation Review Project

**Bottom line:** *Pseudomonas putida* KT2440 is a metabolically versatile soil
bacterium used for bioremediation and biotechnology, and almost all of its GO
annotation comes from automated pipelines. The project started with selected
genes (18, then batches of 50 and 16) and in July 2026 became a genome-wide,
pathway-by-pathway review of the 5,527-protein reference proteome: each batch
starts from a curated module, asks which steps KT2440 can satisfy, and reviews
only the genes needed to fill or resolve those steps. In a September 2026 snapshot
the repo held 921 PSEPK gene reviews (5,324 annotation rows: 2,288 accepted,
990 kept as non-core, 857 marked over-annotated, 391 modified, 243 removed,
470 proposed as `NEW`, 85 undecided) and 138 pathway batch pages under
`P_PUTIDA/batches/`, from about 200 PRs; both counts grow as
batches land. Batches record unresolved steps as explicit holes rather than forcing a
paralog into them (for example, the cytoplasmic D-alanine source for cell-wall
synthesis). The "Completed Reviews" tables below list only the first 84 genes,
and the status columns in `data/psepk_pathway_worklist.tsv` have not been
updated since the pilot.

We did this because a module-first pass spends review effort where a pathway
has a missing, ambiguous or over-propagated step, which scales to a whole
bacterial genome where gene-by-gene review would not.

## Overview

Systematic AI-assisted review of GO annotations for *Pseudomonas putida*, focusing primarily on the well-characterized KT2440 strain (UniProt: PSEPK). *P. putida* is a metabolically versatile soil bacterium of significant interest for bioremediation, industrial biotechnology, and plant growth promotion. Its annotations are predominantly from automated pipelines (InterPro2GO, UniProtKB-KW, TreeGrafter), with very few experimental annotations (~50 from PMIDs), making careful review essential.

## Organism Details

- **Species:** *Pseudomonas putida*
- **Primary strain:** KT2440 (UniProt taxon code: PSEPK)
- **Other strains:** PSEPU (general *P. putida*)
- **Genome:** ~6.2 Mb, ~5,350 protein-coding genes
- **Key biology:** Aromatic compound degradation, solvent tolerance, plant root colonization, polyhydroxyalkanoate (PHA) biosynthesis, rare earth element utilization

## Genome-wide expansion

### Transcription factors and regulatory evidence

KT2440 is the pilot for the TF project's
[bacterial regulon evidence workstream](TRANSCRIPTION_FACTORS/bacterial-regulon-evidence.md).
It will reconcile a whole-proteome TF candidate inventory with existing PSEPK
reviews, then curate by regulatory system and protein family. TF identity,
regulatory relationships, and iModulon membership remain separately sourced
claims. The workstream links RegPrecise, CollecTF, PRODORIC, iModulonDB, genome
annotations, and TF/effector resources without treating database agreement as
independent evidence.

- [x] Establish scope, source register, evidence boundaries, and pilot milestones.
- [x] Audit the existing iModulon prototype and document prerequisites for reuse.
- [x] Build the provisional TF census and [coverage report](P_PUTIDA/tf_census/data/coverage.md), retaining unresolved identities and role classifications.
- [x] Select [20 calibration cases](P_PUTIDA/tf_census/data/calibration.tsv) and document [reproducible builds](P_PUTIDA/tf_census/README.md).
- [x] Repair and validate all 84 PRECISE321 module imports; complete [20 scoped calibration assessments](P_PUTIDA/tf_census/calibration-review.md) and [importer checks](P_PUTIDA/tf_census/imodulon/calibration-results.md).
- [x] Complete [carbon-utilization batch 1](P_PUTIDA/batches/tf_carbon_utilization_01.md): BenR, HexR, PtxS and CbrB, with structured target evidence and pathway-regulatory context.
- [x] Complete [signaling/RNA batch 2](P_PUTIDA/batches/tf_signaling_rna_02.md): GacA, FleQ, RpoS and Hfq, with ten target relationships and explicit regulatory levels.
- [x] Complete [DNA-damage batch 3](P_PUTIDA/batches/tf_dna_damage_03.md): Ada and LexA2 ([PR #8464](https://github.com/ai4curation/ai-gene-review/pull/8464)).
- [x] Complete [unnamed-regulator batch 4](P_PUTIDA/batches/tf_unnamed_04.md): PP_2597, PP_4754 and PP_4660 ([PR #8487](https://github.com/ai4curation/ai-gene-review/pull/8487)).
- [x] Complete [sigma/nucleoid batch 5](P_PUTIDA/batches/tf_sigma_nucleoid_05.md): PvdS and TurB ([PR #8489](https://github.com/ai4curation/ai-gene-review/pull/8489)).
- [x] Complete [sigma-factor batch 6](P_PUTIDA/batches/tf_sigma_06.md): RpoD/PP_0387, RpoH/PP_5108 and FliA/PP_4341 ([PR #8807](https://github.com/ai4curation/ai-gene-review/pull/8807), merged 2026-12-19).
- [x] Complete all 20 calibration cases: [boundary batch 7](P_PUTIDA/batches/tf_boundaries_07.md) covers CheY and FlgM ([PR #8815](https://github.com/ai4curation/ai-gene-review/pull/8815)); [batch 8](P_PUTIDA/batches/tf_calibration_08.md) covers RsmE/PP_3832, KsgA/PP_0401 and plasmid XylR ([PR #8917](https://github.com/ai4curation/ai-gene-review/pull/8917)). All are merged and validated as reconciled on 2026-12-23 (UTC); the non-TF and out-of-proteome controls retain their scope boundaries.
- [x] Complete [nitrogen batch 9](P_PUTIDA/batches/tf_nitrogen_09.md): NtrC and RpoN ([PR #8981](https://github.com/ai4curation/ai-gene-review/pull/8981)), with nitrogen-utilization target context and explicit sigma-factor provenance.
- [x] Complete [aromatic batch 10](P_PUTIDA/batches/tf_aromatic_10.md): CatR and TtgR ([PR #9223](https://github.com/ai4curation/ai-gene-review/pull/9223)), retaining strain limits on promoter and efflux-regulatory evidence.
- [x] Complete [carbon batch 11](P_PUTIDA/batches/tf_carbon_11.md): PcaR and GlpR ([PR #9292](https://github.com/ai4curation/ai-gene-review/pull/9292)), distinguishing measured promoter regulation from predicted binding sites.
- [ ] Complete regulatory-system batches, followed by remaining family-based batches.

The initial candidate union contains 647 proteins: 422 provisional main-TF
candidates, 59 related regulators, 141 unresolved roles and 25 boundary cases
excluded from the main queue by triage. As of the 2026-12-23 status rebuild (UTC), 67 candidates have existing review
files; file presence is not evidence of a current or validated review. The census
joins RegPrecise and published PRECISE321 regulator identities by accession/locus,
with source provenance and explicit alias conflicts.

### Non-enzyme, non-TF backlog

This follow-on lane starts from the genome-wide partition and selects
reference-proteome proteins that are not already in `genes/PSEPK/`, are not in
the TF census candidate union, and do not carry an EC number, a UniProt
catalytic `FUNCTION` statement, or a strongly enzyme-like product name. Build
the current queue directly from the checked-in metadata and review folders:

```bash
python3 projects/P_PUTIDA/build_non_enzyme_worklist.py --format markdown
```

No generated worklist TSV is committed; rerunning the script measures progress
from review files that actually exist. The counts below are as of 2026-12-13,
with filters applied in table order so each row is disjoint. The enzyme-name
filter intentionally keeps sensor histidine kinases and other enzyme-suffix
signaling proteins out of this lane; they need a small follow-on lane rather
than being folded into the non-enzyme backlog. The initial grouping leaves the
largest DUF/unknown block until after named systems with experimental or
ortholog evidence and matches transporters by gene, product, and function text
rather than generic `Transport` or `Electron transport` keywords.

| Disposition | Proteins |
|---|---:|
| Already in genes/PSEPK/ | 1025 |
| TF-census candidates after existing reviews | 587 |
| EC/catalytic/name enzyme filter after existing reviews and TFs | 1192 |
| **Non-enzyme, non-TF worklist** | **2723** |
| **PSEPK partition total** | **5527** |

| Order | Group | Proteins |
|---:|---|---:|
| 10 | ABC transporters and solute-binding proteins | 165 |
| 11 | MFS transporters | 52 |
| 12 | TonB-dependent receptors and outer-membrane porins | 37 |
| 13 | Other transporters and membrane carriers | 324 |
| 20 | Chemoreceptors and chemotaxis | 59 |
| 30 | Flagellum assembly and motility | 11 |
| 40 | Pili, fimbriae, and twitching motility | 9 |
| 50 | Protein secretion systems | 46 |
| 60 | Outer-membrane and envelope proteins | 113 |
| 70 | Ribosome and translation factors | 96 |
| 80 | Chaperones and protein-folding factors | 19 |
| 90 | Toxin-antitoxin systems | 21 |
| 100 | Phage and mobile-element proteins | 100 |
| 110 | Binding and structural proteins | 53 |
| 800 | Other named non-enzyme proteins | 369 |
| 900 | DUF and unknown-function proteins | 1249 |
|  | **Total** | **2723** |

### Pathway coverage

The next phase expands the project from selected genes to a pathway-by-pathway
review of the KT2440 reference proteome. The working pattern is manual pathway
hole filling: start with a curated module, ask which steps are satisfiable in
PSEPK from lightweight UniProt metadata, then review only the genes needed to
resolve missing, ambiguous, over-propagated, or biologically important steps.

The detailed workplan is in
[P_PUTIDA/P_PUTIDA_MODULE_PLAN.md](P_PUTIDA/P_PUTIDA_MODULE_PLAN.md). It covers
the module order, triage rules, module-editing expectations, and the first-pass
metadata snapshot. This phase deliberately separates metadata discovery from
full gene-review seeding: the first pass uses UniProt REST TSV metadata only,
not full UniProt flat files, GOA downloads, PMID caches, or review YAML stubs.

The current focused batch is
[phosphatidylglycerol and cardiolipin biosynthesis](P_PUTIDA/batches/ppu00564_bacterial_phosphatidylglycerol_cardiolipin_biosynthesis.md).
It curates the connected route from CDP-diacylglycerol through
phosphatidylglycerol to alternative bacterial cardiolipin synthase reactions,
with uncertain PSEPK PLD-family paralogs kept as explicit knowledge gaps.

Lightweight data products:

- `projects/P_PUTIDA/fetch_uniprot_metadata.py` downloads basic UniProt metadata
  for proteome `UP000000556`.
- `projects/P_PUTIDA/data/psepk_uniprot_metadata.tsv` is the current metadata
  snapshot for triage and module clustering.
- `projects/P_PUTIDA/data/psepk_uniprot_metadata.manifest.txt` records the
  query, fields, source URL, and retrieval timestamp.
- `projects/P_PUTIDA/build_gene_list.py` derives a curator-facing gene list from
  the metadata snapshot.
- `projects/P_PUTIDA/data/psepk_gene_list.tsv` is the current whole-proteome
  gene list for module bucketing and fetch planning.
- `projects/P_PUTIDA/partition_pathways.py` joins the gene list to KEGG `ppu`
  pathway mappings and assigns each gene to one primary pathway/module/unknown
  bucket.
- `projects/P_PUTIDA/data/psepk_pathway_partition.tsv` is the current primary
  partition, one row per gene.
- `projects/P_PUTIDA/data/psepk_pathway_membership.tsv` preserves overlapping
  KEGG and UniPathway memberships.
- `projects/P_PUTIDA/data/psepk_pathway_buckets.tsv` summarizes the current
  pathway/module buckets.
- `projects/P_PUTIDA/data/psepk_unknown_bucket.tsv` contains genes with unknown
  function or minimal pathway signal.
- `projects/P_PUTIDA/data/psepk_orphan_bucket.tsv` contains EC/domain-family
  orphans that have some annotation signal but no current pathway bucket.
- `projects/P_PUTIDA/build_pathway_worklist.py` builds the PR-oriented pathway
  queue from the bucket table.
- `projects/P_PUTIDA/data/psepk_pathway_worklist.tsv` tracks module mapping,
  deep-research status, gene review coverage, provider coverage, and PR status
  per pathway/module bucket.
- `projects/P_PUTIDA/extract_pathway_batch.py` extracts a per-pathway gene
  checklist from KEGG/UniPathway membership.
- `projects/P_PUTIDA/batches/ppu00400_tryptophan_biosynthesis.md` is the first
  pilot pathway checklist.
- [Gallate catabolism batch](P_PUTIDA/batches/ppu00362_bacterial_gallate_catabolism.md)
  curates the optional GalP entry context and the required GalA-D-B-C reaction
  sequence represented by the reusable bacterial module.

While the Edison-backed Falcon route is unavailable, use OpenScientist for
gene-level research with a full two-hour provider allowance:

```bash
just deep-research-openscientist PSEPK <gene> --timeout 8100 \
  --extra-args --param timeout=7200 --param max_iterations=3
```

Use the same provider for reusable module-level research:

```bash
just module-deep-research-openscientist <module> --timeout 8100 \
  --extra-args --param timeout=7200 --param max_iterations=3
```

For PSEPK-specific pathway/module satisfiability research, use the taxon-aware
wrapper so the prompt includes the species constraint and local candidate genes
from the pathway partition:

```bash
just module-pathway-deep-research openscientist "<module or module title>" \
  <pathway-or-bucket> PSEPK --project P_PUTIDA --timeout 8100 \
  --extra-args --param timeout=7200 --param max_iterations=3
```

PaperBLAST can still be used opportunistically for protein-specific literature
lookup, but it is not the main workflow because the current wrapper is
Cloudflare-sensitive in this environment. Asta remains a lightweight gene-level
fallback; Falcon remains preferred for module synthesis when Edison is
available again. Use `perplexity-lite` only as a secondary fallback.

OpenScientist jobs commonly take more than 20 minutes and difficult runs can
approach the two-hour provider timeout. Do not use a 180-second smoke-test
timeout or infer failure from a quiet wrapper.

## Completed Reviews

### PSEPK (P. putida KT2440) — 18 genes reviewed

| Gene | Annotations | Function | Notes | PR |
|------|-------------|----------|-------|----|
| **BenR** | 8 | Transcriptional regulator, benzoate catabolism | AraC/XylS family | — |
| **PP_0635** | 9 | Uncharacterized protein | DUF domain analysis | — |
| **ada** | 16 | Methyltransferase, DNA repair | Adaptive response to alkylation | — |
| **ampC** | 5 | Beta-lactamase | Antibiotic resistance | — |
| **ftsY** | 11 | Signal recognition particle receptor | Sec-dependent protein targeting | — |
| **hglS** | 2 | Hydroxyglutarate synthase | Rare enzymatic function | — |
| **mrcA** | 16 | Penicillin-binding protein 1a | Peptidoglycan biosynthesis | — |
| **pedH** | 14 | PQQ-dependent alcohol dehydrogenase | REE/lanthanide utilization | — |
| **quiC1_qsuB** | 8 | Quinate/shikimate dehydrogenase | Aromatic compound catabolism | — |
| **rpoS** | — | Stationary phase sigma factor | GO:0016987 core; added starvation/biofilm terms; DRAFT | [#159](https://github.com/ai4curation/ai-gene-review/pull/159) |
| **fleQ** | — | Flagellar/biofilm master regulator | Sigma-54 associated; added flagellum assembly/biofilm terms | [#162](https://github.com/ai4curation/ai-gene-review/pull/162) |
| **pvdA** | — | L-ornithine N5-monooxygenase | Pyoverdine biosynthesis; COMPLETE | [#163](https://github.com/ai4curation/ai-gene-review/pull/163) |
| **algD** | — | GDP-mannose 6-dehydrogenase | Alginate biosynthesis | [#157](https://github.com/ai4curation/ai-gene-review/pull/157) |
| **gacA** | — | GacS/GacA response regulator | Phosphorelay; biofilm/T6SS regulation | [#155](https://github.com/ai4curation/ai-gene-review/pull/155) |
| **pcaG** | — | Protocatechuate 3,4-dioxygenase α subunit | Iron-binding terms corrected (β subunit) | [#160](https://github.com/ai4curation/ai-gene-review/pull/160) |
| **phaC** | — | PHA synthase (phaC-II, Q88D23) | Corrected to PHA biosynthetic process | [#161](https://github.com/ai4curation/ai-gene-review/pull/161) |
| **cbrB** | — | CbrA/CbrB response regulator | Carbon catabolite repression; COMPLETE | [#158](https://github.com/ai4curation/ai-gene-review/pull/158) |
| **xylR** | — | TOL plasmid regulator (P06519) | Not native KT2440; organism mismatch noted | [#156](https://github.com/ai4curation/ai-gene-review/pull/156) |

### PSEPU (general P. putida) — 1 gene

| Gene | Annotations | Function |
|------|-------------|----------|
| **Q88CC1** | reviewed | Uncharacterized |

## Batch 2 — Selected for Review (50 new genes)

Fifty additional well-characterized KT2440 (taxon 160488) genes selected to broaden
functional coverage beyond the initial aromatic-catabolism/biotechnology focus, into
central carbon metabolism, stress response, DNA repair, motility, and membrane transport.
All were seeded via `fetch-gene` (UniProt + GOA). None overlap with previously present
gene folders.

**Status: reviews complete.** Each gene has a Falcon (Edison Scientific) deep-research
report (`*-deep-research-falcon.md`) and a fully reviewed `*-ai-review.yaml` — all GOA
annotations adjudicated (no `PENDING`), with descriptions, `core_functions`, and
references. The review pass corrected a number of mis-annotations and citation errors
surfaced in the raw reports (e.g. wrong PMIDs in exbB/fur/relA/pilA/hpd; cofactor terms
in fur (Zn→Fe(II)) and icd (NADP-specific); TreeGrafter/InterPro2GO over-propagations in
mdh, sdhA, groES, hfq, pvdQ; sigma-factor GO convention for rpoD/rpoH).

### Stress response, chaperones & global regulation (12)

| Gene | UniProt | Function |
|------|---------|----------|
| **dnaK** | Q88DU2 | Hsp70 chaperone (protein folding) |
| **groEL** | Q88N55 | GroEL chaperonin |
| **groES** | Q88N56 | GroES co-chaperonin |
| **grpE** | Q88DU1 | DnaK nucleotide-exchange factor |
| **htpG** | Q88FB9 | Hsp90 chaperone |
| **rpoH** | Q7CCA6 | Heat-shock sigma factor (σ32) |
| **rpoD** | Q88QU7 | Primary/housekeeping sigma factor (σ70) |
| **fur** | Q88DT9 | Ferric uptake regulator |
| **oxyR** | Q88C74 | Peroxide-responsive transcription regulator |
| **relA** | Q88MB8 | (p)ppGpp synthetase (stringent response) |
| **hfq** | Q88DD3 | RNA chaperone / sRNA-mediated regulation |
| **ppk** | Q88CG4 | Polyphosphate kinase |

### DNA repair & recombination (7)

| Gene | UniProt | Function |
|------|---------|----------|
| **recA** | Q88ME4 | Recombinase / SOS response |
| **recB** | Q88DZ5 | Exonuclease V β subunit |
| **ruvB** | Q88NJ0 | Holliday junction branch-migration helicase |
| **uvrB** | Q88LF9 | Excinuclease ABC subunit B (NER) |
| **uvrC** | Q88FJ7 | Excinuclease ABC subunit C (NER) |
| **mutL** | Q88DD1 | DNA mismatch repair (MutL) |
| **mutS** | Q88ME7 | DNA mismatch repair (MutS) |

### Central carbon metabolism — TCA cycle (8)

| Gene | UniProt | Function |
|------|---------|----------|
| **gltA** | Q88FA4 | Citrate synthase |
| **acnB** | Q88KF1 | Aconitase B |
| **icd** | Q88FS2 | Isocitrate dehydrogenase |
| **sucA** | Q88FA9 | 2-oxoglutarate dehydrogenase E1 |
| **sucC** | Q88FB2 | Succinyl-CoA synthetase β |
| **sdhA** | Q88FA7 | Succinate dehydrogenase flavoprotein |
| **fumC** | Q88M20 | Fumarase C |
| **mdh** | Q88Q44 | Malate dehydrogenase |

### Glycolysis / ED / anaplerotic & overflow metabolism (9)

| Gene | UniProt | Function |
|------|---------|----------|
| **gapA** | Q88P44 | Glyceraldehyde-3-phosphate dehydrogenase |
| **pgk** | Q88D64 | Phosphoglycerate kinase |
| **eno** | Q88MF9 | Enolase |
| **tpiA** | Q88DV4 | Triosephosphate isomerase |
| **pykA** | Q88N54 | Pyruvate kinase |
| **ppc** | Q88MR4 | PEP carboxylase (anaplerotic) |
| **pgl** | Q88P30 | 6-phosphogluconolactonase (ED/PPP) |
| **aceA** | Q88FI0 | Isocitrate lyase (glyoxylate shunt) |
| **pta** | Q88PS4 | Phosphate acetyltransferase (acetate overflow) |

### Chemotaxis & motility (4)

| Gene | UniProt | Function |
|------|---------|----------|
| **cheY** | Q88EW2 | Chemotaxis response regulator |
| **cheZ** | Q88EW3 | CheY-P phosphatase |
| **fliG** | Q88ET5 | Flagellar motor switch (C-ring) |
| **pilA** | Q88Q62 | Type IV pilin |

### Membrane transport, iron & nitrogen acquisition (8)

| Gene | UniProt | Function |
|------|---------|----------|
| **oprD** | Q88NK1 | Outer-membrane porin D |
| **oprE** | Q88R99 | Outer-membrane porin E (anaerobically induced) |
| **tonB** | Q88C75 | TonB (energization of OM transport) |
| **exbB** | Q88C77 | ExbB (TonB system) |
| **amtB** | Q88CE8 | Ammonium transporter |
| **glnK** | Q88CE7 | PII nitrogen-regulatory protein |
| **pvdQ** | Q88IU8 | Pyoverdine maturation acylase |
| **fpvA** | Q88F81 | Ferripyoverdine TonB-dependent receptor |

### Aromatic / aromatic-amino-acid catabolism (2)

| Gene | UniProt | Function |
|------|---------|----------|
| **hpd** | Q88HC7 | 4-hydroxyphenylpyruvate dioxygenase |
| **fcs** | Q88HK0 | Feruloyl-CoA synthetase (ferulate catabolism) |

## Batch 3 — Aromatic Amino Acid (AAA) Biosynthesis Pathway (16 genes)

The shikimate → chorismate → Trp/Phe/Tyr biosynthetic pathway in KT2440 (taxon
160488). Complements the existing aromatic *catabolism* coverage (ben/cat/pca) with the
*anabolic* route to aromatic amino acids. Seeded via `fetch-gene`; Falcon (Edison)
deep-research reports generated per gene. **Status: reviews complete** — all
annotations adjudicated, descriptions/core_functions/references populated (e.g. trpC and
aroQ over-propagation fixes; aroA bifunctional EPSPS/TyrA module captured). Name variants not resolving as primary UniProt
symbols in KT2440 are covered by a resolved paralog (aroD→aroQ, aroF/aroG→aroH, aroL→aroK)
or are differently named / fused in *Pseudomonas* (trpG, pheC, tyrA).

### Shikimate trunk (common pathway, 7)

| Gene | UniProt | Function |
|------|---------|----------|
| **aroH** | Q88LR3 | DAHP synthase (3-deoxy-D-arabino-heptulosonate-7-P synthase) |
| **aroB** | Q88CV2 | 3-dehydroquinate synthase |
| **aroQ** | Q88IJ6 | 3-dehydroquinate dehydratase (type II) |
| **aroE** | Q88RQ5 | Shikimate dehydrogenase (AroE class, PP_0074); the paralog PP_3002/Q88IJ7 is an Ael1-class enzyme whose pathway role is unresolved |
| **aroK** | Q88CV1 | Shikimate kinase |
| **aroA** | Q88M05 | EPSP synthase (3-phosphoshikimate 1-carboxyvinyltransferase) |
| **aroC** | Q88LU7 | Chorismate synthase |

### Tryptophan branch (6)

| Gene | UniProt | Function |
|------|---------|----------|
| **trpE** | Q88QS1 | Anthranilate synthase component I |
| **trpD** | Q88QR7 | Anthranilate phosphoribosyltransferase |
| **trpC** | Q88QR6 | Indole-3-glycerol-phosphate synthase |
| **trpF** | Q88LE0 | N-(5'-phosphoribosyl)anthranilate isomerase |
| **trpA** | Q88RP7 | Tryptophan synthase α |
| **trpB** | Q88RP6 | Tryptophan synthase β |

### Phe/Tyr branch & aromatic aminotransferases (3)

| Gene | UniProt | Function |
|------|---------|----------|
| **pheA** | Q88M06 | Chorismate mutase / prephenate dehydratase (P-protein) |
| **tyrB** | Q88LG1 | Aromatic-amino-acid aminotransferase |
| **hisC** | Q88P86 | Histidinol-phosphate / aromatic aminotransferase |

## Priority Genes for Future Review

### Aromatic Catabolism (core P. putida biology)
- **benABCD** — Benzoate dioxygenase complex
- **catABC** — Catechol branch of β-ketoadipate pathway  
- **pcaGHBDCIJF** — Protocatechuate branch
- **nahABCDEF** — Naphthalene degradation (if present in KT2440 derivatives)
- **xylXYZ** — Toluene/xylene degradation (TOL plasmid genes)

### Central Metabolism & Biotechnology
- **phaABCZ** — Polyhydroxyalkanoate biosynthesis
- **glk**, **zwf**, **edd**, **eda** — Glucose catabolism (ED pathway, no EMP)
- **gcd** — Glucose dehydrogenase (periplasmic oxidation)
- **PP_1084** (oleC), **PP_1083** (oleD) — Olefin biosynthesis

### Rare Earth Element Biology
- **pedE** — Ca²⁺-dependent ethanol dehydrogenase (counterpart to pedH)
- **lanM** — Lanmodulin (lanthanide-binding protein)
- **lutH/lutABCDEF** — Lanthanide uptake and transport

### Solvent Tolerance
- **ttgABC**, **ttgDEF**, **ttgGHI** — Toluene efflux pumps (RND family)
- **srpABC** — Solvent resistance regulon

### Plant Interactions
- **pvdABCDES** — Pyoverdine siderophore biosynthesis
- **iaaM/iaaH** — Indole-3-acetic acid biosynthesis (auxin)
- **algABCDEFG** — Alginate biosynthesis

### Stress Response & Regulation
- **rpoS** — Stationary phase sigma factor
- **gacA/gacS** — Global regulatory two-component system
- **fleQ** — Flagellar/biofilm master regulator
- **cbrA/cbrB** — Carbon-nitrogen balance regulation

## Related Projects

- [SPKW-PSEPK](SPKW/SPKW-PSEPK.md) — Analysis of UniProtKB-KW annotation patterns in P. putida
- [REE](REE.md) — Rare earth element biology (pedH is a key gene)
- [BIOSENSORS](BIOSENSORS.md) — Biosensor applications (BenR is relevant)

## Notes

- P. putida KT2440 uses the Entner-Doudoroff pathway exclusively for glucose catabolism (no Embden-Meyerhof-Parnas pathway). This is important for annotation review — glycolysis terms may need careful handling.
- Many genes are annotated by homology to *P. aeruginosa* (PSEAE), but functional divergence is common — P. putida is non-pathogenic while P. aeruginosa is an opportunistic pathogen. Virulence-associated annotations transferred by homology should be scrutinized.
- The REE/lanthanide biology is relatively recent science (post-2011). Annotations for pedH and related genes may be incomplete or missing entirely.

---

# STATUS

## Genome-wide pathway/module curation

- [x] Re-scope P_PUTIDA from selected-gene project to genome-wide pathway/module curation umbrella.
- [x] Confirm working species/proteome: PSEPK / *P. putida* KT2440 / UniProt proteome `UP000000556`.
- [x] Confirm research provider policy: Asta for gene-level first-pass research; Falcon for module-level research; PaperBLAST optional; `perplexity-lite` secondary fallback.
- [x] Apply the 2026-07-20 operational override: OpenScientist for gene and module research while Edison/Falcon is unavailable, with full long-run timeouts.
- [x] Create module-first workplan in `projects/P_PUTIDA/P_PUTIDA_MODULE_PLAN.md`.
- [x] Refresh lightweight UniProt metadata snapshot before module clustering.
- [x] Build whole-proteome gene list from UniProt metadata.
- [x] Cluster all PSEPK proteins into first-pass module buckets from EC, KEGG, BioCyc, UniPathway, GO, InterPro/Pfam/PANTHER, keywords, and protein names.
- [x] Add species-aware module/pathway deep-research wrapper for module satisfiability work.
- [x] Select first pilot module/pathway batch: KEGG `ppu00400` with `tryptophan_biosynthesis` as the seeded neutral module.
- [x] Complete Falcon module-level research for `tryptophan_biosynthesis`.
- [x] Complete Falcon module + pathway + PSEPK research for `ppu00400`.
- [x] Fetch, run Asta, curate, and validate the first pilot gene batch: 28/28 KEGG `ppu00400` members.
- [x] Open the first module/pathway PR for `ppu00400` / `tryptophan_biosynthesis`: [PR #1874](https://github.com/ai4curation/ai-gene-review/pull/1874).
- [x] Curate the `ppu00470` D-amino-acid cell-wall precursor-supply boundary,
  preserving the unresolved cytoplasmic D-alanine source as a real hole.
- [ ] Publish the focused five-part `bacterial_aspartate_to_threonine_biosynthesis`
  batch with eight reviewed PSEPK pathway/paralog candidates.
- [ ] For each later module batch, full `fetch-gene` only the genes selected by module review.
- [ ] Track module satisfiability gaps, over-annotations, missing GO terms, and candidate new module documents.
- [x] Curate the PP_2842-PP_2849 UreA-G urease biogenesis and urea-hydrolysis batch as a separate three-stage module.

# NOTES

## 2026-08-11

Created the urease-biogenesis and urea-hydrolysis batch from the complete
reviewed PP_2842-PP_2849 `ureDABCEFG` locus. This corrects the first-pass
partition, which split `ureABC` into the broad KEGG arginine map and the four
activation proteins into a generic folding/turnover bucket. The reusable module
now separates apo-UreABC assembly, UreDEFG-dependent nickel/GTP activation, and
mature urea hydrolysis. General nickel uptake, urea transport, `ureJ`, and
downstream ammonia assimilation are recorded as context or follow-up rather
than core parts. Historical artifacts from `86cf4fd8e9` were inspected only
path-by-path; no giant commit was rebased or cherry-picked.

Curated the focused D-amino-acid cell-wall precursor-supply batch from broad
KEGG pathway `ppu00470`. The reusable module has three substantive parts:
MurI-dependent D-glutamate production, cytoplasmic D-alanine production, and
D-Ala-D-Ala ligation. The Ddl step uses DdlA-like and DdlB-like PANTHER
subfamilies as potentially redundant variants rather than inventing distinct
reactions for each KT2440 paralog.

The pathway is not fully satisfiable from current evidence. Q88GJ9 Alr/BSR has
a signal peptide, experimentally detected periplasmic activity, strong
lysine/arginine preference, and no detectable peptidoglycan effect under the
tested conditions. Q88CB2 DadX is cytoplasmic and alanine-specific, but its
direct contribution to cell-wall D-alanine has not been tested. The batch
therefore records DadX as `candidate_uncertain` and does not force either
racemase into the species-specific module assignment.

Started the focused bacterial aspartate-to-threonine batch from current
`origin/main`. The new boundary contains five ordered reactions: two shared
aspartate-family trunk reactions, homoserine formation shared with methionine,
and the ThrB/ThrC threonine-specific pair. Exact PSEPK representatives are
Q88EI9, Q88LE4, Q88MU8, Q88RK8, and Q88MU7. Q88LE2, Q88Q34, and Q88Q36 are
reviewed as paralog candidates without assuming equivalent in-vivo flux.

OpenScientist jobs were started for all eight genes, the reusable module, and
the module + ppu00260 + PSEPK satisfiability question with the full 8100/7200
allowances. The annotation-reviewer was consulted explicitly. Historical
commit `86cf4fd8e9` was inspected read-only; no giant cherry-pick or old broad
module restoration was used.

## 2026-07-05

Started the genome-wide expansion plan. The curation unit is now a pathway/module
rather than an individual gene: use UniProt metadata to build the whole-proteome
map, use modules as expected pathway structure, and spend full gene-review effort
only where the module pass creates an actionable curation question.

Updated provider policy: Asta is the normal gene-level first-pass research
provider for this organism; Falcon is the preferred module-level provider.
PaperBLAST remains useful as an opportunistic lookup, but not the main workflow.

Fetched the UniProt-derived gene list for the KT2440 reference proteome:
`projects/P_PUTIDA/data/psepk_gene_list.tsv` has 5,527 protein records, all with
`PP_` ordered locus tags. The snapshot contains 742 reviewed entries, 4,785
unreviewed entries, 1,452 entries with EC numbers, and 26 suggested review-name
collisions that are disambiguated by accession in the `suggested_review_name`
column.

Partitioned the 5,527 genes into first-pass pathway/module buckets using
organism-specific KEGG `ppu` pathway mappings as the primary source, UniPathway
as a fallback pathway source, and UniProt metadata heuristics for non-pathway
systems and unknowns. Current output has 161 primary buckets and 5,673
many-to-many pathway memberships. Primary assignments: 1,724 KEGG-pathway genes,
40 UniPathway-fallback genes, 1,789 functional-module genes, 1,149 orphan genes
with EC/domain signal, and 825 unknown/minimal-signal genes.

Added `scripts/module_pathway_taxon_deep_research_wrapper.py` and
`templates/module_pathway_taxon_research.md.j2` for module + pathway + taxon
deep research. For PSEPK, the wrapper resolves `projects/P_PUTIDA` automatically,
uses the local pathway partition to add candidate genes, and writes reports under
`projects/P_PUTIDA/deep-research/`.

Built `projects/P_PUTIDA/data/psepk_pathway_worklist.tsv` with 161 pathway/module
bucket rows. Selected the first pilot batch: KEGG `ppu00400` ("Phenylalanine,
tyrosine and tryptophan biosynthesis") seeded by the existing neutral
`modules/tryptophan_biosynthesis.yaml` module. The generated checklist
`projects/P_PUTIDA/batches/ppu00400_tryptophan_biosynthesis.md` has 28 candidate
KEGG members, 20 genes whose primary bucket is `ppu00400`, 15 existing review
files, and 0 existing Asta research files.

Attempted `just module-deep-research-falcon tryptophan_biosynthesis`, but the
command stalled in `uv` dependency/environment bootstrap before reaching
`deep-research-client` or the Falcon provider; the run was interrupted without
creating `modules/tryptophan_biosynthesis-deep-research-falcon.md`. The global
`deep-research-client` executable is not on PATH, so the configured execution
route remains blocked on `uv run` completing successfully.

Later in the same local session, fixed the provider execution route by updating
the deep-research wrappers to call `uvx --from deep-research-client[cyberian]==0.2.7rc1
deep-research-client` instead of bootstrapping the full project environment for
each run. Falcon is documented operationally as a long-running provider for this
project; the first completed Falcon module runs took about 22 minutes each.

Completed Falcon research for the pilot:

- `modules/tryptophan_biosynthesis-deep-research-falcon.md`
- `projects/P_PUTIDA/deep-research/PSEPK__tryptophan_biosynthesis__ppu00400-deep-research-falcon.md`

Fetched all missing review folders for the 28 KEGG `ppu00400` members and ran
Asta gene-level retrieval for all 28. The regenerated checklist
`projects/P_PUTIDA/batches/ppu00400_tryptophan_biosynthesis.md` now records 28
existing review files, 28 curated review files, and 28 Asta reports.

Completed the first-pass curation of all `ppu00400` batch gene reviews. Newly
curated stubs included the aroE paralogs, aroQ paralogs, aroF-I/aroF-II, `pabA`
(treated as the TrpG-like anthranilate synthase amidotransferase component for
the tryptophan module), `quiA`, `amaC`, `PP_3768`, and `phhA`. The Falcon
module/taxon report recommends keeping the neutral `tryptophan_biosynthesis`
module boundary strict at chorismate to L-tryptophan and treating upstream
shikimate genes, phenylalanine/tyrosine branch genes, and quinate-catabolic
genes as neighboring or shared-pathway context rather than core tryptophan
module members.

Validation run on 2026-07-05 PDT / 2026-07-06 UTC:

- `just validate PSEPK <gene>` for all 28 genes in
  `projects/P_PUTIDA/batches/ppu00400_tryptophan_biosynthesis.tsv`
- `uv run linkml-validate -s src/ai_gene_review/schema/gene_review.yaml -C ModuleReview modules/tryptophan_biosynthesis.yaml`

All validations passed. Remaining warnings are non-blocking and mostly note that
the gene reviews do not cite Asta reports directly; that is expected for this
light first pass because Asta is retained as retrieval context rather than used
as a hypothesis source unless it adds curation-changing evidence.

Opened draft PR [#1874](https://github.com/ai4curation/ai-gene-review/pull/1874)
for the `ppu00400` / `tryptophan_biosynthesis` pilot batch.
