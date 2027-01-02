# Curation Notes for Mouse `Tcirg1` (`UniProtKB:Q9JHF5`)

## Identity & Sequence Architecture
- **Gene / Accession**: `Tcirg1` (`MGI:1350931`, synonyms `Atp6i`, `Atp6v0a3`, `oc`, `Tirc7`), `UniProtKB:Q9JHF5` (834 aa unreviewed reference-proteome entry, `sequence_version: 1`), `PANTHER:PTHR11629:SF21`.
- **Canonical Structure & Isoforms**: Full-length 834-aa mouse V-ATPase 100/116-kDa `V0` `a3` stator subunit ([PMID:10702241], [PMID:10722719]) shares 84.8% sequence identity over 787 aligned columns with human `TCIRG1` (`Q13488`), containing the cytosolic N-terminal stator-coupling and sorting domain (`aa 1-389`) and the C-terminal eight-transmembrane proton-channel bundle (`aa 390-834`). As in human `TCIRG1`, an alternative lymphocyte-expressed short transcript (`Tirc7`) negatively regulates T- and B-cell proliferation and cytokine responses ([PMID:15294947]).
- **QuickGO Accession Split Note**: Because `UniProtKB:Q9JHF5` is unreviewed in UniProtKB/TrEMBL, MGI's direct experimental GO annotations are attached to `MGI:MGI:1350931` rather than `UniProtKB:Q9JHF5` in QuickGO (`Tcirg1-goa.tsv` contains 15 IBA/IEA rows). Core mouse experimental functions (`bone resorption`, `phagosome acidification`, `phagocytic vesicle membrane`, and `lysosomal membrane`) are therefore proposed as `NEW` annotations directly backed by primary mouse `Tcirg1` genetics and live imaging.

## Conserved Proton-Channel Residues (`UniProtKB:Q9JHF5`, `sv=1`)
- **`Arg740`** (`PANTHER:PTHR11629#tm7_stator_arginine`, aligning to yeast `Vph1` `Arg735` and human `TCIRG1` `Arg736`): Essential TM7 guanidinium barrier residue. In mouse `Tcirg1`, the ENU-derived missense mutation `R740S` acts dominant-negatively on V-ATPase activity, uncouples proton transport from ATP hydrolysis, causes osteopetrosis in `+ / R740S` heterozygotes, and produces lethal postnatal osteopetrosis with absent ruffled borders and abolished intracellular compartment acidification in `R740S / R740S` homozygotes ([PMID:23908015]).
- **`Glu796`** (`PANTHER:PTHR11629#tm8_luminal_glutamate`, aligning to yeast `Vph1` `Glu789` and human `TCIRG1` `Glu792`): Conserved TM8 luminal proton-exit half-channel carboxylate.

## Key Annotation Decisions
- **`ACCEPT`**: `GO:0046961` (IBA + IEA), `GO:1902600` (IBA + IEA), `GO:0016471` (IBA), `GO:0000220` (IEA), `GO:0033179` (IEA), `GO:0007035` (IBA), `GO:0005886` (IBA), `GO:0016324` (IBA + IEA).
- **`KEEP_AS_NON_CORE`**: `GO:0051117` (`ATPase binding` IBA).
- **`TOO_GENERAL`**: `GO:0016020` (`membrane` IEA), entailed by accepted `GO:0005886`, `GO:0016324`, `GO:0005765`, and `GO:0030670`.
- **`REMOVE`**:
  - `GO:0000045` (`autophagosome assembly` IBA `PTN002614972`, self-seeded from `MGI:1350931` / [PMID:23908015]): downstream secondary reduction in autophagosome number and LC3-II with elevated p62 in acidification-null `R740S/R740S` osteoclasts rather than direct participation in autophagosome biogenesis.
  - `GO:0097352` (`autophagosome maturation` IBA `PTN000179511`): over-propagated at Deuterostomia from paralogous zebrafish microglial `atp6v0a1a` phagosome-lysosome fusion ([PMID:18510934]).
- **`NEW` (Primary Mouse Experimental Annotations)**:
  - `GO:0045453` (`bone resorption`, `IMP`, [PMID:10581033])
  - `GO:0090383` (`phagosome acidification`, `IMP`, [PMID:19549681])
  - `GO:0030670` (`phagocytic vesicle membrane`, `IDA`, [PMID:19549681])
  - `GO:0005765` (`lysosomal membrane`, `IDA`, [PMID:12672822])
