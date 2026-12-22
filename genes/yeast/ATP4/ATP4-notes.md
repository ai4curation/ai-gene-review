# ATP4 (Saccharomyces cerevisiae S288C, UniProtKB:P05626) — Curator Notes

## 1. Identity, Nomenclature, and Foundational Structural/Genetic Role (`PANTHER:PTHR12733:SF3`)
- **Gene / Protein**: *Saccharomyces cerevisiae* `ATP4` (`SGD:S000005999`, `YPL078C`, mitochondrial F1Fo ATP synthase subunit 4 / subunit `b`; `UniProtKB:P05626`, sequence version 2, 244 aa; PANTHER 19.0 leaf `PTN000296547` in `PANTHER:PTHR12733:SF3` — experimental PAINT seed for all 4 family-root `PTN000977877` annotations).
- **Nomenclature caution**: Yeast `ATP4` encodes mitochondrial F1Fo ATP synthase peripheral-stalk subunit 4 (`b`) and is unrelated to apicomplexan P-type Na+-ATPase `PfATP4` or vertebrate gastric H+/K+-ATPase `ATP4A`/`ATP4B`.
- **Presequence processing & atomic cryo-EM architecture**:
  - Purified from yeast mitochondrial Fo by Velours et al. (`PMID:2883007`), with N-terminal Edman sequencing (`Met-Ser-Ser-Thr-Pro-Glu-Lys-Gln-Thr-Asp`, residues `36-45`) and `ATP4` gene cloning (`PMID:2892678`) establishing cleavage of a 35-aa basic mitochondrial matrix-targeting presequence (`1..35`) to yield the 209-aa mature polypeptide (`36..244`, 23.25 kDa).
  - Resolved across yeast Complex V cryo-EM reconstructions from 24 A (`PMID:18722382`) to 3.5–3.6 A in dimeric Fo (`PMID:29074581`, PDB `6B2Z`/`6B8H`, chain `b` residues `36-244`) and lipid-bilayer holoenzyme (`PMID:29650704`, PDB `6CP6`, chain `Z` residues `36-244`), defining:
    1. **Dual-TM Fo membrane-wedge hairpin (`36-108`)**: amphipathic matrix segment, first inner-membrane transmembrane helix `bH2` (`66-81`, `KD = 1.650`), short IMS loop (`82-90`, `NELYVINDE`, carrying `Glu83` and `Tyr85`) required for Complex V dimer/oligomer stability (`PMID:18293929`), and second transmembrane helix `bH3` (`90-108`, `KD = 1.994`, N-capped by `Glu90` and carrying essential hydrophobic packing pair `Leu103-Val104` = mature `Leu68-Val69`, `PMID:8068646`).
    2. **Continuous matrix peripheral-stalk stator rod (`109-222`)**: forms a coiled-coil/helical bundle with yeast peripheral-stalk subunits `d` (`Atp7p`), `h` (`Atp14p` / mammalian `F6` ortholog, contacting `Val211` aligned to human `Val219`), and `8` (`Atp8p`), phosphorylated at `Ser144` (`PMID:17761666`).
    3. **C-terminal OSCP-tethering hook `bH4` (`223-244`)**: antiparallel helix carrying conserved hydrophobic residues (`Ile232`, `Ile235`, `Leu238`) binding the C-terminal domain of `Atp5p` (`OSCP`) (`PMID:29650704`).

## 2. Key Yeast Genetic & Biochemical Findings
- **Gene disruption (`PMID:2553130`)**: `atp4` null mutants completely lack oxidative phosphorylation, destabilize F1 attachment to the inner membrane, and impair Fo subunit 6 (`Atp6p`) biogenesis.
- **Hydrophobic `bH3` coupling mutation (`PMID:8068646`)**: Chromosomal replacement of mature `Leu68-Val69` (precursor `Leu103-Val104` in `bH3`) with `Arg-Glu` abolishes F1–Fo assembly and respiratory growth at 37 degrees C, impairs energy coupling at 28 degrees C, increases oligomycin `I50` 2–3-fold for both ATPase and ATP synthase activities, and opens an oligomycin-insensitive, DCCD-sensitive proton-dissipating leak pathway through Fo.
- **IMS loop deletions & Complex V oligomerization (`PMID:18293929`)**: Progressive deletions in the IMS loop linking TM1 (`bH2`) and TM2 (`bH3`) preserve monomeric growth on nonfermentable carbon sources and retain subunit `g` on monomers, but destabilize dimeric/oligomeric ATP synthase supercomplexes, alter subunit `4`/`g`/`6`/`e` disulfide cross-linking, and deform inner-membrane crista morphology.
- **Purified proteoliposome reconstitution (`PMID:20691145`)**: Mass-spectrometrically verified purified yeast `MFoF1` (containing `Atp4p` and all subunits except `k`) reconstituted into phosphatidylcholine/phosphatidic acid liposomes catalyzes ΔpH/Δψ-driven, oligomycin- and uncoupler-sensitive rotary ATP synthesis up to `120 s^-1`.
- **Historical `PMID:4256832` (Tzagoloff & Meagher 1971)**: Early biochemical characterization of rutamycin-sensitive yeast mitochondrial ATPase (`J Biol Chem` 1971, PubMed title-only entry without abstract); inner-membrane localization of `Atp4p` (`GO:0005743`) is independently confirmed at atomic resolution by `PMID:29074581` and `PMID:18722382`.

