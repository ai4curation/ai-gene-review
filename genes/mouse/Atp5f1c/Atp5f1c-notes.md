# Curation Notes for Mouse `Atp5f1c` (`UniProtKB:Q91VR2`)

## 1. Identity and Family Placement

- **Gene / Protein**: Mouse `Atp5f1c` (synonym `Atp5c1`; `MGI:107777`), encoding mitochondrial F1Fo-ATP synthase central-stalk subunit gamma (`UniProtKB:Q91VR2`, sequence version 1, 298 aa precursor: residues 1–25 mitochondrial transit peptide, residues 26–298 mature 273-aa chain).
- **Orthology and conserved rotor motifs**: One-to-one mammalian ortholog of human `ATP5F1C` (`P36542`), sharing identical precursor length (298 aa) and identical 1-based residue coordinates across all three conserved F1 rotor patches (`file:interpro/panther/PTHR11693/PTHR11693-bioinformatics/RESULTS.md`):
  - N-terminal DELSEED-contacting collar: `Lys43`, `Thr45` (`NIQKITK`, 40–46).
  - Rossmann-like globular foot core: `Asp99`, `Arg100`, `Gly101`, `Cys103`, `Gly104` (`DRGLCG`, 99–104).
  - C-terminal catch-loop and central bearing: `Arg277`, `Arg279`, `Gln280`, `Glu286`, `Gly293` (`NRTRQAVITKELIEIISGA`, 276–294).
- **PANTHER 19.0**: Leaf `PANTHER:PTN000190401` in `PANTHER:PTHR11693:SF22` (*ATP SYNTHASE SUBUNIT GAMMA, MITOCHONDRIAL*).

## 2. Experimental Evidence in Mouse and Mammalian Orthologs

- **Mitochondrial inner-membrane and multi-tissue mitochondrial proteomics**:
  - `PMID:12865426`: Directly identified `Atp5f1c` in highly purified mouse liver mitochondrial inner membranes [source: PMID:12865426 "To achieve this goal we have used a novel approach combining the use of highly purified mouse liver mitochondrial inner membranes, extraction of membrane proteins with organic acid, and two-dimensional liquid chromatography coupled to tandem mass spectrometry."].
  - `PMID:14651853` and `PMID:18614015` (MitoCarta): Confirmed mouse `Atp5f1c` across purified mitochondria from 4 (`PMID:14651853`) and 14 (`PMID:18614015`) mouse tissues.
- **Post-translational regulation and physiological modulation in mouse**:
  - `PMID:36160705`: Ionizing radiation induces hyperacetylation of mouse cardiac `Atp5f1c` at `Lys55` (`K55-Ac`, at the top of the N-terminal rotor alpha-helix), which lowers ATP synthase enzymatic activity and ATP synthesis and promotes cardiomyocyte senescence; `Sirt4` and `Sirt5` regulate `K55` deacetylation [source: PMID:36160705 "Atp5f1c K55-Ac decreased ATP enzyme activity and synthesis. Atp5f1c K55 acetylation induced cardiomyocyte senescence, and Sirt4 and Sirt5 regulated Atp5f1c K55 deacetylation."].
  - `PMID:32973183`: Heme-responsive `MFSD7C` (`FLVCR2`, `UniProtKB:Q91X85`) physically associates with Complex V (`Atp5f1c`) under low-heme conditions to favor coupled mitochondrial ATP synthesis over SERCA2b-mediated thermogenesis [source: PMID:32973183 "When heme levels are low, MSFD7C promotes ATP synthesis by interacting with components of the electron transport chain (ETC) complexes III, IV, and V, and destabilizing sarcoendoplasmic reticulum Ca2+-ATPase 2b (SERCA2b)."].
  - `PMID:39814280`: `Atp5f1c` expression is reduced in midbrain and peripheral CD4+ T cells in LPS- and 6-OHDA-induced Parkinson's disease mouse models, and `Atp5f1c` overexpression restores cellular ATP production.
- **UniProt `CC:FUNCTION` typo (`file:mouse/Atp5f1c/Atp5f1c-uniprot.txt`)**:
  - Propagates from `P36542` the typographical error `"ATP synthase complex consist of a soluble F(1) head domain - the catalytic core - and a membrane F(1) domain - the membrane proton channel."` (`"membrane F(1)"` instead of `"membrane F(0)"`); recorded in `reference_review.source_defects`.

## 3. Annotation Review Summary (21 GOA Rows)

- **Core accepted terms (`ACCEPT`)**:
  - `GO:0046933` (`proton-transporting ATP synthase activity, rotational mechanism`; `IBA` `contributes_to`, `IEA` `enables` with `INTERPRO` `WRONG_QUALIFIER` `source_defects`, `ISO` from human `P36542` `contributes_to`).
  - `GO:0042776` (`proton motive force-driven mitochondrial ATP synthesis`; `ISO` from `P36542`).
  - `GO:0045259` (`proton-transporting ATP synthase complex`; `IEA`, `ISO` from rat `RGD:620011` and human `P36542`, `ISS` from bovine `P05631`).
  - `GO:0005739` (`mitochondrion`; `IEA`, `IDA` `PMID:14651853`, `IDA` `PMID:18614015`; kept per `ORGANELLES.md`) and `GO:0005743` (`mitochondrial inner membrane`; `IBA`, `IEA`, `ISO`, `ISS`, `IDA` `PMID:12865426`).
- **Secondary kept terms (`KEEP_AS_NON_CORE`)**:
  - `GO:0016887` (`ATP hydrolysis activity`, `ISO` from `RGD:620011` `contributes_to`): Reverse F1 ATPase mode.
- **Imprecise / subsumed ancestor terms (`TOO_GENERAL`)**:
  - `GO:0015986` (`proton motive force-driven ATP synthesis`; `IBA`, `IEA`): Compartment-neutral ancestor entailed by accepted `GO:0042776` (`proton motive force-driven mitochondrial ATP synthesis`).
- **Removed terms (`REMOVE`)**:
  - `GO:0005515` (`protein binding`, `IPI` `PMID:32973183` with `Q91X85`): Uninformative bare protein-binding term per repository policy.
  - `GO:0043209` (`myelin sheath`, `HDA` `PMID:17634366`): High-throughput gel-based proteomic contamination of purified CNS myelin membrane preparations by abundant axonal/oligodendrocyte inner-mitochondrial-membrane Complex V (`PMID:17634366` specifically validated `SIRT2` myelin transport via immunoelectron microscopy, not mitochondrial `Atp5f1c`).
