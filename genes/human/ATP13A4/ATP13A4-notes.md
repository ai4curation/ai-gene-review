# ATP13A4 (UniProtKB:Q4VNC1) Curation Notes

## Summary & Phylogenetic Context
- **Gene / Accession**: Human `ATP13A4` (`HGNC:25422`, `UniProtKB:Q4VNC1`, canonical Isoform 1 `Q4VNC1-1`, 1196 aa, sequence version 3).
- **PANTHER 19.0 Placement**: `PANTHER:PTHR45630:SF1` (`CATION-TRANSPORTING ATPASE 13A4-RELATED`; leaf `PTN002515573` under Tetrapoda `PTN000643537` and Amniota `PTN000643558`). Evolved via vertebrate duplication of an `ATP13A3`-like ancestor (`PTN008692613`), followed by an amniote duplication (`PTN002899892`) separating `ATP13A4` (`SF1`) from `ATP13A5` (`SF4`) [PMID:29505581].
- **Catalytic & Substrate-Binding Motifs** (`interpro/panther/PTHR45630/PTHR45630-bioinformatics/RESULTS.md`):
  - Actuator (A) domain dephosphorylation loop: `TGES@314` (`314-TGES-317`).
  - Phosphorylation (P) domain catalytic aspartate: **`Asp486`** in `486-DKTGTLT-492` (`FT ACT_SITE 486`; `D486N` abolishes polyamine transport in `PMID:37371498`), plus Mg2+-coordinating `Asp848`/`Asp852` (`GDGAND@847`).
  - TM4 signature motif: neutral **`PPALP@443`** (`443-PPALP-447`, `Ala445`; `Ala449` at +4), lacking the P5A dislocase `PPELP` glutamate.
  - Conserved P5B acidic/aromatic polyamine-coordinating tunnel: TM2 **`Trp217 / Glu220 / Tyr222`** (conservative `Asp->Glu` at `ATP13A2` `Asp254`), TM4 **`Glu429 / Asp436`** (retaining the essential central polyamine gate `Asp436`), and TM6 **`Asn930 / Phe933 / Asp937`**, with an 83-aa post-P-domain cytosolic span (`818..900`).

## Key Literature Findings
1. **Polyamine Transport Activity (`PMID:37371498`, van Veen et al. 2023 *Biomolecules*)**:
   - Human breast cancer MCF7 cells display ~10-fold higher `ATP13A4` mRNA expression than non-tumorigenic MCF10A breast epithelial cells and markedly higher uptake of BODIPY-putrescine (>3-fold), BODIPY-spermidine (>3-fold), and BODIPY-spermine (>10-fold).
   - Lentiviral overexpression of wild-type human `ATP13A4` in MCF10A cells increased uptake of BODIPY-spermine (60-fold), BODIPY-spermidine (25-fold), and BODIPY-putrescine (10-fold)—sensitive to MGBG competition—and strongly sensitized cells to spermine (`IC50: 0.7672 µM`), spermidine (`IC50: 1.249 µM`), and putrescine (`IC50: 5.763 µM`) cytotoxicity and spermidine/spermine-induced JNK phosphorylation.
   - Critically, none of these uptake, cytotoxicity, or JNK-signaling phenotypes occurred with the catalytic phosphorylation-site mutant **`ATP13A4 D486N`**, proving coupled P-type ATPase polyamine transport (`"In addition, the higher cellular uptake of BODIPY-polyamines was not observed with the D486N mutant, demonstrating that the catalytic transport activity of ATP13A4 is required (Figure 4B–D)."`).
2. **Autophosphorylation, Endosomal Membrane Localization, and 10-TM Topology (`PMID:29505581`, Sørensen et al. 2018 *PLoS One*)**:
   - Detected catalytic autophosphorylation of `mATP13A4` in COS-8 microsomal membranes (`4/8` preparations; `"We also observed autophosphorylation of hATP13A3 and mATP13A4 (Fig 3C and 3D)"`).
   - Fluorescence protease protection (FPP) showed cytosolic N- and C-termini and an even number (10) of transmembrane helices preceded by a membrane-associated N-terminal hydrophobic segment (`Ma`, residues `32..52`).
   - Confocal colocalization in HeLa, Neuro2a, and MEF cells demonstrated that N- or C-terminally tagged `hATP13A4` exits the ER and localizes across **early endosomes (`RAB5`)**, **recycling endosomes (`RAB11`)**, and **late endosomes (`RAB7`, endogenous `CD63`)**, with lower overlap with `LAMP2` lysosomes (`"Co-localization of hATP13A4 with GFP-labeled RAB5 (M), RAB7 (N) and RAB11 (O). P-R. Immunocytochemistry of cells overexpressing N- or C-terminal mCherry labeled hATP13A4 with the endogenous markers of late endosomes (CD63, Q-R) and lysosomes (lamp2, P)."`).
   - Human `ATP13A4` did not complement yeast `spf1-` caffeine sensitivity or `ypk9-` Mn2+ sensitivity despite vacuolar targeting in yeast.