## 3. Audit of `ATP4-deep-research-sgd.md` (`SGD:S000005999`)
- **Verbatim SGD text**: *"Subunit b of the stator stalk of mitochondrial F1F0 ATP synthase; ATP synthase is a large, evolutionarily conserved enzyme complex required for ATP synthesis; contributes to the oligomerization of the complex, which in turn determines the shape of inner membrane cristae; phosphorylated"*
- **Curatorial verdict (`correctness: VERIFIED`, `relevance: HIGH`)**: Every clause is concise, accurate, and directly supported by primary yeast studies: stator-stalk subunit `b` identity and requirement for ATP synthesis (`PMID:2553130`, `PMID:8068646`, `PMID:29074581`, `PMID:29650704`), contribution to Complex V oligomerization and inner-membrane crista morphogenesis (`PMID:18293929`, `PMID:29074581`), and mitochondrial phosphorylation at `Ser144` (`PMID:17761666`, `PMID:24769239`). Zero `source_defects` needed on SGD's description.

## 4. GOA Annotation Review Summary (20 deduplicated stub rows covering all 21 GOA rows)
- **`ACCEPT` (Core)**:
  - `GO:0045259` (`proton-transporting ATP synthase complex`, `part_of`: `IBA`, `IDA PMID:18722382`, `NAS PMID:20691145`)
  - `GO:0046933` (`proton-transporting ATP synthase activity, rotational mechanism`, `contributes_to`: `IBA`, `IDA PMID:20691145`)
  - `GO:0005743` (`mitochondrial inner membrane`, `is_active_in`/`located_in`: `IBA`, `IDA PMID:4256832`, `IEA SubCell`)
  - `GO:0005739` (`mitochondrion`, `located_in`/`is_active_in`: `HDA PMID:16823961`, `HDA PMID:24769239`, `IEA SubCell`, `IMP PMID:18293929`)
- **`TOO_GENERAL`**:
  - `GO:0015986` (`proton motive force-driven ATP synthesis`, `involved_in`: `IBA`, `IDA PMID:20691145` [covers both ComplexPortal and SGD GOA rows], `IEA InterPro`, `IMP PMID:8068646`) — true compartment-neutral parent term marked uniformly `TOO_GENERAL` across all existing rows and subsumed by `NEW` `IDA` `GO:0042776` (`PMID:20691145`).
- **`KEEP_AS_NON_CORE` (Secondary assayed holoenzyme / supramolecular assembly roles)**:
  - `GO:0046961` (`proton-transporting ATPase activity, rotational mechanism`, `contributes_to`, `IMP PMID:8068646`) — reverse oligomycin-sensitive F1Fo ATPase/proton-pumping activity assayed directly in `atp4` `Leu68-Val69` mutants (`contributes_to`), secondary to physiological forward ATP synthesis (`GO:0046933`).
  - `GO:0065003` (`protein-containing complex assembly`, `involved_in`, `IMP PMID:18293929`) — reflects the IMS loop of `Atp4p` stabilizing dimeric/oligomeric Complex V supercomplexes; true but broad/non-core relative to primary Complex V stator coupling.
- **`MARK_AS_OVER_ANNOTATED`**:
  - `GO:0015078` (`proton transmembrane transporter activity`, `enables`, `IEA InterPro`) and `GO:1902600` (`proton transmembrane transport`, `involved_in`, `IEA GO_REF:0000120`) — non-channel peripheral-stalk stator subunit; protons translocate via `Atp6p` half-channels and the `Atp9p` `c10` ring (`PMID:29074581`).
- **`NEW` (Core mitochondrial process specificity)**:
  - Propose `GO:0042776` (`proton motive force-driven mitochondrial ATP synthesis`, `involved_in`) supported by `PMID:20691145`, `PMID:8068646`, and `PMID:29074581` so yeast `ATP4` carries the same mitochondrial-specific child term already curated on human `ATP5PB` and mouse `Atp5pb`.
