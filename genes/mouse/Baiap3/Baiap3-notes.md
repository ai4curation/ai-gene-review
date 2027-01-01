# Curation Notes for Mouse `Baiap3` (`UniProtKB:Q80TT2`)

## 1. Identity, Orthology, and Domain Architecture

- **Gene / Accession**: Mouse `Baiap3` (`MGI:2685783`, *BAI1-associated protein 3* / `BAP3`), `UniProtKB:Q80TT2` (`SV=4`, 1150 aa canonical isoform `Q80TT2-2`).
- **PANTHER Placement**: One-to-one mammalian ortholog of human `BAIAP3` (`O94812`, 89.4% sequence identity across 1101 aligned columns) in `PANTHER:PTHR45999:SF1` (`BAI1-ASSOCIATED PROTEIN 3`, clade `PTN002916466` at *Euteleostomi*).
- **Key-Residue Conservation** (`Q80TT2`, `SV=4`; see `file:genes/mouse/Baiap3/Baiap3-phylo.yaml` and `file:interpro/panther/PTHR45999/PTHR45999-bioinformatics/RESULTS.md`):
  - **C2A (`139-298`)**: Retains all five Ca2+-coordinating aspartates (`D174`, `D180`, `D258`, `D260`, `D307` aligning to `Q70J99` `D127`, `D133`, `D206`, `D208`, `D241`).
  - **Central MUN (`MHD1` `626-747`, `MHD2` `851-959`)**: Conserved SNARE-interacting helical bundle; lacks the vertebrate `SF3` (`UNC13D`) Rab27a-binding motif (`T730`, `Q731`, `R802`, `P803` at `Q70J99` `V660`, `K661`, `N739`, `T740`).
  - **C2B (`973-1099`)**: Retains all five Ca2+-coordinating aspartates (`D1004`, `D1010`, `D1068`, `D1070`, `D1076`, plus auxiliary `D1003`/`E1073`).

## 2. Experimental Evidence in Mouse vs Conserved Orthologous Core Function

- **Core Endosome-to-TGN Retrograde Mechanism (conserved with human `BAIAP3` / rat INS-1 assays in `PMID:28626000`)**:
  - Zhang et al. (`PMID:28626000`) demonstrated in human BON cells and rodent INS-1 beta cells that BAIAP3 localizes to cytosol (`GO:0005829`), `Rab11+` recycling endosomes (`GO:0055038`), `Rab9+` late endosomes (`GO:0031902`), and upon Ca2+ influx translocates to `VAMP4+` trans-Golgi network membranes (`GO:0032588`) and transiently to the plasma membrane (`GO:0005886`), binding Ca2+ (`GO:0005509`), PI(4)P/PI(3)P phospholipids (`GO:0005543`), and the TGN/endosomal SNARE complex (`STX6`, `STX16`, `VAMP3`, `VAMP4`; `GO:0000149`, `GO:0019905`) to drive retrograde endosome-to-Golgi transport (`GO:0042147`).
- **Direct Mouse Experimental Characterization (`PMID:23698091`, Wojcik et al. 2013 *Mol. Med.*; `PMID:12498718`, Palmer et al. 2002; `PMID:35028340`, Lo et al. 2021)**:
  - Palmer et al. (`PMID:12498718`) mapped mouse `Baiap3` expression in brain and placenta syncytiotrophoblasts and observed cytoplasmic punctate staining (`GO:0005829`).
  - Wojcik et al. (`PMID:23698091`) generated *Baiap3* knockout mice and analyzed brain expression (hypothalamus, central/medial/basomedial amygdala, bed nucleus of the stria terminalis, periaqueductal gray), seizure threshold, anxiety-related behavior, benzodiazepine tolerance, and organotypic hypothalamus slice firing.
  - **Critical localization result in `PMID:23698091`**: Double immunofluorescence in mouse brain and cultured neurons showed punctate somatic/intracellular Baiap3 immunoreactivity that **did not colocalize to a significant degree with glutamatergic or GABAergic pre- or postsynaptic markers** [source: PMID:23698091 "Baiap3 immunoreactivity appears punctate, but does not seem to localize to either glutamatergic or GABAergic pre- or postsynapses to a significant degree (Supplementary Figures S1C–G )."]. The authors explicitly concluded that increased seizure propensity and altered diazepam responses in *Baiap3* KO mice are **unlikely to be due to a direct effect at GABAergic or glutamatergic synapses** [source: PMID:23698091 "Because we found that Baiap3 did not colocalize with markers of GABAergic or glutamatergic pre-and postsynapses to a significant degree (Supplementary Figures S1C–G ), the increased seizure propensity in Baiap3 KO mice of both sexes and the altered response to benzodiazepines in males is unlikely to be due to a direct effect of Baiap3 at GABAergic or glutamatergic synapses."].

## 3. Source Defects & Harmonization with Human `BAIAP3`

- **SynGO Over-Curation on `Q80TT2` (`PMID:23698091`)**:
  - SynGO annotated `Q80TT2` with `GO:0098982` (`GABA-ergic synapse`, both `IDA` and `IMP`) and `GO:0050804` (`modulation of chemical synaptic transmission`, both `IDA` and `IMP`) from `PMID:23698091`. `GO:0098982` is directly contradicted by Supplementary Figures S1C-G and main text (`REMOVE`, `SYNGO` `WRONG_TERM`), and `IDA` on `GO:0050804` misuses a direct-assay code for a knockout slice phenotype whose synaptic mechanism the authors themselves judged indirect (`MARK_AS_OVER_ANNOTATED`, `SYNGO` `WRONG_EVIDENCE_CODE`).
- **Logical-Inference & PAINT Errors**:
  - `GO:0098793` (`presynapse`, `IEA` `GO_REF:0000108` from `GO:1905413`) is contradicted by `PMID:23698091` (`REMOVE`).
  - `GO:0099503` (`secretory vesicle`, `IBA` `PTN005270539`) is a deep Unikont PAINT overreach from `stac`/`UNC13D` contradicted by `PMID:28626000` (`REMOVE`).
  - `GO:0007186` (`G protein-coupled receptor signaling pathway`, `ISO` `GO_REF:0000008` from `O94812`, `assigned_by: MGI`) propagates MGI's unsupported extrapolation from the BAI1 yeast two-hybrid screen (`PMID:9790924`) (`REMOVE`).
- **Indirect Secretion & Behavioral Phenotypes**:
  - Harmonized with human `BAIAP3`: `GO:0001956`, `GO:0032228`, `GO:0035774`, `GO:0050795`, `GO:0050804`, `GO:1905413`, and `GO:1990502` are `MARK_AS_OVER_ANNOTATED` because `Baiap3` acts directly in endosome-to-TGN retrograde protein recycling (`GO:0042147`), affecting peptidergic/monoaminergic DCV cargo composition and downstream neural circuit excitability only indirectly.
