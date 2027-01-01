# Curation Notes for *Arabidopsis thaliana* `ATPC1` (`UniProtKB:Q01908`)

## 1. Identity, Nomenclature, and Family Placement

- **Gene / Protein**: *Arabidopsis thaliana* `ATPC1` (`At4g04640`, `T19J18.4`; mutant alleles `dpa1` and `cfq`), encoding chloroplastic CF1CFo-ATP synthase central-stalk subunit gamma-1 (`UniProtKB:Q01908`, sequence version 1, 373 aa precursor: residues 1–50 cleavable Ser/Thr-rich chloroplast stromal transit peptide, residues 51–373 mature 323-aa polypeptide, `PMID:1826905`).
- **PANTHER 19.0 & conserved rotor + redox-switch coordinates (`file:interpro/panther/PTHR11693/PTHR11693-bioinformatics/RESULTS.md`)**:
  - Leaf `PANTHER:PTN000190456` in `PANTHER:PTHR11693:SF42` (*ATP SYNTHASE GAMMA CHAIN 1, CHLOROPLASTIC*).
  - **N-terminal DELSEED-contacting collar**: `Lys68`, `Thr70` (`NIQKITK`, positions 65–71; mature `Lys18`/`Thr20`).
  - **Globular Rossmann-like alpha/beta core**: `Asp135`, `Arg136`, `Gly137`, `Leu138`, `Cys139`, `Gly140` (`DRGLCG`, positions 135–140).
  - **Chloroplastic CD-loop reversible regulatory dithiol**: `Cys249` and `Cys255` (`EICDINGTC`, positions 247–255; mature `Cys199`–`Cys205`; `FT DISULFID 249..255`), embedded within the 46-residue Viridiplantae CD-loop insertion (`Thr224`–`Asp289`).
  - **C-terminal catch-loop and central bearing**: `Arg352`, `Arg354`, `Gln355`, `Glu361`, `Gly368` (`NRTRQAVITKELIEIISGA`, positions 351–369).

## 2. Primary Genetic, Biochemical, and Physiological Literature in *Arabidopsis*

- **Discovery and light-regulated expression of `ATPC1` vs `ATPC2` (`PMID:1826905`)**:
  - Cloned intronless *A. thaliana* `atpC1` (373 aa, 50-aa transit peptide) and `atpC2` (`AT1G15700`, `Q01909`, 386 aa, 60-aa transit peptide); `atpC1` mRNA is light-inducible and expressed at >=140-fold higher levels than `atpC2` in illuminated shoots, whereas `atpC1` mRNA is undetectable in dark-adapted plants [source: PMID:1826905 "Poly(A)+ mRNAs corresponding to atpC1 (1.5 kilobases) and atpC2 (2.5 kilobases) were detected in illuminated plants, the amount of the former being at least 140 times that of the latter."].
- **Seedling-lethal `dpa1` knockout and photophosphorylation requirement (`PMID:14576160`)**:
  - T-DNA inactivation of `atpC1` (`dpa1`, *deficiency of plastid ATP synthase 1*) abolishes detectable gamma-1 protein, destabilizes the entire thylakoid CF1CFo holoenzyme (uncompensated by endogenous low-level `ATPC2`), and completely abolishes photophosphorylation even under reducing conditions [source: PMID:14576160 "As a consequence of the destabilized ATP synthase complex, photophosphorylation is abolished even under reducing conditions."].
  - Crucial curation distinction on `GO:0009772` (`photosynthetic electron transport in photosystem II`, `IMP` `PMID:14576160`, `acts_upstream_of_or_within`): Blocking proton efflux through CF1CFo in illuminated `dpa1` leaves causes thylakoid lumen hyper-acidification, thylakoid swelling, and massive ΔpH-triggered non-photochemical fluorescence quenching (`qE`) that secondarily downregulates PSII quantum yield [source: PMID:14576160 "Spectroscopic and biochemical studies have shown that a high proton gradient is responsible for most quenching. Thylakoids of illuminated dpa1 plants were swollen due to an increased proton accumulation in the lumen."]. Marked `MARK_AS_OVER_ANNOTATED` because `acts_upstream_of_or_within` reflects an indirect bioenergetic feedback consequence of abolished transthylakoid proton efflux rather than a direct role in PSII electron transport.
- **Thioredoxin-modulated `Cys249`–`Cys255` CD-loop disulfide switch (`PMID:17959606`, `PMID:22328157`)**:
  - `PMID:17959606`: The `cfq` (*coupling factor quick recovery*) missense mutation (`E244K`, five residues upstream of `Cys249`) raises the midpoint redox potential (`Em,7.9`) of the `Cys249`–`Cys255` regulatory disulfide by +39 mV, impairing thioredoxin-mediated photoreduction and restricting chloroplast ATP synthesis and leaf assimilation under low light [source: PMID:17959606 "Equilibrium redox titration revealed that this mutation made the regulatory sulfhydryl group energetically much more difficult to reduce relative to the wild type (i.e. raised the Em,7.9 by 39 mV). Enzymatic studies using isolated chloroplasts showed significantly lower light-induced ATPase and ATP synthase activity in the mutant compared with the wild type."].
  - `PMID:22328157`: Demonstrates in vivo that `ATPC1` (`gamma1`)-containing CF1CFo exhibits classical light-induced thioredoxin redox gating (oxidized/autoinhibited in the dark to prevent wasteful stromal ATP hydrolysis; reduced/activated in the light), whereas `ATPC2` (`gamma2`, `gamera`) remains constitutively reduced and active in both light and dark to support non-photosynthetic plastids [source: PMID:22328157 "The γ(1)-containing ATP synthase shows classical light-induced redox regulation, whereas the mutant expressing only γ(2)-ATP synthase (gamma exchange-revised ATP synthase, gamera) shows equally high ATP synthase activity in the light and dark."].
