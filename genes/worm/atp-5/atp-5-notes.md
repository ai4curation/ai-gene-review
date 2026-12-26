# Curation Notes for *Caenorhabditis elegans* `atp-5` (`UniProtKB:Q17763`, `WBGene00007385` / `C06H2.1`)

## Identity & Sequence Architecture
- **Gene / Locus**: *Caenorhabditis elegans* `atp-5` (`C06H2.1`, `WB:WBGene00007385`, `NCBITaxon:6239`), encoding mitochondrial F1Fo-ATP synthase peripheral-stalk subunit d (`UniProtKB:Q17763`, unreviewed TrEMBL entry with `PE = 1: Evidence at protein level`, 191 aa, sequence version 2).
- **PANTHER 19.0 Placement**: Leaf `PTN000294704` in `PANTHER:PTHR12700:SF12` (`ATP SYNTHASE SUBUNIT D, MITOCHONDRIAL`), sister to *Caenorhabditis briggsae* `A8XT10` at node `PTN000294703` (`Caenorhabditis`), sharing 22.8% identity over 136 aligned columns with human `ATP5PD` (`UniProtKB:O75947`) and 16.4% identity over 134 aligned columns with yeast `ATP7` (`UniProtKB:P30902`).
- **Non-Circular Bioinformatics (`PTHR12700-bioinformatics/RESULTS.md`)**:
  - `Q17763` (191 aa) is completely hydrophilic (`max KD18 = 0.750`, zero transmembrane-grade helices `>= 1.6`), matching all 150 active `PTHR12700` leaves.
  - Conserves aromatic hydrophobic packing at `dH2` clamp position (`Phe56`, conservative `W -> F` substitution relative to human `O75947` `Trp54`; `claim_type: SUBSTITUTED` at `PANTHER:PTHR12700#dh2_stator_clamp_trp54`) and retains the invariant C-terminal peripheral-stalk foot proline (`Pro146`, aligned to human `O75947` `Pro141`; `claim_type: RETAINED` at `PANTHER:PTHR12700#cterm_stator_foot_pro141`).
  - Carries modest peripheral-stalk extensions relative to yeast/bovine subunit d (`191 aa` vs `161 aa` bovine / `174 aa` yeast), corroborated by mass spectrometry and AlphaFold-fitted cryo-ET dimer modeling (`PMID:38164968`).
- **MOD Description Check**: `ai-gene-review mod-description-deep-research worm atp-5` confirmed `no_curated: 1` (WormBase supplies no hand-written curated gene synopsis for `WBGene00007385`).

## Experimental Literature Synthesis
1. **Cryo-ET Structure & Peripheral-Stalk Remodeling in *C. elegans* Dimeric Complex V (`PMID:38164968`, Buzzard et al. 2024)**:
   - Sub-tomogram averaging of 1,755 *C. elegans* crista-membrane ATP synthase dimers resolved both central and peripheral stalks with an unusually wide `105°` dimer angle (producing sharper `50°` crista ridge curvature and flatter lamellar cristae than yeast `86°`).
   - Because nematodes lack canonical Complex V subunits `8`, `i/j`, and `k`, *C. elegans* dimer-interface subunits `e`, `f`, `g` and peripheral-stalk subunits `b`, `d` (`atp-5`), and `F6` carry sequence extensions corroborated by LC-MS/MS of mature mitochondrial subunits and AlphaFold multimer fitting into the cryo-ET dimer map (`EMD-18991`).
2. **Proteomic Identification & Hypoxic Stress Response (`PMID:20858264`, Li et al. 2010)**:
   - 2D-DIGE and MALDI-TOF/TOF mass spectrometry of wild-type N2 L4 nematodes exposed to 4 h hypoxia (`0.2% O2`) identified `ATP-5` (`C06H2.1`, `Q17763`, spot 10, Mascot score 245) alongside `ATP-2` (`P46561`) as significantly upregulated ATP synthase subunits.
3. **Mitochondrial Perturbation & Proteotoxicity Phenotype (`PMID:28242297`, Mukherjee et al. 2017)**:
   - Post-developmental L4 RNAi knockdown of `atp-5` (the *C. elegans* ortholog of human `ATP5H`/`ATP5PD`) in body-wall muscle `Aβ3-42` transgenic worms (`CL2006`) significantly delayed age-associated paralysis (`P < 0.01`), matching conserved Complex V knockdown longevity/proteostasis phenotypes across nematodes and *Drosophila* (`ATPsynD`).

## GOA Review & Source Defects
- **Accepted Core Terms**:
  - `GO:0005743` (`mitochondrial inner membrane`, `IBA`, `IEA`): `ACCEPT`.
  - `GO:0045259` (`proton-transporting ATP synthase complex`, `IBA`, `IEA`): `ACCEPT`.
  - `GO:0046933` (`contributes_to` `proton-transporting ATP synthase activity, rotational mechanism`, `IBA`): `ACCEPT`.
  - `GO:0015986` (`proton motive force-driven ATP synthesis`, `IBA`, `IEA`): refined uniformly via `MODIFY` across both rows to `GO:0042776` (`proton motive force-driven mitochondrial ATP synthesis`) because `PTN000294648` and `InterPro:IPR008689`/`IPR036228` define strictly eukaryotic mitochondrial Complex V subunit d (`PMID:38164968`).
- **Removed / Over-Annotated InterPro2GO Proton-Channel Artifacts**:
  - `GO:0015078` (`enables` `proton transmembrane transporter activity`, `IEA` `InterPro:IPR008689`/`IPR036228`): `REMOVE` + `source_defects` (`WRONG_TERM` on `INTERPRO` `InterPro:IPR008689`); `Q17763` has zero transmembrane helices (`max KD18 = 0.750`) and resides on the matrix face of the peripheral stalk, whereas transmembrane proton conduction occurs at the Fo subunit a / c8-ring interface (`PMID:29074581`, `PMID:38164968`).
  - `GO:1902600` (`involved_in` `proton transmembrane transport`, `IEA` `GO_REF:0000108` from `GO:0015078`): `MARK_AS_OVER_ANNOTATED`.
- **Proposed `NEW` Direct Molecular Function**:
  - `enables` `GO:0005198` (`structural molecule activity`, `IC` `GO_REF:0000036` from `GO:0045259`), capturing the direct non-catalytic peripheral-stalk structural-clamp role of *C. elegans* `ATP-5` established by Nano-LC mass spectrometry of purified dimers, cryo-ET sub-tomogram averaging, and peripheral-stalk modeling (`PMID:38164968`).
- **UniProt TrEMBL `ARBA` Keyword Note**:
  - `UniProtKB:Q17763` carries automated ARBA keyword `KW   CF(0)` (chloroplast Fo nomenclature) and `Hydrogen ion transport`; documented in `references[].reference_review` and `source_defects`.
