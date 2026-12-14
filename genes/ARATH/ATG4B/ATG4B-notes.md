# Curation Notes for *Arabidopsis thaliana* `ATG4B` (`Q9M1Y0`, `AT3G59950`)

## Identity, Isoforms & Phylogenetic Placement
- **UniProtKB**: `Q9M1Y0` (`ATG4B_ARATH`, SV=1, 477 aa; TAIR:`AT3G59950` / locus `2080447`).
- **PANTHER 19.0**: `PANTHER:PTHR22624` (*CYSTEINE PROTEASE ATG4*), Brassicaceae subfamily `PTHR22624:SF54` (*CYSTEINE PROTEASE ATG4B*), leaf `PTN000504668` (sister to *Arabidopsis* `ATG4A` `Q8S929` `AT2G44140` in `PTHR22624:SF49` across the pre-Brassicaceae duplication `PTN000504667`).
- **Conserved C54 Active-Site & Recognition Architecture** (`interpro/panther/PTHR22624/PTHR22624-bioinformatics/RESULTS.md`):
  - Oxyanion-hole tyrosine: `Tyr153`
  - Catalytic nucleophile: `Cys173` (`169-VNWGCMLRS-177`; `Ser177` at +4 rather than vertebrate `Cys`)
  - Active-site substrate-tail clamp: `Trp241` (`237-AAGSWVGPY-245`)
  - Catalytic aspartate & histidine: `Asp368` and `His370` (`364-GFYLDPHDVQQ-374`)
  - C-terminal classical LIR motif: `474-WQLL-477`
- **Splice Isoforms (`alternative_products`)**:
  - `Q9M1Y0-1`: Canonical full-length 477-aa catalytically active enzyme.
  - `Q9M1Y0-2` (`VSP_025233, VSP_025234, VSP_025235`, attributed to intron retention in `ATG4B-uniprot.txt`): Lacks residues `1..86`, substitutes `329..353`, and deletes residues `354..477`, completely removing catalytic triad residues `Asp368` and `His370` as well as the C-terminal `474-WQLL-477` LIR motif — **catalytically inactive** as a peptidase/delipidase.

## Core Biochemical & Genetic Evidence
1. **Redundant pro-ATG8 C-terminal priming and ATG8-PE deconjugation (`PMID:15494556`, `PMID:15178341`)**:
   - *Arabidopsis* expresses nine `ATG8` paralogs (`ATG8a`-`ATG8i`, where `ATG8a`-`ATG8g` carry C-terminal extensions after the conserved glycine while `ATG8h` and `ATG8i` terminate naturally at the catalytic glycine) and two `ATG4` paralogs (`ATG4a` and `ATG4b`, sharing 71% sequence identity).
   - Yoshimoto et al. 2004 (`PMID:15494556`) demonstrated that `ATG4b` (like `ATG4a`) cleaves the C-terminal extensions of `ATG8a`-`ATG8g` (and ectopic C-terminal `3xmyc` tags on `ATG8h`/`ATG8i`) when co-expressed in `Δatg4Δatg8` yeast, and complements yeast `atg4` autophagy defects (`PMID:15178341`, `PMID:15494556`).
   - Single T-DNA null mutants (`atg4a-1` or `atg4b-1`) retain ATG8 lipidation, whereas the `atg4a4b-1` double mutant completely abolishes ATG8 lipidation, autophagosome/autophagic-body accumulation, and vacuolar delivery of all `GFP-ATG8` reporters — crucially including naturally glycine-ending `GFP-ATG8i`, proving that ATG4-mediated deconjugation (`GO:0019786`) is essential for plant autophagy alongside C-terminal priming (`GO:0004197`) (`PMID:15494556`).
   - Later kinetic comparison (Woo et al. 2014) showed `ATG4a` is ~3-fold more catalytically active than `ATG4b` in vitro and both are reversibly inhibited by `H2O2` oxidation.
2. **Cytosolic localization (`NEW` `GO:0005829` cytosol; `REMOVE` `GO:0009507` chloroplast)**:
   - Uncleavable `GFP-ATG8-A` variants and unprocessed `ATG8` in `atg4a4b-1` accumulate in the high-speed supernatant (`HSS`) / diffuse cytosol (`PMID:15494556`), and `ATG4B` lacks any N-terminal plastid transit peptide or transmembrane segment.
   - GOA carries only broad `GO:0005737` (`cytoplasm`, marked `TOO_GENERAL` once `NEW` `GO:0005829` `cytosol` is added) plus an erroneous TAIR `ISM` (`GO_REF:0000122`, AtSubP sequence-model prediction) to `GO:0009507` (`chloroplast`), which is `REMOVE`d with a `WRONG_TERM` `source_defects` entry on `TAIR`.
3. **PAINT Over-propagated Selective Autophagy IBAs (`MARK_AS_OVER_ANNOTATED`)**:
   - In alignment with `PTHR22624-review.yaml` (`SF54` listed in `affected_subfamilies`), all three root-node selective-autophagy IBAs seeded solely from yeast or metazoans — `GO:0034727` (`piecemeal microautophagy of the nucleus`, yeast Nvj1-Vac8 seed), `GO:0000423` (`mitophagy`, human `ATG4B`/`ATG4D` seeds), and `GO:0035973` (`aggrephagy`, worm `atg-4.1` seed) — are marked `MARK_AS_OVER_ANNOTATED` with verbatim quotes from `ATG4B-phylo.yaml`.