3. **Re-evaluation of Early ER / Calcium Overexpression Report (`PMID:19731010`, Vallipuram et al. 2010 *Cell Mol Neurobiol*) & Neurodevelopmental Genetics (`PMID:15925480`, Kwasnicka-Crawford et al. 2005 *Genomics*)**:
   - `PMID:15925480` identified disruption of `ATP13A4` by a paracentric `inv(3)(q25.32-q29)` breakpoint in a child with expressive and receptive language delay and noted coding variants (`I181M`, `V353A`, `E646D`).
   - `PMID:19731010` transiently overexpressed myc- or DsRed-tagged mouse `Atp13a4` in COS-7 cells, observing calnexin-overlapping ER staining and a modest increase in resting cytosolic fura-2 `[Ca2+]i` (`97.8 ± 8.7` vs `71.5 ± 5.2 nM`), absent in `E628D` (human `E646D`) and `D468V` (human `D486V`). Under `projects/ORGANELLES.md` Rule 7 and `PMID:29505581`, COS-7 ER staining reflects biosynthetic transit / high-level overexpression retention rather than native residence (`GO:0005783` and `GO:0005789` marked `MARK_AS_OVER_ANNOTATED`), and the fura-2 shift in ER-overloaded COS-7 cells does not establish an endogenous calcium-homeostasis role (`GO:0006874` IBA on `PTN000643505` -> `REMOVE`).

## Audit of External Provider Deep Research & Reactome Pathways
- **`ATP13A4-deep-research-affinage.md`**:
  - Accurately summarizes `PMID:37371498` (MCF7/MCF10A polyamine uptake) and `PMID:29505581` (autophosphorylation, endosomal localization, yeast non-complementation), and notes recent astrocytic polyamine-homeostasis work.
  - **Defects recorded in `source_defects`**:
    1. Formats a 2025 bioRxiv preprint DOI (`10.1101/2025.04.04.25325117`) as a malformed pseudo-PubMed identifier `PMID:bio_10.1101_2025.04.04.25325117` (not imported into `references`).
    2. Grounds `GO:0005783` (`endoplasmic reticulum`) in its `localization` profile alongside `GO:0005768` (`endosome`), treating COS-7 heterologous overexpression retention (`PMID:19731010`) as resident functional localization despite acknowledging `"with reported endoplasmic reticulum localization in heterologous overexpression systems"`.
  - Coarse `goslim_generic` terms (`GO:0005215`, `GO:0140657`, `GO:0016787`, `GO:0005768`) were not imported.
- **`Reactome:R-HSA-5251989`** (*ATP13A4,5 transport divalent ions from extracellular region to cytosol*):
  - Outdated speculative reaction extrapolating yeast `ypk9Δ` divalent heavy-metal toxicity to plasma-membrane divalent-cation import by human `ATP13A4`/`ATP13A5`; generates erroneous `TAS` rows on `GO:0005886` (`plasma membrane`) and `GO:0019829` (`ATPase-coupled monoatomic cation transmembrane transporter activity`), both `REMOVE`d and logged in `source_defects`.
- **Rhea2GO ABC-Transporter Mapping (`GO_REF:0000116` — `RHEA:29999` -> `GO:0015417` and `RHEA:29995` -> `GO:0015594`)**:
  - Generic ATP-hydrolyzing polyamine/putrescine reactions (`RHEA:29999`, `RHEA:29995`) map via Rhea2GO to ABC-type GO terms (`GO:0015417` `ABC-type polyamine transporter activity`, `GO:0015594` `ABC-type putrescine transporter activity`); both `IEA` rows are marked `REMOVE` (`NOT_APPLICABLE` across `PTHR45630`) with structured `source_defects` (`WRONG_TERM`, `resource: UNIPROT`) for upstream export.
