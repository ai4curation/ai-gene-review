# ASTN2 (UniProtKB:O75129) Curation Notes

## Identity and Family Context
- **Gene / Accession**: Human `ASTN2` (`HGNC:17021`, `UniProtKB:O75129`, sequence version `SV=2`, 1,339 aa canonical isoform 1 `O75129-1`).
- **PANTHER 19.0**: `PANTHER:PTHR16592` (`ASTROTACTIN-1-LIKE`), subfamily `PANTHER:PTHR16592:SF2` (`ASTROTACTIN-2`, clade root `PANTHER:PTN002703259`, leaf `PTN002497552`). Shares 97.9% sequence identity over 1,256 aligned columns with mouse `Astn2` (`UniProtKB:Q80Z10`, `MGI:MGI:1889277`) and 51.0% identity with paralogous mouse `Astn1` (`UniProtKB:Q61137`, `MGI:MGI:1098567`) across the pre-euteleostome vertebrate duplication `PANTHER:PTN000422025`.

## Isoform Numbering Offset (`O75129-2` vs Canonical `O75129-1`)
- Ni et al. 2016 (`PMID:27249642`, `DOI:10.1098/rsob.160053`, `PDB:5J67`) crystallized the C-terminal endodomain/ectodomain cloned from human `ASTN2` isoform 2 (`UniProtKB:O75129-2`, 1,288 aa, lacking cytosolic-loop exon residues `339..389`, `VSP_028932`).
- Consequently, all ectodomain residue coordinates reported in `PMID:27249642` shift by **+51** in canonical `UniProtKB:O75129` (`SV=2`, 1,339 aa):
  - `Asn719` (`O75129-2`) -> `Asn770` (`O75129`)
  - `Asn732` (`O75129-2`, buried high-mannose glycan stabilizing MACPF/EGF-4/FnIII) -> `Asn783` (`O75129`)
  - `Arg1124` (`O75129-2`, direct electrostatic phosphorylated-inositol ligand; `R1124T` abolishes `Ins(4,5)P2` binding and strongly reduces `Ins(3,4,5)P3` affinity) -> `Arg1175` (`O75129`, annotated as `FT   MUTAGEN         1175` in `ASTN2-uniprot.txt`)
  - `Trp1259` (`O75129-2`, C-terminal beta-hairpin inositol-ring stacking residue) -> `Trp1310` (`O75129`)

## Membrane Topology, Maturation, and Subcellular Localization
- Microsomal glycosylation mapping, protease protection, and Edman sequencing on mouse `Astn1` and `Astn2` (`PMID:30696770`) established that `ASTN2` has a cleaved N-terminal signal peptide (`1..49` in `O75129`, `1..51` in `Q80Z10`), an N-terminal lumenal domain (`50..206`), two transmembrane helices (`TMH1` `207..227` and `TMH2` `435..455`) separated by a cytosolic loop (`228..434`), and a large C-terminal lumenal domain (`456..1339`). Endoplasmic reticulum signal peptidase cleaves `ASTN2` at the lumenal end of `TMH2` (`Gly465-Asn466` in `Q80Z10`, aligned to `Gly452-Ser453` in `O75129`), leaving the two fragments covalently tethered by an interchain disulfide bond (`PMID:30696770`).
- **Absence from the neuronal cell surface**: Live-cell immunostaining and flow cytometry in `PMID:20573900` showed that the C terminus of `ASTN2` is detected on only `0.063 ± 0.006%` of cells alone (`0.222 ± 0.066%` with `ASTN1`) and that endogenous `ASTN2` is not exposed on the surface of live cerebellar granule neurons ([source: PMID:20573900 "Live staining of purified cerebellar granule cells confirmed that endogenous ASTN2 is not exposed on the cell surface (data not shown)."]). Likewise, pulse-chase live surface staining in cerebellar granule neurons (`PMID:30242134`) confirmed [source: PMID:30242134 "Negative control, showing that the EGFP from ASTN2-EGFP (or EGFP) is not detected on the surface."].
- **Endosomal membrane residence and surface-protein trafficking**: Immunogold electron microscopy and confocal colocalization in native mouse cerebellar Purkinje and granule neurons (`PMID:30242134`) localized endogenous `ASTN2` to ER and endocytic vesicle membranes across recycling (`Rab4`), early (`Rab5`), and late (`Rab7`) endosomes, where `ASTN2` binds `AP-2` and ESCRT-II subunit `VPS36` and internalizes/degrades surface cargo including `ASTN1` (`PMID:20573900`, `PMID:39150780`), neuroligins (`NLGN1`–`NLGN4`), `OLFM1`, and `SLC12A5`/`KCC2` (`PMID:30242134`).

## Structural Biology and Ligand Binding (`PMID:27249642`)
- The 3.2 Å crystal structure (`PDB:5J67`, `PMID:27249642`) of the human `ASTN2` endodomain reveals an atypical non-pore-forming `MACPF` domain (`IPR020864`), `EGF-4`, `FnIII` (`IPR045574`), a `Ca2+`-coordinating annexin-like domain (`IPR040685`, structurally homologous to repeat 3 of human annexin V), and a disulfide-anchored C-terminal beta-hairpin (`IPR040510`).
- Surface plasmon resonance (SPR) and competition assays show that human `ASTN2` (but **not** `ASTN1`) binds phosphorylated inositol headgroups (`Ins(4,5)P2`, `Ins(3,4,5)P3`, and soluble competitor `Ins(1,3,4,5)P4`) via `Arg1175` (`Arg1124` in `O75129-2`) and `Trp1310` (`Trp1259` in `O75129-2`).

## Human Genetics and iPSC Disease Models
- Exonic deletions near the 3' end of `ASTN2` (disrupting the FnIII/annexin-like cassette across all isoforms) are significantly enriched in male individuals with autism spectrum disorder, ADHD, speech delay, and neurodevelopmental phenotypes (`PMID:24381304`).
- Patient-derived heterozygous `ASTN2`-deleted and biallelic genome-edited human iPSC-derived neurons exhibit reduced `ZNF558` expression, derepression of `SPATA18`, and elevated mitophagy (`PMID:38830862` — indirect downstream transcriptional/cellular phenotype, not a direct molecular activity of ASTN2).

## Audit of `ASTN2-deep-research-affinage.md`
- `affinage_deep_research.py` passed trust gates (`faith_pct: 83.3%`, 5 citations: `PMID:20573900`, `PMID:30242134`, `PMID:36807153`, `PMID:38830862`, `PMID:39150780`).
- **Defects recorded in `reference_review.source_defects`**:
  1. **`WRONG_STATEMENT` (`localization`)**: Affinage grounds localization to `- **localization:** GO:0031410 cytoplasmic vesicle, GO:0005886 plasma membrane`, contradicting `PMID:20573900` and `PMID:30242134`, which explicitly demonstrate that `ASTN2` is **not** exposed on the plasma membrane (`0.063%` live-surface staining; negative surface control in granule cells) and instead resides on intracellular endosomal/ER membranes.
  2. **`MISSING_STATEMENT`**: Affinage completely misses `PMID:27249642` (`PDB:5J67` human `ASTN2` crystal structure establishing `Ca2+` binding via the annexin-like fold and `ASTN2`-specific inositol-polyphosphate binding via `Arg1175`) and `PMID:30696770` (dual-TMH topology and ER signal-peptidase cleavage). Also, Affinage's `goslim_generic` terms (`GO:0038024 cargo receptor activity`, `GO:0098772`) are not imported directly.
