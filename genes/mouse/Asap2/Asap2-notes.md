# Curation Notes for Mouse Asap2 (`UniProtKB:Q7SIG6`, `PANTHER:PTHR45854:SF4`)

## 1. Gene & Family Identity
- **MGI symbol**: `Asap2` (*ArfGAP with SH3 domain, ankyrin repeat and PH domain 2*; aliases `Ddef2`, `Pag3`, `Pap`, `Papalpha`).
- **UniProtKB**: `Q7SIG6` (canonical mouse `Papbeta`-type 958-aa isoform `Q7SIG6-1`, sequence version 3; 1,005-aa `Papalpha` isoform `Q7SIG6-2`, `PMID:10022920`).
- **PANTHER subfamily**: `PTHR45854:SF4` (1:1 mammalian ortholog of human `ASAP2` `O43150`).

## 2. Domain Architecture & Native `Q7SIG6` Residue Coordinates
Mouse `Asap2` (`Q7SIG6`, 958 aa) was cloned directly from mouse brain by Andreev et al. (`PMID:10022920`) and functionally characterized in mouse macrophages (`P388D1` and primary bone marrow-derived macrophages) by Uchida et al. (`PMID:11304556`) and Norton et al. (`PMID:27601625`):
1. **N-BAR domain** (`~35–249`): Contains **`Cys86`**, the direct selenoprotein K (`Selenok`)-dependent S-palmitoylation site identified in mouse macrophages (`PMID:27601625`); palmitoylation at `Cys86` licenses calpain-2 proteolysis within the BAR domain so cleaved `Asap2` dissociates from maturing `FcgammaR` phagocytic cups, enabling cup closure and efficient IgG-opsonized phagocytosis (`PMID:27601625`).
2. **PH domain** (`~309–411`): Conserved `PI(4,5)P2`-coordinating pocket (`Lys317`, `Arg329`, `His342` in `Q7SIG6`) mediating `PI(4,5)P2`-dependent GAP activation (`PMID:10022920`).
3. **C4-type Zn2+-finger Arf-GAP domain** (`~426–542`): Coordinates `Zn2+` via `Cys439`, `Cys442`, `Cys459`, and `Cys462` and supplies the invariant catalytic arginine finger **`Arg467`** (`PMID:10022920`, `PMID:10601011`). Recombinant mouse `Papalpha`/`Papbeta` catalyzes `PI(4,5)P2`-dependent GTP hydrolysis on **Arf1 and Arf5** in vitro and has far weaker activity on Arf6 (`PMID:10022920`, `PMID:10601011`), while regulating `Arf6`/actin dynamics at macrophage phagocytic cups in cells (`PMID:11304556`, `PMID:27601625`).
4. **Ankyrin repeats** (`~559–683`), **proline-rich region**, and **C-terminal SH3 domain** (`~900–957`): Binds `Ptk2b`/`Pyk2` (`PMID:10022920`) and paxillin (`PMID:10749932`).

## 3. Audit of Existing GOA Rows & Stale ND Annotation
- **Stale `ND` row (`GO:0005575` `cellular_component`, `GO_REF:0000015`, `assigned_by: MGI`)**: **`REMOVE` with `nd_case: STALE`**! Multiple primary mouse studies directly localize mouse `Asap2` in mouse cells:
  1. `PMID:10022920` (Andreev et al. 1999): Endogenous and expressed mouse `PAP`/`Asap2` localizes to the Golgi complex and plasma membrane ruffles in Swiss 3T3 / 293T cells.
  2. `PMID:11304556` (Uchida et al. 2001): Endogenous and expressed `PAG3`/`Asap2` is enriched with F-actin and `ARF6` at **phagocytic cups** (`GO:0001891`) formed beneath IgG-opsonized beads in mouse `P388D1` macrophages.
  3. `PMID:27601625` (Norton et al. 2017): In primary mouse bone marrow-derived macrophages, `Asap2` accumulates at `FcgammaR` **phagocytic cups** unless `Selenok`-dependent `Cys86` palmitoylation and calpain-2 cleavage release it.
  Recorded with `MGI` `OUTDATED_STATEMENT` / `DELETE_ROW` `source_defects` and paired with `NEW` `GO:0001891` (`phagocytic cup`) and `GO:0006909` (`phagocytosis`).
- **`Asap2-uniprot.txt`**: Propagates the inverted `CC -!- FUNCTION: Activates the small GTPases ARF1, ARF5 and ARF6.` statement (`UNIPROT` `WRONG_STATEMENT`).
