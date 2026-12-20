# Arabidopsis thaliana ATG101 (`UniProtKB:F4K265`, `PANTHER:PTHR13292:SF0`) — Curation Notes

## 1. Identity, Architecture, Verified Coordinates, and Splice Isoforms (`survey_pthr13292.py`)
- **Gene / Accession**: `ATG101` (`Araport:AT5G66930`, `MUD21.19`), `UniProtKB:F4K265` (`SV=1`, 215 aa canonical `F4K265-1`; alternative splice isoform `F4K265-2`, 157 aa).
- **Programmatically Verified Functional Sites on `F4K265-1` (215 aa, `survey_pthr13292.py`)**:
  - Polar HORMA interface core: `His32` (`29-IVFHRAL-35`) and `Asp42` (`40-PKDIDL-45`).
  - Contiguous plant **WF finger**: `Trp99`–`Phe100` (`98-SWFT-101` in `96-QPSWFTKIE-104`).
  - αC hydrophobic HORMA-dimerization patch: `Leu159`, `Phe160`, `Ile163` (`157-EVLFQIIKF-165`).
- **Alternative Splice Isoform `F4K265-2` (157 aa, `VSP_057968` + `VSP_057969`)**:
  - `VSP_057968` replaces `139-EASEERSSRRTLLEQSLQE-157` with `GSIDQFPVLISKNYIFLLL` (C-terminal window `135-MDPGGSIDQFPVLISKNYIFLLL-157`) and `VSP_057969` deletes `158..215` (`158-VLFQIIKFVNEKKDHVPPINDGVIYYPFEITIPSSSDSAFGMDMFKRILHSGHPSMLG-215`). Because `F4K265-2` eliminates the entire αC Atg13-binding helix (`Leu159`/`Phe160`/`Ile163`), strands β4–β6, and the C-terminal tail (cloned only from large-scale cDNA `AY056211`, `PMID:14593172`), it lacks the canonical HORMA heterodimerization interface; documented in `functional_isoforms`.

## 2. GOA Row Accounting & Experimental Synthesis (`PMID:24563201`)
- `ATG101-goa.tsv` contains **9** data rows across 8 distinct GO terms; all 9 rows map 1:1 to `existing_annotations`.
- **Experimental evidence in *Arabidopsis* (Li, Chung & Vierstra 2014, `PMID:24563201`)**:
  - Full-length `ATG101` (`F4K265-1`, 215 aa) interacts directly in both Y2H orientations and in planta BiFC with `ATG13a` (`Q9SUG7`) and `ATG11` (`Q9SCK0`, upstream of residue 575), but does **not** interact directly with `ATG1a`, with `ATG8e`, or with itself (`"ATG101 in either Y2H orientation interacted with ATG11 and ATG13a but not with itself or ATG1a."`).
  - Reconstituted YFP BiFC signal for `ATG11`/`ATG101` forms punctate cytoplasmic foci colocalizing with `ATG8e` at assembly sites for the `ATG1/13` complex on autophagic structures, whereas `ATG13a`/`ATG101` alone is diffuse in the cytoplasm (`"suggesting that ATG11 links ATG101 to autophagic structures as well"`). Note that `PMID:24563201` functionally dissected `atg11-1`/`atg11-2` mutants rather than an `atg101` knockout mutant.
- **Annotation Decisions**:
  - `GO:0000045` (`autophagosome assembly`, `IBA`), `GO:0000407` (`phagophore assembly site`, `IBA`), `GO:1990316` (`Atg1/ULK1 kinase complex`, `IBA`): `ACCEPT` (supported by `PMID:24563201` Y2H/BiFC complex assembly at autophagic puncta + conserved `His32`, `Trp99`/`Phe100`, `Leu159`/`Phe160`/`Ile163`).
  - `GO:0005515` (`IPI` `PMID:24563201` with `Q9SCK0` `ATG11` and `Q9SUG7` `ATG13a`): `MODIFY` -> `GO:0030674` (`protein-macromolecule adaptor activity`), capturing `ATG101`'s scaffolding role linking `ATG13a` and `ATG11` in the plant `ATG1/13` initiation complex.
  - `GO:0005776` (`autophagosome`, `IEA` `SL-0023`): `KEEP_AS_NON_CORE` — `ATG11`/`ATG101` BiFC puncta colocalize with `ATG8e` on developing autophagic structures and are delivered to the vacuole (`PMID:24563201`), while the primary initiation site is `GO:0000407` (`phagophore assembly site`).
  - `GO:0006914` (`autophagy`, `IEA` `IPR012445`): `KEEP_AS_NON_CORE` per the 2026-11-14 maintainer ruling.
  - `GO:0005634` (`nucleus`, `ISM` `GO_REF:0000122` `AtSubP` sequence-composition prediction assigned by `TAIR`): `REMOVE` + `source_defects` (`resource: TAIR`) — `ATG101` lacks nuclear localization signals and BiFC in planta (`PMID:24563201`) shows cytoplasmic diffuse (`ATG13a`/`ATG101`) and cytoplasmic autophagic puncta (`ATG11`/`ATG101`) localization.
  - `GO:0019901` (`protein kinase binding`, `IBA`, `PTN000329035`): `REMOVE` — Y2H in `PMID:24563201` explicitly showed *Arabidopsis* `ATG101` does **not** bind `ATG1a` directly (`"interacted with ATG11 and ATG13a but not with itself or ATG1a"`).
  - `F4K265-uniprot.txt` `CC FUNCTION`: notes `"Required for selective mitophagy. {ECO:0000250|UniProtKB:Q9SUG7}"` — recorded in `reference_review` as inferred from `ATG13a`/`ATG11` rather than direct `atg101` mutant testing (`PMID:24563201` wrote `"ATG11 (and possibly ATG101) provides important scaffolds connecting the ATG1/13 complex to both general autophagy and selective mitophagy"`).