- **Biogenesis via stromal chaperone `PAB` (`PMID:25775508`)**:
  - `PAB` (`AT4G34090`, `UniProtKB:Q94JY0`) binds newly folded `ATPC1` downstream of `Cpn60` to chaperone its assembly into the `alpha3beta3gamma` `CF1` catalytic core.
- **UniProt `FT ACT_SITE 139` defect (`file:ARATH/ATPC1/ATPC1-uniprot.txt`)**:
  - `ATPC1-uniprot.txt` annotates `FT ACT_SITE 139` (`Cys139` inside the `DRGLCG` `135–140` Rossmann-core turn) by similarity (`ECO:0000250`). Subunit gamma has no catalytic active site — ATP synthesis/hydrolysis occurs exclusively at the `alpha/beta` interfaces (`CF1` beta `AtpB`), while `Cys139` is a buried structural Rossmann-core residue distinct from the `Cys249`–`Cys255` regulatory disulfide; recorded as a `CONFIRMED` `WRONG_STATEMENT` `source_defects` on `file:ARATH/ATPC1/ATPC1-uniprot.txt`.

## 3. Annotation Review Summary (27 GOA Rows)

- **Core accepted terms (`ACCEPT`)**:
  - `GO:0046933` (`proton-transporting ATP synthase activity, rotational mechanism`; `IBA` `contributes_to`, `IEA` `enables` with `INTERPRO` `WRONG_QUALIFIER` `source_defects`).
  - `GO:0015986` (`proton motive force-driven ATP synthesis`; `IBA`, `IEA`, `TAS` `PMID:1826905`).
  - `GO:0045259` (`proton-transporting ATP synthase complex`; `IEA`, `TAS` `PMID:1826905`).
  - `GO:0009535` (`chloroplast thylakoid membrane`; `IEA`, `HDA` `PMID:14729914`, `HDA` `PMID:15322131`).
  - `GO:0030234` (`enzyme regulator activity`; `IEA` `ARBA:ARBA00026580`, `TAS` `PMID:1826905`): Reflects the intrinsic thioredoxin-modulated `Cys249`–`Cys255` CD-loop redox switch that gates `CF1CFo` catalytic activation (`PMID:17959606`, `PMID:22328157`).
- **Refined terms (`MODIFY`)**:
  - `GO:0006754` (`ATP biosynthetic process`, `IMP` `PMID:14576160`) -> `MODIFY` to `GO:0015986` (`proton motive force-driven ATP synthesis`), since `PMID:14576160` directly demonstrates abolished photophosphorylation in `dpa1`.
- **Imprecise ancestor terms (`TOO_GENERAL`)**:
  - `GO:0009507` (`chloroplast`; `IEA`, `HDA` `PMID:18431481`, `HDA` `PMID:25293756`, `TAS` `PMID:1826905`), `GO:0009534` (`chloroplast thylakoid`, `HDA` `PMID:20061580`), and `GO:0009579` (`thylakoid`, 4 `HDA` rows: `PMID:11826309`, `PMID:14729914`, `PMID:16648217`, `PMID:18633119`): Subsumed by `GO:0009535` (`chloroplast thylakoid membrane`), as plastids are not yet covered by `projects/ORGANELLES.md`.
- **Over-annotated terms (`MARK_AS_OVER_ANNOTATED`)**:
  - `GO:0009941` (`chloroplast envelope`; `HDA` `PMID:12938931`, `HDA` `PMID:20061580`): High-throughput envelope proteomics cross-detection of abundant peripheral thylakoid `CF1`, paired with `CHECK_FIGURES_TABLES` `full_text_request` entries to inspect per-protein abundance/spectral-count partitioning tables for `AT4G04640`.
  - `GO:0009772` (`photosynthetic electron transport in photosystem II`, `IMP` `PMID:14576160`, `acts_upstream_of_or_within`): Indirect downstream consequence of lumen hyper-acidification and ΔpH-dependent non-photochemical quenching (`qE`) when thylakoid proton efflux through `CF1CFo` is lost in `dpa1`.
- **Removed terms (`REMOVE`)**:
  - `GO:0005515` (`protein binding`, `IPI` `PMID:25775508` with `PAB` `Q94JY0`): Uninformative bare protein binding (`PAB` is a biogenesis chaperone acting on `ATPC1`).
  - `GO:0005829` (`cytosol`, `HDA` `PMID:28887381`): Leaf homogenization release of extrinsic stromal-facing `CF1` complexes from ruptured chloroplasts into soluble fractions.
