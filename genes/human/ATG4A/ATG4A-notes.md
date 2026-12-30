# Curation Notes for Human `ATG4A` (`UniProtKB:Q8WYN0`)

## 1. Gene & Protein Summary
- **Gene symbol**: `ATG4A` (`HGNC:16489`; aliases `APG4A`, `AUTL2`, `autophagin-2`)
- **UniProtKB**: `Q8WYN0` (sequence version `1`, `398` aa; `EC 3.4.22.-`)
- **PANTHER 19.0**: `PANTHER:PTHR22624` (*CYSTEINE PROTEASE ATG4*), subfamily `PTHR22624:SF35` (*CYSTEINE PROTEASE ATG4A*), leaf `PTN002503339`
- **Catalytic and regulatory architecture** (`interpro/panther/PTHR22624/PTHR22624-bioinformatics/RESULTS.md`):
  - Peptidase C54 catalytic triad: nucleophile `Cys77` (`73-AGWGCMLRCGQM-84`), polarizing `Asp279`, and general base/acid `His281` (`275-LIFLDPHTTQT-285`) — note that while N-terminal residues are shifted `+3` relative to `ATG4B` (`Q9Y4P1`: `Tyr54`, `Cys74`, `Cys78`, `Trp142`), a 2-residue internal length difference brings `ATG4A`'s dyad to `Asp279`/`His281` (`+1` relative to `ATG4B` `Asp278`/`His280`).
  - Oxyanion-hole `Tyr57` (`53-LWFTYRRKF-61`) and substrate-clamp `Trp145` (`141-SIGEWFGPN-149`).
  - Redox-regulatory cysteine `Cys81` (`+4` from `Cys77` in `73-AGWGCMLRCGQM-84`), oxidized by starvation-induced `H2O2` to reversibly attenuate delipidation and permit autophagosome formation (`PMID:17347651`).
  - C-terminal LC3-interacting region (LIR) `393-FEIL-396` (`388-DLEEDFEILSV-398`), governing access to lipidated GABARAP/LC3 substrates (`PMID:29458288`, `PMID:32732290`); lacks an N-terminal caspase `DEVD` motif (unlike `ATG4C`/`ATG4D`).
  - Targeted by coxsackievirus B3 protease 2A before `Gly374` (`PMID:36146840`), truncating the C-terminal LIR tail and inactivating autophagy function.
- **Alternative splice isoforms** (`Q8WYN0` `FT VAR_SEQ`):
  - `Q8WYN0-1` (`398` aa, canonical): intact catalytic triad (`Cys77`/`Asp279`/`His281`), `Tyr57`, `Trp145`, and C-terminal LIR `393-FEIL-396`.
  - `Q8WYN0-2` (`VSP_013025` missing `211..272`): deletes 62 aa of the core C54 fold including substrate-binding and regulatory-loop determinants upstream of `Asp279`/`His281`.
  - `Q8WYN0-3` (`VSP_025902` missing `1..77`): catalytically inactive, missing oxyanion-hole `Tyr57` and catalytic nucleophile `Cys77`.
  - `Q8WYN0-5` (isoform `4`, `VSP_030499` missing `41..64`): lacks oxyanion-hole `Tyr57`.

## 2. Substrate Specificity & Cellular Role
- **Priming vs delipidation specificity**:
  - `ATG4A` was originally isolated as the human C-terminal priming protease for `GABARAPL2` (`GATE-16`), cleaving after `Gly116` (`PMID:12473658`).
  - Comparative kinetics across all four mammalian ATG4 paralogs (`PMID:21177865`) established that `ATG4A` is the second fastest soluble priming enzyme after `ATG4B`, strongly favoring the `GABARAP` subfamily (especially `GABARAPL2`/`GATE-16`) with minimal priming activity toward soluble `MAP1LC3B`.
  - On lipid-anchored substrates in reconstituted proteoliposomes (`PMID:29458288`), all four human ATG4 proteases (`ATG4A`–`D`) are activated to comparable delipidation rates in a C-terminal LIR-sensitive manner.
  - In `ATG4B/C/D`-depleted human cells (`PMID:30661429`), endogenous `ATG4A` contributes to residual `GABARAPL1`/`GABARAPL2` priming sufficient for GABARAPL1 lipidation on autophagic structures, and human ATG4s also cleave covalent `LC3`/`GABARAP`–protein adducts ("deLC3ylation", `PMID:31315929`). However, when re-expressed alone in `ATG4A/B/C/D` quadruple-knockout HeLa cells (`PMID:32732290`), `ATG4A` without `ATG4B` (or LC3 processing) cannot sustain full macroautophagic flux and allows GABARAP accumulation on non-autophagosomal membranes.
  - Cell-type-selective physiological roles include selective upregulation in maturing human erythroid progenitors where `ATG4A` is required for mitochondrial clearance (reticulocyte mitophagy) and enucleation (`PMID:35443024`), antiviral autophagy against HSV2 in CNS/fibroblast innate defense (`PMID:33310865`), and compensatory upregulation upon `ATG4B` loss in pancreatic cancer cells (`PMID:37701987`).

