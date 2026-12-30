# C1R (human, UniProt P00736) — review notes

Reviewed 2026-12-22. Status DRAFT. All 66 GOA rows reviewed; rows sharing a term share a verdict.

## What the gene is

Complement C1r, the autoactivating serine protease of the C1 complex (CUB1-EGF-CUB2-CCP1-CCP2-SP;
triad His502/Asp557/Ser654). Two C1r molecules form the centre of the Ca2+-dependent C1s-C1r-C1r-C1s
tetramer that binds C1q.
[source: PMID:11673533 "The first enzymatic event in the classical pathway of complement activation is autoactivation of the C1r subcomponent of the C1 complex."]
[source: PMID:11673533 "Activated C1r then cleaves and activates zymogen C1s."]
[source: PMID:11445589 "Both wild-type fragments were recovered as two-chain, activated proteases, whereas all mutants retained a single-chain, proenzyme structure, providing the first experimental evidence that C1r activation is an autolytic process."]
C1r2s2 also stabilises C1q on surface IgG, including on S. aureus
[source: PMID:34155115 "More detailed molecular investigations revealed that C1r2s2 proteases are important for generating stable C1q–IgG complexes on various target surfaces."].

## Sources and limits

- `C1R-uniprot.txt` (FUNCTION, CATALYTIC ACTIVITY, ACTIVITY REGULATION, SUBUNIT, SUBCELLULAR LOCATION,
  DOMAIN, PTM, disease entries).
- All 27 GOA PMIDs are cached in the working tree. Full text for PMID:20178990, 23533145, 27745832,
  28104818, 28514442, 28742139, 31749804, 33961781, 34155115 (the BioPlex papers read only at abstract
  level); the rest are abstract-only, and PMID:6249812 and PMID:6271784 are title-only (accepted on the
  curator's reading, `correctness: UNVERIFIED`).
- Reactome: seven of the eight cited entries were materialized from HEAD into `reactome/` and read;
  titles filled from `display_name`. R-HSA-173623 (classical pathway TAS) is not cached and
  reactome.org is blocked; its title stays the stub placeholder.
- QuickGO ancestors: GO:0031638 zymogen activation is under GO:0006508 proteolysis (so proteolysis is
  TOO_GENERAL); GO:0006958 is under GO:0006956 and GO:0006955.
- PubMed (eutils via MCP): `C1r autoactivation C1s cleavage mechanism` → 3 hits (10982804, 23589288,
  27273087); none cached, none quoted.
- No PANTHER/phylo extract (PANTHER data unreachable), so no IBA row is overruled. No provider deep research.

## Decisions

- Core: serine-type endopeptidase activity, in classical pathway activation and zymogen activation
  (autoactivation, then C1s activation), in the C1 complex, extracellular region and cell surface.
- 7 bare `GO:0005515` rows REMOVE under the protein-binding policy: partner C1s (P09871) on six rows,
  SERPING1 (P05155, inhibitor) on one.
- `GO:0008236` serine-type peptidase activity (TAS, PMID:2834284) MODIFY → GO:0004252: the same paper
  backs the GO:0004252 TAS row and the activity is endopeptidic.
- `GO:0140313` molecular sequestering activity (EXP, DisProt, PMID:20178990) MODIFY laterally →
  GO:0005509 calcium ion binding. The full text shows Ca2+ binding by CUB2 with folding; nothing shows
  sequestering. Possible DisProt mapping error; not recorded as a formal source defect because the
  DisProt entry itself was not read.
- Proteolysis, immune response, complement activation: TOO_GENERAL (descendants accepted).
- Calcium ion binding and identical protein binding: KEEP_AS_NON_CORE (structural).
- Extracellular exosome (HDA): MARK_AS_OVER_ANNOTATED. Blood microparticle (IBA + HDA):
  KEEP_AS_NON_CORE (IBA not overruled without the tree; rows kept consistent).
