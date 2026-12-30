# Lztr1 (Mus musculus, UniProtKB:Q9CQ33) — Curation Notes

## 1. Identity, Architecture, and PANTHER Family Context
- **Gene / Accession**: Mouse *Lztr1* (`MGI:MGI:1914113`, `UniProtKB:Q9CQ33`, 837 aa, `sequence_version: 2`; historical synonym `Tcfl2`).
- **PANTHER Placement**: Leaf `PTN000582109` in `PANTHER:PTHR46376:SF1`, descending from the bilaterian `SF1` speciation node `PTN000582095` (96.2% identity over 799 aligned columns to human `LZTR1` `UniProtKB:Q8N653`).
- **Domain Architecture**: Intracellular N-terminal six-bladed Kelch beta-propeller (`Kelch 1–6`, aa 46–419) followed by tandem C-terminal `BTB1-BACK1-BTB2-BACK2` dimerization and CUL3-binding domains (`BTB 1` aa 440–534; `BTB 2` aa 664–733). Lacks signal peptide, transmembrane helices, and any basic DNA-binding leucine-zipper motif (`file:interpro/panther/PTHR46376/PTHR46376-bioinformatics/RESULTS.md`).
- **Isoforms**: Canonical `Q9CQ33-1` (837 aa) retains all functional Kelch and BTB-BACK residues (`Tyr116`, `Asn140`, `Asn227`, `Gly245`, `Arg280`, `Arg409`, `Arg463`, `Leu809`); `Q9CQ33-2` (`VSP_007170`, replacing aa 800–837) arises from putative intron retention at position 800 (`file:genes/mouse/Lztr1/Lztr1-uniprot.txt`) and replaces the BACK2 hydrophobic dimerization segment containing `Leu809` (orthologous to human `Leu812`).

## 2. Primary Mouse Experimental Evidence
- **CRL3-Lztr1 RAS Ubiquitination & Embryonic Lethality (`PMID:30442762`)**: Homozygous `Lztr1-/-` mouse embryos die perinatally between E17.5 and birth; `Lztr1`-null MEFs lose endogenous Hras Lys170 ubiquitination (`"Ubiquitome analysis revealed that ubiquitination of Hras at Lys170 (K170) was abrogated in MEFs lacking Lztr1 (Fig. 2F and fig. S6G), indicating that endogenous Ras may serve as a substrate for the LZTR1-CUL3 complex."`) and exhibit elevated RAS membrane association and MEK/ERK phosphorylation.
- **Direct Biochemical & Genetic Epistasis with Rit1 (`PMID:30872527`, `PMID:35467524`)**: Recombinant mouse Lztr1 preferentially binds mouse Rit1 over Kras in pull-down assays (`PMID:35467524`), `Lztr1-/-` mouse tissues accumulate endogenous Rit1 (`PMID:30872527`, `PMID:35467524`), and germline `Rit1` deletion rescues `Lztr1-/-` embryonic cardiovascular lethality, ventricular noncompaction, and MEF MAPK hyperactivation (`PMID:35467524`).
- **Autosomal-Dominant Noonan Knock-in Mice (`Lztr1G245R/+` and `Lztr1R409C/+`, `PMID:39352760`)**: Knock-in mice carrying Kelch pocket mutations `p.G245R` and `p.R409C` (orthologous to human `p.G248R` and `p.R412C`) lose Rit1/Mras binding, act as dominant-negative inhibitors of wild-type Lztr1 dimers, accumulate Rit1 and Mras in left ventricular cardiomyocytes, and develop MAPK-driven cardiac hypertrophy rescued by trametinib.
- **Endothelial Recycling-Endosome CHMP1B Ubiquitination (`PMID:32175818`)**: Whole-body and endothelial-specific (`PdgfbiCreERT2; Lztr1fl/fl`) `Lztr1` deletion diminishes cullin-dependent ubiquitination of ESCRT-III component CHMP1B in mouse yolk sacs and sorted endothelial cells, causing RAB11+ recycling-endosome accumulation, dysregulated VEGFR2 trafficking, and vascular hemorrhage/leakage.

## 3. GOA Review Summary (33 Existing Annotations)
- **`ACCEPT` (30 rows)**:
  - `GO:1990756` (`ubiquitin-like ligase-substrate adaptor activity`: `IBA`, `IEA`, `ISO`)
  - `GO:0031267` (`small GTPase binding`: `IEA`, `ISO`, `ISS` — directly supported in mouse by `PMID:35467524` and `PMID:39352760`)
  - `GO:0016567` (`protein ubiquitination`: `IEA`, `IMP` `PMID:30442762`, `ISO`)
  - `GO:0043161` (`proteasome-mediated ubiquitin-dependent protein catabolic process`: `IEA`, `ISO` — supported by mouse Rit1/Mras accumulation in `PMID:30872527`, `PMID:35467524`, `PMID:39352760`)
  - `GO:0046580` (`negative regulation of Ras protein signal transduction`: `IBA` self-seed `MGI:MGI:1914113`, `IEA`, `IMP` `PMID:30442762`, `ISO`)
  - `GO:0005794` (`Golgi apparatus`: `IBA`, `IEA`, `ISO`, `ISS`)
  - `GO:0031463` (`Cul3-RING ubiquitin ligase complex`: `IBA`, `IEA`, `ISO`, `ISS`)
  - `GO:0055037` (`recycling endosome`: `IEA`, `ISO`, `ISS`)
  - `GO:0055038` (`recycling endosome membrane`: `IBA`, `IEA`, `ISO`, `ISS`)
- **`TOO_GENERAL` (3 rows)**:
  - `GO:0012505` (`endomembrane system`: `IEA`, `ISO`, `ISS` — true umbrella term subsumed by `GO:0005794` and `GO:0055038`, consistent with human `LZTR1`).