## 3. Audit of External Provider Synthesis (`ATG4A-deep-research-affinage.md`)
- `self_evaluation_pairwise: tie`, `n_discoveries: 13`, `citation_count: 14`.
- **Strengths**: Captures `PMID:32732290` (C-terminal LIR and QKO insufficiency), `PMID:35443024` (erythroid maturation & mitochondrial clearance), `PMID:33310865` (HSV2 antiviral autophagy), `PMID:36146840` (CVB3 2A cleavage before `Gly374`) and `PMID:37701987` (centrosomal pro-LC3B/cell-cycle defects in `ATG4A`/`ATG4B` DKO).
  - The gastric cancer citation in the provider synthesis (PMID:27276686) is indexed as “Retracted Publication”. Its proposed Notch/EMT mechanism is excluded from the evidence for ATG4A.
- **Defects recorded in `references[].reference_review.source_defects`**:
  1. `OUTDATED_STATEMENT` / `WRONG_STATEMENT` (`slot: current_model` & `citations`): Cites malformed preprint token `PMID:bio_10.1101_2025.01.25.634746` (`WRONG_STATEMENT` in `slot: citations`) and omits `ATG4A`'s selective biochemical efficiency as the primary mammalian `GABARAPL2`/`GATE-16` priming protease (`PMID:12473658`, `PMID:21177865`) while overstating `PMID:32732290` as a blanket inability to delipidate GABARAP (`PMID:29458288` showed robust reconstituted delipidation by `ATG4A`).
  2. `MISSING_STATEMENT` (`slot: localization`): Outputs `- **localization:** *(none)*` and coarse `goslim_generic` `GO:0140096` / `GO:0016787` instead of cytosolic/cytoplasmic localization (`GO:0005829` / `GO:0005737`) and `GO:0004197` / `GO:0019786`.
- Note on retracted `PMID:12446702` (Mariño et al. 2003, withdrawn `PMID:30808002`): Cited in UniProt `DE AltName: Autophagin-2`; recorded in `references` with `is_invalid: true` and never used as evidence.

## 4. GOA Annotation Accounting (`29` raw GOA rows -> `28` unique seeded + `1` `NEW` = `29` `existing_annotations`)
- `ATG4A-goa.tsv` contains `29` rows, which collapse to `28` unique GOA-derived `existing_annotations` entries because `('GO:0008234', 'enables', 'IDA', 'PMID:12473658', '')` is present twice in GOA: once assigned by `UniProt` (`20050323`) and once assigned by `MGI` (`20060110`) — recorded as `DUPLICATE_ASSERTION` in `source_defects`. One `NEW` row is added for `GO:0005829` (`cytosol`, `is_active_in`, `IDA PMID:31315929`) per `projects/CYTOPLASM.md`, bringing `existing_annotations` to `29` entries.
- **Actions**:
  - `ACCEPT` (9): `GO:0000045` (`IBA`, `IDA PMID:21177865`), `GO:0004197` (`IBA`), `GO:0016485` (`IBA`), `GO:0019786` (`IBA`, `IDA PMID:31315929`, `IEA`), `GO:0051697` (`IDA PMID:29458288`, `IDA PMID:32732290`).
  - `NEW` (1): `GO:0005829` (`cytosol`, `is_active_in`, `IDA PMID:31315929`).
  - `TOO_GENERAL` (3): `GO:0005737` (`cytoplasm`: `IBA`, `IEA`, `ISS` — entailed by `is_active_in` `GO:0005829` `cytosol` per `projects/CYTOPLASM.md`).
  - `KEEP_AS_NON_CORE` (2): `GO:0000423` (`mitophagy` `IBA` — supported in human erythroid maturation `PMID:35443024` and PINK1/Parkin phagophore growth `PMID:33773106`, downstream selective cargo context), `GO:0035973` (`aggrephagy` `IBA`).
  - `MODIFY` (10): `GO:0006508` (`proteolysis` `IDA` x3: `PMID:12473658`, `PMID:15169837`, `PMID:21177865` -> `GO:0016485`), `GO:0006914` (`autophagy` `IDA PMID:30661429` -> `GO:0000045`), `GO:0008234` (`cysteine-type peptidase activity` `IDA` x5 + `IEA` x1 -> `GO:0004197` and/or `GO:0019786`).
  - `MARK_AS_OVER_ANNOTATED` (1): `GO:0034727` (`piecemeal microautophagy of the nucleus` `IBA` from yeast `SGD:S000005167`).
  - `REMOVE` (3): bare `GO:0005515` (`protein binding` `IPI` x3: `PMID:25416956` `Q8IVW4`, `PMID:25416956` `Q9H0R8`/`GABARAPL2`, `PMID:32296183` `Q9H0R8`/`GABARAPL2`).
