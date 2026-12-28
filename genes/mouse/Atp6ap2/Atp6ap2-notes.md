# Curation Notes for Mouse `Atp6ap2` (`UniProtKB:Q9CYN9`, `MGI:1917745`)

## 1. Gene Identity & Phylogenetic Context (`PANTHER:PTHR13351`)
- **Protein**: `UniProtKB:Q9CYN9` (`RENR_MOUSE`, 350 aa, `sequence_version: 2`, X-linked `Atp6ap2`).
- **Subfamily & Orthology**: Canonical mammalian member of `PANTHER:PTHR13351:SF1` (`PTN000331522`), sharing `94.0%` sequence identity over 348 aligned columns (`99.7%` coverage) with human `ATP6AP2` (`UniProtKB:O75787`, 350 aa).
- **Conserved Structural & Trafficking Motifs** (`interpro/panther/PTHR13351/PTHR13351-bioinformatics/RESULTS.md`):
  - Disulfide-free ectodomain (`0` cysteines) with N-terminal signal peptide (`1-MAVLVVLLFFLV-12`, `KD12 = 3.44`) and conserved luminal hydrophobic packing / CDG positions `Arg72` and `Leu99` (corresponding to human `Arg71` and `Leu98`).
  - Juxtamembrane trans-Golgi furin/site-1 protease cleavage site `276-RKTR-279` / `Leu282` (`Arg276` = human `Arg275`, `Arg279` = human `Arg278`).
  - C-terminal V0 c-ring transmembrane helix (`304-SVVFNLVLWIMIGLALAVIIT-324`, `KD21 = 2.48`), cytoplasmic V0-subunit-d1 interface alpha-helix (`335-YDSIIYRMT-343`, conserving `Asp336`, `Tyr340`, `Arg341`), and C-terminal COPI ER-retrieval dibasic motif `346-KIRID-350` (`Lys346`/`Arg348`).

## 2. Key Primary Experimental Literature in Mouse
- **Cardiomyocyte Conditional Knockout (`PMID:20570919`, Kinouchi et al. 2010 — *The (pro)renin receptor/ATP6AP2 is essential for vacuolar H+-ATPase assembly in murine cardiomyocytes*)**:
  - Germline loss of `Atp6ap2` is embryonic lethal in male hemizygous mice, whereas `Ren1`/`Ren2` knockout mice are viable — proving that essentiality is renin-independent.
  - Cardiomyocyte-specific `Atp6ap2` ablation causes lethal heart failure with accumulation of RAB7/LAMP2-positive multivesicular vacuoles and autophagic cargo (`p62`/`LC3-II`), driven by selective loss of V-ATPase V0-sector subunits (`ATP6V0A1`/`A2`/`A3`, `ATP6V0C`) and vesicular deacidification (`PMID:20570919`, `"Notably, ablation of Atp6ap2 selectively suppressed expression of the V(O) subunits of V-ATPase, resulting in deacidification of the intracellular vesicles."`).
- **Glutamatergic Neuron & Hepatocyte Conditional Knockouts (`PMID:26376863`, Dubos et al. 2015; `PMID:29127204`, Rujano et al. 2017)**:
  - Endogenous/tagged mouse `Atp6ap2` localizes predominantly to the endoplasmic reticulum membrane (colocalizing with KDEL-ER) and partially to lysosomes, autophagosomes, axons, and dendritic spines (`PMID:26376863`, `"We showed that Atp6ap2 is predominantly localised in the endoplasmic reticulum (ER) where it colocalized with the ER marker KDEL-ER"`).
  - Forebrain glutamatergic knockout (`Camk2a-Cre`) causes hyperlocomotion, impaired contextual/cued fear memory, altered synapse morphology/presynaptic transmission, and autophagy-linked neurodegeneration (`PMID:26376863`).
  - Hepatocyte-specific knockout (`Alb-Cre`, `PMID:29127204`) causes serum transferrin/glycoprotein hypoglycosylation, lipid accumulation, and autophagic defects phenocopying human X-linked `ATP6AP2`-CDG.
- **Developing Cerebral Cortex Conditional Knockout (`PMID:30985297`, Hirose et al. 2019)**:
  - Neural-progenitor conditional deletion of `Atp6ap2` impairs V-ATPase membrane assembly, neural stem cell self-renewal, endolysosomal acidification, and autophagolysosomal degradation, triggering massive cortical apoptosis (`PMID:30985297`, `"Conditional deletion of Atp6ap2 in developing mouse brain impaired V-ATPase-dependent functions, causing impaired neural stem cell self-renewal, premature neuronal differentiation, and apoptosis resulting in degeneration of nearly the entire cortex."`).
