# RnrL (ribonucleotide reductase R1) review notes

## Literature journal
- UniProt P48591: [source: file:DROME/RnrL/RnrL-uniprot.txt "Catalyzes the biosynthesis of deoxyribonucleotides from the corresponding ribonucleotides."]; allosteric ATP/dNTP control on the M1 subunit.
- Compensatory growth: [source: PMID:21926302 "We find specific alleles of bunched (bun) and Ribonucleoside diphosphate reductase large subunit (RnrL) reduce compensatory growth in the imaginal disc"]
- Deep research (falcon) summarizes RNAi in intestinal stem cells [source: file:DROME/RnrL/RnrL-deep-research-falcon.md "In adult midgut intestinal stem cells, four days of RnrL RNAi increased the replication-associated markers γH2Av and RpA70-GFP, delayed S phase, and impaired proliferation"], IRBIT regulation (Arnaoutov and Dasso 2014; Arnaoutov et al. 2020) and maternal requirement (Perez-Mojica et al. 2025).

## Curation decisions
- Core: R1 catalytic subunit (GO:0004748) in deoxyribonucleotide biosynthesis, RNR complex, cytosol.
- Tissue regeneration (IMP) kept as non-core: reflects proliferative nucleotide demand.
- Not curated (not in GOA/cache): IRBIT binding (PMID not cached), stem-cell RNAi preprint.


## 2026-12-14 PANTHER 19.0 IBA phylogenetic audit

- Generated `RnrL-phylo.yaml` against PANTHER 19.0 (`PTHR11573`, 186 leaves in 118 species and 7 subfamilies; `P48591` leaf `PTN000171433` in `PTHR11573:SF6` lies 14 speciation steps below LUCA root `PTN000171388`, 0 duplications, path length `1.735`, joining 1:1 Bilateria orthologs human `RRM1` `P23921` at `75.8%` identity and mouse `Rrm1` `MGI:MGI:98180` at `75.6%` identity over 763 aligned columns). Also verified `just mod-description-deep-research DROME RnrL` (`no_curated: 1`).
- Audited all 4 GOA `IBA` rows (`GO:0004748`, `GO:0005524`, `GO:0005971`, `GO:0009263`), recording `propagation_review` (`NO_FAILURE_CORE`, aligned with `PTHR11573-review.yaml` `SOUND` assessments), and omitted the unannotated eukaryotic `GO:0005737` (`cytoplasm`) location from `core_functions` per `projects/CYTOPLASM.md`.
