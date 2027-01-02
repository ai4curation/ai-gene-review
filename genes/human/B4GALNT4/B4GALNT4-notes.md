# Curation Notes for Human `B4GALNT4` (`UniProtKB:Q76KP1`, `PTHR12369:SF46`)

## 2027-01-01 — Batch 96 (`PANTHER:PTHR12369`) Family-Guided Review

### 1. Evolutionary Placement and Domain/Active-Site Architecture
- **Family & Subfamily**: Member of `PANTHER:PTHR12369` (*CHONDROITIN SYNTHASE*), subfamily `PTHR12369:SF46` (*N-ACETYL-BETA-GLUCOSAMINYL-GLYCOPROTEIN 4-BETA-N-ACETYLGALACTOSAMINYLTRANSFERASE 1*). `B4GALNT4` (`Q76KP1`, 1,039 aa, SV=1) arose from a vertebrate duplication (`PTN008536975`) shared with `B4GALNT3` (`Q6L9W6`, `PTHR12369:SF15`, 42.6% sequence identity) within the eumetazoan LacdiNAc synthase clade (`PTN000961914`).
- **Domain Architecture & Catalytic Motifs (`PTHR12369-bioinformatics/RESULTS.md`)**:
  - Single-pass type II Golgi transmembrane protein (`aa 7–25` signal-anchor), luminal stem region containing the conserved **non-catalytic PA14 domain** essential for glycoprotein and oligosaccharide transfer (`PMID:38844136`), and C-terminal **CAZy GT7 catalytic domain** (`InterPro:IPR008428`).
  - Lacks an active N-terminal GT31 glucuronosyltransferase domain (`N190/S191/E192`, `D256/H257`, `P309` at the aligned `CHSY1` GT31 columns) and has no chondroitin polymerase activity.
  - Retains the intact C-terminal GT7 catalytic triad:
    - **`D915-L916-H917`** (`DLH` motif, homologous to `CHSY1` `D631-V632-D633` and `B4GALNT3` `D879-L880-H881`)
    - **`W989-G990-G991-E992-D993`** (`D993` catalytic base, homologous to `CHSY1` `D720`)
    - **`H1017`** (direct Mn2+ ligand, homologous to `CHSY1` `H744`).

### 2. Primary Biochemical Evidence
- **Core Enzymatic Reaction (`GO:0033842`, EC `2.4.1.244`)**:
  - Gotoh et al. (`PMID:15044014`) cloned full-length human `B4GALNT4` (`AB089939`, 1,039 aa) and demonstrated that recombinant soluble `B4GALNT4` transfers `GalNAc` from `UDP-GalNAc` in a `beta-1,4` linkage onto `GlcNAc-beta-benzyl` and oligosaccharide acceptors to synthesize `LacdiNAc` (`GalNAc-beta-1,4-GlcNAc`), with acceptor specificity similar to `B4GALNT3` in vitro but non-overlapping tissue expression (high in brain, fetal kidney, ovary, and colon rather than stomach/testis).
  - Tokoro et al. (`PMID:38844136`) demonstrated that `B4GALNT4` shares the stem PA14 domain with `B4GALNT3` and that `LacdiNAc` installation on N-glycans suppresses downstream sialylation, fucosylation, and HNK-1 capping while being blocked upstream by bisecting `GlcNAc`.

### 3. External Deep-Research Audit (`B4GALNT4-deep-research-affinage.md`)
- Audited `B4GALNT4-deep-research-affinage.md` in `references[].reference_review`: `relevance: HIGH`, `correctness: DISPUTED`, with a `CONFIRMED` `WRONG_STATEMENT` `source_defect` (`resource: AFFINAGE`).
  - While Affinage accurately captures `B4GALNT4`'s Golgi type-II LacdiNAc synthesis (`PMID:30898876`, `PMID:33403396`) and PA14 domain requirement (`PMID:38844136`), it uncritically repeats claims from two 2026 oncology papers (`PMID:42172843` on `SLC7A11` `N314` and `PMID:41698153` on `PDK1`/`PDPK1` `N531`) asserting that `B4GALNT4` directly *"N-glycosylates"* client proteins at asparagine residues. Biochemically, primary attachment of N-glycans to Asn is catalyzed in the ER by oligosaccharyltransferase (`OST`), whereas Golgi `B4GALNT4` only adds `beta-1,4-GalNAc` onto terminal `beta-GlcNAc` branches of pre-existing N-glycans; mutating an Asn sequon (`N314` or `N531`) abolishes the entire N-glycan scaffold rather than proving direct polypeptide N-glycosylation by `B4GALNT4`. Furthermore, cytosolic/pleckstrin-domain kinase `PDPK1` (often mislabeled `PDK1`) does not normally traverse the Golgi lumen. Accordingly, we do not import downstream ferroptosis or PI3K-AKT cancer phenotypes as core GO process annotations.

### 4. Summary of Annotation Decisions
- **`ACCEPT` (3 rows)**: `GO:0005794` (`IBA` `GO_REF:0000033`), `GO:0032580` (`IEA` `GO_REF:0000120`), `GO:0033842` (`IEA` `GO_REF:0000120`).
- **`MODIFY` (3 rows)**: All three `GO:0008376` (`acetylgalactosaminyltransferase activity`) rows (`IBA` `GO_REF:0000033` from `PTN000961849`, `IDA` `PMID:15044014`, `IEA` `GO_REF:0000117`) refined to `GO:0033842`, with `residue_claims` (`RETAINED` on `D915`, `D993`, `H1017`) on the `IBA` row.
- **`NEW` (1 row)**: `GO:0009101` (`glycoprotein biosynthetic process`, `IDA` `PMID:15044014`) to fill the missing core Biological Process annotation consistently with `B4GALNT3` and `PTHR12369-review.yaml`.
