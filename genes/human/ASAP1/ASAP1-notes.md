# Curation Notes for Human ASAP1 (`UniProtKB:Q9ULH1`, `PANTHER:PTHR45854:SF2`)

## 1. Gene & Family Identity
- **HGNC symbol**: `ASAP1` (*ArfGAP with SH3 domain, ankyrin repeat and PH domain 1*; aliases `AMAP1`, `CENTB4`, `DDEF1`, `KIAA1249`, `PAG2`).
- **UniProtKB**: `Q9ULH1` (canonical isoform `Q9ULH1-1`, 1,129 aa, sequence version 4).
- **PANTHER subfamily**: `PTHR45854:SF2` (*ARF-GAP WITH SH3 DOMAIN, ANKYRIN REPEAT AND PH DOMAIN-CONTAINING PROTEIN 1*; clade root `PTN002912277`).

## 2. Domain Architecture & Ortholog/Isoform Residue Mapping
Canonical human `ASAP1` (`Q9ULH1`, 1,129 aa) comprises:
1. **N-BAR domain** (`~35–265`): Crescent-shaped homodimeric membrane-sensing/tubulating module (`PMID:16431365`) that also directly binds and unipolar-bundles F-actin via a basic patch (`Lys75`, `Lys76`, `Lys79`; `PMID:31785555`, `PMID:32444496`, `PMID:35143843`), binds nonmuscle myosin IIA (`MYH9`; `PMID:26893376`), binds the rhodopsin `FR` ciliary targeting motif (`PMID:22983554`), and binds `RAB11FIP3` (`PMID:18685082`, `PMID:25673879`), while intramolecularly autoinhibiting basal GAP catalysis (`PMID:19017632`).
2. **PH domain** (`~325–426`): Cooperatively binds `PI(4,5)P2` across canonical (`Lys333`, `Arg345`, `His358` in `Q9ULH1`, corresponding to mouse `Asap1` `Lys348`, `Arg360`, `His373` in `PDB:5C6R`/`5C79`, `PMID:26365802`) and atypical pockets and directly engages the myristoylated N-terminus of `ARF1` (`PMID:31591270`, `PMID:32998886`, `PMID:37989735`) to stimulate GAP catalysis by >10^4-fold (`PMID:10734117`).
3. **C4-type Zn2+-finger Arf-GAP domain** (`~441–557`): Coordinates a structural `Zn2+` ion via `Cys454`, `Cys457`, `Cys474`, and `Cys477` and supplies the invariant catalytic arginine finger **`Arg482`** (`Q9ULH1`, corresponding to mouse `Asap1` `Arg497` in `Q9QWY8` and bovine `ASAP1` `Arg485` in `O97902`; `PMID:9819391`, `PMID:10601011`, `PMID:17112341`).
4. **Ankyrin repeats** (`~574–699`): Pack rigidly against the Arf-GAP core to stabilize the catalytic fold (`PMID:10601011`).
5. **Proline-rich region, tandem `E/DLPPKP` repeats, and Src/Pyk2 phosphorylation site**: Includes Src/Pyk2 phosphorylation target **`Tyr767`** in `Q9ULH1` (corresponding to mouse `Asap1a` `Tyr782` in `Q9QWY8`; `PMID:9819391`, `PMID:12771146`, `PMID:17893324`) and tandem `E/DLPPKP` octapeptide repeats (`~795–914`) distinctive of `SF2`. Note that mouse `Asap1a` (`Q9QWY8`, 1,147 aa) includes a 15-aa rodent-retained alternative exon in the BAR–PH linker containing `Tyr308` (`PMID:12771146`), which is spliced out in canonical human `Q9ULH1` (where residue 308 is `Arg308` and residue 782 is `Ser782`).
6. **C-terminal SH3 domain** (`~1065–1125`): Binds focal adhesion kinase (`PTK2`/`FAK`; `PMID:12058076`), `PTK2B`/`Pyk2` (`PMID:12771146`), and noncanonical positively charged `xPx+Px+` motifs in `MICAL1` and giant ankyrin-B (`ANK2`) via two acidic surface patches (`PMID:36674928`, `PMID:39265663`).

## 3. Arf Substrate Specificity
- Purified full-length and `PZA` (`PH–ArfGAP–ANK`) `ASAP1` are potent `PI(4,5)P2`-dependent GAPs for class I (**ARF1**) and class II (**ARF5**, **ARF4**) GTPases (`kcat ~57 s^-1`, `Km ~2.2 uM` on `Arf1-GTP`; `PMID:9819391`, `PMID:17112341`, `PMID:22983554`) and utilize class III **ARF6** substantially less efficiently in vitro—requiring ~200-fold more `PZA` protein for `Arf6` than for `Arf1` (`PMID:9819391`)—and show no ARF6 GAP activity in cell-based assays (`PMID:11773070`, `PMID:18685082`), although overexpression/oncogenic `AMAP1` studies report non-catalytic or effector-like interactions with hyperactivated `ARF6` (`PMID:37500798`).

## 4. Audit of External Sources & Existing GOA Rows
- **`ASAP1-deep-research-affinage.md`** (`https://affinage.wi.mit.edu/api/gene/ASAP1`, `faith_pct: 97.6%`): High-recall synthesis of 43 primary papers, but contains three concrete `source_defects` (`correctness: DISPUTED`):
  1. Unflagged mouse `Asap1a` (`Q9QWY8`) residue coordinates `Y308 and Y782` (`PMID:12771146`) presented in a human `Q9ULH1` profile (`308` in `Q9ULH1` is `Arg308` because the exon carrying mouse `Tyr308` is absent from canonical `Q9ULH1`, and mouse `Tyr782` corresponds to human `Tyr767`).
  2. Unflagged mouse `Asap1a` catalytic/interface coordinates `Arg-497` and `W479, I490, R505, L511, D512` (`PMID:17112341`) presented without offset in a human `Q9ULH1` profile (human equivalents: `Arg482` and `Trp464, Ile475, Arg490, Leu496, Asp497`).
  3. Malformed citation entry `- PMID:39763923` representing an unrefereed 2024 bioRxiv preprint indexed in PubMed (`journal: bioRxiv`), noted in `review_notes`. Coarse `goslim_generic` GO terms (`GO:0098772`, `GO:0008092`, `GO:0008289`, `GO:0060090`) were not imported.
- **`ASAP1-uniprot.txt`**: `CC -!- SUBUNIT` contains a gene-symbol typo `"RAP11FIP3"` instead of `RAB11FIP3` (`PMID:25673879`); recorded as `UNIPROT` `WRONG_STATEMENT`.
- **GOA `GO:0045296` (`cadherin binding`, `HDA`, `PMID:25468996`, `BHF-UCL`)**: Marked `MARK_AS_OVER_ANNOTATED` with `ARUK_UCL` `WRONG_TERM` (`SCOPE_OVER_REACH`) defect because `PMID:25468996` is an E-cadherin–BirA* proximity biotinylation (`BioID`) screen of 561 vicinal proteins at cell-cell contacts (~10–20 nm radius) and did not test direct binding between `ASAP1` and any cadherin.
- **35 bare `GO:0005515` (`protein binding`, `IPI`) rows**: `REMOVE` per protein-binding policy.
