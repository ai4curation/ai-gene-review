# Curation Notes for Human ASAP2 (`UniProtKB:O43150`, `PANTHER:PTHR45854:SF4`)

## 1. Gene & Family Identity
- **HGNC symbol**: `ASAP2` (*ArfGAP with SH3 domain, ankyrin repeat and PH domain 2*; aliases `AMAP2`, `CENTB3`, `DDEF2`, `KIAA0400`, `PAG3`, `PAP`, `SHAG1`).
- **UniProtKB**: `O43150` (canonical isoform `O43150-1`, 1,006 aa, sequence version 3).
- **PANTHER subfamily**: `PTHR45854:SF4` (*ARFGAP WITH SH3 DOMAIN, ANKYRIN REPEAT AND PH DOMAIN 2-RELATED*; jawed-vertebrate sister paralog of `ASAP1`).

## 2. Domain Architecture & Key Sequence-Verified Sites (`O43150`)
Canonical human `ASAP2` (`1,006 aa`) shares the full ASAP multidomain architecture (lacking only the `SF2`-specific `E/DLPPKP` repeat array of `ASAP1`):
1. **N-BAR domain** (`~35–246`): Contains **`Cys86`**, the conserved selenoprotein K (`SELENOK`)-dependent S-palmitoylation site (`Cys86` in both human `O43150` and mouse `Q7SIG6`) required for calpain-2 cleavage within the BAR domain and release from maturing macrophage phagocytic cups (`PMID:27601625`).
2. **PH domain** (`~306–408`): Retains the canonical `PI(4,5)P2`-coordinating basic pocket (`Lys314`, `Arg326`, `His339` in `O43150`) that mediates `PI(4,5)P2`-dependent activation of Arf-GAP catalysis (`PMID:10022920`, `PMID:10601011`).
3. **C4-type Zn2+-finger Arf-GAP domain** (`~423–539`): Coordinates structural `Zn2+` via `Cys436`, `Cys439`, `Cys456`, and `Cys459` and supplies the invariant catalytic arginine finger **`Arg464`** (`O43150`, corresponding to mouse `Asap2` `Arg467` in `Q7SIG6`; `PMID:10022920`, `PMID:10601011`).
4. **Ankyrin repeats** (`~556–680`) and **proline-rich / C-terminal SH3 region** (`~948–1005`): Binds `PTK2B`/`Pyk2` (`PMID:10022920`), paxillin (`PXN`; `PMID:10749932`), and `SH3KBP1`/`CIN85` (`PMID:37061723`), with `TAOK3` phosphorylation sites at `Ser701`, `Ser712`, `Ser722`, `Ser728` (`PMID:41850541` — verified `S701`, `S712`, `S722`, `S728` in `O43150`).

## 3. Arf1/Arf5 vs Arf6 Substrate Specificity Controversy
- **Purified biochemical specificity (`PMID:10022920`, `PMID:10601011`)**: Recombinant `ASAP2` (`PAPalpha`) purified from *E. coli* or mammalian cells exhibits potent `PI(4,5)P2`-stimulated GAP activity on class I **ARF1** and class II **ARF5**, and **far weaker** (~100- to 1,000-fold lower) catalytic efficiency on class III **ARF6**.
- **Cell-biological `PAG3`/`AMAP2` claims (`PMID:10749932`, `PMID:11304556`)**: Kondo et al. (`PMID:10749932`) did not assay purified GAP kinetics on `ARF6` (explicitly citing prior work showing in vitro GAP activity toward several ARFs and noting that all three ARF classes affected paxillin localization), while Uchida et al. (`PMID:11304556`) inferred `ARF6` as an intracellular substrate in `FcgammaR`-mediated macrophage phagocytosis from co-localization at phagocytic cups and rescue of `ASAP2`-overexpression blockade by `ARF6` (but not `ARF1` or `ARF5`) co-overexpression.

## 4. Audit of External Sources & Symbol-Collision Defects
- **`PMID:11716503` GOA `IPI` row (`GO:0005515` with `NUDT21`/`O43809`, `assigned_by: UniProt`)**: Classic **`PAP` symbol collision**! `PMID:11716503` (Kim & Lee 2001 *FEBS Lett*, *"Interaction between mammalian poly(A) polymerase and human cleavage factor I 25-kDa subunit"*) studied bovine nuclear **poly(A) polymerase alpha (`PAPOLA`, human ortholog `UniProtKB:P51003`)**, NOT Pyk2 C-terminus-associated protein `PAP`/`ASAP2` (`UniProtKB:O43150`)! Recorded as `UNIPROT` `WRONG_GENE_PRODUCT` (`cause: SYMBOL_COLLISION`, `requested_change: DELETE_ROW`).
- **`ASAP2-uniprot.txt`**: `CC -!- FUNCTION: Activates the small GTPases ARF1, ARF5 and ARF6.` inverts the biochemical polarity of a GTPase-activating protein (`GAP`), which stimulates GTP hydrolysis to **inactivate** ARF GTPases (`PMID:10022920`, `PMID:10601011`). Recorded as `UNIPROT` `WRONG_STATEMENT`.
- **`ASAP2-deep-research-affinage.md`** (`https://affinage.wi.mit.edu/api/gene/ASAP2`, `faith_pct: 100.0%`): Contains two `AFFINAGE` `WRONG_STATEMENT` defects (`correctness: DISPUTED`):
  1. In `dated_findings` (`PMID:10749932`), claims `ASAP2` `"exhibits ARF-GAP activity toward ARF6 in vitro"`, whereas `PMID:10749932` performed no in vitro GAP assays and cited prior work (`PMID:10022920`) showing strong `PI(4,5)P2`-dependent GAP activity on `ARF1` and `ARF5` with minimal activity on `ARF6`.
  2. In `Current model`, asserts `ASAP2` acts `"through its GAP activity toward ARF6 (but not ARF1 or ARF5)"` to control paxillin recruitment (`[PMID:10749932, PMID:11304556]`), erasing `ASAP2`'s primary purified enzymatic specificity for `ARF1` and `ARF5` (`PMID:10022920`, `PMID:10601011`) and misrepresenting `PMID:10749932`, which reported that all three ARF classes affected paxillin localization.