- **Presynaptic Vesicle Acidification & Reversible V1/V0 Cycling (`PMID:28793259`, Bodzeta et al. 2017)**:
  - Cultured mouse hippocampal neuron pHluorin/synaptophysin assays establish that V-ATPase (monitored via luminal-epitope-tagged `Atp6ap2` / V0 sector) acidifies recycling synaptic vesicles and reversibly disassembles to bias exocytosis toward proton/neurotransmitter-filled vesicles (`PMID:28793259`).
- **Wnt/beta-Catenin Signaling (`PMID:20093472`, Cruciat et al. 2010)**:
  - Mouse `Atp6ap2` (`MGI:1917745`) is one of the two experimental PAINT seeds at Bilateria (`PTN000331504`) for `GO:0030177` (`positive regulation of Wnt signaling pathway`), acting in a renin-independent manner as an adaptor coupling Frizzled/LRP6 receptors to V-ATPase-mediated endosomal acidification (`PMID:20093472`).

## 3. Annotation Review Decisions (`Atp6ap2-goa.tsv`, 59 GOA rows + 1 `NEW` row)
- **Core V-ATPase Assembly & Proton-Transport / Acidification (`ACCEPT` + `NEW`)**:
  - `ACCEPT`: `GO:0016471` (`vacuolar proton-transporting V-type ATPase complex`), `GO:0000220` (`vacuolar proton-transporting V-type ATPase, V0 domain`), `GO:0005789` (`endoplasmic reticulum membrane`), `GO:0005765` (`lysosomal membrane`), `GO:0005764` (`lysosome` — root organelle retained alongside `GO:0005765` per `projects/ORGANELLES.md`), `GO:0010008` (`endosome membrane`), `GO:0030672` (`synaptic vesicle membrane`), `GO:0007042` (`lysosomal lumen acidification`), `GO:0097401` (`synaptic vesicle lumen acidification`).
  - `NEW`: `GO:0070072` (`vacuolar proton-transporting V-type ATPase complex assembly`, `IMP`, `PMID:20570919`, `involved_in`), directly supported by selective V0-subunit loss upon mouse `Atp6ap2` ablation (`PMID:20570919`) and impaired V-ATPase membrane assembly in `Atp6ap2`-deficient mouse cortex (`PMID:30985297`).
- **Core Mammalian Renin/Prorenin Receptor Role (`ACCEPT`)**:
  - `ACCEPT`: `GO:0038023` (`signaling receptor activity`, `IEA` `InterPro:IPR012493` — true and warranted on mammalian `Atp6ap2`, where cell-surface renin/prorenin receptor signaling is conserved across rodents and humans), `GO:0009897` (`external side of plasma membrane`, `IBA`/`ISO`/`IEA`), `GO:0002003` (`angiotensin maturation`), `GO:0043408` (`regulation of MAPK cascade`).
- **Contextual / Pleiotropic Roles & Subcompartments (`KEEP_AS_NON_CORE`)**:
  - `KEEP_AS_NON_CORE`: `GO:0000421` (`autophagosome membrane`), `GO:0005576` (`extracellular region` — shed sPRR fragment), `GO:0016324` (`apical plasma membrane`), `GO:0030424` (`axon`), `GO:0030665` (`clathrin-coated vesicle membrane`), `GO:0032591` (`dendritic spine membrane`), `GO:0044297` (`cell body`), `GO:0021626` (`central nervous system maturation`), `GO:0030177` (`positive regulation of Wnt signaling pathway`), `GO:0090263` (`positive regulation of canonical Wnt signaling pathway`), `GO:0032914` (`positive regulation of transforming growth factor beta1 production`).
- **Imprecise Generic Membrane / Cytoplasm Terms (`TOO_GENERAL`)**:
  - `TOO_GENERAL`: `GO:0016020` (`membrane`), `GO:0098588` (`bounding membrane of organelle`), `GO:0005737` (`cytoplasm`).
- **Cross-Species Over-Projections (`MARK_AS_OVER_ANNOTATED`)**:
  - `MARK_AS_OVER_ANNOTATED`: `GO:0021903` (`rostrocaudal neural tube patterning`), `GO:0048069` (`eye pigmentation`), `GO:0060323` (`head morphogenesis`) — projected via `ISO`/`IEA` from human `O75787`, where they originated from *Xenopus* morpholino experiments (`PMID:20093472`).
